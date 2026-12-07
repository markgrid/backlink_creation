"""Telegra.ph. Docs: https://telegra.ph/api

No drafts: createPage is public at once, so draft mode refuses. Pages can be edited but never deleted.

The VPS's route to Telegram's servers (149.154.x) resets ~75% of connections (seen 2026-11-16), so every
call is retried up to 10 times. Before re-sending createPage, the account's page list is checked for the
same title, so a create that landed before its connection dropped is never posted twice.
"""
from __future__ import annotations

import json
import time

import requests

from common.env import need
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import telegraph_nodes

PLATFORM_ID = "telegra-ph"
API = "https://api.telegra.ph"


def _ok(r) -> dict:
    d = r.json()
    if not d.get("ok"):
        raise ApiError(f"Telegraph: {d.get('error', 'not ok')}")
    return d["result"]


TRIES = 10


def _req(method: str, path: str, **kw) -> dict:
    """Read call with patient retries over the flaky route."""
    for attempt in range(TRIES):
        try:
            return _ok(call(method, f"{API}/{path}", retry=False, **kw))
        except (requests.ConnectionError, requests.Timeout):
            if attempt == TRIES - 1:
                raise
            time.sleep(min(2 + attempt, 6))
    raise AssertionError("unreachable")


def _find(tok: str, title: str) -> dict | None:
    pages = _req("POST", "getPageList", data={"access_token": tok, "limit": 200}).get("pages", [])
    return next((p for p in pages if p.get("title") == title), None)


def publish(post: Post, draft: bool) -> Published:
    if draft:
        raise ApiError("Telegra.ph has no drafts (every page is public at once); run with --public")
    (tok,) = need("TELEGRAPH_ACCESS_TOKEN")
    title = post.title[:256]
    data = {"access_token": tok, "title": title, "author_name": post.anchor_text[:128], "author_url": post.target_url,
            "content": json.dumps(telegraph_nodes(post.body_html), ensure_ascii=False), "return_content": "false"}
    for attempt in range(TRIES):
        try:
            res = _ok(call("POST", f"{API}/createPage", data=data))   # a write: never auto-retried by call()
            return Published(content_id=res["path"], url=res["url"], public=True)
        except (requests.ConnectionError, requests.Timeout):
            time.sleep(min(2 + attempt, 6))
            landed = _find(tok, title)                               # did it land before the drop?
            if landed:
                return Published(content_id=landed["path"], url=landed["url"], public=True)
    raise ApiError(f"Telegra.ph unreachable after {TRIES} tries (this server's route to Telegram resets connections)")


def exists(content_id: str) -> bool:
    try:
        _req("GET", f"getPage/{content_id}", params={"return_content": "false"})
        return True
    except ApiError:
        return False


def preview(post: Post) -> str:
    return f"Telegraph page, author {post.anchor_text!r} -> {post.target_url}, {len(telegraph_nodes(post.body_html))} top-level nodes"


def whoami() -> str:
    (tok,) = need("TELEGRAPH_ACCESS_TOKEN")
    r = _req("POST", "getAccountInfo", data={"access_token": tok,
                                             "fields": json.dumps(["short_name", "author_name", "page_count"])})
    return f"{r.get('short_name')} / author '{r.get('author_name', '')}' ({r.get('page_count', 0)} pages)"
