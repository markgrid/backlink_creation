"""One-time OAuth approval for Blogger and WordPress.com. Tokens are written to the client file and never printed."""
from __future__ import annotations

from common.env import client_env, write_client_keys
from lanes.api import blogger, wpcom

PLATFORMS = {"blogger": blogger, "wordpress-com": wpcom}


def main(client: str, platform: str, code: str | None) -> int:
    adapter = PLATFORMS.get(platform)
    if adapter is None:
        print(f"{platform}: oauth is implemented for {', '.join(sorted(PLATFORMS))}")
        return 2
    with client_env(client):
        if not code:
            print(adapter.auth_url())
            print(f"A person opens that URL, approves access, and reruns with --code. The token will be saved to vault/clients/{client}.env.")
            return 0
        if platform == "blogger":
            refresh = adapter.exchange_code(code)
            write_client_keys(client, {"BLOGGER_REFRESH_TOKEN": refresh})
            print(f"Saved BLOGGER_REFRESH_TOKEN to vault/clients/{client}.env. Set BLOGGER_BLOG_ID in that file if it is not there yet.")
        else:
            tokens = adapter.exchange_code(code)
            write_client_keys(client, tokens)
            names = ", ".join(tokens)
            print(f"Saved {names} to vault/clients/{client}.env. Set WPCOM_SITE in that file if it is not there yet.")
    return 0
