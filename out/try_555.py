"""One reachability attempt for every site in the 555 catalog. No signups, no secrets."""
from __future__ import annotations

import csv
import re
import sqlite3
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
import yaml

ROOT = Path("/root/offpage-runner")
OUT = ROOT / "out" / "full-555-try.md"
CSV_OUT = ROOT / "out" / "full-555-try.csv"
UA = {"User-Agent": "Mozilla/5.0 (offpage-runner list check)"}
EMAIL = re.compile(r"\S+@\S+")


def load_sites() -> list[dict]:
    homes = {}
    flags = {}
    for name in ("platforms.yaml", "platforms-164.yaml", "platforms-171.yaml"):
        data = yaml.safe_load((ROOT / "catalog" / name).read_text())
        for pid, meta in data.items():
            meta = meta or {}
            homes[pid] = (meta.get("home") or meta.get("signup") or "").strip()
            for key in ("dead", "phone_only", "paid_only"):
                if meta.get(key):
                    flags[pid] = f"{key}: {meta[key]}"
    status = {}
    with (ROOT / "out" / "all-555-status.csv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            status[row["platform_id"]] = row
    sites = []
    for row in status.values():
        pid = row["platform_id"]
        sites.append({
            "n": int(row["#"]),
            "id": pid,
            "name": row["platform"],
            "fit": row["fit"],
            "old": row["status"],
            "route": row["probe_route"],
            "url": homes.get(pid, ""),
            "flag": flags.get(pid, ""),
        })
    sites.sort(key=lambda s: s["n"])
    return sites


def prior_posts() -> dict[str, str]:
    con = sqlite3.connect(ROOT / "store" / "offpage.db")
    con.row_factory = sqlite3.Row
    out = {}
    q = "SELECT platform_id, run_status, live_url, url, failure_reason FROM placements WHERE client='roshan' AND content_key='2026-12-a'"
    for r in con.execute(q):
        url = r["live_url"] or r["url"] or ""
        if r["run_status"] in ("verified", "published") and url:
            out[r["platform_id"]] = f"posted {url}"
        else:
            out[r["platform_id"]] = "blocked: " + clean(r["failure_reason"] or r["run_status"])
    out["codeberg-pages"] = "blocked: token does not have the required scope"
    return out


def clean(text: str) -> str:
    text = EMAIL.sub("[email]", text or "")
    text = re.sub(r"(?i)password\s*[:=]\s*\S+", "password [redacted]", text)
    return " ".join(text.split())[:140]


def probe(url: str) -> str:
    if not url:
        return "no url on file"
    try:
        r = requests.get(url, timeout=15, headers=UA, allow_redirects=True)
    except requests.RequestException as exc:
        return type(exc).__name__
    text = (r.text or "")[:3000].lower()
    wall = ""
    for word in ("captcha", "verify you are human", "just a moment", "cloudflare", "sign in", "log in"):
        if word in text:
            wall = word
            break
    bit = f"http {r.status_code}"
    if wall:
        bit += f", {wall}"
    return bit


def main() -> None:
    sites = load_sites()
    posts = prior_posts()
    with ThreadPoolExecutor(max_workers=24) as pool:
        futs = {pool.submit(probe, s["url"]): s["id"] for s in sites}
        got = {futs[fut]: fut.result() for fut in as_completed(futs)}
    lines = []
    rows = []
    for s in sites:
        fresh = got[s["id"]]
        extra = posts.get(s["id"], "")
        note = s["flag"]
        parts = [fresh]
        if extra:
            parts.append(extra)
        elif s["old"] == "skipped_by_fit":
            parts.append("earlier: skipped, not a fit")
        elif s["old"] == "NOT_TRIED":
            parts.append("earlier: never tried")
        if note:
            parts.append(note)
        result = "; ".join(parts)
        lines.append(f"{s['n']}. {s['name']} — {result}")
        rows.append({**s, "result": result})
    posted = sum(1 for r in rows if "posted http" in r["result"] or "posted https" in r["result"])
    down = sum(1 for r in rows if any(w in r["result"].split(";")[0] for w in ("Error", "timeout", "no url")))
    header = [
        "# Full catalog try (555 sites)",
        "",
        "The built catalog is 555 sites: the original 220, plus the 164 list, plus the 171 list.",
        "Each line is one request to the site's home page on 27 Nov 2026. No new accounts were created.",
        f"Sites: {len(rows)}. Already posted this month: {posted}. Could not connect or no url: {down}.",
        "",
    ]
    OUT.write_text("\n".join(header + lines) + "\n")
    with CSV_OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["n", "id", "name", "fit", "old", "route", "url", "result"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in w.fieldnames})
    print(f"wrote {len(rows)} posted_marker {posted} unreachable {down}")
    print(OUT)


if __name__ == "__main__":
    main()
