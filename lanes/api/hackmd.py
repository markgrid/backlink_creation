"""HackMD. Docs: https://hackmd.io/@hackmd-api/developer-portal

Draft = note readable only by its owner. Public = note readable by anyone (readPermission guest).
"""
from __future__ import annotations

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call

PLATFORM_ID = "hackmd"
API = "https://api.hackmd.io/v1"
whoami = keycheck.hackmd


def _h() -> dict:
    (k,) = need("HACKMD_TOKEN")
    return {"Authorization": f"Bearer {k}"}


def publish(post: Post, draft: bool) -> Published:
    content = f"# {post.title}\n\n{post.body_markdown}\n"
    if post.tags:
        content = f"---\ntags: {', '.join(post.tags)}\n---\n\n" + content
    d = call("POST", f"{API}/notes", headers=_h(), json={
        "title": post.title, "content": content,
        "readPermission": "owner" if draft else "guest", "writePermission": "owner",
        "commentPermission": "disabled"}).json()
    if not d.get("id"):
        raise ApiError("HackMD returned no note id")
    url = d.get("publishLink") or f"https://hackmd.io/{d['id']}"
    return Published(content_id=d["id"], url=url, public=not draft)


def exists(content_id: str) -> bool:
    try:
        call("GET", f"{API}/notes/{content_id}", headers=_h())
        return True
    except ApiError as e:
        if "HTTP 404" in str(e) or "HTTP 403" in str(e):
            return False
        raise
