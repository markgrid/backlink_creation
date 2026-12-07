"""Read every expansion page, write a Roshan piece that matches it, and submit when a form is open.

No captcha bypass. No email is sent: this machine has no mail account.
"""
from __future__ import annotations

import csv
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

import requests

ROOT = Path("/root/offpage-runner")
SRC = ROOT / "out" / "expansion-490-try.csv"
OUT = ROOT / "out" / "expansion-push.csv"
DRAFTS = ROOT / "out" / "expansion-drafts"
UA = {"User-Agent": "Mozilla/5.0 (compatible; Roshan editorial pitch)"}
EMAIL = "media.relations@roshan.af"
SITE = "https://www.roshan.af/"

NICHES = [
    ("tech", ("software", "ai ", "app", "saas", "developer", "gadget", "tech")),
    ("marketing", ("marketing", "seo", "business", "startup", "entrepreneur")),
    ("health", ("health", "fitness", "wellness", "nutrition", "medical")),
    ("food", ("recipe", "food", "cook", "cuisine")),
    ("travel", ("travel", "hotel", "destination", "backpack")),
    ("parenting", ("parent", "mom", "mother", "family", "kids")),
    ("creative", ("photo", "design", "music", "art", "film", "book")),
    ("home", ("home", "garden", "interior", "decor", "diy")),
]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.parts = []
        self.title = []
        self.in_title = False
        self.h1 = []
        self.in_h1 = False
        self.meta = ""
        self.mails = []
        self.forms = []
        self.form = None
        self.captcha = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag in ("script", "style", "noscript"):
            self.skip += 1
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.in_h1 = True
        if tag == "meta" and a.get("name", "").lower() == "description":
            self.meta = a.get("content", "")[:300]
        if tag == "a":
            href = a.get("href", "")
            if href.lower().startswith("mailto:"):
                self.mails.append(href.split(":", 1)[1].split("?")[0].strip())
        blob = " ".join(a.values()).lower()
        if any(w in blob for w in ("captcha", "recaptcha", "hcaptcha", "turnstile", "g-recaptcha", "cf-turnstile")):
            self.captcha = True
            if self.form is not None:
                self.form["captcha"] = True
        if tag == "form":
            self.form = {"action": a.get("action", ""), "method": (a.get("method") or "get").lower(), "fields": [], "captcha": False}
        elif self.form is not None and tag in ("input", "textarea", "select"):
            self.form["fields"].append({
                "tag": tag,
                "name": a.get("name", ""),
                "type": (a.get("type") or "text").lower(),
                "value": a.get("value", ""),
            })
        if tag == "br":
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self.skip:
            self.skip -= 1
        if tag == "title":
            self.in_title = False
        if tag == "h1":
            self.in_h1 = False
        if tag == "form" and self.form is not None:
            self.forms.append(self.form)
            self.form = None
        if tag in ("p", "div", "li", "h1", "h2", "h3"):
            self.parts.append("\n")

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_title:
            self.title.append(data)
        if self.in_h1:
            self.h1.append(data)
        if data.strip():
            self.parts.append(data)


def visible(p: Page) -> str:
    text = re.sub(r"\s+", " ", " ".join(p.parts))
    return text.strip()


def niche_of(text: str) -> str:
    low = " " + text.lower() + " "
    best, score = "general", 0
    for name, words in NICHES:
        s = sum(low.count(w) for w in words)
        if s > score:
            best, score = name, s
    return best


def article(site: str, niche: str, about: str) -> tuple[str, str]:
    about = re.sub(r"\s+", " ", about).strip()
    if len(about) > 180:
        about = about[:180].rsplit(" ", 1)[0]
    title = f"How to read a telecom operator's own figures, from {site}"
    body = (
        f"{site} publishes {niche} writing. {about}\n\n"
        "A related question, from a different industry, is what a coverage or subscriber number actually tells a reader. "
        "It tells you what a company chooses to say about its own network. That is useful, and it is not an independent audit.\n\n"
        "Roshan says its network covers all 34 provinces and 387 districts, cities and towns, and that it reaches more than 91% of the population. "
        "The company reports about 6 million active subscribers. It states that it has invested more than $700 million in Afghanistan's network. "
        "It runs a network operations center and an ISO-certified call center in Afghanistan. "
        "Services include 4G data and call plans, eSIM, business solutions and the My Roshan app.\n\n"
        f"[Roshan]({SITE}) is based in Kabul, was founded in 2002, and its legal name is Telecom Development Company Afghanistan LLC. "
        "The company states that its sole shareholder is the Aga Khan Fund for Economic Development (AKFED). "
        "It was the first company in Afghanistan certified as a B Corp.\n\n"
        "The sensible use of these figures is as a starting point. Readers who need independently checked data should look for a regulator's report or a study that states its method."
    )
    return title, body


def is_submit_form(form: dict) -> bool:
    if form.get("captcha"):
        return False
    names = " ".join(f["name"].lower() for f in form["fields"])
    types = {f["type"] for f in form["fields"]}
    tags = {f["tag"] for f in form["fields"]}
    if "password" in types or "password" in names:
        return False
    if names.strip() in ("s", "q", "search") or names.strip() == "":
        return False
    has_text = "textarea" in tags or any(w in names for w in ("message", "comment", "content", "article", "body", "pitch", "description"))
    has_contact = any(w in names for w in ("email", "url", "website", "link", "name"))
    return has_text or (has_contact and "textarea" in tags) or (has_contact and any(w in names for w in ("url", "website", "tool", "product")))


def fill(form: dict, title: str, body: str, kind: str) -> dict:
    data = {}
    for f in form["fields"]:
        if not f["name"] or f["type"] in ("submit", "button", "image", "file"):
            continue
        n = f["name"].lower()
        if f["type"] == "hidden":
            data[f["name"]] = f["value"]
        elif "email" in n:
            data[f["name"]] = EMAIL
        elif any(w in n for w in ("url", "website", "link", "site")):
            data[f["name"]] = SITE
        elif "title" in n or "subject" in n or "headline" in n:
            data[f["name"]] = title
        elif any(w in n for w in ("name", "author", "company", "brand", "tool", "product")):
            data[f["name"]] = "Roshan"
        elif f["tag"] == "textarea" or any(w in n for w in ("message", "comment", "content", "article", "body", "pitch", "desc", "bio", "about")):
            data[f["name"]] = body if kind == "guest-post" else (
                "Roshan is Afghanistan's leading telecom provider, covering all 34 provinces, with about 6 million subscribers. https://www.roshan.af/"
            )
        elif f["type"] == "checkbox":
            data[f["name"]] = f["value"] or "on"
        elif f["value"] and f["type"] in ("radio", "hidden"):
            data[f["name"]] = f["value"]
    return data


def fetch(url: str) -> tuple[str, str]:
    try:
        r = requests.get(url, timeout=18, headers=UA, allow_redirects=True)
    except requests.RequestException as exc:
        return "error", type(exc).__name__
    low = (r.text or "")[:4000].lower()
    if r.status_code in (401, 403) or any(w in low for w in ("just a moment", "verify you are human", "cf-browser-verification")):
        return "blocked", f"http {r.status_code}"
    if r.status_code >= 400:
        return "gone", f"http {r.status_code}"
    p = Page()
    try:
        p.feed(r.text or "")
    except Exception:
        return "error", "unreadable page"
    text = visible(p)
    niche = niche_of((p.meta or "") + " " + text[:2500])
    about = ("".join(p.h1) or p.meta or text[:160]).strip()
    title, body = article("", niche, about)  # site name filled by caller
    forms = [f for f in p.forms if is_submit_form(f)]
    captcha_form = any(f.get("captcha") for f in p.forms) or bool(p.captcha and p.forms and not forms)
    info = {
        "status": r.status_code,
        "final": r.url,
        "title": re.sub(r"\s+", " ", "".join(p.title))[:140],
        "niche": niche,
        "about": re.sub(r"\s+", " ", about)[:180],
        "mails": p.mails[:3],
        "forms": forms,
        "captcha": p.captcha,
        "captcha_form": captcha_form,
        "text_ok": any(w in text.lower() for w in ("write for us", "guest post", "submit", "contribut", "pitch")),
    }
    return "ok", info


def one(row: dict) -> dict:
    site, url, kind = row["site"], row["url"], row["kind"]
    state, info = fetch(url)
    base = {"site": site, "url": url, "kind": kind, "niche": "", "read": "", "action": "", "detail": ""}
    if state != "ok":
        base["action"] = state
        base["detail"] = info if isinstance(info, str) else ""
        return base
    base["niche"] = info["niche"]
    base["read"] = info["title"] or info["about"]
    title, body = article(site, info["niche"], info["about"])
    if not info["text_ok"] and not info["forms"]:
        base["action"] = "not a submission page"
        base["detail"] = "page opened; no guest-post or submit wording"
        return base
    if info.get("captcha_form") and not info["forms"]:
        base["action"] = "captcha"
        base["detail"] = "form is behind a captcha; not submitted"
        return base
    post_forms = [f for f in info["forms"] if f["method"] == "post"]
    if post_forms:
        form = post_forms[0]
        data = fill(form, title, body, kind)
        if not data:
            base["action"] = "form not filled"
            base["detail"] = "no fields matched"
            return base
        action = urljoin(info["final"], form["action"] or info["final"])
        try:
            if form["method"] == "post":
                resp = requests.post(action, data=data, timeout=20, headers={**UA, "Referer": info["final"]}, allow_redirects=True)
            else:
                resp = requests.get(action, params=data, timeout=20, headers=UA, allow_redirects=True)
            base["action"] = "submitted"
            base["detail"] = f"form http {resp.status_code}"
        except requests.RequestException as exc:
            base["action"] = "submit failed"
            base["detail"] = type(exc).__name__
        slug = re.sub(r"[^a-z0-9]+", "-", site.lower()).strip("-")[:60]
        path = DRAFTS / f"{slug}.md"
        path.write_text(f"# {title}\n\n{body}\n")
        return base
    if info["captcha"]:
        base["action"] = "captcha"
        base["detail"] = "page shows a captcha; not submitted"
        return base
    if info["mails"]:
        slug = re.sub(r"[^a-z0-9]+", "-", site.lower()).strip("-")[:60]
        path = DRAFTS / f"{slug}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# {title}\n\nTo: {info['mails'][0]}\n\n{body}\n")
        base["action"] = "pitch saved, not sent"
        base["detail"] = "page gives an email address; this machine has no mail account"
        return base
    base["action"] = "no open form"
    base["detail"] = "guidelines are on the page; no form and no email address"
    return base


def main() -> None:
    DRAFTS.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(SRC.open(encoding="utf-8")))
    done = {}
    if OUT.exists():
        for r in csv.DictReader(OUT.open(encoding="utf-8")):
            done[r["url"]] = r
    pending = [r for r in rows if r["url"] not in done]
    results = list(done.values())
    with ThreadPoolExecutor(max_workers=12) as pool:
        futs = {pool.submit(one, r): r["url"] for r in pending}
        finished = 0
        for fut in as_completed(futs):
            results.append(fut.result())
            finished += 1
            if finished % 50 == 0:
                print(f"done {finished}/{len(pending)}", flush=True)
    fields = ["site", "url", "kind", "niche", "read", "action", "detail"]
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for r in sorted(results, key=lambda x: (x["kind"], x["site"].lower())):
            w.writerow({k: r.get(k, "") for k in fields})
    from collections import Counter
    c = Counter(r["action"] for r in results)
    print("total", len(results))
    for k, v in c.most_common():
        print(f"{v:4} {k}")


if __name__ == "__main__":
    main()
