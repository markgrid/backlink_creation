"""Bright Data Scraping Browser (Browser API) CDP endpoint helpers."""
from __future__ import annotations

import os
from pathlib import Path
from urllib.parse import quote

from common.sources import ROOT

VAULT = ROOT / "vault" / "brightdata.env"


def _load_vault() -> dict[str, str]:
    out: dict[str, str] = {}
    if not VAULT.exists():
        return out
    for line in VAULT.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def _get(name: str, default: str = "") -> str:
    return (os.environ.get(name) or _load_vault().get(name) or default).strip()


def browser_mode() -> str:
    """local | brightdata — follows OFFPAGE_BROWSER (credentials checked in cdp_url())."""
    mode = _get("OFFPAGE_BROWSER", "local").lower()
    if mode in ("brightdata", "bright", "bd", "scraping_browser"):
        return "brightdata"
    return "local"


def nav_timeout_ms() -> int:
    try:
        return max(15_000, int(_get("OFFPAGE_NAV_TIMEOUT_MS", "90000")))
    except ValueError:
        return 90_000


def action_timeout_ms() -> int:
    try:
        return max(5_000, int(_get("OFFPAGE_ACTION_TIMEOUT_MS", "30000")))
    except ValueError:
        return 30_000


def cdp_url() -> str:
    """
    WebSocket CDP URL for Playwright / browser-use:
      wss://USER:PASS@brd.superproxy.io:9222
    """
    full = _get("BRIGHTDATA_BROWSER_WS")
    if full:
        return full

    auth = _get("BRIGHTDATA_AUTH")
    if not auth:
        user = _get("BRIGHTDATA_USERNAME")
        password = _get("BRIGHTDATA_PASSWORD")
        if not user:
            customer = _get("BRIGHTDATA_CUSTOMER")
            zone = _get("BRIGHTDATA_ZONE")
            if customer and zone:
                user = f"brd-customer-{customer}-zone-{zone}"
        if user and password:
            auth = f"{user}:{password}"

    if not auth or ":" not in auth:
        raise SystemExit(
            "Bright Data Browser API is enabled (OFFPAGE_BROWSER=brightdata) but credentials are incomplete.\n"
            f"Set BRIGHTDATA_PASSWORD (zone password) in {VAULT},\n"
            "or set BRIGHTDATA_BROWSER_WS / BRIGHTDATA_AUTH / BRIGHTDATA_USERNAME+PASSWORD.\n"
            "Create a Browser API zone in the Bright Data control panel if you have none."
        )

    user, password = auth.split(":", 1)
    if not user or not password:
        raise SystemExit("Bright Data AUTH must be username:password")
    return f"wss://{quote(user, safe='')}:{quote(password, safe='')}@brd.superproxy.io:9222"
