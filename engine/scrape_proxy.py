"""Residential proxy helpers for local Chrome (Scrape.do / ScrapingBee / Apify) + HTML fetch checks.

browser-use 1.0 cannot set a proxy on Browser('chromium'), so ProxiedChrome launches local
Google Chrome with Playwright (user_data_dir + proxy) and browser-use attaches via CDP.
"""
from __future__ import annotations

import json
import os
import random
import socket
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from common.sources import ROOT

VAULT_SCRAPE = ROOT / "vault" / "scrape.env"
VAULT_APIFY = ROOT / "vault" / "apify.env"
CHROME = "/usr/bin/google-chrome"


def _load_vault_file(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def _load_vault() -> dict[str, str]:
    # Later files override earlier keys only if set (apify password lives in apify.env).
    out = _load_vault_file(VAULT_SCRAPE)
    for k, v in _load_vault_file(VAULT_APIFY).items():
        if v or k not in out:
            out[k] = v
    return out


def _get(name: str, default: str = "") -> str:
    return (os.environ.get(name) or _load_vault().get(name) or default).strip()


def proxy_provider() -> str:
    """scrape_do | scrapingbee | apify | off"""
    return _get("OFFPAGE_HTTP_PROXY", "off").lower().replace("-", "_")


def proxy_enabled() -> bool:
    return proxy_provider() in ("scrape_do", "scrapedo", "scrapingbee", "bee", "apify", "apify_residential")


def playwright_proxy() -> dict[str, str]:
    """Auth proxy dict for Playwright chromium.launch / launch_persistent_context."""
    provider = proxy_provider()
    session = str(random.randint(100000, 999999))
    if provider in ("scrape_do", "scrapedo"):
        token = _get("SCRAPE_DO_TOKEN")
        if not token:
            raise SystemExit(f"OFFPAGE_HTTP_PROXY=scrape_do but SCRAPE_DO_TOKEN missing in {VAULT_SCRAPE}")
        params = _get("SCRAPE_DO_PROXY_PARAMS", "customHeaders=true&super=true&geoCode=us")
        if "sessionId=" not in params:
            params = f"{params}&sessionId={session}"
        host = _get("SCRAPE_DO_PROXY_HOST", "pm.scrape.do")
        port = _get("SCRAPE_DO_PROXY_PORT", "8080")
        return {
            "server": f"http://{host}:{port}",
            "username": token,
            "password": params,
            "_session": session,
            "_provider": "scrape_do",
        }
    if provider in ("scrapingbee", "bee"):
        key = _get("SCRAPINGBEE_API_KEY")
        if not key:
            raise SystemExit(f"OFFPAGE_HTTP_PROXY=scrapingbee but SCRAPINGBEE_API_KEY missing in {VAULT_SCRAPE}")
        # Each browser subrequest burns credits; keep render_js off for proxy mode.
        params = _get("SCRAPINGBEE_PROXY_PARAMS", "render_js=False&premium_proxy=True&country_code=us")
        return {
            "server": "http://proxy.scrapingbee.com:8886",
            "username": key,
            "password": params,
            "_session": session,
            "_provider": "scrapingbee",
        }
    if provider in ("apify", "apify_residential"):
        password = _get("APIFY_PROXY_PASSWORD")
        if not password:
            raise SystemExit(
                f"OFFPAGE_HTTP_PROXY=apify but APIFY_PROXY_PASSWORD is empty.\n"
                f"Put the Apify Console *proxy* password (not API token) in {VAULT_APIFY}."
            )
        base_user = _get("APIFY_PROXY_USERNAME", "groups-RESIDENTIAL")
        # Sticky residential IP for one signup run (Cloudflare-friendly).
        username = f"{base_user},session-roshan_{session}"
        server = _get("APIFY_PROXY_SERVER", "http://proxy.apify.com:8000")
        return {
            "server": server,
            "username": username,
            "password": password,
            "_session": session,
            "_provider": "apify",
        }
    raise SystemExit(f"Unknown OFFPAGE_HTTP_PROXY={provider!r}")

def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


class ProxiedChrome:
    """Local Google Chrome via Playwright + authenticated residential proxy, exposed over CDP for browser-use."""

    def __init__(self) -> None:
        self.cdp_http = ""
        self.meta: dict[str, Any] = {}
        self._pw = None
        self._context = None

    async def start(self, user_data_dir: str | Path) -> str:
        from playwright.async_api import async_playwright

        raw = playwright_proxy()
        self.meta = {
            "provider": raw.pop("_provider", ""),
            "session": raw.pop("_session", ""),
            "server": raw.get("server", ""),
        }
        port = _free_port()
        self._pw = await async_playwright().start()
        self._context = await self._pw.chromium.launch_persistent_context(
            str(user_data_dir),
            executable_path=CHROME,
            headless=False,
            proxy=raw,
            ignore_https_errors=True,
            args=[
                f"--remote-debugging-port={port}",
                "--remote-allow-origins=*",
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--no-first-run",
                "--no-default-browser-check",
                "--window-size=1440,900",
            ],
            viewport={"width": 1440, "height": 900},
        )
        # Wait until DevTools HTTP endpoint answers.
        import asyncio

        url = f"http://127.0.0.1:{port}/json/version"
        for _ in range(80):
            try:
                with urllib.request.urlopen(url, timeout=1) as r:
                    info = json.loads(r.read().decode())
                    if info.get("webSocketDebuggerUrl") or info.get("Browser"):
                        self.cdp_http = f"http://127.0.0.1:{port}"
                        self.meta["cdp"] = self.cdp_http
                        return self.cdp_http
            except Exception:
                await asyncio.sleep(0.25)
        await self.stop()
        raise RuntimeError(f"Proxied Chrome did not open CDP on port {port}")

    async def stop(self) -> None:
        if self._context is not None:
            try:
                await self._context.close()
            except Exception:
                pass
            self._context = None
        if self._pw is not None:
            try:
                await self._pw.stop()
            except Exception:
                pass
            self._pw = None


def html_fetch(url: str, provider: str | None = None, timeout: int = 90) -> dict[str, Any]:
    """Read-only page fetch via ScrapingBee or Scrape.do HTML API (not for interactive signup)."""
    provider = (provider or _get("OFFPAGE_HTML_PROVIDER") or "scrapingbee").lower().replace("-", "_")
    try:
        if provider in ("scrapingbee", "bee"):
            key = _get("SCRAPINGBEE_API_KEY")
            if not key:
                return {"ok": False, "provider": provider, "error": "SCRAPINGBEE_API_KEY missing"}
            q = urllib.parse.urlencode(
                {
                    "api_key": key,
                    "url": url,
                    "render_js": "true",
                    "premium_proxy": "true",
                    "country_code": "us",
                    "wait": "3000",
                }
            )
            api = f"https://app.scrapingbee.com/api/v1/?{q}"
        elif provider in ("scrape_do", "scrapedo", "scrape.do"):
            token = _get("SCRAPE_DO_TOKEN")
            if not token:
                return {"ok": False, "provider": provider, "error": "SCRAPE_DO_TOKEN missing"}
            q = urllib.parse.urlencode(
                {
                    "token": token,
                    "url": url,
                    "render": "true",
                    "super": "true",
                    "geoCode": "us",
                }
            )
            api = f"https://api.scrape.do/?{q}"
        else:
            return {"ok": False, "provider": provider, "error": f"unknown provider {provider}"}

        req = urllib.request.Request(api, headers={"User-Agent": "offpage-runner-html-check/1"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", "replace")
            status = r.status
        low = body.lower()
        cf = any(
            x in low
            for x in (
                "just a moment",
                "verify you are human",
                "performing security verification",
                "sorry, you have been blocked",
                "cf-browser-verification",
            )
        )
        return {
            "ok": status == 200 and not cf,
            "provider": provider,
            "http_status": status,
            "bytes": len(body),
            "cloudflare_wall": cf,
            "title": _title(body),
            "has_google": "google" in low and ("sign" in low or "continue" in low or "log" in low),
        }
    except urllib.error.HTTPError as e:
        return {"ok": False, "provider": provider, "error": f"HTTP {e.code}", "http_status": e.code}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "provider": provider, "error": str(e)[:300]}


def _title(html: str) -> str:
    import re

    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
    if not m:
        return ""
    return re.sub(r"\s+", " ", m.group(1)).strip()[:120]
