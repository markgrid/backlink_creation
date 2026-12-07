"""Tier A platforms this pipeline can publish to, and the client-file keys each one needs.

Browser-only Tier A sites are listed so onboarding can name them. This module never signs
anyone up.
"""
from __future__ import annotations

# Publishers that already work, plus Blogger and WordPress.com (built in this task).
MONTHLY_PLATFORMS = [
    "mataroa",
    "netlify",
    "gitlab-pages",
    "vercel",
    "tumblr",
    "cloudflare-pages",
    "blogger",
    "wordpress-com",
]

# Keys that must be in vault/clients/<client>.env. Shared app ids (OAuth client, consumer key)
# stay in .env and are not listed here.
CLIENT_KEYS: dict[str, list[str]] = {
    "mataroa": ["MATAROA_API_KEY"],
    "netlify": ["NETLIFY_TOKEN"],
    "gitlab-pages": ["GITLAB_TOKEN"],
    "vercel": ["VERCEL_TOKEN"],
    "tumblr": ["TUMBLR_OAUTH_TOKEN", "TUMBLR_OAUTH_TOKEN_SECRET", "TUMBLR_BLOG"],
    "cloudflare-pages": ["CF_API_TOKEN", "CF_ACCOUNT_ID"],
    "blogger": ["BLOGGER_REFRESH_TOKEN", "BLOGGER_BLOG_ID"],
    "wordpress-com": ["WPCOM_SITE"],
    "notion": ["NOTION_TOKEN", "NOTION_PARENT_PAGE_ID"],
}

# At least one of these must be set, in addition to CLIENT_KEYS.
ANY_KEYS: dict[str, list[str]] = {
    "wordpress-com": ["WPCOM_ACCESS_TOKEN", "WPCOM_REFRESH_TOKEN"],
}

# A person has to create these. The runner does not open them.
MANUAL_TIER_A = [
    ("render", "No publisher here. A person deploys a page from a git repo."),
    ("neocities", "No publisher here. A person creates the site (free plan, 1 GB)."),
    ("google-sites", "Browser only. A person adds the page."),
    ("sourcehut-pages", "A person creates the account. An earlier Roshan account was suspended; keep posts real."),
    ("strikingly", "Browser only. A person adds the post."),
    ("simdif", "Browser only. A person adds the page."),
    ("github-pages", "A person creates the GitHub account (signup was blocked for our script)."),
    ("hatena-blog", "Captcha at signup. A person creates the account, then an API key can be saved."),
    ("livejournal", "No publisher here. A person creates the account."),
    ("carrd", "Browser only. A person updates the page."),
    ("notion", "Publisher exists. A person creates the integration and sets NOTION_TOKEN and NOTION_PARENT_PAGE_ID in the client file."),
]


def client_ready(client: str, platform_id: str, has) -> bool:
    """`has(key) -> bool` reads the client file only. Never returns a secret."""
    needed = CLIENT_KEYS.get(platform_id, [])
    if not needed or not all(has(k) for k in needed):
        return False
    any_of = ANY_KEYS.get(platform_id)
    if any_of and not any(has(k) for k in any_of):
        return False
    return True


def missing_keys(client: str, platform_id: str, has) -> list[str]:
    missing = [k for k in CLIENT_KEYS.get(platform_id, []) if not has(k)]
    any_of = ANY_KEYS.get(platform_id)
    if any_of and not any(has(k) for k in any_of):
        missing.append("one of " + " or ".join(any_of))
    return missing
