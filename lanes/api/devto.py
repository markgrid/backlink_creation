"""Dev.to (Forem API). Docs: https://developers.forem.com/api/v1"""
from __future__ import annotations

import re

from common.env import need
from lanes.api.base import Post, Published, call

PLATFORM_ID = "dev-to"
API = "https://dev.to/api"


def _h() -> dict:
    (key,) = need("DEVTO_API_KEY")
    return {"api-key": key, "Accept": "application/vnd.forem.api-v1+json"}


def whoami() -> str:
    return call("GET", f"{API}/users/me", headers=_h()).json()["username"]


def publish(post: Post, draft: bool) -> Published:
    # Dev.to tags: at most 4, lowercase alphanumeric only.
    tags = [re.sub(r"[^a-z0-9]", "", t.lower()) for t in post.tags][:4]
    article = {"title": post.title, "body_markdown": post.body_markdown, "published": not draft, "tags": [t for t in tags if t]}
    if post.canonical_url:
        article["canonical_url"] = post.canonical_url
    d = call("POST", f"{API}/articles", headers=_h(), json={"article": article}).json()
    return Published(content_id=str(d["id"]), url=d.get("url"), public=not draft)


def exists(content_id: str) -> bool:
    page = 1
    while True:
        items = call("GET", f"{API}/articles/me/all", headers=_h(), params={"page": page, "per_page": 1000}).json()
        if any(str(a["id"]) == content_id for a in items):
            return True
        if len(items) < 1000:
            return False
        page += 1
