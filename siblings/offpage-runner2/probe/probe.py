"""Step 0 probe: visit each platform's signup page (read-only) and classify how it can be automated.

Usage (from offpage-runner/):
    python3 -m probe.probe                      # all non-skipped workbook rows
    python3 -m probe.probe --only wix,dev-to    # some rows
    python3 -m probe.probe --limit 10 --headed  # watch it

Never submits a form or types into a field. It may click a "Sign up" button to open a signup modal.
Output: out/probe/<timestamp>/{results.jsonl, results.csv, summary.md, shots/}  and out/probe/latest -> that dir.
"""
from __future__ import annotations

import argparse
import asyncio
import collections
import csv
import datetime as dt
import json
import os
import re
import sys
import time
from pathlib import Path

from playwright.async_api import Browser, Error as PWError, async_playwright

from common.sources import ROOT, api_ready_platforms, catalog, workbook_rows
from probe.detect import SCAN_JS, host, pick_entry, route, scan_findings

NAV_TIMEOUT_MS = 25_000
SITE_BUDGET_S = 200       # soft: no new hop starts after this
SITE_TIMEOUT_S = 280      # hard: the row is cut off, keeping findings recorded so far
SETTLE_S = 1.0
RENDER_WAIT_S = 45

ROUTE_ORDER = [
    "api_ready", "google_account", "microsoft_account", "apple_account", "sso_google", "sso_other", "form_clean",
    "form_invisible_check", "blocked_challenge", "blocked_botwall", "phone_only", "paid_only", "needs_review", "unreachable", "local_network_block", "dead_site", "no_catalog",
]
ROUTE_MEANING = {
    "api_ready": "API credentials already in backlink-runner/.env",
    "google_account": "The product is a Google account itself (Sites, Docs, Drive...): the client's Google profile is the account",
    "microsoft_account": "The product is a Microsoft account itself",
    "apple_account": "Needs an Apple ID (Apple ID creation needs a phone and an Apple device check)",
    "phone_only": "Signup is by phone number only: needs the client's real number",
    "paid_only": "Accounts are paid: skipped unless the client pays",
    "sso_google": "Sign up with Google offered: unattended via the client's logged-in Chrome profile",
    "sso_other": "Only other SSO (GitHub/Microsoft/Apple/Facebook/LinkedIn) offered",
    "form_clean": "Plain signup form, no captcha seen: unattended form fill + catch-all inbox",
    "form_invisible_check": "Form with an invisible/background check script (reCAPTCHA v3, Turnstile managed...): try unattended, outcome unproven",
    "blocked_challenge": "Visible captcha on the signup form and no SSO: runner skips",
    "blocked_botwall": "Bot wall (Cloudflare/DataDome/Akamai, or a fake 403/404) even in a visible browser: runner skips",
    "needs_review": "No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml",
    "unreachable": "Page failed to load",
    "local_network_block": "Blocked by this office network's web filter (TLS intercepted): re-probe from the runner's server",
    "dead_site": "Site no longer exists (marked dead in the catalog)",
    "no_catalog": "Missing from catalog/platforms.yaml",
}


async def goto(page, url: str):
    """Commit first, then give the DOM time; heavy marketing sites often miss a strict DOMContentLoaded deadline."""
    resp = await page.goto(url, wait_until="commit")
    try:
        await page.wait_for_load_state("domcontentloaded", timeout=NAV_TIMEOUT_MS)
    except PWError:
        pass
    return resp


async def shot(page, path: Path) -> None:
    """Best-effort screenshot; never fails the row (some pages stall on web fonts)."""
    try:
        await page.screenshot(path=str(path), timeout=8_000, animations="disabled", caret="hide")
    except Exception:  # noqa: BLE001
        pass


async def settle(page) -> None:
    try:
        await page.wait_for_load_state("networkidle", timeout=5_000)
    except PWError:
        pass
    await asyncio.sleep(SETTLE_S)


PULSE_JS = """() => [document.querySelectorAll('input:not([type=hidden])').length,
  document.body ? document.body.innerText.length : 0,
  document.querySelectorAll('a,button,[role=button]').length]"""


async def wait_for_render(page, limit_s: float = RENDER_WAIT_S) -> None:
    """Single-page apps here take 10-15 s to draw their form. Poll until inputs appear or the page stops
    changing (same text/clickable counts twice running, with real content), up to `limit_s`."""
    last, t0 = None, time.monotonic()
    while time.monotonic() - t0 < limit_s:
        try:
            pulse = await page.main_frame.evaluate(PULSE_JS)
        except PWError:  # mid-navigation
            pulse = None
        if pulse:
            inputs, text_len, clicks = pulse
            if inputs:
                await asyncio.sleep(1.0)  # let sibling buttons (SSO) finish drawing
                return
            if pulse == last and text_len > 150 and clicks >= 3:
                return
        last = pulse
        await asyncio.sleep(2.5)


async def wait_for_change(page, url_before: str, limit_s: float = 12) -> None:
    """After clicking a button (not a link): wait for a signup modal's fields or a navigation."""
    t0 = time.monotonic()
    while time.monotonic() - t0 < limit_s:
        if page.url != url_before:
            return
        try:
            n = await page.main_frame.evaluate(
                "() => document.querySelectorAll('input[type=email],input[type=password],[role=dialog] input,dialog input').length")
            if n:
                return
        except PWError:
            pass
        await asyncio.sleep(1.0)


async def scan(page, net: list[str]) -> tuple[dict, dict]:
    """Snapshot of the main frame plus every child frame (SSO buttons and forms often sit in iframes)."""
    await wait_for_render(page)
    for attempt in range(2):
        try:
            merged = await page.main_frame.evaluate(SCAN_JS, 0)
            break
        except PWError as e:
            if attempt or "context was destroyed" not in str(e):
                raise
            await settle(page)
    for idx, fr in enumerate(page.frames[1:12], start=1):
        try:
            sub = await fr.evaluate(SCAN_JS, idx)
        except PWError:
            continue
        merged["clickables"] += sub["clickables"]
        merged["inputs"] += sub["inputs"]
    return merged, scan_findings(merged, net)


CONSENT = re.compile(r"^(accept( all)?( cookies)?|allow( all)?( cookies)?|agree( and close)?|i agree|got it|ok|okay|"
                     r"accept & close|accept and continue|consent)$", re.I)


async def dismiss_consent(page) -> None:
    """Accept a cookie banner if one covers the page; it intercepts clicks on the signup button."""
    for role in ("button", "link"):
        loc = page.get_by_role(role, name=CONSENT).filter(visible=True)
        try:
            if await loc.count():
                await loc.first.click(timeout=2_000)
                await asyncio.sleep(0.8)
                return
        except PWError:
            continue


async def click_marked(page, key: str, text: str = "") -> None:
    """Click the exact element the scan marked, in whichever frame holds it."""
    sel = f'[data-probe-c="{key}"]'
    idx = int(key.split(":")[0])
    frames = page.frames
    order = ([frames[idx]] if idx < len(frames) else []) + [f for f in frames if f is not (frames[idx] if idx < len(frames) else None)]
    for fr in order:
        loc = fr.locator(sel)
        try:
            if not await loc.count():
                continue
        except PWError:
            continue
        try:
            await loc.first.click(timeout=5_000)
        except PWError:  # covered by an overlay: click the element itself
            await loc.first.evaluate("el => el.click()")
        return
    if text:  # the page re-rendered after the scan: find the same label again
        for role in ("link", "button"):
            loc = page.get_by_role(role, name=text, exact=True).filter(visible=True)
            if await loc.count():
                await loc.first.click(timeout=5_000)
                return
    raise PWError(f"marked element {key} not found")


def record(out: dict, page, snap: dict, f: dict) -> None:
    """Store the latest findings on the row right away, so a later timeout keeps what was seen."""
    out["final_url"] = page.url
    out["title"] = snap["title"][:120]
    out["text_len"] = len(snap["text"])
    out.update(f)
    st = out["http_status"] or 0
    if not snap["inputs"] and (st in (401, 403, 429, 503) or (st == 404 and out["entry_kind"] == "home")):
        # A homepage cannot really be "not found"; sites serve 403/404 to browsers they flag as automated.
        out["botwall"] = True


async def probe_one(browser: Browser, pid: str, entry: dict, shots: Path, out: dict) -> None:
    """Fills `out` in place. The caller may cancel this at the site budget; `out` then keeps the last findings."""
    deadline = time.monotonic() + SITE_BUDGET_S
    ctx = await browser.new_context(viewport={"width": 1366, "height": 900}, locale="en-US")
    net: list[str] = []
    ctx.on("request", lambda r: net.append(r.url))
    page = await ctx.new_page()
    page.set_default_timeout(NAV_TIMEOUT_MS)
    steps: list[str] = out["steps"]
    try:
        try:
            resp = await goto(page, out["start_url"])
        except PWError as e:
            if not entry.get("signup") or "ERR_NAME_NOT_RESOLVED" in str(e) and host(entry["home"]) == host(out["start_url"]):
                raise
            steps.append("signup_url_failed->home")
            out["entry_kind"] = "home"
            resp = await goto(page, entry["home"])
        out["http_status"] = resp.status if resp else None
        if out["http_status"] and out["http_status"] >= 400 and entry.get("signup") and out["entry_kind"] == "direct" \
                and out["http_status"] not in (403, 429, 503):
            # stale signup URL in the catalog: start again from the homepage and discover the link
            steps.append(f"signup_url_{out['http_status']}->home")
            out["entry_kind"] = "home"
            resp = await goto(page, entry["home"])
            out["http_status"] = resp.status if resp else None
        await settle(page)
        snap, f = await scan(page, net)
        record(out, page, snap, f)

        # No auth form/SSO yet: follow the best signup (else login) link or button, up to 2 hops.
        # A failed hop keeps the findings already recorded instead of failing the row.
        for hop in range(2):
            has_auth = f["sso"] or {"email", "password", "phone", "username"} & set(f["fields"])
            if has_auth or f["botwall"] or time.monotonic() > deadline - 20:
                break
            cand = pick_entry(snap, page.url)
            if not cand:
                break
            steps.append(f"hop{hop + 1}:{cand['kind']}:{cand['text'][:30]}")
            out["entry_kind"] = f"found_{cand['kind']}"
            try:
                await dismiss_consent(page)
                if cand["href"]:
                    await goto(page, cand["href"])
                else:
                    url_before = page.url
                    await click_marked(page, cand["key"], cand["text"])
                    await wait_for_change(page, url_before)
                await settle(page)
                snap, f = await scan(page, net)
                record(out, page, snap, f)
            except PWError as e:
                steps.append(f"hop{hop + 1}_failed:{str(e).splitlines()[0][:60]}")
                break
    except Exception as e:  # noqa: BLE001 - every failure is a row result, never a crash
        out["error"] = f"{type(e).__name__}: {str(e).splitlines()[0][:200]}"
        out["final_url"] = out.get("final_url") or page.url
    finally:
        await shot(page, shots / f"{pid}.png")
        await ctx.close()


async def launch(p, headed: bool) -> Browser:
    # Visible windows are parked off-screen so they do not cover the desktop.
    extra = ["--window-position=-2600,0"] if headed else []
    return await p.chromium.launch(channel="chrome", headless=not headed, args=extra)


RUN_KEYS = ("rerun", "only", "limit", "headed", "no_recheck")


def resolve_run_dir(name: str) -> Path:
    d = Path(name)
    return d if d.is_absolute() else ROOT / "out" / "probe" / name


def load_partial(out_dir: Path) -> dict[str, dict]:
    """Rows already finished in this run (last line per platform wins: a visible re-check overrides headless)."""
    done: dict[str, dict] = {}
    f = out_dir / "partial.jsonl"
    if f.exists():
        for line in f.read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                done[rec["platform_id"]] = rec
    return done


async def run(args) -> Path:
    if args.resume:
        out_dir = resolve_run_dir(args.resume)
        cfg = json.loads((out_dir / "run.json").read_text())
        for k in RUN_KEYS:
            setattr(args, k, cfg.get(k))
        base_dir = Path(cfg["base_dir"]) if cfg.get("base_dir") else None
    else:
        out_dir = ROOT / "out" / "probe" / dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        out_dir.mkdir(parents=True, exist_ok=True)
        base_dir = (ROOT / "out" / "probe" / "latest").resolve() if args.rerun else None
        cfg = {k: getattr(args, k) for k in RUN_KEYS}
        cfg.update(base_dir=str(base_dir) if base_dir else None, started=dt.datetime.now().isoformat(timespec="seconds"))
        (out_dir / "run.json").write_text(json.dumps(cfg, indent=2))
    shots = out_dir / "shots"
    shots.mkdir(parents=True, exist_ok=True)

    rows = workbook_rows()
    prev: list[dict] = []
    if args.rerun:
        routes = set(args.rerun.split(","))
        with (base_dir / "results.jsonl").open() as fh:
            prev = [json.loads(line) for line in fh]
        again = {r["platform_id"] for r in prev if r["route"] in routes}
        prev = [r for r in prev if r["platform_id"] not in again]
        rows = [r for r in rows if r["platform_id"] in again]
        print(f"Re-probing {len(rows)} rows with route in {sorted(routes)} from {base_dir.name}; "
              f"keeping {len(prev)} earlier results.")
    if args.only:
        wanted = set(args.only.split(","))
        rows = [r for r in rows if r["platform_id"] in wanted]
    if args.limit:
        rows = rows[: args.limit]
    cat = catalog()
    ready = api_ready_platforms()

    done = load_partial(out_dir)
    results: list[dict] = list(done.values())
    todo = [r for r in rows if r["platform_id"] not in done]
    if done:
        print(f"Resuming {out_dir.name}: {len(done)} rows already saved, {len(todo)} to go.")
    partial = (out_dir / "partial.jsonl").open("a")

    def save(rec: dict) -> None:
        """Checkpoint: every finished row is on disk before the next one is counted."""
        results.append(rec)
        partial.write(json.dumps(rec, ensure_ascii=False) + "\n")
        partial.flush()

    sem = asyncio.Semaphore(args.concurrency)
    t0 = time.time()

    async with async_playwright() as p:
        browser = await launch(p, args.headed)

        async def task(r: dict, browser=browser, sem=sem, visible=bool(args.headed)):
            pid = r["platform_id"]
            base = {"platform_id": pid, "platform": r["Platform"], "category": r["Category"],
                    "backlink_type": r["Backlink type"], "fit": r["fit_for_roshan"], "lane": r["lane"],
                    "capability": r["capabilities"], "pass": "visible" if visible else "headless"}
            entry = cat.get(pid)
            if not entry:
                save({**base, "route": "no_catalog"})
                return
            for hint, rname in (("dead", "dead_site"), ("phone_only", "phone_only"), ("paid_only", "paid_only")):
                if entry.get(hint):
                    save({**base, "route": rname, "error": entry[hint], "start_url": entry["home"]})
                    return
            if entry.get("account"):
                save({**base, "route": f"{entry['account']}_account", "start_url": entry["home"],
                      "error": "catalog hint: the product is this account"})
                return
            res = {"start_url": entry.get("signup") or entry["home"], "final_url": "", "http_status": None,
                   "entry_kind": "direct" if entry.get("signup") else "home", "steps": [], "error": None,
                   "sso": [], "captcha_present": [], "captcha_visible": [], "fields": [], "flags": [], "botwall": False}
            async with sem:
                try:
                    await asyncio.wait_for(probe_one(browser, pid, entry, shots, res), SITE_TIMEOUT_S)
                except asyncio.TimeoutError:
                    res["steps"].append("cut_off_at_site_timeout")
                    if not res.get("title"):  # nothing was ever scanned
                        res["error"] = "site timeout"
            is_ready = r["Platform"] in ready
            res["route"] = route(is_ready, pid, res.get("final_url", ""), res, res.get("error"))
            save({**base, **res})
            print(f"[{len(results):>3}/{len(rows)}] {pid:<32} {res['route']:<22} "
                  f"sso={','.join(res.get('sso', [])) or '-'} captcha={','.join(res.get('captcha_present', [])) or '-'}"
                  f"{' ERR ' + res['error'] if res.get('error') else ''}", flush=True)

        await asyncio.gather(*(task(r) for r in todo))
        await browser.close()

        # Second pass: rows that hit a bot wall or failed to load in headless are re-probed in a visible
        # (off-screen) Chrome, which is how the real runner will browse. Rows already re-checked are skipped.
        if not args.headed and not args.no_recheck:
            again_ids = {r["platform_id"] for r in results if r.get("pass") != "visible" and (
                r["route"] in ("blocked_botwall", "unreachable")
                or (r["route"] == "needs_review" and r.get("text_len", 0) < 50))}  # blank page: app never drew
            if again_ids:
                print(f"\nRe-checking {len(again_ids)} rows in a visible browser...", flush=True)
                results[:] = [r for r in results if r["platform_id"] not in again_ids]
                headed = await launch(p, True)
                sem2 = asyncio.Semaphore(min(3, args.concurrency))
                await asyncio.gather(*(task(r, headed, sem2, True) for r in rows if r["platform_id"] in again_ids))
                await headed.close()
    partial.close()

    results.extend(prev)
    results.sort(key=lambda r: r["platform_id"])
    write_outputs(out_dir, results, time.time() - t0, args)
    (out_dir / "COMPLETE").write_text(dt.datetime.now().isoformat(timespec="seconds"))
    latest = ROOT / "out" / "probe" / "latest"
    if latest.is_symlink() or latest.exists():
        latest.unlink()
    latest.symlink_to(out_dir.name)
    return out_dir


CSV_COLS = ["platform_id", "platform", "category", "backlink_type", "fit", "lane", "capability", "route",
            "sso", "captcha_present", "captcha_visible", "botwall", "google_one_tap_script", "fields", "flags",
            "entry_kind", "steps", "captcha_evidence", "http_status", "start_url", "final_url", "title", "error"]


def write_outputs(out_dir: Path, results: list[dict], secs: float, args) -> None:
    with (out_dir / "results.jsonl").open("w") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (out_dir / "results.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLS, extrasaction="ignore")
        w.writeheader()
        for r in results:
            w.writerow({k: (";".join(v) if isinstance(v, list) else v) for k, v in r.items()})

    by_route = collections.Counter(r["route"] for r in results)
    unattended = sum(by_route[k] for k in ("api_ready", "google_account", "sso_google", "form_clean"))
    likely = by_route["form_invisible_check"] + by_route["sso_other"] + by_route["microsoft_account"]
    flags = collections.Counter(fl for r in results for fl in r.get("flags", []))
    phone = sum(1 for r in results if "phone" in r.get("fields", []))
    lines = [
        f"# Probe summary ({dt.datetime.now():%Y-%m-%d %H:%M})",
        "",
        f"{len(results)} platforms probed in {secs / 60:.1f} min: "
        + ("visible Chrome." if args.headed else "headless Chrome, bot-walled and failed rows re-checked in visible Chrome."),
        "",
        f"- **Unattended now or by design:** {unattended} (API ready, Google account, Google SSO, clean form)",
        f"- **Probably unattended, unproven:** {likely} (other SSO, invisible checks)",
        f"- **Runner skips today:** {by_route['blocked_challenge']} visible captcha, {by_route['blocked_botwall']} bot wall; phone only {by_route['phone_only']}, paid only {by_route['paid_only']}, Apple ID {by_route['apple_account']}",
        f"- **Needs a fix to the catalog:** {by_route['needs_review'] + by_route['unreachable'] + by_route['no_catalog']}; dead sites: {by_route['dead_site']}",
        "",
        "| Route | Rows | Meaning |",
        "|---|---:|---|",
    ]
    lines += [f"| `{k}` | {by_route[k]} | {ROUTE_MEANING[k]} |" for k in ROUTE_ORDER if by_route[k]]
    lines += ["", f"Signup forms with a phone field: {phone}. Text flags: "
              + (", ".join(f"{k} {v}" for k, v in flags.most_common()) or "none") + ".", ""]
    lines += ["Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; "
              "headless can over-count bot walls; SSO is detected from button text and auth links.", ""]
    for k in ROUTE_ORDER:
        names = [r["platform"] for r in results if r["route"] == k]
        if names:
            lines += [f"## {k} ({len(names)})", ", ".join(names), ""]
    (out_dir / "summary.md").write_text("\n".join(lines))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="comma-separated platform_ids")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--concurrency", type=int, default=6)
    ap.add_argument("--headed", action="store_true", help="whole run in a visible browser")
    ap.add_argument("--no-recheck", action="store_true", help="skip the visible-browser second pass")
    ap.add_argument("--resume", help="continue a stopped run: its folder name under out/probe/ (keeps its settings)")
    ap.add_argument("--rerun", help="comma-separated routes: re-probe only rows with these routes in out/probe/latest "
                                    "and merge them with the rest of that run (e.g. needs_review,unreachable)")
    args = ap.parse_args()
    out_dir = asyncio.run(run(args))
    print(f"\nWrote {out_dir}")
    print((out_dir / "summary.md").read_text().split("\n## ")[0])


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    main()
