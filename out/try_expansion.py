"""Open every 26 Nov contributor or submit page once. No pitches, no form posts."""
from __future__ import annotations

import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

ROOT = Path("/root/offpage-runner")
SRC = ROOT / "out" / "final-backlink-places.csv"
OUT = ROOT / "out" / "expansion-490-try.md"
CSV_OUT = ROOT / "out" / "expansion-490-try.csv"
UA = {"User-Agent": "Mozilla/5.0 (offpage-runner list check)"}


def wanted(evidence: str) -> bool:
    return evidence.startswith("Contributor page found 26 Nov") or evidence.startswith("Submit page found 26 Nov")


def kind_of(evidence: str) -> str:
    return "guest-post" if evidence.startswith("Contributor") else "directory"


def classify(status: int, text: str) -> str:
    low = text.lower()
    wall = ""
    for word in ("captcha", "verify you are human", "just a moment", "cloudflare"):
        if word in low:
            wall = word
            break
    if status in (401, 403) or wall:
        return f"blocked ({status}" + (f", {wall}" if wall else "") + ")"
    if status in (404, 410, 451):
        return f"gone (http {status})"
    if status >= 500:
        return f"site error (http {status})"
    if status >= 400:
        return f"http {status}"
    guest = any(w in low for w in ("write for us", "guest post", "guest-post", "become a contributor", "submission guidelines", "contribute"))
    submit = any(w in low for w in ("submit your", "add your", "list your", "submit a product", "submit tool", "add listing"))
    paid = any(w in low for w in ("sponsored post", "pay to post", "paid guest", "pricing", "per post", "$"))
    bits = []
    if guest:
        bits.append("contributor page still up")
    elif submit:
        bits.append("submit page still up")
    else:
        bits.append("opened, no contributor or submit wording")
    if paid:
        bits.append("page mentions payment")
    return "; ".join(bits)


def fetch(url: str) -> str:
    try:
        r = requests.get(url, timeout=15, headers=UA, allow_redirects=True)
    except requests.RequestException as exc:
        return type(exc).__name__
    return classify(r.status_code, (r.text or "")[:8000])


def main() -> None:
    seen = set()
    rows = []
    with SRC.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if not wanted(row["Our evidence"]):
                continue
            url = row["URL"].strip()
            if url in seen:
                continue
            seen.add(url)
            rows.append({
                "site": row["Site"],
                "url": url,
                "kind": kind_of(row["Our evidence"]),
                "evidence": row["Our evidence"],
            })
    with ThreadPoolExecutor(max_workers=24) as pool:
        futs = {pool.submit(fetch, r["url"]): i for i, r in enumerate(rows)}
        for fut in as_completed(futs):
            rows[futs[fut]]["result"] = fut.result()
    guest = [r for r in rows if r["kind"] == "guest-post"]
    dirs = [r for r in rows if r["kind"] == "directory"]
    def tally(group):
        live = sum(1 for r in group if "still up" in r["result"])
        paid = sum(1 for r in group if "payment" in r["result"])
        blocked = sum(1 for r in group if r["result"].startswith("blocked") or "Error" in r["result"] or r["result"].startswith("gone") or r["result"].startswith("site error") or r["result"].startswith("http "))
        other = len(group) - live
        return live, paid, blocked, other
    gl, gp, gb, go = tally(guest)
    dl, dp, db, do = tally(dirs)
    lines = [
        "# Expansion list try",
        "",
        "Opened each page marked \"Contributor page found 26 Nov\" or \"Submit page found 26 Nov\" in final-backlink-places.csv.",
        "The Claude note said 451 guest-post sites and 39 directories. This file now has more rows with those marks, so every current row was opened. No pitch was sent and no directory form was submitted.",
        "",
        f"Guest-post pages: {len(guest)}. Contributor wording still on the page: {gl}. Not that: {go}.",
        f"Directory pages: {len(dirs)}. Submit wording still on the page: {dl}. Not that: {do}.",
        f"Pages that also mention payment: guest {gp}, directory {dp}.",
        "",
        "## Guest-post pages",
        "",
    ]
    for r in guest:
        lines.append(f"- {r['site']} — {r['result']} — {r['url']}")
    lines += ["", "## Directory pages", ""]
    for r in dirs:
        lines.append(f"- {r['site']} — {r['result']} — {r['url']}")
    OUT.write_text("\n".join(lines) + "\n")
    with CSV_OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["kind", "site", "url", "evidence", "result"])
        w.writeheader()
        w.writerows(rows)
    print(f"guest {len(guest)} still {gl} other {go} paid_mention {gp}")
    print(f"dir {len(dirs)} still {dl} other {do} paid_mention {dp}")
    print(OUT)


if __name__ == "__main__":
    main()
