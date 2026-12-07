"""Buttondown. Docs: https://docs.buttondown.com/api-introduction

Public mode adds the post to the newsletter's public web archive WITHOUT emailing subscribers
(status "imported", archival_mode "archive_only"). Draft mode saves a draft. Nothing here ever sends email.
"""
from __future__ import annotations

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import first_paragraph, slug

PLATFORM_ID = "buttondown"
API = "https://api.buttondown.com/v1"
whoami = keycheck.buttondown


def _h() -> dict:
    (k,) = need("BUTTONDOWN_API_KEY")
    return {"Authorization": f"Token {k}"}


def publish(post: Post, draft: bool) -> Published:
    body = {"subject": post.title, "body": post.body_markdown, "slug": slug(post.title, 60),
            "description": first_paragraph(post, 200),
            "status": "draft" if draft else "imported"}
    if not draft:
        body["archival_mode"] = "archive_only"
    d = call("POST", f"{API}/emails", headers=_h(), json=body).json()
    if not d.get("id"):
        raise ApiError("Buttondown returned no email id")
    if d.get("status") not in ("draft", "imported"):
        raise ApiError(f"Buttondown set status {d.get('status')!r}; expected draft/imported. Check the email {d['id']} now.")
    return Published(content_id=d["id"], url=None if draft else d.get("absolute_url"), public=not draft)


def exists(content_id: str) -> bool:
    try:
        d = call("GET", f"{API}/emails/{content_id}", headers=_h()).json()
        return d.get("status") != "deleted"
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"archive-only post /{slug(post.title, 60)} (status imported: NOT emailed to subscribers)"
