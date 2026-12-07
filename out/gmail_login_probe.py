"""Sign into the Roshan Gmail in Chrome. Prints only the page state, never the password."""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

task = Path("/root/offpage-runner/out/signup/roshan/hex-pm-20261119-042028/task.txt").read_text()
pw = re.search(r"GOOGLE ACCOUNT PASSWORD for \S+: (\S+)", task).group(1)
user = "r.osha.n.187323@gmail.com"
out = Path("/root/offpage-runner/out/gmail-login.png")

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False, args=["--no-sandbox", "--disable-dev-shm-usage"])
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.goto("https://accounts.google.com/signin/v2/identifier?service=mail", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3000)
    page.screenshot(path=str(out))
    print("START_URL", page.url.split("?")[0])
    print("START_TITLE", page.title())
    print("START_TEXT", re.sub(r"\s+", " ", page.inner_text("body"))[:400])
    email = page.get_by_role("textbox", name="Email or phone")
    email.wait_for(timeout=20000)
    email.fill(user)
    page.get_by_role("button", name="Next").click()
    page.wait_for_timeout(3000)
    pwd = page.locator("input[type=password]")
    try:
        pwd.wait_for(timeout=15000)
    except Exception:
        page.screenshot(path=str(out))
        print("NO_PASSWORD_FIELD")
        print(page.title())
        print(re.sub(r"\s+", " ", page.inner_text("body"))[:400])
        browser.close()
        raise SystemExit(0)
    pwd.fill(pw)
    page.locator("#passwordNext").click()
    page.wait_for_timeout(6000)
    page.screenshot(path=str(out))
    text = re.sub(r"\s+", " ", page.inner_text("body"))[:500]
    print("URL", page.url.split("?")[0])
    print("TITLE", page.title())
    print("TEXT", text)
    browser.close()
