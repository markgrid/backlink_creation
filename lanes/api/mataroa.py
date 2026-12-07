"""Mataroa. Docs: https://mataroa.blog/api/docs/

A post without published_at is a draft; with today's date it is live on MATAROA_BLOG_URL.
"""
from __future__ import annotations

import datetime as dt

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call

PLATFORM_ID = "mataroa"
API = "https://mataroa.blog/api"
whoami = keycheck.mataroa


def _h() -> dict:
    (k,) = need("MATAROA_API_KEY")
    return {"Authorization": f"Bearer {k}"}


def publish(post: Post, draft: bool) -> Published:
    body = {"title": post.title, "body": post.body_markdown}
    if not draft:
        body["published_at"] = dt.date.today().isoformat()
    d = call("POST", f"{API}/posts/", headers=_h(), json=body).json()
    if not d.get("ok", True) or not d.get("slug"):
        raise ApiError(f"Mataroa: {d.get('error', d)}"[:300])
    return Published(content_id=d["slug"], url=d.get("url"), public=not draft)


def exists(content_id: str) -> bool:
    try:
        return bool(call("GET", f"{API}/posts/{content_id}/", headers=_h()).json().get("ok", True))
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise
