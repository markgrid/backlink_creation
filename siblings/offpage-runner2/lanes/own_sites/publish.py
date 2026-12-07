"""Publish a validated draft to one of the own sites, rebuild the sites, and verify the live page.

Publishing = one Sanity mutation (createOrReplace of document `post-<slug>`) into that site's own Sanity project, using the
site's write token (SANITY_API_WRITE_TOKEN_<SITE>, read from the llm-blog env file, never printed). createOrReplace on a
fixed id means a rerun never creates a second copy.

The sites are static: a post appears after the next rebuild. rebuild() builds now; otherwise the builder rebuilds on the
next daily push (about 13:11 IST, 18:47 IST, 06:53 IST).
"""
from __future__ import annotations

import datetime as dt
import re
import subprocess
import time

import requests

from common import env
from lanes.own_sites.sites import SITES, Site

API_VERSION = "2024-01-01"
DATASET = "production"
AUTOPOSTER_DIR = "/root/markgrid-autoposter"
BUILD_CMD = ["docker", "compose", "run", "--rm", "--no-deps", "markgrid-llmblog-builder", "build-now"]


class PublishError(RuntimeError):
    pass


def _base(site: Site) -> str:
    return f"https://{site.sanity_project}.api.sanity.io/v{API_VERSION}"


def _headers(site: Site) -> dict:
    return {"Authorization": f"Bearer {env.need(site.token_name)}"}


def doc_id(slug: str) -> str:
    return f"post-{slug}"


def sanity_doc(site: Site, slug: str, draft: dict, publish_date: dt.date | None = None) -> dict:
    when = dt.datetime.combine(publish_date or dt.date.today(), dt.time(9, 0), tzinfo=dt.timezone.utc).isoformat()
    return {
        "_id": doc_id(slug), "_type": "post", "site": site.id, "title": draft["title"],
        "slug": {"_type": "slug", "current": slug}, "description": draft["description"],
        "publishedAt": when, "updatedAt": when,
        "authorName": site.desk, "authorBio": site.desk_bio,
        "category": "Essay", "contentType": "essay", "tags": draft["tags"],
        "markdownBody": draft["markdown"], "sources": [], "faqItems": [], "keyClaims": [],
    }


def count_posts(site: Site) -> int:
    """Read-only: how many posts the site's Sanity project holds (also proves the token works)."""
    r = requests.get(f"{_base(site)}/data/query/{DATASET}", headers=_headers(site), timeout=30,
                     params={"query": 'count(*[_type=="post"])'})
    if r.status_code != 200:
        raise PublishError(f"{site.id}: Sanity HTTP {r.status_code}")
    return int(r.json()["result"])


def exists(site: Site, slug: str) -> bool:
    r = requests.get(f"{_base(site)}/data/query/{DATASET}", headers=_headers(site), timeout=30,
                     params={"query": "defined(*[_id==$id][0]._id)", "$id": f'"{doc_id(slug)}"'})
    if r.status_code != 200:
        raise PublishError(f"{site.id}: Sanity HTTP {r.status_code}")
    return bool(r.json()["result"])


def publish(site: Site, slug: str, draft: dict, publish_date: dt.date | None = None) -> str:
    """Returns the public URL the post will have once the site is rebuilt. Writes nothing if the id already exists."""
    if exists(site, slug):
        return site.url(slug)
    doc = sanity_doc(site, slug, draft, publish_date)
    r = requests.post(f"{_base(site)}/data/mutate/{DATASET}", headers=_headers(site), timeout=60,
                      json={"mutations": [{"createOrReplace": doc}]})
    if r.status_code != 200:
        raise PublishError(f"{site.id}: Sanity write HTTP {r.status_code}: {r.text[:200]}")
    return site.url(slug)


def rebuild() -> tuple[bool, str]:
    """Build all five sites now so the new posts go live. Needs docker access to the autoposter stack."""
    p = subprocess.run(BUILD_CMD, cwd=AUTOPOSTER_DIR, capture_output=True, text=True, timeout=1800)
    return p.returncode == 0, (p.stdout + p.stderr)[-600:]


def verify(url: str, target_url: str, anchor: str, wait_s: int = 0) -> dict:
    """Open the public page logged out and look for the link, its rel and any noindex."""
    deadline = time.time() + wait_s
    while True:
        try:
            r = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0 (offpage-runner2 check)"})
        except requests.RequestException as e:
            r = None
            err = str(e)[:100]
        if r is not None and r.status_code == 200:
            html = r.text
            m = re.search(r'<a\b([^>]*\bhref="%s/?"[^>]*)>(.*?)</a>' % re.escape(target_url.rstrip("/")), html, flags=re.S)
            rel = (re.search(r'rel="([^"]*)"', m.group(1)).group(1) if m and re.search(r'rel="([^"]*)"', m.group(1)) else "")
            noindex = bool(re.search(r'<meta[^>]+name="robots"[^>]+noindex', html, flags=re.I))
            return {"ok": bool(m), "http": 200, "anchor_text": re.sub(r"<[^>]+>", "", m.group(2)).strip() if m else "",
                    "rel": rel or "dofollow", "noindex": noindex, "anchor_matches": bool(m) and re.sub(r"<[^>]+>", "", m.group(2)).strip() == anchor}
        if time.time() >= deadline:
            return {"ok": False, "http": r.status_code if r is not None else None, "note": "page not live yet" if r is not None else err}
        time.sleep(20)
