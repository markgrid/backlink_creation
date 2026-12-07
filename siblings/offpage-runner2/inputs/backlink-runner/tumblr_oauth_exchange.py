#!/usr/bin/env python3
"""Exchange Tumblr OAuth verifier for access tokens. Updates .env."""
from __future__ import annotations

import re
import sys
from pathlib import Path

from requests_oauthlib import OAuth1Session

ROOT = Path(__file__).resolve().parent
ENV = ROOT / ".env"
STATE = ROOT / ".tumblr_oauth_state.json"


def load_env() -> dict[str, str]:
    out: dict[str, str] = {}
    if not ENV.exists():
        return out
    for line in ENV.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k] = v
    return out


def patch_env(updates: dict[str, str]) -> None:
    s = ENV.read_text() if ENV.exists() else ""
    for n, v in updates.items():
        line = f"{n}={v}"
        if re.search(rf"^{re.escape(n)}=", s, re.M):
            s = re.sub(rf"^{re.escape(n)}=.*$", line, s, flags=re.M)
        else:
            s = s.rstrip("\n") + "\n" + line + "\n"
    ENV.write_text(s)
    ENV.chmod(0o600)


def main() -> None:
    env = load_env()
    ck, cs = env["TUMBLR_CONSUMER_KEY"], env["TUMBLR_CONSUMER_SECRET"]
    cb = "https://staging.markgrid.ai/orchestrator/api/backlink-runner/oauth/tumblr/callback"

    if len(sys.argv) >= 3:
        resource_owner_key, verifier = sys.argv[1], sys.argv[2]
        import json

        state = json.loads(STATE.read_text()) if STATE.exists() else {}
        resource_owner_secret = state.get("oauth_token_secret", "")
        if not resource_owner_secret:
            print("Missing request token secret; re-run without args to start new authorize URL.", file=sys.stderr)
            sys.exit(1)
        oauth = OAuth1Session(
            ck,
            client_secret=cs,
            resource_owner_key=resource_owner_key,
            resource_owner_secret=resource_owner_secret,
            verifier=verifier,
        )
    else:
        oauth = OAuth1Session(ck, client_secret=cs, callback_uri=cb)
        tokens = oauth.fetch_request_token("https://www.tumblr.com/oauth/request_token")
        import json

        STATE.write_text(json.dumps(tokens))
        STATE.chmod(0o600)
        url = oauth.authorization_url("https://www.tumblr.com/oauth/authorize")
        print(url)
        return

    access = oauth.fetch_access_token("https://www.tumblr.com/oauth/access_token")
    patch_env(
        {
            "TUMBLR_OAUTH_TOKEN": access["oauth_token"],
            "TUMBLR_OAUTH_TOKEN_SECRET": access["oauth_token_secret"],
        }
    )
    print("saved TUMBLR_OAUTH_TOKEN and TUMBLR_OAUTH_TOKEN_SECRET")


if __name__ == "__main__":
    main()
