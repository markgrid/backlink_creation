"""Vercel. Docs: https://vercel.com/docs/rest-api/reference/endpoints/deployments/create-a-new-deployment

One project per article holding a single index.html. Public = production deployment, live at the
project's production domain (<name>.vercel.app or a suffixed variant). Draft = preview deployment,
which Vercel's default protection keeps behind a Vercel login.
"""
from __future__ import annotations

import time

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import html_page, site_name

PLATFORM_ID = "vercel"
API = "https://api.vercel.com"
whoami = keycheck.vercel


def _h() -> dict:
    (k,) = need("VERCEL_TOKEN")
    return {"Authorization": f"Bearer {k}"}


def publish(post: Post, draft: bool) -> Published:
    body = {"name": site_name(post), "files": [{"file": "index.html", "data": html_page(post)}],
            "projectSettings": {"framework": None}}
    if not draft:
        body["target"] = "production"
    dep = call("POST", f"{API}/v13/deployments", headers=_h(), params={"skipAutoDetectionConfirmation": "1"},
               json=body).json()
    for _ in range(60):
        dep = call("GET", f"{API}/v13/deployments/{dep['id']}", headers=_h()).json()
        if dep.get("readyState") == "READY":
            break
        if dep.get("readyState") in ("ERROR", "CANCELED"):
            raise ApiError(f"Vercel deployment {dep['id']} {dep['readyState']}: {dep.get('errorMessage', '')}")
        time.sleep(2)
    else:
        raise ApiError(f"Vercel deployment {dep['id']} not ready after 2 minutes")
    if draft:
        return Published(content_id=dep["id"], url=f"https://{dep['url']}", public=False)
    aliases = sorted(dep.get("alias") or [], key=len)   # shortest alias = the project's production domain
    url = f"https://{aliases[0]}" if aliases else f"https://{dep['url']}"
    return Published(content_id=dep["id"], url=url, public=True)


def exists(content_id: str) -> bool:
    try:
        return call("GET", f"{API}/v13/deployments/{content_id}", headers=_h()).json().get("readyState") == "READY"
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"project {site_name(post)} -> https://{site_name(post)}.vercel.app (index.html, {len(html_page(post))} bytes)"
