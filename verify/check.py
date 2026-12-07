"""Logged-out check of a live placement: is the link there, what rel does it carry, is the page noindex. Takes a screenshot."""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from common.sources import ROOT

EVIDENCE = ROOT / "out" / "evidence"

LINKS_JS = """(target) => [...document.querySelectorAll('a[href]')]
  .filter(a => a.href.startsWith(target) || a.href.startsWith(target.replace('://www.', '://')))
  .map(a => ({href: a.href, rel: (a.getAttribute('rel') || '').toLowerCase(), text: a.innerText.trim()}))"""
ROBOTS_JS = """() => [...document.querySelectorAll('meta[name=robots], meta[name=googlebot]')].map(m => (m.content || '').toLowerCase()).join(',')"""


@dataclass
class Check:
    anchor_found: bool
    link_rel: str          # dofollow | nofollow | ugc | sponsored (combined, e.g. "nofollow ugc"), or "" if not found
    noindex: bool
    screenshot: str        # path relative to offpage-runner/
    http_status: int | None
    note: str = ""


def _rel_label(rel: str) -> str:
    flags = [r for r in ("nofollow", "ugc", "sponsored") if r in rel.split()]
    return " ".join(flags) or "dofollow"


def check(live_url: str, target_url: str, client: str, platform_id: str) -> Check:
    EVIDENCE.joinpath(client).mkdir(parents=True, exist_ok=True)
    shot = EVIDENCE / client / f"{platform_id}-{dt.datetime.now():%Y%m%d-%H%M%S}.png"
    target = target_url.rstrip("/")
    pass_used = "headless"
    with sync_playwright() as p:
        for headless in (True, False):
            # Second pass: a visible Chrome (under Xvfb on the server) for sites that challenge headless browsers.
            # It only looks; it never clicks or solves a challenge.
            browser = p.chromium.launch(channel="chrome", headless=headless)
            try:
                page = browser.new_context(viewport={"width": 1366, "height": 900}).new_page()  # fresh = logged out
                resp = page.goto(live_url, wait_until="domcontentloaded", timeout=45_000)
                try:
                    page.wait_for_load_state("networkidle", timeout=10_000)
                except Exception:  # noqa: BLE001 - busy pages never go idle; the fixed wait below covers them
                    pass
                page.wait_for_timeout(3_000)
                links = page.evaluate(LINKS_JS, target)
                robots = page.evaluate(ROBOTS_JS)
                header_robots = (resp.headers.get("x-robots-tag", "") if resp else "").lower()
                page.screenshot(path=str(shot), full_page=False)
            finally:
                browser.close()
            blocked = resp is not None and resp.status in (401, 403, 429, 503)
            if links or not blocked:
                break
            pass_used = "visible"
    best = next((l for l in links if _rel_label(l["rel"]) == "dofollow"), links[0] if links else None)
    host = urlsplit(target_url).hostname
    return Check(
        anchor_found=best is not None,
        link_rel=_rel_label(best["rel"]) if best else "",
        noindex="noindex" in robots or "noindex" in header_robots,
        screenshot=str(shot.relative_to(ROOT)),
        http_status=resp.status if resp else None,
        note=f"{len(links)} link(s) to {host}" + (f", anchor text {best['text']!r}" if best else "")
             + (" (visible-browser pass)" if pass_used == "visible" else ""),
    )
