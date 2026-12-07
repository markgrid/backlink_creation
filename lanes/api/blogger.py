"""Blogger API v3. A person approves Google access once; the refresh token stays in the client key file.

Docs: https://developers.google.com/blogger/docs/3.0/using
Drafts use isDraft=true. Public posts omit it.
"""
from __future__ import annotations

import json
import time
from pathlib import Path
from urllib.parse import urlencode

import requests

from common.env import MissingKey, env, need
from common.sources import ROOT
from lanes.api.base import ApiError, Post, Published, call

PLATFORM_ID = "blogger"
API = "https://www.googleapis.com/blogger/v3"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
SCOPE = "https://www.googleapis.com/auth/blogger"

_cached: dict[str, tuple[float, str]] = {}


def _client_json() -> dict:
    (path,) = need("GOOGLE_OAUTH_CLIENT_JSON")
    file = Path(path)
    if not file.is_absolute():
        file = ROOT / file
    if not file.exists():
        raise MissingKey("GOOGLE_OAUTH_CLIENT_JSON does not point at a file")
    try:
        data = json.loads(file.read_text())
    except json.JSONDecodeError as exc:
        raise ApiError("Google OAuth client file is not valid JSON") from exc
    block = data.get("installed") or data.get("web") or data
    if not block.get("client_id") or not block.get("client_secret"):
        raise ApiError("Google OAuth client file is missing client_id or client_secret")
    return block


def auth_url() -> str:
    """URL a person opens once. The client secret is not included."""
    block = _client_json()
    redirect = (block.get("redirect_uris") or ["http://localhost"])[0]
    query = urlencode({
        "client_id": block["client_id"],
        "redirect_uri": redirect,
        "response_type": "code",
        "scope": SCOPE,
        "access_type": "offline",
        "prompt": "consent",
    })
    return f"{AUTH_URL}?{query}"


def exchange_code(code: str) -> str:
    """Trade a one-time code for a refresh token. Returns the refresh token; callers must not print it."""
    block = _client_json()
    redirect = (block.get("redirect_uris") or ["http://localhost"])[0]
    r = requests.post(TOKEN_URL, data={
        "code": code,
        "client_id": block["client_id"],
        "client_secret": block["client_secret"],
        "redirect_uri": redirect,
        "grant_type": "authorization_code",
    }, timeout=30)
    if r.status_code >= 400:
        raise ApiError(f"Google code exchange failed (HTTP {r.status_code})")
    refresh = (r.json() or {}).get("refresh_token")
    if not refresh:
        raise ApiError("Google did not return a refresh token; approve again with prompt=consent")
    return refresh


def _access_token() -> str:
    (refresh,) = need("BLOGGER_REFRESH_TOKEN")
    hit = _cached.get(refresh[-8:])
    if hit and hit[0] > time.time():
        return hit[1]
    block = _client_json()
    r = requests.post(TOKEN_URL, data={
        "client_id": block["client_id"],
        "client_secret": block["client_secret"],
        "refresh_token": refresh,
        "grant_type": "refresh_token",
    }, timeout=30)
    if r.status_code >= 400:
        raise ApiError(f"Google token refresh failed (HTTP {r.status_code})")
    token = (r.json() or {}).get("access_token")
    if not token:
        raise ApiError("Google token refresh returned no access token")
    _cached[refresh[-8:]] = (time.time() + 3000, token)
    return token


def _headers() -> dict:
    return {"Authorization": f"Bearer {_access_token()}"}


def _blog_id() -> str:
    (blog_id,) = need("BLOGGER_BLOG_ID")
    return blog_id


def whoami() -> str:
    blog = call("GET", f"{API}/blogs/{_blog_id()}", headers=_headers()).json()
    return f"{blog.get('name') or 'blog'} ({blog.get('url') or 'no url'})"


def preflight() -> str:
    return whoami()


def publish(post: Post, draft: bool) -> Published:
    params = {"isDraft": "true"} if draft else None
    body = {"kind": "blogger#post", "title": post.title, "content": post.body_html}
    data = call("POST", f"{API}/blogs/{_blog_id()}/posts", headers=_headers(), params=params, json=body).json()
    post_id = str(data.get("id") or "")
    if not post_id:
        raise ApiError("Blogger returned no post id")
    return Published(content_id=post_id, url=None if draft else data.get("url"), public=not draft)


def exists(content_id: str) -> bool:
    try:
        call("GET", f"{API}/blogs/{_blog_id()}/posts/{content_id}", headers=_headers())
        return True
    except ApiError as exc:
        if "HTTP 404" in str(exc):
            return False
        raise


def preview(post: Post) -> str:
    blog = env().get("BLOGGER_BLOG_ID")
    where = f"blog {blog}" if blog else "the blog in BLOGGER_BLOG_ID"
    return f"Blogger draft on {where}: {post.title!r} ({len(post.body_html)} bytes of HTML)"
