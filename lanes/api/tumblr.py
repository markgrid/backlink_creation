"""Tumblr (API v2, OAuth 1.0a). Docs: https://www.tumblr.com/docs/en/api/v2

Posts go to TUMBLR_BLOG (a blog of the token owner).
"""
from __future__ import annotations

from requests_oauthlib import OAuth1

from common.env import need
from lanes.api.base import ApiError, Post, Published, call

PLATFORM_ID = "tumblr"
API = "https://api.tumblr.com/v2"


def _auth() -> OAuth1:
    ck, cs, tok, sec = need("TUMBLR_CONSUMER_KEY", "TUMBLR_CONSUMER_SECRET", "TUMBLR_OAUTH_TOKEN", "TUMBLR_OAUTH_TOKEN_SECRET")
    return OAuth1(ck, cs, tok, sec)


def _blog() -> str:
    (blog,) = need("TUMBLR_BLOG")
    return blog


def whoami() -> str:
    u = call("GET", f"{API}/user/info", auth=_auth()).json()["response"]["user"]
    return f"{u['name']} (posting to {_blog()})"


def publish(post: Post, draft: bool) -> Published:
    data = {"type": "text", "title": post.title, "body": post.body_html, "format": "html",
            "state": "draft" if draft else "published", "tags": ",".join(post.tags)}
    d = call("POST", f"{API}/blog/{_blog()}/post", auth=_auth(), data=data).json()["response"]
    pid = str(d.get("id_string") or d.get("id") or "")
    if not pid:
        raise ApiError("Tumblr returned no post id")
    # Public URL on www.tumblr.com: works even when the blog has no public <name>.tumblr.com subdomain
    # (seen 2026-11-16 for kunal789), and that subdomain answers bots with a challenge.
    name = _blog().split(".")[0]
    return Published(content_id=pid, url=None if draft else f"https://www.tumblr.com/{name}/{pid}", public=not draft)


def exists(content_id: str) -> bool:
    try:
        call("GET", f"{API}/blog/{_blog()}/posts/{content_id}", auth=_auth())
        return True
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise
