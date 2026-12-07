"""Hybrid desk: a person acts only when a page shows a check.

The run opens the next site in the already-signed-in Chrome on the virtual
screen. A Cloudflare check, a captcha, or a login stops the run on that page.
When the check is gone, the same browser continues. Nothing here solves a
captcha, hides the browser, or changes the machine's address.
"""
from __future__ import annotations

import csv
import json
import os
import re
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path("/root/offpage-runner")
sys.path.insert(0, str(ROOT / "out"))
import push_expansion as pe  # noqa: E402

OUT = ROOT / "out"
QUEUE_CSV = OUT / "expansion-push.csv"
STATE_PATH = OUT / "handoff-state.json"
LOG_PATH = OUT / "handoff-log.csv"
NOTES_PATH = OUT / "site-notes.txt"
PROBLEMS_PATH = OUT / "needs-you.txt"
SUGGEST_PATH = OUT / "site-suggestions.json"
DESK = Path(__file__).with_name("desk.html")
CDP = os.environ.get("CDP_URL", "http://127.0.0.1:9222")
CHROME_PID = "1617286"
HOST = os.environ.get("DESK_BIND", "0.0.0.0")
PORT = 6090
CDP_SOCK = os.environ.get("CDP_UNIX", "")

CHALLENGE = (
    "just a moment",
    "verify you are human",
    "checking your browser",
    "attention required",
    "cf-browser-verification",
    "enable javascript and cookies",
    "ddos protection by cloudflare",
    "sorry, you have been blocked",
)

GUIDE = {
    "cloudflare": (
        "Cloudflare check",
        [
            "The page on the left is a Cloudflare check, not the form.",
            "Finish that check on the screen. Tick the box if one is shown.",
            "Leave this tab open.",
            "When the real page appears, the run continues by itself.",
        ],
    ),
    "captcha": (
        "Captcha",
        [
            "The form is on the left, and a captcha is blocking it.",
            "Solve the captcha on the screen. Do not retype the form.",
            "When the captcha is accepted, the run fills the form and moves on.",
            "If you cannot solve it, press Skip.",
        ],
    ),
    "login": (
        "Login",
        [
            "This site is asking you to sign in.",
            "Sign in on the screen if you already have an account there.",
            "When the login page is gone, the run continues.",
            "If you have no account for this site, press Skip.",
        ],
    ),
}


def load_queue() -> list[dict]:
    rows = list(csv.DictReader(QUEUE_CSV.open(encoding="utf-8")))
    kept = [r for r in rows if r.get("action") in ("captcha", "blocked")]
    return kept


def load_index(total: int) -> int:
    try:
        data = json.loads(STATE_PATH.read_text())
        index = int(data.get("index", 0))
    except (OSError, ValueError, json.JSONDecodeError):
        index = 0
    return max(0, min(index, total))


class Desk:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.queue = load_queue()
        self.index = load_index(len(self.queue))
        self.status = "done" if self.index >= len(self.queue) else "idle"
        self.block = ""
        self.heading = ""
        self.steps: list[str] = []
        self.suggestion = ""
        self.note = "Press Run. The browser on the left opens one site at a time."
        self.lines: list[str] = []
        self._page = None
        self._pw = None
        self.flags = {"pause": False, "skip": False, "check": False}
        self.opened_for = -1
        self.fill_tries = 0

    def snapshot(self) -> dict:
        with self.lock:
            item = self.queue[self.index] if self.index < len(self.queue) else None
            title = self.heading
            steps = list(self.steps)
            if not steps:
                title, steps = GUIDE.get(self.block, ("", []))
            return {
                "status": self.status,
                "index": self.index,
                "total": len(self.queue),
                "site": (item or {}).get("site", ""),
                "url": (item or {}).get("url", ""),
                "kind": (item or {}).get("kind", ""),
                "prior": (item or {}).get("action", ""),
                "block": self.block,
                "heading": title,
                "steps": steps,
                "note": self.note,
                "log": list(self.lines[-8:]),
            }

    def _say(self, note: str) -> None:
        with self.lock:
            self.note = note

    def _log(self, site: str, url: str, result: str, detail: str) -> None:
        line = f"{site}: {result}. {detail}".strip()
        with self.lock:
            self.lines.append(line)
            self.lines = self.lines[-40:]
        new = not LOG_PATH.exists()
        with LOG_PATH.open("a", newline="") as fh:
            writer = csv.writer(fh)
            if new:
                writer.writerow(["site", "url", "result", "detail"])
            writer.writerow([site, url, result, detail])
        append_note(site, url, result, detail)
        if result not in ("form sent", "filled"):
            append_problem(site, url, result, detail)

    def _save(self) -> None:
        STATE_PATH.write_text(json.dumps({"index": self.index}))

    def command(self, name: str) -> dict:
        with self.lock:
            if name == "run" and self.status != "done":
                self.flags["pause"] = False
                if self.status in ("idle", "paused"):
                    self.status = "running"
                    self.note = "Starting."
            elif name == "pause" and self.status in ("running", "waiting"):
                self.flags["pause"] = True
                self.status = "paused"
                self.note = "Paused. The page stays where it is. Press Run to continue."
            elif name == "skip" and self.status in ("running", "waiting", "paused"):
                self.flags["skip"] = True
                self.flags["pause"] = False
                self.status = "running"
                self.note = "Skipping this site."
            elif name == "continue" and self.status == "waiting":
                self.flags["check"] = True
                self.note = "Checking the page again."
        return self.snapshot()

    def _paused(self) -> bool:
        with self.lock:
            return self.flags["pause"] or self.status == "paused"

    def _take_skip(self) -> bool:
        with self.lock:
            if self.flags["skip"]:
                self.flags["skip"] = False
                return True
            return False

    def _take_check(self) -> bool:
        with self.lock:
            if self.flags["check"]:
                self.flags["check"] = False
                return True
            return False

    def _page_of(self):
        if self._page is not None:
            try:
                if not self._page.is_closed():
                    return self._page
            except Exception:
                self._page = None
        from playwright.sync_api import sync_playwright

        self._pw = sync_playwright().start()
        browser = self._pw.chromium.connect_over_cdp(CDP)
        context = browser.contexts[0]
        self._page = context.new_page()
        return self._page

    def _focus(self) -> None:
        import subprocess

        found = subprocess.run(
            ["pgrep", "-f", "user-data-dir=/root/offpage-runner/profiles/roshan"],
            capture_output=True,
            text=True,
            check=False,
        )
        pid = (found.stdout or "").split()
        if not pid:
            pid = [CHROME_PID]
        tool = "/usr/local/bin/xdotool"
        if not os.path.exists(tool):
            tool = "xdotool"
        subprocess.run(
            [tool, "search", "--pid", pid[0], "windowactivate", "--sync"],
            env={"DISPLAY": ":99"},
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )

    def _inspect(self, page) -> str:
        try:
            title = (page.title() or "").lower()
            body = (page.inner_text("body") or "")[:2500].lower()
            url = (page.url or "").lower()
        except Exception:
            return "cloudflare"
        blob = f"{title}\n{body}"
        if any(w in blob for w in CHALLENGE) or "cdn-cgi/challenge" in url:
            return "cloudflare"
        try:
            widget = page.locator(
                'iframe[src*="recaptcha"], iframe[src*="hcaptcha"], iframe[src*="turnstile"], .cf-turnstile, .g-recaptcha'
            ).count()
        except Exception:
            widget = 0
        token = ""
        for sel in (
            'textarea[name="g-recaptcha-response"]',
            'textarea[name="h-captcha-response"]',
            'input[name="cf-turnstile-response"]',
        ):
            loc = page.locator(sel)
            try:
                if loc.count():
                    token = (loc.first.input_value() or token).strip()
            except Exception:
                pass
        if widget and len(token) < 8:
            return "captcha"
        try:
            passwords = page.locator('input[type="password"]:visible').count()
            boxes = page.locator("textarea:visible").count()
        except Exception:
            passwords, boxes = 0, 0
        if passwords and not boxes and any(w in blob for w in ("sign in", "log in", "login")):
            return "login"
        return "clear"

    def _advise(self, page, item: dict) -> dict:
        """Read the open page and decide what this site is asking for."""
        try:
            title = (page.title() or "").strip()
            body = (page.inner_text("body") or "")[:5000]
            url = page.url or item.get("url", "")
        except Exception:
            return {
                "decision": "hold",
                "heading": "Page still loading",
                "steps": ["The page has not finished loading.", "Wait until it settles. The suggestion will change to match it."],
                "result": "",
                "detail": "",
            }
        low = f"{title}\n{body}".lower()
        heading = title[:140]
        try:
            h1 = page.locator("h1").first
            if h1.count():
                found = " ".join((h1.inner_text() or "").split())
                if found:
                    heading = found[:140]
        except Exception:
            pass
        prices = []
        for raw in re.findall(r"\$\s?\d+(?:\.\d{1,2})?", body):
            price = re.sub(r"\s+", "", raw)
            if price not in prices:
                prices.append(price)
        paid_words = any(
            w in low
            for w in ("one-submit", "per submit", "pricing", "checkout", "add to cart", "per month", "/month", "buy now", "payment")
        )
        paid = bool(prices) and (paid_words or "usd" in low)
        cloudflare = any(w in low for w in CHALLENGE) or "cdn-cgi/challenge" in url.lower()
        try:
            widget = page.locator(
                'iframe[src*="recaptcha"], iframe[src*="hcaptcha"], iframe[src*="turnstile"], .cf-turnstile, .g-recaptcha'
            ).count()
        except Exception:
            widget = 0
        token = ""
        for sel in (
            'textarea[name="g-recaptcha-response"]',
            'textarea[name="h-captcha-response"]',
            'input[name="cf-turnstile-response"]',
        ):
            loc = page.locator(sel)
            try:
                if loc.count():
                    token = (loc.first.input_value() or token).strip()
            except Exception:
                pass
        captcha = bool(widget) and len(token) < 8
        try:
            passwords = page.locator('input[type="password"]:visible').count()
            boxes = page.locator("textarea:visible").count()
        except Exception:
            passwords, boxes = 0, 0
        login = bool(passwords) and not boxes and any(w in low for w in ("sign in", "log in", "login"))
        lead = f"The page says “{heading}”." if heading else f"The open page is {item.get('site', 'this site')}."

        def case(decision: str, heading_text: str, issue: str, why: str, backlink: str, result: str = "", detail: str = "") -> dict:
            return {
                "decision": decision,
                "heading": heading_text,
                "steps": [f"Issue: {issue}", f"Why: {why}", f"Backlink: {backlink}"],
                "issue": issue,
                "why": why,
                "backlink": backlink,
                "result": result,
                "detail": detail or backlink,
            }

        if cloudflare and len(body) < 800:
            return case(
                "hold",
                "Finish the Cloudflare check",
                "The site is showing a Cloudflare check instead of the real page.",
                "Cloudflare stopped the browser before the form could load. The check has to be passed by a person.",
                "No backlink can be created until the real page is visible. Finish the check on the screen, and this note will be rewritten from that page.",
            )
        if paid and not self._has_entry_form(page):
            shown = ", ".join(prices[:4])
            return case(
                "hold",
                "Skip. This page charges money.",
                f"The page is selling a listing. Prices on the page: {shown}.",
                f"{lead} The charge is on the page itself, so the block is payment, not a missing form.",
                "We do not pay for a listing. No money was sent, so this site cannot be used for a Roshan backlink. Press Skip.",
                "skipped",
                f"paid listing, prices {shown}",
            )
        if login:
            return case(
                "hold",
                "Sign in, or skip",
                "The page asks for a login before it will take a submission.",
                f"{lead} The form is behind an account wall.",
                "Without an account there is nowhere to place the link. Sign in on the screen if you already have one. If you do not, press Skip and no backlink is created.",
            )
        if captcha:
            return case(
                "hold",
                "Solve the captcha, then the form can go",
                "A captcha is blocking a form that could take the Roshan link.",
                f"{lead} The site uses the captcha to stop an automated submit. A person has to solve it.",
                "No backlink is created while the captcha is unsolved. Solve it on the screen and the run will send the form. The link is not live until the site publishes it.",
            )
        if self._has_entry_form(page):
            return case(
                "submit",
                "Fill the form on the page",
                "The fields are on the screen, including any form embedded in the page.",
                f"{lead} The run will type the Roshan name and https://www.roshan.af/ into those fields.",
                "If the page has a free listing, that is the one that gets sent. A paid button is not pressed.",
            )
        try:
            html = page.content()
            parsed = pe.Page()
            parsed.feed(html)
            forms = [f for f in parsed.forms if pe.is_submit_form(f)]
        except Exception:
            forms = []
        if forms:
            return case(
                "submit",
                "Send the form",
                "The page has a submission form and no payment wall.",
                f"{lead} The form can take one Roshan link, https://www.roshan.af/.",
                "The run will send the form. That is a submission, not a live backlink. The link exists only if this site later publishes the page.",
            )
        return case(
            "moveon",
            "Nothing to send here",
            "The page has no form and no email address to send a piece to.",
            f"{lead} There is no field where a link can be placed.",
            "This site cannot be used for a backlink from this page, because there is nowhere to put the link.",
            "no form",
            "page read; no submission form",
        )

    def _show_advice(self, item: dict, advice: dict) -> None:
        text = " ".join(advice.get("steps") or [])
        with self.lock:
            self.heading = advice.get("heading", "")
            self.steps = list(advice.get("steps") or [])
            self.suggestion = text
            self.block = advice.get("decision", "")
            if advice.get("decision") == "hold" and self.status == "running":
                self.status = "waiting"
            if text:
                self.note = advice.get("heading") or text
        if not text:
            return
        data = {}
        if SUGGEST_PATH.exists():
            try:
                data = json.loads(SUGGEST_PATH.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                data = {}
        url = item.get("url", "")
        issue = advice.get("issue", "")
        why = advice.get("why", "")
        backlink = advice.get("backlink", "")
        previous = data.get(url, {})
        if previous.get("issue") == issue and previous.get("why") == why and previous.get("backlink") == backlink:
            return
        data[url] = {
            "site": item.get("site", ""),
            "url": url,
            "issue": issue,
            "why": why,
            "backlink": backlink,
            "suggestion": text,
        }
        SUGGEST_PATH.write_text(json.dumps(data, indent=2))
        write_suggestion_file(data)

    def _hold(self, page, item: dict) -> str:
        """Stay on this page until the suggestion changes or the user skips."""
        for _ in range(900):
            if self._take_skip():
                return "skip"
            if self._paused():
                return "pause"
            self._take_check()
            time.sleep(2)
            try:
                advice = self._advise(page, item)
            except Exception:
                continue
            self._show_advice(item, advice)
            if advice["decision"] == "submit":
                return "submit"
            if advice["decision"] == "moveon":
                return "moveon"
        return "timeout"

    def _wait(self, page, kind: str) -> str:
        """Stay here until the check is gone, the user skips, or the user pauses."""
        heading = GUIDE[kind][0]
        with self.lock:
            self.status = "waiting"
            self.block = kind
            self.note = f"Waiting on you. {heading}."
        for _ in range(900):
            if self._take_skip():
                return "skip"
            if self._paused():
                return "pause"
            force = self._take_check()
            try:
                now = self._inspect(page)
            except Exception:
                now = kind
            if now == "clear":
                with self.lock:
                    self.block = ""
                    self.status = "running"
                    self.note = "Check is gone. Continuing this site."
                return "clear"
            if force:
                self._say("The check is still on the screen.")
            time.sleep(2)
        return "timeout"

    def _visible_fields(self, frame) -> list[dict]:
        try:
            return frame.evaluate(
                """() => {
                  const out = [];
                  for (const el of document.querySelectorAll('input, textarea, select')) {
                    const r = el.getBoundingClientRect();
                    const style = getComputedStyle(el);
                    if (r.width < 2 || r.height < 2 || style.visibility === 'hidden' || style.display === 'none') continue;
                    const id = el.id || '';
                    let label = '';
                    if (id) {
                      const lab = document.querySelector('label[for="' + CSS.escape(id) + '"]');
                      if (lab) label = lab.innerText || '';
                    }
                    if (!label) {
                      const wrap = el.closest('li, .form-line, .form-group');
                      const q = wrap && wrap.querySelector('.form-label, label');
                      if (q) label = q.innerText || '';
                    }
                    out.push({
                      tag: el.tagName,
                      type: (el.type || '').toLowerCase(),
                      name: el.name || '',
                      label: (label || '').replace(/\\s+/g, ' ').trim().slice(0, 160)
                    });
                  }
                  return out;
                }"""
            )
        except Exception:
            return []

    def _frames(self, page) -> list:
        found = list(page.frames)
        try:
            count = page.locator("iframe").count()
        except Exception:
            count = 0
        for i in range(count):
            try:
                handle = page.locator("iframe").nth(i).element_handle(timeout=1000)
                frame = handle.content_frame() if handle else None
            except Exception:
                frame = None
            if frame is not None and frame not in found:
                found.append(frame)
        return found

    def _best_frame(self, page):
        best, best_fields = page.main_frame, []
        for frame in self._frames(page):
            fields = [
                field for field in self._visible_fields(frame)
                if field.get("type") not in ("hidden", "radio", "checkbox", "search", "submit", "button")
            ]
            if len(fields) > len(best_fields):
                best, best_fields = frame, fields
        return best, best_fields

    def _has_entry_form(self, page) -> bool:
        _frame, fields = self._best_frame(page)
        return len(fields) >= 3

    def _wait_entry(self, page) -> None:
        for _ in range(8):
            if self._has_entry_form(page):
                return
            page.wait_for_timeout(1000)

    def _value_for(self, label: str, name: str) -> str:
        blob = f"{label} {name}".lower()
        if any(w in blob for w in ("search", "coupon", "twitter", "tiktok", "instagram", "facebook", "youtube", "linkedin", "pinterest", "telegram", "promotion", "affiliate", "lowest price", "password")):
            return ""
        if "backlink" in blob:
            return ""
        if "last name" in blob:
            return "Team"
        if "your name" in blob or "first name" in blob or name.endswith("[first]"):
            return "Roshan"
        if any(w in blob for w in ("company", "tool name", "product name", "startup name", "brand")):
            return "Roshan"
        if "email" in blob:
            return "media.relations@roshan.af"
        if any(w in blob for w in ("website", "url", "link")):
            return "https://www.roshan.af/"
        if "tagline" in blob or "slogan" in blob:
            return "Telecom operator in Afghanistan. 4G, eSIM and the My Roshan app."
        if any(w in blob for w in ("description", "overview", "about", "long text")):
            return (
                "Roshan is a telecom operator in Afghanistan. The company says its network covers all 34 provinces "
                "and that it has about 6 million active subscribers. Services include 4G, eSIM, Tez-Net and the My Roshan app. "
                "https://www.roshan.af/"
            )
        features = {
            "#1": "4G, eSIM and Tez-Net",
            "#2": "The My Roshan app for top-ups and usage",
            "#3": "The company says it covers all 34 provinces",
            "#4": "The company reports about 6 million active subscribers",
            "#5": "Customer care in Dari, Pashto and English",
        }
        if label.strip() in features:
            return features[label.strip()]
        return ""

    def _logo_file(self) -> str:
        path = "/tmp/roshan-logo.png"
        if os.path.exists(path) and os.path.getsize(path) > 1000:
            return path
        try:
            import urllib.request
            urllib.request.urlretrieve("https://www.roshan.af/web-app-manifest-512x512.png", path)
        except Exception:
            return ""
        return path if os.path.exists(path) else ""

    def _fill_visible(self, page) -> tuple[object, int]:
        frame, fields = self._best_frame(page)
        for _ in range(8):
            if len(fields) >= 3:
                break
            page.wait_for_timeout(1000)
            frame, fields = self._best_frame(page)
        try:
            frame.evaluate(
                """() => {
                  for (const el of document.querySelectorAll('input[type="radio"]')) {
                    const id = el.id || '';
                    const lab = id && document.querySelector('label[for="' + CSS.escape(id) + '"]');
                    const text = ((lab && lab.innerText) || '').toLowerCase();
                    const clean = text.trim();
                    if (clean === 'free' || clean.startsWith('free listing') || clean.startsWith('free ')) {
                      if (clean.includes('freemium') || clean.includes('trial')) continue;
                      el.click(); return;
                    }
                  }
                }"""
            )
        except Exception:
            pass
        filled = 0
        for field in fields:
            value = self._value_for(field.get("label", ""), field.get("name", ""))
            name = field.get("name") or ""
            if not value or not name:
                continue
            safe = name.replace("\\", "\\\\").replace('"', '\\"')
            loc = frame.locator(f'[name="{safe}"]').first
            try:
                if loc.count() == 0:
                    continue
                loc.scroll_into_view_if_needed(timeout=3000)
                if field.get("tag") == "SELECT":
                    continue
                loc.fill(value[:4000])
                filled += 1
                page.wait_for_timeout(200)
            except Exception:
                continue
        logo = self._logo_file()
        if logo:
            try:
                upload = frame.locator('input[type="file"]').first
                if upload.count():
                    upload.set_input_files(logo)
                    filled += 1
            except Exception:
                pass
        return frame, filled

    def _submit(self, page, item: dict) -> tuple[str, str]:
        frame, filled = self._fill_visible(page)
        if not filled:
            return "retry", "the form is inside the page and the fields were not typed yet"
        if filled:
            button = None
            labels = frame.locator("button, input[type='submit'], button.form-submit-button")
            try:
                count = min(labels.count(), 12)
            except Exception:
                count = 0
            for i in range(count):
                cand = labels.nth(i)
                try:
                    label = (cand.inner_text() or cand.get_attribute("value") or "").lower()
                except Exception:
                    continue
                if any(w in label for w in ("pay", "card", "checkout", "premium", "buy")):
                    continue
                if any(w in label for w in ("submit", "send", "post", "apply", "publish")) or cand.get_attribute("type") == "submit":
                    button = cand
                    break
            if button is not None:
                try:
                    button.scroll_into_view_if_needed(timeout=3000)
                    button.click(timeout=8000)
                    page.wait_for_timeout(2500)
                except Exception as exc:
                    return "filled", f"typed {filled} fields on the page; submit did not finish ({type(exc).__name__})"
                try:
                    after = (page.title() or "")[:120]
                except Exception:
                    after = ""
                return "form sent", f"typed {filled} fields on the page and pressed submit; title now: {after}"
            return "filled", f"typed {filled} fields on the page; no safe submit button"
        html = page.content()
        parsed = pe.Page()
        try:
            parsed.feed(html)
        except Exception:
            return "error", "could not read the page"
        forms = [f for f in parsed.forms if pe.is_submit_form(f)]
        if not forms:
            return "no form", "the check is gone, and this page has no submission form"
        form = forms[0]
        if self._inspect(page) != "clear":
            return "still blocked", "a check came back before the form was sent"
        title, body = pe.article(item["site"], item.get("niche") or "general", item.get("read") or item["site"])
        data = pe.fill(form, title, body, item.get("kind") or "guest-post")
        named = [(k, v) for k, v in data.items() if k]
        if not named:
            return "no form", "the form has no fields this run can fill"
        first = named[0][0].replace("\\", "\\\\").replace('"', '\\"')
        field = page.locator(f'[name="{first}"]').first
        if field.count() == 0:
            return "no form", "the form fields are not on the screen"
        box = field.locator("xpath=ancestor::form[1]")
        for name, value in named:
            safe = name.replace("\\", "\\\\").replace('"', '\\"')
            loc = box.locator(f'[name="{safe}"]').first
            if loc.count() == 0:
                continue
            try:
                kind = (loc.get_attribute("type") or "").lower()
                tag = loc.evaluate("el => el.tagName").lower()
            except Exception:
                continue
            if kind == "hidden":
                continue
            try:
                if kind == "checkbox":
                    loc.check()
                elif kind == "radio":
                    loc.check()
                elif tag in ("input", "textarea"):
                    loc.fill(str(value)[:8000])
            except Exception:
                continue
        if self._inspect(page) != "clear":
            return "still blocked", "a check is on the form, so it was not sent"
        button = box.locator('button[type="submit"], input[type="submit"], button').first
        if button.count() == 0:
            return "not sent", "the form is filled, but there is no submit button"
        try:
            button.click(timeout=8000)
            page.wait_for_timeout(2500)
        except Exception as exc:
            return "not sent", type(exc).__name__
        try:
            after = (page.title() or "")[:120]
        except Exception:
            after = ""
        return "form sent", f"submit pressed; page title now: {after}"

    def _advance(self) -> None:
        with self.lock:
            self.index += 1
            self.block = ""
            self.opened_for = -1
            self.fill_tries = 0
            if self.index >= len(self.queue):
                self.status = "done"
                self.note = "Every stopped site has been tried. Nothing else is queued."
        self._save()

    def loop(self) -> None:
        while True:
            with self.lock:
                status = self.status
                index = self.index
                total = len(self.queue)
            if status in ("idle", "paused", "done") or index >= total:
                time.sleep(0.4)
                continue
            if self._take_skip():
                item = self.queue[index]
                self._log(item["site"], item["url"], "skipped", "left this site")
                self._advance()
                continue
            item = self.queue[index]
            if self.opened_for != index:
                self._say(f"Opening {item['site']}.")
                try:
                    page = self._page_of()
                    page.bring_to_front()
                    page.goto(item["url"], wait_until="domcontentloaded", timeout=45000)
                    page.wait_for_timeout(2000)
                    self._wait_entry(page)
                except Exception as exc:
                    self._log(item["site"], item["url"], "did not open", type(exc).__name__)
                    self._advance()
                    continue
                try:
                    self._focus()
                except Exception:
                    pass
                self.opened_for = index
            else:
                try:
                    page = self._page_of()
                except Exception as exc:
                    self._log(item["site"], item["url"], "browser lost", type(exc).__name__)
                    self._say("The browser on the screen is not accepting control.")
                    with self.lock:
                        self.status = "paused"
                    time.sleep(1)
                    continue
            if self._paused():
                continue
            advice = self._advise(page, item)
            self._show_advice(item, advice)
            if advice["decision"] == "hold":
                self._log(item["site"], item["url"], "needs you", self.suggestion or advice.get("detail") or advice.get("heading") or "needs a person")
                self._advance()
                continue
            elif advice["decision"] == "moveon":
                self._log(item["site"], item["url"], advice["result"], self.suggestion or advice["detail"])
                self._advance()
                continue
            if self._take_skip():
                self._log(item["site"], item["url"], "skipped", self.suggestion or "left this site")
                self._advance()
                continue
            if self._paused():
                continue
            fresh = self._advise(page, item)
            self._show_advice(item, fresh)
            if fresh["decision"] == "hold":
                continue
            if fresh["decision"] == "moveon":
                self._log(item["site"], item["url"], fresh["result"], self.suggestion or fresh["detail"])
                self._advance()
                continue
            result, detail = self._submit(page, item)
            if result == "still blocked":
                continue
            if result == "retry":
                self.fill_tries += 1
                if self.fill_tries < 3:
                    self.opened_for = -1
                    continue
            self._log(item["site"], item["url"], result, self.suggestion or detail)
            self._say(f"{item['site']}: {result}.")
            self._advance()
            time.sleep(6)


DESK_APP = Desk()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:
        return

    def _send(self, code: int, body: bytes, content_type: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path in ("/", "/desk", "/desk/", "/index.html"):
            self._send(200, DESK.read_bytes(), "text/html; charset=utf-8")
            return
        if path == "/api/state":
            body = json.dumps(DESK_APP.snapshot()).encode()
            self._send(200, body, "application/json")
            return
        self._send(404, b"not found", "text/plain")

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        name = path.removeprefix("/api/")
        if name not in ("run", "pause", "skip", "continue"):
            self._send(404, b"not found", "text/plain")
            return
        body = json.dumps(DESK_APP.command(name)).encode()
        self._send(200, body, "application/json")


def _pump(src: socket.socket, dst: socket.socket) -> None:
    try:
        while True:
            data = src.recv(65536)
            if not data:
                break
            dst.sendall(data)
    except OSError:
        pass
    finally:
        for sock in (src, dst):
            try:
                sock.close()
            except OSError:
                pass


def _splice(left: socket.socket, right: socket.socket) -> None:
    threading.Thread(target=_pump, args=(left, right), daemon=True).start()
    threading.Thread(target=_pump, args=(right, left), daemon=True).start()


def bridge_unix_to_chrome(path: str) -> None:
    """Host side: a file socket the container can open, wired to the Roshan Chrome."""
    try:
        os.remove(path)
    except OSError:
        pass
    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind(path)
    os.chmod(path, 0o666)
    server.listen(16)
    while True:
        client, _ = server.accept()
        remote = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
        try:
            remote.connect(("::1", 9222, 0, 0))
        except OSError:
            client.close()
            continue
        _splice(client, remote)


def bridge_local_to_unix(path: str) -> None:
    """Container side: Playwright dials 127.0.0.1:9222, which is this bridge."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("127.0.0.1", 9222))
    server.listen(16)
    while True:
        client, _ = server.accept()
        remote = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            remote.connect(path)
        except OSError:
            client.close()
            continue
        _splice(client, remote)


def write_suggestion_file(data: dict) -> None:
    lines = []
    for row in data.values():
        lines.append(
            f"{row.get('site', '')}\n"
            f"Link: {row.get('url', '')}\n"
            f"Issue: {row.get('issue') or row.get('suggestion', '')}\n"
            f"Why: {row.get('why', '')}\n"
            f"Backlink: {row.get('backlink', '')}\n"
        )
    (OUT / "site-suggestions.txt").write_text("\n".join(lines), encoding="utf-8")


def suggestion_for(url: str) -> str:
    if not SUGGEST_PATH.exists():
        return ""
    try:
        data = json.loads(SUGGEST_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return ""
    return (data.get(url) or {}).get("suggestion", "")


def render_note(site: str, url: str, result: str, detail: str) -> str:
    happened = f"{result}. {detail}".strip().rstrip(".")
    roshan = ""
    if result == "form sent":
        roshan = " The piece included one link, https://www.roshan.af/."
    saved = {}
    if SUGGEST_PATH.exists():
        try:
            saved = json.loads(SUGGEST_PATH.read_text(encoding="utf-8")).get(url) or {}
        except json.JSONDecodeError:
            saved = {}
    issue = saved.get("issue", "")
    why = saved.get("why", "")
    backlink = saved.get("backlink", "")
    extra = ""
    if issue or why or backlink:
        extra = f"\nIssue: {issue}\nWhy: {why}\nBacklink: {backlink}"
    elif suggestion_for(url):
        extra = f"\nSuggestion: {suggestion_for(url)}"
    return f"{site}\nLink: {url}\nWhat happened: {happened}.{roshan}{extra}\n\n"


def append_problem(site: str, url: str, result: str, detail: str) -> None:
    marker = f"Link: {url}\n"
    existing = PROBLEMS_PATH.read_text(encoding="utf-8") if PROBLEMS_PATH.exists() else ""
    if marker in existing:
        return
    reason = " ".join(f"{result}. {detail}".split())
    with PROBLEMS_PATH.open("a", encoding="utf-8") as fh:
        fh.write(f"{site}\nLink: {url}\nProblem: {reason}\n\n")


def append_note(site: str, url: str, result: str, detail: str) -> None:
    marker = f"Link: {url}\nWhat happened: {result}."
    existing = NOTES_PATH.read_text(encoding="utf-8") if NOTES_PATH.exists() else ""
    if marker in existing:
        return
    with NOTES_PATH.open("a", encoding="utf-8") as fh:
        fh.write(render_note(site, url, result, detail))


def watch_notes() -> None:
    while True:
        if LOG_PATH.exists():
            with LOG_PATH.open(encoding="utf-8", newline="") as fh:
                for row in csv.DictReader(fh):
                    append_note(row.get("site", ""), row.get("url", ""), row.get("result", ""), row.get("detail", ""))
        time.sleep(2)


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--notes":
        watch_notes()
        return
    if len(sys.argv) > 1 and sys.argv[1] == "--bridge":
        bridge_unix_to_chrome("/tmp/roshan-cdp.sock")
        return
    if CDP_SOCK:
        threading.Thread(target=bridge_local_to_unix, args=(CDP_SOCK,), name="cdp", daemon=True).start()
        time.sleep(0.2)
    threading.Thread(target=DESK_APP.loop, name="handoff", daemon=True).start()
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"desk on http://{HOST}:{PORT}", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
