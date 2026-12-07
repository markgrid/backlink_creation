"""GitBook. Docs: https://gitbook.com/docs/developers/gitbook-api/api-reference

One space per article: create space -> change request -> insert a Markdown page -> merge.
Draft stops there (the space is private to the organization).
Public also adds the space to a public docs site named after the client (created on first use) and
publishes the site. The organization is GITBOOK_ORG_ID if set, otherwise the token owner's first one.
"""
from __future__ import annotations

from common.env import env, need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call

PLATFORM_ID = "gitbook"
API = "https://api.gitbook.com/v1"
whoami = keycheck.gitbook


def _h() -> dict:
    (k,) = need("GITBOOK_API_KEY")
    return {"Authorization": f"Bearer {k}"}


def _short(text: str, n: int) -> str:
    """GitBook caps space titles at 50 characters: cut at a word boundary."""
    if len(text) <= n:
        return text
    cut = text[: n - 1].rsplit(" ", 1)[0].rstrip(" :,-")
    return cut + "…"


def _org() -> str:
    if env().get("GITBOOK_ORG_ID"):
        return env()["GITBOOK_ORG_ID"]
    items = call("GET", f"{API}/orgs", headers=_h()).json().get("items", [])
    if not items:
        raise ApiError("GitBook token has no organization")
    return items[0]["id"]


def _site(org: str, title: str) -> dict:
    for s in call("GET", f"{API}/orgs/{org}/sites", headers=_h()).json().get("items", []):
        if s.get("title") == title:
            return s
    return call("POST", f"{API}/orgs/{org}/sites", headers=_h(), json={"title": title, "visibility": "public"}).json()


def publish(post: Post, draft: bool) -> Published:
    org = _org()
    space = call("POST", f"{API}/orgs/{org}/spaces", headers=_h(), json={"title": _short(post.title, 50)}).json()
    cr = call("POST", f"{API}/spaces/{space['id']}/change-requests", headers=_h(),
              json={"subject": f"Add {post.content_key}"}).json()
    doc = {"markdown": f"# {post.title}\n\n{post.body_markdown}\n"}
    # A new space starts with one empty default page ("Page"). Reuse it so the site opens on the article.
    pages = call("GET", f"{API}/spaces/{space['id']}/change-requests/{cr['id']}/content/pages", headers=_h()).json().get("pages", [])
    change = ({"operation": "update_page", "page": pages[0]["id"], "document": doc} if len(pages) == 1
              else {"operation": "insert_page", "document": doc})
    call("POST", f"{API}/spaces/{space['id']}/change-requests/{cr['id']}/content", headers=_h(), json={"changes": [change]})
    call("POST", f"{API}/spaces/{space['id']}/change-requests/{cr['id']}/merge", headers=_h())
    if draft:
        return Published(content_id=space["id"], url=(space.get("urls") or {}).get("app"), public=False)
    site = _site(org, post.anchor_text)
    ss = call("POST", f"{API}/orgs/{org}/sites/{site['id']}/site-spaces", headers=_h(), json={"spaceId": space["id"]}).json()
    try:
        call("POST", f"{API}/orgs/{org}/sites/{site['id']}/publish", headers=_h())
    except ApiError as exc:
        if "already published" not in str(exc).lower():
            raise
    url = (ss.get("urls") or {}).get("published")
    if not url:
        url = (call("GET", f"{API}/orgs/{org}/sites/{site['id']}", headers=_h()).json().get("urls") or {}).get("published")
    return Published(content_id=space["id"], url=url, public=bool(url))


def exists(content_id: str) -> bool:
    try:
        return not call("GET", f"{API}/spaces/{content_id}", headers=_h()).json().get("deletedAt")
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"space {post.title[:60]!r} + public site {post.anchor_text!r}"


def preflight() -> str:
    org = _org()
    sites = call("GET", f"{API}/orgs/{org}/sites", headers=_h()).json().get("items", [])
    return f"org {org}, {len(sites)} site(s): {', '.join(s.get('title', '?') for s in sites) or 'none'}"
