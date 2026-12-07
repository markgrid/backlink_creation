"""Cloudflare Pages, Direct Upload (the same calls wrangler makes). Docs: https://developers.cloudflare.com/pages/

One Pages project per article holding a single index.html. Public = deployment on the production
branch (main), live at https://<project>.pages.dev. Draft = deployment on branch "draft", which gets
only an unlisted preview URL.
"""
from __future__ import annotations

import base64
import json
import time

from blake3 import blake3

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import html_page, site_name

PLATFORM_ID = "cloudflare-pages"
API = "https://api.cloudflare.com/client/v4"
whoami = keycheck.cloudflare


def _acct() -> tuple[str, dict]:
    acct, tok = need("CF_ACCOUNT_ID", "CF_API_TOKEN")
    return f"{API}/accounts/{acct}/pages/projects", {"Authorization": f"Bearer {tok}"}


def _project(name: str) -> dict:
    base, h = _acct()
    try:
        return call("GET", f"{base}/{name}", headers=h).json()["result"]
    except ApiError as e:
        if "HTTP 404" not in str(e):
            raise
    return call("POST", base, headers=h, json={"name": name, "production_branch": "main"}).json()["result"]


def publish(post: Post, draft: bool) -> Published:
    base, h = _acct()
    name = site_name(post, 58)
    proj = _project(name)
    b64 = base64.b64encode(html_page(post).encode()).decode()
    digest = blake3((b64 + "html").encode()).hexdigest()[:32]
    jwt = call("GET", f"{base}/{name}/upload-token", headers=h).json()["result"]["jwt"]
    jh = {"Authorization": f"Bearer {jwt}"}
    missing = call("POST", f"{API}/pages/assets/check-missing", headers=jh, json={"hashes": [digest]}).json()["result"]
    if digest in missing:
        call("POST", f"{API}/pages/assets/upload", headers=jh, json=[
            {"key": digest, "value": b64, "metadata": {"contentType": "text/html"}, "base64": True}])
    call("POST", f"{API}/pages/assets/upsert-hashes", headers=jh, json={"hashes": [digest]})
    dep = call("POST", f"{base}/{name}/deployments", headers=h, files={
        "manifest": (None, json.dumps({"/index.html": digest})),
        "branch": (None, "draft" if draft else "main")}).json()["result"]
    for _ in range(60):
        dep = call("GET", f"{base}/{name}/deployments/{dep['id']}", headers=h).json()["result"]
        stage = dep.get("latest_stage") or {}
        if stage.get("name") == "deploy" and stage.get("status") == "success":
            break
        if stage.get("status") == "failure":
            raise ApiError(f"Cloudflare Pages deployment failed at stage {stage.get('name')}")
        time.sleep(2)
    else:
        raise ApiError(f"Cloudflare Pages deployment {dep['id']} not done after 2 minutes")
    url = dep.get("url") if draft else f"https://{proj.get('subdomain') or name + '.pages.dev'}"
    return Published(content_id=f"{name}/{dep['id']}", url=url, public=not draft)


def exists(content_id: str) -> bool:
    base, h = _acct()
    name, dep_id = content_id.split("/", 1)
    try:
        call("GET", f"{base}/{name}/deployments/{dep_id}", headers=h)
        return True
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"Pages project https://{site_name(post, 58)}.pages.dev (index.html, {len(html_page(post))} bytes)"
