#!/usr/bin/env python3
"""Build a shareable Markdown list of Roshan backlinks: 71 new + 61 prior LIVE + 15 own-site."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path("/root/offpage-runner")
OWN = Path("/root/offpage-runner2/out/own_sites")
OUT = ROOT / "out" / "Roshan-backlinks-share.md"


def latest_results() -> dict[str, tuple[str, dict, str]]:
    results: dict[str, tuple[str, dict, str]] = {}
    signup = ROOT / "out" / "signup" / "roshan"
    for d in signup.iterdir():
        if not d.is_dir():
            continue
        m = re.match(r"^(.+)-(\d{8}-\d{6})$", d.name)
        if not m:
            continue
        pid, ts = m.group(1), m.group(2)
        for name in ("claude-result.json", "cursor-result.json", "result.json"):
            rf = d / name
            if not rf.exists():
                continue
            try:
                data = json.loads(rf.read_text())
            except Exception:
                continue
            url = (data.get("profile_url") or data.get("url") or "").strip()
            status = (data.get("status") or "").strip()
            score = 2 if status == "done" and url else (1 if url else 0)
            prev = results.get(pid)
            if prev is None or (ts, score) > (prev[0], 2 if (prev[1].get("status") or "").strip() == "done" and prev[2] else (1 if prev[2] else 0)):
                results[pid] = (ts, data, url)
            break
    return results


def workbook_urls(live_ids: set[str]) -> dict[str, str]:
    found: dict[str, str] = {}
    xlsx = ROOT / "inputs" / "backlink-runner" / "roshan-backlink-accounts.xlsx"
    if not xlsx.exists():
        return found
    try:
        from openpyxl import load_workbook
    except ImportError:
        return found
    wb = load_workbook(xlsx, read_only=True, data_only=True)
    for name in wb.sheetnames:
        ws = wb[name]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        header = [str(c).strip().lower() if c is not None else "" for c in rows[0]]
        id_i = next((i for i, h in enumerate(header) if h in ("platform_id", "platform", "id", "site")), None)
        if id_i is None:
            continue
        url_cols = [
            i
            for i, h in enumerate(header)
            if any(k in h for k in ("profile_url", "live_url", "public_url", "backlink", "page_url"))
            or h in ("url", "link")
        ]
        for r in rows[1:]:
            if not r or r[id_i] is None:
                continue
            pid = str(r[id_i]).strip()
            if pid not in live_ids:
                continue
            for i in url_cols:
                if i < len(r) and r[i] and str(r[i]).startswith("http"):
                    found[pid] = str(r[i]).strip()
                    break
    return found


def md_escape(s: str) -> str:
    return s.replace("|", "\\|")


def main() -> None:
    meta = json.loads((ROOT / "out" / "queue-claude-remaining-555-meta.json").read_text())
    live = list(meta["live_skipped"])
    live_set = set(live)
    results = latest_results()
    wb = workbook_urls(live_set)

    new_rows: list[tuple[str, str]] = []
    for pid, (ts, data, url) in results.items():
        if pid in live_set:
            continue
        if (data.get("status") or "").strip() != "done":
            continue
        u = (data.get("profile_url") or data.get("url") or "").strip()
        if u:
            new_rows.append((pid, u))
    new_rows.sort()

    prior_rows: list[tuple[str, str]] = []
    prior_missing: list[str] = []
    for pid in live:
        url = ""
        if pid in results and results[pid][2]:
            url = results[pid][2]
        if not url and pid in wb:
            url = wb[pid]
        prior_rows.append((pid, url))
        if not url:
            prior_missing.append(pid)

    verify = json.loads((OWN / "verify.json").read_text())
    own_rows: list[tuple[str, str, str, str]] = []
    for key in sorted(verify.keys()):
        item = verify[key]
        site = key.rsplit("-", 1)[0]
        own_rows.append((site, key, item.get("anchor") or "", item.get("url") or ""))

    lines: list[str] = []
    lines.append("# Roshan (roshan.af) — Backlink list for SEO")
    lines.append("")
    lines.append("Shareable inventory of live Roshan backlinks from the off-page runs.")
    lines.append("")
    lines.append("| Bucket | Count |")
    lines.append("| --- | ---: |")
    lines.append(f"| New platform backlinks (Claude campaign) | {len(new_rows)} |")
    lines.append(f"| Prior LIVE platform backlinks | {len(prior_rows)} |")
    lines.append(f"| Own-site blog backlinks | {len(own_rows)} |")
    lines.append(f"| **Total listed** | **{len(new_rows) + len(prior_rows) + len(own_rows)}** |")
    lines.append("")
    lines.append("Target site for all links: **https://www.roshan.af/**")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"## 1. New platform backlinks ({len(new_rows)})")
    lines.append("")
    lines.append("Created in the recent Claude automation; each has a saved recipe under `out/recipes/<platform>/`.")
    lines.append("")
    lines.append("| # | Platform | Live URL |")
    lines.append("| ---: | --- | --- |")
    for i, (pid, url) in enumerate(new_rows, 1):
        lines.append(f"| {i} | `{pid}` | {url} |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"## 2. Prior LIVE platform backlinks ({len(prior_rows)})")
    lines.append("")
    lines.append("Already live before the Claude remaining-555 / 164 waves (skipped as LIVE). Recipes were not saved for this set.")
    lines.append("")
    lines.append("| # | Platform | Live URL |")
    lines.append("| ---: | --- | --- |")
    for i, (pid, url) in enumerate(prior_rows, 1):
        cell = url if url else "*(URL not in current run records — needs manual lookup)*"
        lines.append(f"| {i} | `{pid}` | {cell} |")
    if prior_missing:
        lines.append("")
        lines.append(
            "Platforms without a stored public URL in run results: "
            + ", ".join(f"`{p}`" for p in prior_missing)
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"## 3. Own-site blog backlinks ({len(own_rows)})")
    lines.append("")
    lines.append(
        "Published on owned properties (3 posts × 5 sites). Verified logged-out: link to roshan.af present, "
        "planned anchor, `rel=\"noopener noreferrer\"` only (no nofollow), no noindex. Source: `offpage-runner2/out/own_sites/verify.json`."
    )
    lines.append("")
    lines.append("| # | Site | Anchor | Live URL |")
    lines.append("| ---: | --- | --- | --- |")
    for i, (site, key, anchor, url) in enumerate(own_rows, 1):
        lines.append(f"| {i} | {md_escape(site)} | {md_escape(anchor)} | {url} |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Notes for SEO review")
    lines.append("")
    lines.append("- Prefer checking each URL logged out / in a private window.")
    lines.append("- Platform recipes (new set only): `/root/offpage-runner/out/recipes/<platform>/recipe.md`")
    lines.append("- New-71 TSV export: `/root/offpage-runner/out/roshan-new-backlinks-71.tsv`")
    lines.append("- Own-site verify/state: `/root/offpage-runner2/out/own_sites/`")
    lines.append("")

    OUT.write_text("\n".join(lines))
    print(f"wrote {OUT}")
    print(f"new={len(new_rows)} prior={len(prior_rows)} prior_missing_url={len(prior_missing)} own={len(own_rows)} total={len(new_rows)+len(prior_rows)+len(own_rows)}")


if __name__ == "__main__":
    main()
