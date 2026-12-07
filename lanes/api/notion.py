"""Notion. Docs: https://developers.notion.com/reference/post-page

Creates a page under NOTION_PARENT_PAGE_ID (the integration must be connected to that page).
The API cannot publish to the web. A page is public only if its parent was published with
"Share > Publish" in Notion by a person; children inherit that. So:
  draft  -> page under the parent, private
  public -> same, and refused unless the parent is published (public_url set)
"""
from __future__ import annotations

from common.env import env, need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import notion_blocks

PLATFORM_ID = "notion"
API = "https://api.notion.com/v1"
whoami = keycheck.notion


def _h() -> dict:
    (k,) = need("NOTION_TOKEN")
    return {"Authorization": f"Bearer {k}", "Notion-Version": "2022-06-28"}


def _parent() -> dict:
    pid = env().get("NOTION_PARENT_PAGE_ID", "").strip()
    if not pid:
        raise ApiError("set NOTION_PARENT_PAGE_ID in .env: a Notion page connected to the integration "
                       "(and published to the web, for public posts)")
    return call("GET", f"{API}/pages/{pid}", headers=_h()).json()


def publish(post: Post, draft: bool) -> Published:
    parent = _parent()
    if not draft and not parent.get("public_url"):
        raise ApiError("the NOTION_PARENT_PAGE_ID page is not published to the web, so a child page can't be public. "
                       "In Notion: open that page, Share > Publish, then rerun.")
    blocks = notion_blocks(post.body_markdown)
    d = call("POST", f"{API}/pages", headers=_h(), json={
        "parent": {"page_id": parent["id"]},
        "properties": {"title": {"title": [{"type": "text", "text": {"content": post.title[:2000]}}]}},
        "children": blocks[:100]}).json()
    for i in range(100, len(blocks), 100):
        call("PATCH", f"{API}/blocks/{d['id']}/children", headers=_h(), json={"children": blocks[i:i + 100]})
    page = call("GET", f"{API}/pages/{d['id']}", headers=_h()).json()
    url = page.get("public_url") if not draft else page.get("url")
    return Published(content_id=d["id"], url=url, public=not draft and bool(page.get("public_url")))


def exists(content_id: str) -> bool:
    try:
        return not call("GET", f"{API}/pages/{content_id}", headers=_h()).json().get("archived", False)
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"page under NOTION_PARENT_PAGE_ID with {len(notion_blocks(post.body_markdown))} blocks"


def preflight() -> str:
    p = _parent()
    return f"parent page ok, published to web: {'yes ' + p['public_url'] if p.get('public_url') else 'NO (public posts will be refused)'}"
