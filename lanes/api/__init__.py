"""API lane: one adapter module per platform (see base.py for the interface)."""
from __future__ import annotations

from lanes.api import (blogger, buttondown, cloudflare_pages, devto, gitbook, gitlab_pages, hackmd, hashnode, mastodon,
                       mataroa, netlify, notion, raindrop, telegraph, tumblr, vercel, wpcom)
from lanes.api.keycheck import CHECKS

# platform_id -> adapter module with whoami/publish/exists
PUBLISHERS = {m.PLATFORM_ID: m for m in (devto, hashnode, tumblr, telegraph, mataroa, hackmd, mastodon, notion, gitbook,
                                         buttondown, raindrop, netlify, vercel, cloudflare_pages, gitlab_pages,
                                         blogger, wpcom)}

# platform_id -> whoami function, for all 16 api_ready platforms
WHOAMI = {**CHECKS, **{pid: m.whoami for pid, m in PUBLISHERS.items()}}
