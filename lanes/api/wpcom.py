"""WordPress.com REST API. A person approves the app once per site; the token stays in the client key file.

Shared app credentials (WPCOM_CLIENT_ID, WPCOM_CLIENT_SECRET, WPCOM_REDIRECT_URI) stay in .env.
The client file holds WPCOM_SITE and either WPCOM_ACCESS_TOKEN or WPCOM_REFRESH_TOKEN.
Docs: https://developer.wordpress.com/docs/api/
"""
from __future__ import annotations

import time
from urllib.parse import urlencode

import requests

from common.env import env, need
from lanes.api.base import ApiError, Post, Published, call

PLATFORM_ID = "wordpress-com"
API = "https://public-api.wordpress.com"
AUTH_URL = f"{API}/oauth2/authorize"
TOKEN_URL = f"{API}/oauth2/token"
SCOPE = "posts"

_cached: dict[str, tuple[float, str]] = {}


def auth_url() -> str:
    """URL a person opens once. The client secret is not included."""
    client_id, _secret, redirect = need("WPCOM_CLIENT_ID", "WPCOM_CLIENT_SECRET", "WPCOM_REDIRECT_URI")
    query = urlencode({
        "client_id": client_id,
        "redirect_uri": redirect,
        "response_type": "code",
        "scope": SCOPE,
    })
    return f"{AUTH_URL}?{query}"


def exchange_code(code: str) -> dict[str, str]:
    """Trade a one-time code for tokens. Callers must not print the returned dict."""
    client_id, secret, redirect = need("WPCOM_CLIENT_ID", "WPCOM_CLIENT_SECRET", "WPCOM_REDIRECT_URI")
    r = requests.post(TOKEN_URL, data={
        "client_id": client_id,
        "client_secret": secret,
        "redirect_uri": redirect,
        "code": code,
        "grant_type": "authorization_code",
    }, timeout=30)
    if r.status_code >= 400:
        raise ApiError(f"WordPress.com code exchange failed (HTTP {r.status_code})")
    data = r.json() or {}
    if not data.get("access_token"):
        raise ApiError("WordPress.com did not return an access token")
    out = {"WPCOM_ACCESS_TOKEN": data["access_token"]}
    if data.get("refresh_token"):
        out["WPCOM_REFRESH_TOKEN"] = data["refresh_token"]
    return out


def _access_token() -> str:
    current = env()
    refresh = current.get("WPCOM_REFRESH_TOKEN")
    if refresh:
        hit = _cached.get(refresh[-8:])
        if hit and hit[0] > time.time():
            return hit[1]
        client_id, secret = need("WPCOM_CLIENT_ID", "WPCOM_CLIENT_SECRET")
        r = requests.post(TOKEN_URL, data={
            "client_id": client_id,
            "client_secret": secret,
            "refresh_token": refresh,
            "grant_type": "refresh_token",
        }, timeout=30)
        if r.status_code >= 400:
            raise ApiError(f"WordPress.com token refresh failed (HTTP {r.status_code})")
        token = (r.json() or {}).get("access_token")
        if not token:
            raise ApiError("WordPress.com token refresh returned no access token")
        _cached[refresh[-8:]] = (time.time() + 3000, token)
        return token
    (token,) = need("WPCOM_ACCESS_TOKEN")
    return token


def _headers() -> dict:
    return {"Authorization": f"Bearer {_access_token()}"}


def _site() -> str:
    (site,) = need("WPCOM_SITE")
    return site


def whoami() -> str:
    me = call("GET", f"{API}/rest/v1.1/me", headers=_headers()).json()
    name = me.get("username") or me.get("display_name") or "account"
    return f"{name} (site {_site()})"


def preflight() -> str:
    return whoami()


def publish(post: Post, draft: bool) -> Published:
    body = {"title": post.title, "content": post.body_html, "status": "draft" if draft else "publish"}
    data = call("POST", f"{API}/wp/v2/sites/{_site()}/posts", headers=_headers(), json=body).json()
    post_id = str(data.get("id") or "")
    if not post_id:
        raise ApiError("WordPress.com returned no post id")
    url = data.get("link") or data.get("URL")
    return Published(content_id=post_id, url=None if draft else url, public=not draft)


def exists(content_id: str) -> bool:
    try:
        call("GET", f"{API}/wp/v2/sites/{_site()}/posts/{content_id}", headers=_headers())
        return True
    except ApiError as exc:
        if "HTTP 404" in str(exc):
            return False
        raise


def preview(post: Post) -> str:
    site = env().get("WPCOM_SITE") or "the site in WPCOM_SITE"
    return f"WordPress.com draft on {site}: {post.title!r} ({len(post.body_html)} bytes of HTML)"
