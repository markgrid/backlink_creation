"""Mastodon (MASTODON_INSTANCE). Docs: https://docs.joinmastodon.org/methods/statuses/

A short status (title, first paragraph, link, hashtags), not the full article. Mastodon has no drafts:
draft mode posts with visibility "direct" and no mentions, which only the account itself can see.
"""
from __future__ import annotations

import re

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import first_paragraph

PLATFORM_ID = "mastodon"
whoami = keycheck.mastodon
LIMIT = 500


def _base() -> tuple[str, dict]:
    inst, tok = need("MASTODON_INSTANCE", "MASTODON_ACCESS_TOKEN")
    return inst.rstrip("/"), {"Authorization": f"Bearer {tok}"}


def status_text(post: Post) -> str:
    tags = " ".join("#" + re.sub(r"[^A-Za-z0-9]", "", t.title()) for t in post.tags[:4])
    # Mastodon counts every URL as 23 characters; counting the real length is a safe upper bound.
    room = LIMIT - len(f"{post.title}\n\n\n\n{post.target_url}\n\n{tags}")
    para = first_paragraph(post, room) if room > 40 else ""
    return "\n\n".join(x for x in (post.title, para, post.target_url, tags) if x)


def publish(post: Post, draft: bool) -> Published:
    base, h = _base()
    d = call("POST", f"{base}/api/v1/statuses", headers={**h, "Idempotency-Key": f"{post.client}-{post.content_key}"},
             data={"status": status_text(post), "visibility": "direct" if draft else "public", "language": "en"}).json()
    if not d.get("id"):
        raise ApiError("Mastodon returned no status id")
    return Published(content_id=d["id"], url=d.get("url"), public=not draft)


def exists(content_id: str) -> bool:
    base, h = _base()
    try:
        call("GET", f"{base}/api/v1/statuses/{content_id}", headers=h)
        return True
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    t = status_text(post)
    return f"status ({len(t)}/{LIMIT} chars):\n{t}"
