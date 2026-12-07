#!/usr/bin/env python3
"""One-off: open Padlet via Scrape.do residential proxy and test password typing."""
from __future__ import annotations

import asyncio
import os
import random
import re
from pathlib import Path

from playwright.async_api import async_playwright

OUT = Path("/app/out/proxy-trial-padlet") if Path("/app/out").exists() else Path("/root/offpage-runner/out/proxy-trial-padlet")
CHROME = "/usr/bin/google-chrome"
TOKEN = os.environ.get("SCRAPE_DO_TOKEN", "")


def load_token() -> str:
    if TOKEN:
        return TOKEN
    vault = Path("/app/vault/scrape.env") if Path("/app/vault").exists() else Path("/root/offpage-runner/vault/scrape.env")
    for line in vault.read_text().splitlines():
        line = line.strip()
        if line.startswith("SCRAPE_DO_TOKEN="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("SCRAPE_DO_TOKEN missing")


async def main() -> None:
    token = load_token()
    session = random.randint(100000, 999999)
    OUT.mkdir(parents=True, exist_ok=True)
    log: list[str] = []

    def say(msg: str) -> None:
        print(msg, flush=True)
        log.append(msg)

    proxy = {
        "server": "http://pm.scrape.do:8080",
        "username": token,
        "password": f"customHeaders=true&super=true&geoCode=us&sessionId={session}",
    }
    say(f"Using Scrape.do proxy sessionId={session}")

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            executable_path=CHROME,
            headless=False,
            proxy=proxy,
            args=[
                "--ignore-certificate-errors",
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--window-size=1440,900",
            ],
        )
        ctx = await browser.new_context(ignore_https_errors=True, viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        page.set_default_timeout(90000)
        try:
            say("goto padlet signup…")
            await page.goto("https://padlet.com/auth/signup", wait_until="domcontentloaded", timeout=90000)
            await page.wait_for_timeout(5000)
            url1 = page.url
            title1 = await page.title()
            try:
                body1 = await page.locator("body").inner_text(timeout=15000)
            except Exception as e:  # noqa: BLE001
                body1 = str(e)
            await page.screenshot(path=str(OUT / "01-signup.png"))
            blob = f"{body1}\n{title1}"
            cf = bool(
                re.search(
                    r"just a moment|verify you are human|performing security|sorry, you have been blocked|cloudflare",
                    blob,
                    re.I,
                )
            )
            say(f"after_goto url={url1} title={title1[:80]!r} cf_wall={cf}")
            say(f"body_snip={re.sub(r'\\s+', ' ', body1)[:220]}")

            google = page.get_by_text(
                re.compile(r"continue with google|sign up with google|sign in with google", re.I)
            ).first
            has_google = await google.is_visible(timeout=8000)
            say(f"google_button_visible={has_google}")
            if has_google:
                await google.click(timeout=15000)
                await page.wait_for_timeout(5000)
                p2 = ctx.pages[-1]
                await p2.wait_for_timeout(2500)
                url2 = p2.url
                try:
                    body2 = await p2.locator("body").inner_text(timeout=15000)
                except Exception as e:  # noqa: BLE001
                    body2 = str(e)
                await p2.screenshot(path=str(OUT / "02-google.png"))
                say(f"after_google url={url2}")
                say(f"google_snip={re.sub(r'\\s+', ' ', body2)[:220]}")

                pass_loc = p2.locator("input[type=password]").first
                pass_vis = await pass_loc.is_visible(timeout=10000)
                say(f"password_field_visible={pass_vis}")
                if pass_vis:
                    try:
                        await pass_loc.fill("dummy-test-not-real-password")
                        val = await pass_loc.input_value()
                        say(
                            f"password_fill_ok={len(val) > 0} "
                            "(local Chrome via Scrape.do — Bright Data would block this)"
                        )
                    except Exception as e:  # noqa: BLE001
                        say(f"password_fill_FAILED={str(e)[:240]}")
        except Exception as e:  # noqa: BLE001
            say(f"FATAL {e}")
            try:
                await page.screenshot(path=str(OUT / "fatal.png"))
            except Exception:
                pass
        finally:
            await browser.close()
            (OUT / "result.txt").write_text("\n".join(log) + "\n")
            say(f"wrote {OUT}/result.txt")


if __name__ == "__main__":
    asyncio.run(main())
