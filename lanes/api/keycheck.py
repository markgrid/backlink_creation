"""Read-only "who does this key act as?" checks for API platforms that don't have a publish adapter yet.

Each function returns the account name or raises. None of them write anything.
"""
from __future__ import annotations

import json

from common.env import env, need
from lanes.api.base import ApiError, call


def _bearer(key: str) -> dict:
    (v,) = need(key)
    return {"Authorization": f"Bearer {v}"}


def mastodon() -> str:
    (inst,) = need("MASTODON_INSTANCE")
    return "@" + call("GET", f"{inst.rstrip('/')}/api/v1/accounts/verify_credentials", headers=_bearer("MASTODON_ACCESS_TOKEN")).json()["acct"]


def notion() -> str:
    d = call("GET", "https://api.notion.com/v1/users/me", headers={**_bearer("NOTION_TOKEN"), "Notion-Version": "2022-06-28"}).json()
    return d.get("name") or d.get("bot", {}).get("workspace_name") or d["id"]


def hackmd() -> str:
    return call("GET", "https://api.hackmd.io/v1/me", headers=_bearer("HACKMD_TOKEN")).json()["userPath"]


def gitbook() -> str:
    d = call("GET", "https://api.gitbook.com/v1/user", headers=_bearer("GITBOOK_API_KEY")).json()
    return d.get("displayName") or d["id"]


def telegraph() -> str:
    (tok,) = need("TELEGRAPH_ACCESS_TOKEN")
    d = call("POST", "https://api.telegra.ph/getAccountInfo", retry=True,
             data={"access_token": tok, "fields": json.dumps(["short_name", "author_name", "page_count"])}).json()
    if not d.get("ok"):
        raise ApiError(d.get("error", "not ok"))
    r = d["result"]
    return f"{r.get('short_name')} / author '{r.get('author_name', '')}' ({r.get('page_count', 0)} pages)"


def mataroa() -> str:
    d = call("GET", "https://mataroa.blog/api/posts/", headers=_bearer("MATAROA_API_KEY")).json()
    if not d.get("ok", True):
        raise ApiError(d.get("error", "not ok"))
    return f"{env().get('MATAROA_BLOG_URL', '?')} ({len(d.get('post_list', []))} posts)"


def buttondown() -> str:
    (k,) = need("BUTTONDOWN_API_KEY")
    d = call("GET", "https://api.buttondown.com/v1/newsletters", headers={"Authorization": f"Token {k}"}).json()
    names = [n.get("username") or n.get("name") for n in d.get("results", [])]
    return ", ".join(n for n in names if n) or "key ok"


def raindrop() -> str:
    u = call("GET", "https://api.raindrop.io/rest/v1/user", headers=_bearer("RAINDROP_TEST_TOKEN")).json()["user"]
    return u.get("name") or str(u.get("_id"))


def netlify() -> str:
    d = call("GET", "https://api.netlify.com/api/v1/user", headers=_bearer("NETLIFY_TOKEN")).json()
    return d.get("slug") or d.get("full_name") or d["id"]


def vercel() -> str:
    u = call("GET", "https://api.vercel.com/v2/user", headers=_bearer("VERCEL_TOKEN")).json()["user"]
    return u.get("username") or u["id"]


def cloudflare() -> str:
    (acct,) = need("CF_ACCOUNT_ID")
    d = call("GET", "https://api.cloudflare.com/client/v4/user/tokens/verify", headers=_bearer("CF_API_TOKEN")).json()
    status = d["result"]["status"]
    projects = call("GET", f"https://api.cloudflare.com/client/v4/accounts/{acct}/pages/projects", headers=_bearer("CF_API_TOKEN")).json()
    return f"token {status}, Pages access ok ({len(projects.get('result', []))} projects)"


def gitlab() -> str:
    return call("GET", "https://gitlab.com/api/v4/user", headers=_bearer("GITLAB_TOKEN")).json()["username"]


def codeberg() -> str:
    api, tok = need("CODEBERG_API_URL", "CODEBERG_TOKEN")
    return call("GET", f"{api.rstrip('/')}/user", headers={"Authorization": f"token {tok}"}).json()["login"]


CHECKS = {
    "mastodon": mastodon, "notion": notion, "hackmd": hackmd, "gitbook": gitbook, "telegra-ph": telegraph,
    "mataroa": mataroa, "buttondown": buttondown, "raindrop-io": raindrop, "netlify": netlify, "vercel": vercel,
    "cloudflare-pages": cloudflare, "gitlab-pages": gitlab, "codeberg-pages": codeberg,
}
