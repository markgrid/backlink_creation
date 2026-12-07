"""Send the saved guest-post pitches from the signed-in Roshan Gmail. One note at a time."""
from __future__ import annotations

import csv
import re
import time
from pathlib import Path
from urllib.parse import quote

from playwright.sync_api import sync_playwright

ROOT = Path("/root/offpage-runner")
DRAFTS = ROOT / "out" / "expansion-drafts"
PUSH = ROOT / "out" / "expansion-push.csv"
LOG = ROOT / "out" / "expansion-mail-log.csv"
LINK = "https://www.roshan.af/"

FACTS = [
    "Roshan covers all 34 provinces and says the network reaches more than 91% of the population.",
    "The company reports about 6 million active subscribers.",
    "It was founded in 2002 in Kabul. The legal name is Telecom Development Company Afghanistan LLC.",
    "The company says its sole shareholder is the Aga Khan Fund for Economic Development.",
    "It runs a network operations center and an ISO-certified call center in Afghanistan.",
]


def pitches() -> list[dict]:
    rows = []
    for r in csv.DictReader(PUSH.open()):
        if r["action"] != "pitch saved, not sent":
            continue
        slug = re.sub(r"[^a-z0-9]+", "-", r["site"].lower()).strip("-")[:60]
        path = DRAFTS / f"{slug}.md"
        if not path.exists():
            continue
        text = path.read_text(errors="replace")
        m = re.search(r"^To:\s*(\S+)", text, re.M)
        if not m or "@" not in m.group(1):
            continue
        rows.append({"site": r["site"], "niche": r["niche"] or "general", "to": m.group(1).strip(), "slug": slug})
    return rows


def note(i: int, site: str, niche: str) -> tuple[str, str]:
    a = FACTS[i % len(FACTS)]
    b = FACTS[(i + 2) % len(FACTS)]
    subjects = [
        f"Guest post for {site}",
        f"A short piece for {site}",
        f"Contributor note for {site}",
        f"Pitch for {site}",
    ]
    bodies = [
        (
            f"Hi,\n\n"
            f"I handle communications for Roshan, a mobile operator in Afghanistan. I read the contributor page on {site}.\n\n"
            f"I can write a short piece on how to read a carrier's own coverage numbers, using Roshan as the example. {a} {b} "
            f"The piece would mention Roshan once and link to {LINK}\n\n"
            f"Tell me the length you want. If this is the wrong desk, no problem.\n\n"
            f"Thanks,\nRoshan Team"
        ),
        (
            f"Hello,\n\n"
            f"Saw that {site} takes guest posts on {niche}. I work with Roshan in Kabul.\n\n"
            f"The idea is a plain explanation of what a subscriber figure does and does not say. {a} "
            f"Readers can look at the company here: {LINK}\n\n"
            f"Happy to follow your guidelines. If you would rather not, just say so.\n\n"
            f"Roshan Team"
        ),
        (
            f"Hi,\n\n"
            f"Quick pitch for {site}. Roshan is Afghanistan's mobile operator, and I can send an article that treats its published numbers as claims, not an audit.\n\n"
            f"{a} {b} One link, the name Roshan, to {LINK}\n\n"
            f"What word count do you prefer?\n\n"
            f"Thanks,\nRoshan Team"
        ),
        (
            f"Hello,\n\n"
            f"I am writing from Roshan. Your page for {site} asks for contributors, so I wanted to offer a piece rather than a copied post.\n\n"
            f"{b} The article would stay on that point and link once to {LINK}\n\n"
            f"If the topic is outside what you run, ignore this.\n\n"
            f"Roshan Team"
        ),
    ]
    return subjects[i % 4], bodies[i % 4]


def already() -> set[str]:
    if not LOG.exists():
        return set()
    return {r["to"] for r in csv.DictReader(LOG.open()) if r.get("result") == "sent"}


def send_one(page, to: str, subject: str, body: str) -> str:
    url = (
        "https://mail.google.com/mail/u/0/?view=cm&fs=1&tf=1"
        f"&to={quote(to)}&su={quote(subject)}&body={quote(body)}"
    )
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3000)
    if "Compose" not in page.title() and "compose" not in page.url.lower():
        return "compose did not open"
    page.keyboard.press("Control+Enter")
    page.wait_for_timeout(2500)
    text = page.inner_text("body")[:1500].lower()
    if "message sent" in text:
        return "sent"
    if "captcha" in text or ("unusual" in text and "verify" in text):
        return "blocked: " + " ".join(text.split())[:160]
    return "not sent"


def main() -> None:
    import os
    limit = int(os.environ.get("PITCH_LIMIT", "0") or "0")
    done = already()
    queue = [p for p in pitches() if p["to"].lower() not in {x.lower() for x in done}]
    if limit:
        queue = queue[:limit]
    print(f"to send {len(queue)}", flush=True)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    new = not LOG.exists()
    fh = LOG.open("a", newline="")
    w = csv.DictWriter(fh, fieldnames=["site", "to", "result"])
    if new:
        w.writeheader()
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        page = None
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "mail.google.com" in pg.url or "accounts.google.com" in pg.url:
                    page = pg
                    break
        if page is None:
            page = browser.contexts[0].pages[0]
        for i, item in enumerate(queue):
            subject, body = note(i + len(done), item["site"], item["niche"])
            try:
                result = send_one(page, item["to"], subject, body)
            except Exception as exc:
                result = f"error: {type(exc).__name__}: {str(exc)[:120]}"
            w.writerow({"site": item["site"], "to": item["to"], "result": result})
            fh.flush()
            print(f"{i+1}/{len(queue)} {item['site']} {result}", flush=True)
            if not result.startswith("sent"):
                print("stopped", flush=True)
                break
            time.sleep(12)
    fh.close()


if __name__ == "__main__":
    main()
