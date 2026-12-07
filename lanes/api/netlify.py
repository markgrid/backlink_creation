"""Netlify. Docs: https://docs.netlify.com/api/get-started/#file-digest-method

One site per article (<client>-<article-key>.netlify.app) holding a single index.html.
Draft mode makes a draft deploy (unlisted preview URL, not the site's main URL).
"""
from __future__ import annotations

import hashlib
import time

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import html_page, site_name

PLATFORM_ID = "netlify"
API = "https://api.netlify.com/api/v1"
whoami = keycheck.netlify


def _h() -> dict:
    (k,) = need("NETLIFY_TOKEN")
    return {"Authorization": f"Bearer {k}"}


def _site(name: str) -> dict:
    for s in call("GET", f"{API}/sites", headers=_h(), params={"name": name, "filter": "owner"}).json():
        if s.get("name") == name:
            return s
    try:
        return call("POST", f"{API}/sites", headers=_h(), json={"name": name}).json()
    except ApiError as e:
        if "HTTP 422" not in str(e):
            raise
        # Name taken by someone else: add a short suffix.
        return call("POST", f"{API}/sites", headers=_h(), json={"name": f"{name}-{int(time.time()) % 100000}"}).json()


def _make_public(site: dict) -> dict:
    """The account may protect every site with a Netlify login (sso_login, seen on 2026-11-16). Turn it off for this site."""
    if site.get("sso_login") or site.get("has_password"):
        site = call("PATCH", f"{API}/sites/{site['id']}", headers=_h(), json={"sso_login": False, "password": None}).json()
        if site.get("sso_login"):
            raise ApiError("Netlify keeps this site behind a login (account-level visitor access); "
                           "turn it off in Netlify: Team settings > Access & security > Visitor access")
    return site


def publish(post: Post, draft: bool) -> Published:
    page = html_page(post).encode()
    sha1 = hashlib.sha1(page).hexdigest()
    site = _site(site_name(post))
    if not draft:
        site = _make_public(site)
    dep = call("POST", f"{API}/sites/{site['id']}/deploys", headers=_h(),
               json={"files": {"/index.html": sha1}, "draft": draft}).json()
    if sha1 in dep.get("required", []):
        call("PUT", f"{API}/deploys/{dep['id']}/files/index.html",
             headers={**_h(), "Content-Type": "application/octet-stream"}, data=page)
    for _ in range(60):
        dep = call("GET", f"{API}/deploys/{dep['id']}", headers=_h()).json()
        if dep.get("state") == "ready":
            break
        if dep.get("state") == "error":
            raise ApiError(f"Netlify deploy failed: {dep.get('error_message')}")
        time.sleep(2)
    else:
        raise ApiError(f"Netlify deploy {dep['id']} not ready after 2 minutes (state {dep.get('state')})")
    url = dep.get("deploy_ssl_url") if draft else site.get("ssl_url") or f"https://{site['name']}.netlify.app"
    return Published(content_id=f"{site['id']}/{dep['id']}", url=url, public=not draft)


def exists(content_id: str) -> bool:
    _, deploy_id = content_id.split("/", 1)
    try:
        return call("GET", f"{API}/deploys/{deploy_id}", headers=_h()).json().get("state") == "ready"
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"site https://{site_name(post)}.netlify.app (index.html, {len(html_page(post))} bytes)"
