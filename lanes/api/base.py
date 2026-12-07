"""Shared types for API adapters.

Every adapter module exposes:
    PLATFORM_ID: str                               # catalog/platforms.yaml key
    whoami() -> str                                # account name the key acts as; raises on a bad key
And, once it can publish:
    publish(post: Post, draft: bool) -> Published  # one call, one placement
    exists(content_id: str) -> bool                # so reruns never double-post
"""
from __future__ import annotations

from dataclasses import dataclass, field

import time

import requests

TIMEOUT = 30


@dataclass
class Post:
    client: str
    platform_id: str
    content_key: str        # stable id of this piece of content: (client, platform, content_key) is published at most once
    title: str
    body_markdown: str
    body_html: str
    target_url: str
    anchor_text: str
    tags: list[str] = field(default_factory=list)
    canonical_url: str | None = None


@dataclass
class Published:
    content_id: str
    url: str | None          # where the post lives (for a draft: the edit/preview URL, if any)
    public: bool             # False for drafts: verify skips them


class ApiError(RuntimeError):
    pass


def call(method: str, url: str, retry: bool | None = None, **kw) -> requests.Response:
    """HTTP call that raises ApiError with status and a short body. Never includes request headers (they hold keys).

    Dropped connections are retried (3 tries) for reads only: GET/HEAD by default, or any call with retry=True.
    Writes are never retried, because a write may have landed before the connection dropped (double post)."""
    kw.setdefault("timeout", TIMEOUT)
    tries = 3 if (retry if retry is not None else method.upper() in ("GET", "HEAD")) else 1
    for attempt in range(tries):
        try:
            r = requests.request(method, url, **kw)
            break
        except (requests.ConnectionError, requests.Timeout):
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))
    if r.status_code >= 400:
        raise ApiError(f"HTTP {r.status_code}: {r.text[:200].strip()}")
    return r
