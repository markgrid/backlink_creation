"""Step 2, first cut: sign up on a platform with the client's Google account and set up the brand profile.

The page driver is browser-use (pinned in requirements.txt). Default: local Google Chrome in a persistent
per-client profile (profiles/<client>/). With OFFPAGE_BROWSER=brightdata: Bright Data Scraping Browser over CDP.
The model comes from OpenRouter (OPENROUTER_MODEL_DRIVER). No Browser Use cloud, key or telemetry.

Rules enforced in the task and checked after the run:
  - finish the account, profile, and website link, including every step the site shows
  - no credit cards or paid plans; use a phone number only when the site offers no other path
  - only the platform's own domain plus Google sign-in pages
"""
from __future__ import annotations

import asyncio
import datetime as dt
import json
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field

from common.env import env, need
from common.llm import BASE_URL, model
from common.sources import ROOT

PROFILES = ROOT / "profiles"
EVIDENCE = ROOT / "out" / "evidence"
RUNS = ROOT / "out" / "signup"
CHROME = "/usr/bin/google-chrome"


class SignupResult(BaseModel):
    status: Literal["done", "blocked_challenge", "blocked_phone", "blocked_paid", "blocked_other", "failed"]
    profile_url: str | None = Field(None, description="public URL of the brand profile/page, if one exists")
    username: str | None = Field(None, description="the username/handle that was chosen")
    link_added: bool = Field(False, description="the client's website link is on the public profile")
    reason: str = Field("", description="what happened, in one or two sentences; for blocked/failed say exactly why")


def platform(pid: str) -> dict:
    import os
    path = Path(os.environ["OFFPAGE_CATALOG"]) if os.environ.get("OFFPAGE_CATALOG") else ROOT / "catalog" / "platforms.yaml"
    cat = yaml.safe_load(path.read_text())
    if pid not in cat:
        raise SystemExit(f"{pid} is not in {path}")
    return cat[pid]


# What to make on each kind of site (the workbook's `capability`). Kept short; the model adapts to the page.
GOALS = {
    "profile_link_only": "Set up the brand profile (name, bio, logo, website link). Nothing else.",
    "can_build_page": "Create ONE small public page/site about Roshan (title, 2-4 short paragraphs from the facts, the logo, "
                      "one link to the website). Publish it on the free subdomain.",
    "can_post_article": "Publish ONE short article about Roshan (300-500 words) from the facts and the article template, "
                        "with one link to the website. Title from the title pattern.",
    "document_upload": "Publish ONE public document about Roshan. Upload the ready-made overview file from FILES: overview_pdf "
                       "(use overview_pptx on slide/presentation sites, overview_docx only if the site takes Word but not PDF). "
                       "Title: \"Roshan: Company Overview\". Description: the short bio plus one link to the website. Make it "
                       "public. If the site can only build items in its own editor, make one simple item from the facts instead.",
    "bookmark_link": "Create ONE public board/collection named Roshan with a bookmark/card linking to the website and the short bio.",
    "listing_form": "Create the company/brand listing with the listing details below and the website link.",
    "media_upload": "Upload the logo or cover banner as ONE public item with a title, the short bio and the website link in the description.",
}


def pick_anchor(pack: dict, pid: str) -> str:
    """Stable per platform: the same site always gets the same anchor; across sites the weights in the pack hold."""
    import hashlib
    anchors = pack["brand"].get("anchors") or [{"text": pack["brand"]["anchor_text"], "weight": 1}]
    total = sum(a["weight"] for a in anchors)
    x = int(hashlib.sha256(f"{pack['client']}:{pid}".encode()).hexdigest(), 16) % total
    for a in anchors:
        if x < a["weight"]:
            return a["text"]
        x -= a["weight"]
    return anchors[0]["text"]


def unique_copy_for_platform(pack: dict, pid: str, anchor: str) -> str:
    """Per-platform distinct title + angle so blog/profile text is not copy-pasted across sites."""
    import hashlib
    import re
    b = pack["brand"]
    h = int(hashlib.sha256(f"unique:{pack.get('client')}:{pid}".encode()).hexdigest(), 16)
    label = re.sub(r"[-_]+", " ", pid).strip().title() or pid
    titles = [
        f"How {b['name']} keeps Afghanistan connected",
        f"{b['name']}: Afghanistan's total communications provider",
        f"Inside {b['name']} — mobile coverage that reaches communities",
        f"Why businesses choose {b['name']} for connectivity",
        f"{b['name']} company overview for partners and customers",
        f"Building digital access across Afghanistan with {b['name']}",
        f"{b['name']} — telecom that supports everyday life",
        f"From Kabul outward: the story of {b['name']}",
        f"{b['name']} network coverage and customer focus",
        f"Meet {b['name']}: connecting people, homes and businesses",
        f"A practical look at {b['name']} for new customers",
        f"{b['name']} at a glance: services people actually use",
        f"What {b['name']} offers households and local firms",
        f"{b['name']} — staying in touch across Afghanistan",
        f"An introduction to {b['name']} and its official website",
        f"{b['name']} communications: a short company profile",
        f"Learning about {b['name']} before you sign up for service",
        f"{b['name']} in plain language: who they are and what they do",
        f"Coverage, customers, and {b['name']}'s role in daily life",
        f"Getting to know {b['name']} as Afghanistan's telecom brand",
    ]
    angles = [
        "Focus on network coverage and how people stay connected day to day.",
        "Focus on the company as a long-standing Afghan telecom brand and what it offers customers.",
        "Focus on reliability for families and small businesses that need mobile and data service.",
        "Focus on the brand's role in national connectivity without inventing awards or rankings.",
        "Focus on a short company introduction suitable for a directory or profile bio.",
        "Focus on a partner-facing blurb: who Roshan is and where to learn more online.",
        "Focus on community impact of connectivity in plain language (no invented statistics).",
        "Focus on a news-style brief: who the company is, what it does, and the official website.",
        "Focus on mobile data and voice as everyday tools, without inventing product names.",
        "Focus on a visitor-facing explainer: where to go next (official website) after reading.",
        "Focus on trust and continuity of service for people who need to stay reachable.",
        "Focus on a listing-style summary: name, what the company does, official link.",
    ]
    openings = [
        f"{b['name']} is Afghanistan's leading total communications provider.",
        f"Across Afghanistan, {b['name']} provides mobile and communications services people rely on.",
        f"{b['name']} ({b.get('legal_name', b['name'])}) helps keep people and businesses connected.",
        f"If you need a clear introduction to {b['name']}, start with the official site and this short overview.",
        f"People looking for Afghan telecom options often start by learning who {b['name']} is.",
        f"This short note introduces {b['name']} and points readers to the official website for details.",
        f"For anyone researching Afghan mobile and data providers, {b['name']} is a core name to know.",
        f"{b['name']} serves customers who need dependable ways to call, message, and get online.",
    ]
    title = titles[h % len(titles)]
    # Force title uniqueness even when hash buckets collide across a large batch.
    if (h // 3) % 2 == 0:
        title = f"{title} ({label})"
    else:
        title = f"{label}: {title}"
    angle = angles[(h // 7) % len(angles)]
    opening = openings[(h // 13) % len(openings)]
    fingerprint = f"ros-{pid}-{h % 9973:04d}"
    return f"""
UNIQUE COPY FOR THIS SITE ONLY (platform id: {pid}):
- Suggested title / headline: {title}
- Angle for this page: {angle}
- Opening line you may adapt: {opening}
- Website link text/anchor must be: "{anchor}" → {b['target_url']}
- Write bio/article/listing text FRESH for this site. Do NOT reuse identical paragraphs you would use on another site.
- Keep facts only from BRAND DETAILS below. Vary sentence order, length, and wording so each platform gets distinct copy.
- If the site only needs a short bio, write 2–4 unique sentences. If it needs an article, write 3–5 short unique paragraphs.
- Do not paste the same body text used on any other platform. This page's copy fingerprint is {fingerprint} — make wording unique to it.
"""


def site_info(pid: str) -> dict:
    """capability, backlink type, and signup route for a platform, from the latest probe."""
    import csv
    f = ROOT / "out" / "probe" / "latest" / "results.csv"
    for r in csv.DictReader(f.open()):
        if r["platform_id"] == pid:
            return {
                "capability": r.get("capability") or "profile_link_only",
                "type": r.get("backlink_type") or "",
                "route": r.get("route") or "",
            }
    try:
        plat = platform(pid)
    except SystemExit:
        plat = {}
    if plat.get("capability"):
        return {
            "capability": plat["capability"],
            "type": plat.get("backlink_type") or "",
            "route": plat.get("route") or "",
        }
    return {"capability": "profile_link_only", "type": "", "route": ""}


def google_password() -> str:
    """Password for the client's Google account. Lives in the vault, not in git."""
    f = ROOT / "vault" / "roshan-google.password"
    return f.read_text().strip() if f.exists() else ""


def login_step(route: str, gmail: str) -> str:
    """Tell the robot which account path this site actually offers. It still adapts to the page."""
    gmail_confirm = (
        f"If the site emails a code or a confirmation link, open https://mail.google.com in another tab "
        f"(already signed in as {gmail}), open that message, and finish the confirmation."
    )
    if route == "google_account":
        return (
            f"1. This product belongs to the Google account {gmail}. This browser is already signed in. "
            f"Do not create a new Google account. Open the product and publish the item on the free plan."
        )
    if route in ("sso_google", "api_ready"):
        return (
            f"1. Open the signup URL. Prefer \"Continue with Google\" using {gmail}. "
            f"If that button is not there, fill the email form with {gmail}. {gmail_confirm} "
            f"Complete every step the site shows, then continue until the account exists."
        )
    if route == "sso_other":
        return (
            f"1. Open the signup URL. Use Google ({gmail}) if a Google button is on the page. "
            f"If not, use the email form with {gmail}. {gmail_confirm} "
            f"If the only buttons are GitHub, Microsoft, Apple, Facebook or LinkedIn, open \"more options\" "
            f"or \"sign up with email\" once. If there is still no way to finish with {gmail}, "
            f"status blocked_other and name the buttons the page showed."
        )
    if route in ("phone_only", "paid_only", "apple_account"):
        return (
            f"1. Open the signup URL and look for an email or Google path using {gmail}. "
            f"If the only path is a phone number, a paid plan, or an Apple ID, stop with blocked_phone, "
            f"blocked_paid, or blocked_other and say what the page showed."
        )
    return (
        f"1. Open the signup URL. Use Google sign-in if it is offered ({gmail}). "
        f"Otherwise fill the form with email {gmail} and the display name from the brand details. "
        f"{gmail_confirm} Complete every step the site shows. "
        f"If the site does not load, or the only path is a phone number or a paid plan, stop with "
        f"failed, blocked_phone, or blocked_paid and say what the page showed."
    )


def task_text(pack: dict, pid: str, plat: dict, files: dict[str, str], only: str | None = None) -> str:
    b = pack["brand"]
    g = pack.get("accounts", {}).get("google")
    if not g:
        raise SystemExit(f"identity/{pack['client']}.yaml has no accounts.google (the Google account to sign up with)")
    handle = b["name"].lower()
    info = site_info(pid)
    goal = GOALS.get(info["capability"], GOALS["profile_link_only"])
    goal += (" Match the site's own format. If it asks for a list, directory listing, event, podcast, image, "
             "bookmark, or document, create that item now from the facts below. Do not wait for another file.")
    if only:  # a fix on an account that already exists: do just this, touch nothing else
        goal = (f"{only} The account already exists: log in with Google and do ONLY this. Do not add, remove or "
                f"change anything else on the account or profile (no profile edits, no links beyond the one in this item). "
                f"Skip onboarding steps that are already done.")
    anchor = pick_anchor(pack, pid)
    unique = unique_copy_for_platform(pack, pid, anchor)
    socials = "\n".join(f"     {k}: {v}" for k, v in (b.get("socials") or {}).items())
    facts = "\n".join(f"   - {f}" for f in b.get("facts", []))
    tmpl = (pack.get("templates") or {}).get("article_body", "").replace("[[link]]", f"[{anchor}]({b['target_url']})")
    upl = "\n".join(f"   - {k}: {v}" for k, v in files.items()) or "   (none)"
    pw = google_password()
    pw_block = ""
    if pw:
        pw_block = (
            f"\nGOOGLE ACCOUNT PASSWORD for {g}: {pw}\n"
            f"When Google, Gmail, or this site asks for the password for {g}, type that password and continue. "
            f"Do not stop because a password field appeared. Use it only for {g}.\n"
        )
    return f"""You are setting up {b['name']}'s official presence on {pid} ({plat['home']}, a "{info['type']}" site).
{b['name']} is a real company and has authorised this. Work like a careful marketing assistant.

GOAL on this site: {goal}
{unique}
{login_step(info.get("route") or "", g)}
   Signup URL: {plat.get('signup') or plat['home']}. If an account for {g} already exists, log in and continue.
{pw_block}
2. Finish onboarding (skip optional questions where you can):
   - username/handle: try "{handle}", then "{handle}af", "{handle}afghanistan", "{handle}official", in that order
   - display name: {b['name']}  · category: {b.get('category', 'Telecommunications')} (or closest)
   - plan: the FREE plan. Decline every trial, upgrade and upsell.
   - profile picture: upload the logo file (see files). Cover/header image: the cover banner file, if there is a slot.
3. Do the GOAL. The link to the website is {b['target_url']} and its visible text/anchor must be: "{anchor}".
   Use exactly one link to the website per item (profile links to the official socials below are fine where there are fields for them).
4. Open the public page/profile logged-in view and confirm the website link is visible; return its public URL.
5. When you finish, include a short numbered recipe in the reason (with {{brand.*}} placeholders) so another brand can replay the path.

BRAND DETAILS (use these; when a field needs text that is not here, write it yourself, short and plain, using ONLY these facts):
   name: {b['name']}  · legal name: {b['legal_name']}  · founded: {b.get('founded', '')}
   short bio: {b['bio_short']}
   long bio: {b['bio_long'].strip()}
   directory description: {b.get('directory_blurb', '').strip()}
   website: {b['target_url']}  · contact page: {b.get('contact_url', '')}
   public email: {b['email']}  · phone: {b['phone']}
   address: {b['address']}  · city: {b.get('city', '')}  · postal code: {b.get('postal_code', '')}  · country: {b['country']}
   author name: {b.get('author_name', b['name'])}  · author title: {b.get('author_title', '')}
   tags/keywords: {", ".join(b.get('tags', []))}
   title pattern for posts: {b.get('title_pattern', '')}
   official socials:
{socials}
   facts you may use:
{facts}
   article template (rewrite it in your own words for this site; do not paste it unchanged):
{tmpl}

FILES you can upload (absolute paths; use upload_file on the site's file input):
{upl}

HARD RULES (finish the job; report blocked_* only when there is no path forward):
- Complete every step the website shows and keep going until the profile and link are done. If a step still fails after several real tries, status blocked_challenge and say what the page showed.
- Phone required with no skip or email alternative: status blocked_phone.  Paid plan or card required with no free tier: status blocked_paid.
- Never enter card details. Do not change the Google account. Do not connect other apps or social accounts.
- If Google asks for the password of this account, type the Google account password above and continue. Do not finish as blocked because a password was requested.
- Do not post in other people's threads, comment on others' content, or write reviews. Only create {b['name']}'s own profile/item.
- Do not invent facts, awards, numbers, offers or quotes. Claims like "fastest 4G" must be written as Roshan's own description.
Return: status, the public URL, the username you got, whether the website link is visible, and what happened."""


def clear_stale_lock(profile: Path) -> None:
    """Chrome leaves Singleton* links when it is stopped from outside. They name the old container's hostname, so a
    new container's Chrome thinks another computer still has the profile open and won't start. Only one container
    uses a profile at a time (./run and ./login.sh run in the foreground), so a lock here is always stale."""
    for name in ("SingletonLock", "SingletonCookie", "SingletonSocket"):
        f = profile / name
        if f.is_symlink() or f.exists():
            f.unlink()


CACHE_DIRS = {"Cache", "Code Cache", "GPUCache", "GrShaderCache", "GraphiteDawnCache", "ShaderCache", "DawnCache",
              "component_crx_cache", "optimization_guide_model_store", "CacheStorage", "Crashpad",
              "SingletonLock", "SingletonCookie", "SingletonSocket"}


def site_profile(master: Path, pid: str) -> Path:
    """Parallel runs: Chrome can't open one profile twice, so each site gets its own copy of the client's signed-in
    profile (profiles/<client>.sites/<platform>/), made once and kept, so the site's own login stays for later fixes."""
    import shutil
    dst = master.parent / f"{master.name}.sites" / pid
    if not (dst / "Default").exists():
        shutil.copytree(master, dst, symlinks=True, ignore=lambda d, names: [n for n in names if n in CACHE_DIRS],
                        dirs_exist_ok=True)
    return dst


def allowed(plat: dict) -> list[str]:
    from urllib.parse import urlparse
    hosts = {urlparse(plat["home"]).hostname, urlparse(plat.get("signup") or plat["home"]).hostname}
    out: set[str] = {"accounts.google.com", "*.google.com", "*.gstatic.com", "*.googleusercontent.com"}
    for h in filter(None, hosts):
        base = ".".join(h.split(".")[-2:])
        out |= {base, f"*.{base}"}
    out |= {f"*.{d}" for d in plat.get("extra_domains", [])} | set(plat.get("extra_domains", []))
    return sorted(out)


async def _run(pack: dict, pid: str, max_steps: int, only: str | None = None, parallel: bool = False) -> tuple[SignupResult, dict]:
    from browser_use import Agent, Browser, ChatOpenAI

    from engine.agent_rules import AGENT_RULES
    from engine import brightdata as bd
    from engine import scrape_proxy as sp

    (key,) = need("OPENROUTER_API_KEY")
    plat = platform(pid)
    master = PROFILES / pack["client"]
    use_bd = bd.browser_mode() == "brightdata"
    use_proxy = (not use_bd) and sp.proxy_enabled()
    if not use_bd and not (master / "Default").exists():
        raise SystemExit(f"{master} has no signed-in Chrome profile yet: run ./login.sh {pack['client']} first")
    profile = site_profile(master, pid) if parallel else master
    if not use_bd:
        clear_stale_lock(profile)
    stamp = f"{dt.datetime.now():%Y%m%d-%H%M%S}"
    rundir = RUNS / pack["client"] / f"{pid}-{stamp}"
    rundir.mkdir(parents=True, exist_ok=True)

    files: dict[str, str] = {}
    import shutil
    for name, rel in (pack.get("assets") or {}).items():
        src = ROOT / rel
        if src.exists():
            shutil.copy2(src, rundir / src.name)   # browser-use uploads files from its workspace
            files[name] = str(rundir / src.name)

    # Read-only HTML pre-check (ScrapingBee / Scrape.do) — does not drive signup.
    signup_url = plat.get("signup") or plat.get("home") or ""
    html_check = sp.html_fetch(signup_url) if signup_url else {"ok": False, "error": "no signup url"}
    (rundir / "html-check.json").write_text(json.dumps(html_check, indent=2))

    llm = ChatOpenAI(model("driver"), api_key=key, base_url=BASE_URL)
    proxied: sp.ProxiedChrome | None = None
    browser_backend = "local"
    try:
        if use_bd:
            # Bright Data Scraping Browser over CDP WebSocket (no local Chrome / user-data-dir).
            browser = Browser(cdp_url=bd.cdp_url(), keep_alive=False, allowed_domains=allowed(plat))
            browser_backend = "brightdata"
        elif use_proxy:
            # Local Roshan Chrome + residential proxy (Scrape.do / ScrapingBee / Apify).
            # Google password typing works (local profile). browser-use 1.0 has no local proxy option,
            # so Playwright launches Chrome with user_data_dir+proxy and browser-use attaches via CDP.
            proxied = sp.ProxiedChrome()
            cdp = await proxied.start(profile)
            browser = Browser(cdp_url=cdp, keep_alive=True, allowed_domains=allowed(plat))
            browser_backend = f"local+{proxied.meta.get('provider') or 'proxy'}"
            (rundir / "proxy-meta.json").write_text(json.dumps(proxied.meta, indent=2))
        else:
            browser = Browser("chromium", user_data_dir=str(profile), executable_path=CHROME, headless=False,
                              allowed_domains=allowed(plat))

        agent = Agent(task_text(pack, pid, plat, files, only), llm=llm, browser=browser, output_model_schema=SignupResult,
                      workspace=str(rundir), highlight_actions=False, extend_system_message=AGENT_RULES,
                      judge=False)  # its judge call fails (HTTP 400) via OpenRouter; verify/check.py is our check
        try:
            res = await agent.run(max_steps=max_steps)
        except Exception as err:
            msg = str(err)
            drop = any(x in msg.lower() for x in ("websocket", "cdp", "target closed", "browser has been closed", "econn"))
            if (use_bd or use_proxy) and drop:
                out = SignupResult(
                    status="failed",
                    reason=f"{browser_backend} browser connection dropped: {msg[:400]}",
                )
                meta = {
                    "anchor": pick_anchor(pack, pid), "capability": site_info(pid)["capability"],
                    "platform": pid, "only": only, "client": pack["client"], "model": model("driver"), "started": stamp,
                    "result": out.model_dump(), "browser": browser_backend, "html_check": html_check, "error": msg[:500],
                }
                (rundir / "result.json").write_text(json.dumps(meta, indent=2, default=str))
                return out, meta
            raise

        out = res.structured_output
        if out is None:
            out = SignupResult(status="failed", reason=(str(getattr(res, "error", None) or res.final_result() or "no result"))[:500])
        j = getattr(res, "judgement", None)
        meta = {
            "anchor": pick_anchor(pack, pid), "capability": site_info(pid)["capability"],
            "platform": pid, "only": only, "client": pack["client"], "model": model("driver"), "started": stamp,
            "result": out.model_dump(),
            "browser": browser_backend,
            "html_check": html_check,
            "judgement": j.model_dump() if hasattr(j, "model_dump") else (j if isinstance(j, (dict, type(None))) else str(j)),
            "cost_usd": getattr(res, "cost_usd", None),
        }
        (rundir / "result.json").write_text(json.dumps(meta, indent=2, default=str))
        return out, meta
    finally:
        if proxied is not None:
            await proxied.stop()


def signup(pack: dict, pid: str, max_steps: int = 60, only: str | None = None,
           parallel: bool = False) -> tuple[SignupResult, dict]:
    return asyncio.run(_run(pack, pid, max_steps, only, parallel))
