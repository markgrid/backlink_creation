#!/usr/bin/env python3
"""Refresh api-lane-38-tracker.csv attempt_status from .env presence (no secret values)."""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENV = ROOT / ".env"
TRACKER = ROOT / "api-lane-38-tracker.csv"

# platform -> any of these env keys means 'ready' or 'partial'
RULES: dict[str, tuple[str, list[str]]] = {
    "Dev.to": ("ready", ["DEVTO_API_KEY"]),
    "Hashnode": ("ready", ["HASHNODE_TOKEN"]),
    "Tumblr": ("ready", ["TUMBLR_OAUTH_TOKEN", "TUMBLR_CONSUMER_KEY"]),
    "HackMD": ("ready", ["HACKMD_TOKEN"]),
    "Notion": ("ready", ["NOTION_TOKEN"]),
    "Netlify": ("ready", ["NETLIFY_TOKEN"]),
    "GitLab Pages": ("ready", ["GITLAB_TOKEN"]),
    "Telegra.ph": ("done", ["TELEGRAPH_ACCESS_TOKEN"]),
    "Mataroa": ("done", ["MATAROA_API_KEY"]),
    "WordPress.com": ("done", ["WPCOM_CLIENT_SECRET"]),
    "Blogger": ("done", ["BLOGGER_BLOG_ID", "GOOGLE_OAUTH_CLIENT_JSON"]),
    "Vercel": ("done", ["VERCEL_TOKEN"]),
    "Codeberg Pages": ("attempted", ["CODEBERG_TOKEN"]),
    "Write.as": ("blocked", []),
    "Pinterest": ("skip", []),
    "YouTube": ("skip", []),
    "GitHub Pages": ("blocked", ["GITHUB_TOKEN"]),
    "Neocities": ("skip", []),
}


def load_env_keys() -> set[str]:
    if not ENV.exists():
        return set()
    keys: set[str] = set()
    for line in ENV.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        keys.add(line.split("=", 1)[0])
    return keys


def credential_status(platform: str, env_keys: set[str]) -> str:
    rule = RULES.get(platform)
    if not rule:
        return "none"
    _, required = rule
    if not required:
        return rule[0] if rule[0] in ("blocked", "skip") else "none"
    have = [k for k in required if k in env_keys]
    if platform == "Blogger":
        if "BLOGGER_REFRESH_TOKEN" in env_keys:
            return "ready"
        return "partial" if have else "none"
    if platform == "WordPress.com":
        return "partial" if "WPCOM_CLIENT_SECRET" in env_keys else "none"
    if platform == "Tumblr":
        return "ready" if "TUMBLR_OAUTH_TOKEN" in env_keys else "partial"
    return "ready" if len(have) == len(required) or (platform in ("Mataroa", "Telegra.ph") and have) else ("partial" if have else "none")


def main() -> None:
    env_keys = load_env_keys()
    rows: list[dict[str, str]] = []
    with TRACKER.open(newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        for row in reader:
            p = row["platform"]
            if p in RULES and RULES[p][0] in ("done", "ready", "attempted", "blocked", "skip"):
                if RULES[p][0] != "skip" and RULES[p][0] != "blocked":
                    row["attempt_status"] = RULES[p][0] if credential_status(p, env_keys) != "none" else row.get("attempt_status", "pending")
            cs = credential_status(p, env_keys)
            if cs != "none":
                row["credential_status"] = cs
            rows.append(row)
    with TRACKER.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"Updated {TRACKER}")


if __name__ == "__main__":
    main()
