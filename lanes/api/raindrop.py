"""Raindrop.io. Docs: https://developer.raindrop.io

A bookmark to the target URL with title, excerpt and tags. Draft mode saves it to "Unsorted" (private).
Public mode saves it to a public collection named after the client (created on first use); the public
page is https://raindrop.io/<user>/<collection-slug>-<collection-id>.
"""
from __future__ import annotations

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import first_paragraph

PLATFORM_ID = "raindrop-io"
API = "https://api.raindrop.io/rest/v1"
UNSORTED = -1
whoami = keycheck.raindrop


def _h() -> dict:
    (k,) = need("RAINDROP_TEST_TOKEN")
    return {"Authorization": f"Bearer {k}"}


def _public_collection(title: str) -> dict:
    found = next((c for c in call("GET", f"{API}/collections", headers=_h()).json().get("items", [])
                  if c.get("title") == title), None)
    c = found or call("POST", f"{API}/collection", headers=_h(), json={"title": title, "public": True}).json()["item"]
    if not c.get("public"):     # Raindrop ignores "public" on create (seen 2026-11-16): set it explicitly
        c = call("PUT", f"{API}/collection/{c['_id']}", headers=_h(), json={"public": True}).json()["item"]
    if not c.get("public"):
        raise ApiError(f"Raindrop collection {c['_id']} stays private")
    return c


def publish(post: Post, draft: bool) -> Published:
    coll = None if draft else _public_collection(post.anchor_text)
    d = call("POST", f"{API}/raindrop", headers=_h(), json={
        "link": post.target_url, "title": post.title, "excerpt": first_paragraph(post, 900),
        "tags": post.tags, "collection": {"$id": UNSORTED if coll is None else coll["_id"]},
        "pleaseParse": {}}).json()
    item = d.get("item") or {}
    if not item.get("_id"):
        raise ApiError(f"Raindrop returned no bookmark id: {str(d)[:200]}")
    url = None
    if coll is not None:
        user = call("GET", f"{API}/user", headers=_h()).json()["user"]["name"]
        url = f"https://raindrop.io/{user}/{coll.get('slug') or 'collection'}-{coll['_id']}"
    return Published(content_id=str(item["_id"]), url=url, public=not draft)


def exists(content_id: str) -> bool:
    try:
        d = call("GET", f"{API}/raindrop/{content_id}", headers=_h()).json()
        return bool(d.get("item")) and d["item"].get("collection", {}).get("$id") != -99   # -99 = trash
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"bookmark {post.target_url} titled {post.title!r} -> public collection {post.anchor_text!r}"


def preflight() -> str:
    cols = call("GET", f"{API}/collections", headers=_h()).json().get("items", [])
    return f"{whoami()}, {len(cols)} collections"
