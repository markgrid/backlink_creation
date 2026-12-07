"""Hashnode (GraphQL). Docs: https://apidocs.hashnode.com

Posts go to the token owner's first publication, or HASHNODE_PUBLICATION_ID if set in .env.
"""
from __future__ import annotations

import re

from common.env import env, need
from lanes.api.base import ApiError, Post, Published, call

PLATFORM_ID = "hashnode"
GQL = "https://gql.hashnode.com"


def _q(query: str, variables: dict | None = None) -> dict:
    (token,) = need("HASHNODE_TOKEN")
    r = call("POST", GQL, headers={"Authorization": token}, json={"query": query, "variables": variables or {}},
             allow_redirects=False)
    if "json" not in r.headers.get("content-type", ""):
        # Since 2026-05-13 every Hashnode API call (and their CLI) needs a paid Pro plan on the publication;
        # without it gql.hashnode.com redirects to https://hashnode.com/changelog/2026-05-13-graphql-api-paid-access
        raise ApiError("Hashnode API needs a paid Pro plan on the publication since 2026-05-13 "
                       "(Blog dashboard > Billing > Upgrade to Pro). Without Pro, Hashnode moves to the browser lane.")
    d = r.json()
    if d.get("errors"):
        raise ApiError("; ".join(e.get("message", "?") for e in d["errors"])[:300])
    return d["data"]


def _me() -> dict:
    return _q("query { me { username publications(first: 10) { edges { node { id url } } } } }")["me"]


def whoami() -> str:
    me = _me()
    pubs = [e["node"]["url"] for e in me["publications"]["edges"]]
    return f"{me['username']} ({', '.join(pubs) or 'no publication'})"


def _publication_id() -> str:
    if env().get("HASHNODE_PUBLICATION_ID"):
        return env()["HASHNODE_PUBLICATION_ID"]
    edges = _me()["publications"]["edges"]
    if not edges:
        raise ApiError("token owner has no Hashnode publication (blog); create one first")
    return edges[0]["node"]["id"]


def _tags(tags: list[str]) -> list[dict]:
    out = []
    for t in tags[:5]:
        slug = re.sub(r"[^a-z0-9-]", "", t.lower().replace(" ", "-"))
        if slug:
            out.append({"slug": slug, "name": t})
    return out


def publish(post: Post, draft: bool) -> Published:
    inp = {"publicationId": _publication_id(), "title": post.title, "contentMarkdown": post.body_markdown, "tags": _tags(post.tags)}
    if draft:
        d = _q("mutation($input: CreateDraftInput!) { createDraft(input: $input) { draft { id } } }", {"input": inp})
        return Published(content_id=d["createDraft"]["draft"]["id"], url=None, public=False)
    if post.canonical_url:
        inp["originalArticleURL"] = post.canonical_url
    d = _q("mutation($input: PublishPostInput!) { publishPost(input: $input) { post { id url } } }", {"input": inp})
    p = d["publishPost"]["post"]
    return Published(content_id=p["id"], url=p["url"], public=True)


def exists(content_id: str) -> bool:
    d = _q("query($id: ID!) { post(id: $id) { id } draft(id: $id) { id } }", {"id": content_id})
    return bool(d.get("post") or d.get("draft"))
