"""Build the Roshan backlink accounts + placements workbook from Yash's platform list.

Run: python3 build_sheet.py
Input:  ~/Downloads/final_free_backlink_platforms.xlsx  (Platforms sheet, 555 rows)
Output: roshan-backlink-accounts.xlsx (next to this file)

Rules are plain lookups, no LLM. Edit the sets below and re-run; it never overwrites
the output if the file is open elsewhere (write goes to a temp file first).
"""
import os, re, sys, datetime, urllib.parse
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

SRC = os.path.expanduser("~/Downloads/final_free_backlink_platforms.xlsx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "roshan-backlink-accounts.xlsx")
TODAY = datetime.date.today().isoformat()

CLIENT = {
    "client": "Roshan",
    "client_job_id": "3aafa254-ed4a-415a-bcb3-3cc15c3e1c23",
    "client_user": "roshan-1339",
    "target_url": "https://www.roshan.af/",
    "login_identity": "TBD - confirm (proposed: two99seo@gmail.com)",
}

# Platforms with an official API we can publish through once a token exists.
API = {
    "Dev.to": "devto_api", "Hashnode": "hashnode_graphql", "Blogger": "blogger_api_v3",
    "WordPress.com": "wpcom_rest", "Tumblr": "tumblr_api", "GitHub Pages": "git_push",
    "GitHub": "github_api", "GitHub Gist": "github_api", "GitLab": "gitlab_api",
    "GitLab Pages": "git_push", "Codeberg Pages": "git_push", "Telegra.ph": "telegraph_api",
    "Write.as": "writeas_api", "Mataroa": "mataroa_api", "Buttondown": "buttondown_api",
    "Mastodon": "mastodon_api", "Bluesky": "atproto_api", "Notion": "notion_api",
    "YouTube": "youtube_data_api", "Vimeo": "vimeo_api", "Dailymotion": "dailymotion_api",
    "Flickr": "flickr_api", "Imgur": "imgur_api", "Archive.org": "ia_s3_api",
    "Netlify": "netlify_api", "Vercel": "vercel_api", "Cloudflare Pages": "cf_pages_api",
    "Raindrop.io": "raindrop_api", "Diigo": "diigo_api",
    "Coda": "coda_api", "GitBook": "gitbook_api", "HackMD": "hackmd_api",
    "Pastebin": "pastebin_api", "Hive Blog": "hive_api", "PeakD": "hive_api",
    "Eventbrite": "eventbrite_api", "Spreaker": "spreaker_api", "Podbean": "podbean_api",
    "Zenodo": "zenodo_api", "Figshare": "figshare_api", "OSF": "osf_api",
    "Pinterest": "pinterest_api (app review)", "Disqus": "disqus_api",
}

# Static site signup / file upload hosts — not article/blog API publish targets for this pilot.
SITE_CREATION_HOSTS = {
    "Neocities",
}

# Backlink types that are forms/listings/moderated: system prepares, a person submits.
ASSISTED_TYPES = re.compile(
    r"listing|directory|Review site|Company profile|Professional|Agent|Classified|Chamber|"
    r"Press release|Forum|Q&A|Product / startup|Software|Extension|App listing|Marketplace|"
    r"Author profile|Course|Crowdfunding|Event listing|showcase|Package|Research|Game / asset|"
    r"Social channel", re.I)

# Fit for Roshan (Afghan telecom). "no" = would be a fake or off-topic link; don't create.
NO_CATEGORIES = {
    "Research, academic & maker": "Research/package/maker sites need real research or code",
    "Vertical directories (legal, health, real estate)": "Not legal/health/real-estate business",
    "Creative communities": "Art communities, no fit for a telecom",
    "Marketplaces, freelance & learning": "Not a freelancer, seller, author or course",
    "Software directories & app stores": "Needs a real software listing",
    "Developer & technical": "Needs a real code project",
    "Blogging & publishing (regional)": "Wrong language/market (JP/CN/KR/RU/IN)",
    "India & global B2B / trade directories": "Not an Indian or trade-export business",
}
NO_PLATFORMS = {
    # local citations in countries where Roshan has no address = fake citations
    "Yelp", "Yellow Pages", "Manta", "Superpages", "MerchantCircle", "eLocal", "BBB", "Nextdoor",
    "Thumbtack", "Angi", "Houzz", "Tripadvisor", "Yell.com", "FreeIndex", "Thomson Local",
    "Justdial", "Sulekha", "IndiaMART", "TradeIndia", "ExportersIndia", "Insider Pages",
    "EZlocal", "Whitepages", "Yellow Pages Canada", "Yellow Pages Australia", "True Local",
    "Pages Jaunes", "Gelbe Seiten", "Das Oertliche", "Paginas Amarillas", "Naver Place",
    "Tabelog", "Zomato", "OpenTable", "Bark", "Porch", "Alignable", "Baidu Maps", "Yandex Business",
    "2GIS", "UpCity", "DesignRush", "Sortlist", "The Manifest", "Clutch", "GoodFirms", "G2",
    "Capterra", "Alibaba", "ThomasNet", "Local Chamber of Commerce sites",
    # social/creator sites with no fit
    "Goodreads", "Last.fm", "Letterboxd", "Strava", "Bandcamp", "Gumroad", "Ko-fi", "Patreon",
    "Gab", "MeWe", "Truth Social", "Vero", "Ello", "Kick", "Twitch", "Niconico", "ShareChat",
    "Snapchat", "Clubhouse", "Care2", "Polywork", "Contra", "Credly", "Peerlist", "Journoportfolio",
    "Muck Rack", "Clippings.me", "Authory", "Wattpad", "Steemit", "Publish0x", "Read.cash",
    "Mirror.xyz", "Diaryland", "Skyrock", "Blog.hu", "Edublogs", "Lemon8", "WeChat", "LINE", "Viber",
    "Spotify for Podcasters", "Apple Podcasts", "iHeartRadio", "Genius", "Musixmatch", "ReverbNation",
    "Audiomack", "Audius", "BitChute", "Kickstarter", "Indiegogo", "GoFundMe",
    "Hacker News", "Lobsters", "Designer News", "Slashdot", "Indie Hackers", "BetaList",
    "Product Hunt", "SaaSHub", "StackShare", "Slant", "SourceForge", "F6S", "Crozdesk",
    "Launching Next", "Uneed", "Startup Stash", "Fazier", "TinyLaunch", "MicroLaunch", "Dang.ai",
    "There's An AI For That", "Futurepedia", "Toolify", "AlternativeTo",
    "CSS Design Awards", "SiteInspire", "Land-book", "Lapa Ninja", "Landingfolio", "Godly",
    "Stack Exchange", "Moz Community", "Google Search Central Community", "Webflow Forum",
    "Shopify Community", "WordPress.org Forums", "Microsoft Tech Community", "Atlassian Community",
    "HubSpot Community", "Salesforce Trailblazer Community", "Apple Support Communities",
    "Adobe Community", "Figma Forum", "Airtable Community", "Zapier Community",
    "Digital Point", "SitePoint Forums", "WebmasterWorld", "Warrior Forum", "BiggerPockets",
    "Overleaf", "Read the Docs", "ReadMe", "Figma Community", "Airtable Universe",
    "Free hosting site", "InfinityFree", "AwardSpace", "ByetHost", "x10Hosting", "FreeHostia",
    "Replit", "Render", "Koyeb", "Deno Deploy", "SourceHut Pages", "Firebase Hosting", "Surge.sh",
}
# Accounts Roshan already owns (from MarkGrid job): never create a second official profile.
CLIENT_OWNED = {
    "Instagram": "https://www.instagram.com/roshanconnects/",
    "LinkedIn": "https://www.linkedin.com/company/roshan/",
}
# Official brand presence the client should own/claim, not something we "build links" on.
CLIENT_SHOULD_OWN = {"Facebook", "X", "TikTok", "YouTube", "Threads", "Telegram", "Google Business Profile",
                     "Bing Places", "Apple Business Connect", "Crunchbase", "Glassdoor", "Wellfound",
                     "Indeed Company Pages", "Dun & Bradstreet", "ZoomInfo", "Owler", "Craft.co",
                     "Comparably", "AmbitionBox", "Trustpilot", "Sitejabber", "Pinterest", "VK"}
WEAK = {"Fandom", "Wikidot", "Looker Studio public reports", "HubSpot Free CMS",
        "Mailchimp Landing Pages", "Gamma", "Bubble", "Softr", "Glide", "Appy Pie",
        "Mix", "Pearltrees", "Folkd", "Digg", "Fark", "Plurk", "BibSonomy", "Symbaloo", "Start.me",
        "Instapaper", "Reddit", "Quora", "Ask.fm", "Answers.com", "Tapatalk", "Spiceworks",
        "Growth.org", "Discord", "Minds", "Diaspora", "Lemmy", "Tildes", "Pixelfed", "PeerTube",
        "Rumble", "Odysee", "Wistia", "SoundCloud", "Mixcloud", "Podchaser", "Listen Notes",
        "Castbox", "Buzzsprout", "Audioboom", "PodOmatic", "Spreaker", "Podbean", "Giphy",
        "500px", "Behance", "Dribbble", "Bloglovin", "Feedspot", "BizSugar", "GrowthHackers",
        "Vocal Media", "HubPages", "NewsBreak", "Hive Blog", "PeakD", "Paragraph", "Dreamwidth",
        "LiveJournal", "Over-blog", "Beehiiv", "Buttondown", "Substack",
        "Free press release sites"}

# Already-tested accounts from seo-backlink-setup-tracker.csv (2026-03-27) - Kunal's personal Gmail.
EXISTING = {
    "Blogger": "ready under kunaltomar597 (personal): markgrid-seo-ops.blogspot.com, blog id 914196422469108659",
    "Dev.to": "ready under kunaltomar597 (personal); API key 'markgrid-backlink-runner' created 2026-11-12",
    "Google Sites": "SSO works under kunaltomar597 (personal); no site yet",
    "Medium": "not started", "Hashnode": "not started (no account 2026-11-12)",
}

CAPABILITY = [
    (r"Article|Blog|Newsletter", "can_post_article"),
    (r"Web 2.0|Static site|Free hosting|One-page|Landing page|Public page|Wiki", "can_build_page"),
    (r"PPT|PDF|document|Infographic|\bFile\b", "document_upload"),
    (r"Image|Video|Audio|Podcast|Music|3D", "media_upload"),
    (r"listing|directory|Company profile|Review site|Chamber|Classified", "listing_form"),
    (r"Profile|Link-in-bio|Portfolio|Creator|Artist", "profile_link_only"),
    (r"bookmarking|curation|Board", "bookmark_link"),
    (r"Forum|Q&A|community posting|commenting", "community_post"),
    (r"Press release", "press_release"),
    (r"Social channel", "channel_post"),
]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def capability(btype):
    for pat, cap in CAPABILITY:
        if re.search(pat, btype or "", re.I):
            return cap
    return "other"


def fit(name, cat):
    if name in CLIENT_OWNED:
        return "client_owned", "Roshan already has this account (from MarkGrid brand job)"
    if name in CLIENT_SHOULD_OWN:
        return "client_should_own", "Official brand profile: Roshan must own or claim it, not the agency"
    if name in NO_PLATFORMS:
        return "no", "No real fit for an Afghan telecom; a link here looks fake"
    if cat in NO_CATEGORIES:
        return "no", NO_CATEGORIES[cat]
    if name in WEAK or cat in WEAK:
        return "weak", "Possible, low value or heavy moderation; do after the yes rows"
    return "yes", "Good fit for brand content or a branded page"


def lane(name, btype, fitv):
    if fitv in ("no", "client_owned"):
        return "skip", ""
    if name in SITE_CREATION_HOSTS:
        return "skip", "site_creation_host"
    if name in API:
        return "api", API[name]
    if ASSISTED_TYPES.search(btype or ""):
        return "assisted", "assisted_form"
    return "browser_script", f"pw_{slug(name)}"


def account_status(fitv):
    return {"no": "skip_not_relevant", "client_owned": "client_owned_exists",
            "client_should_own": "client_to_claim"}.get(fitv, "not_started")


ACCOUNT_COLS = [
    # catalog (from Yash)
    ("#", 5), ("platform_id", 22), ("Platform", 22), ("Category", 28), ("Backlink type", 22),
    ("Quality", 8), ("Typical link (D/N/V)", 10), ("Cost", 16), ("Batch", 6),
    # decision
    ("fit_for_roshan", 14), ("fit_reason", 40), ("lane", 14), ("adapter_id", 22),
    ("capabilities", 18), ("automation_allowed", 12),
    # account
    ("client", 10), ("client_job_id", 38), ("login_identity", 30), ("auth_method", 16),
    ("account_status", 20), ("session_ref", 26), ("existing_account", 40), ("signup_url", 40),
    ("profile_url", 30), ("dashboard_url", 30), ("account_created_at", 14),
    ("last_ok_at", 14),
    # placement
    ("target_url", 26), ("anchor_text", 20), ("content_id", 16), ("run_status", 14),
    ("live_url", 30), ("link_rel", 12), ("indexed", 10), ("date_posted", 12), ("verified_at", 12),
    ("screenshot_ref", 20), ("failure_reason", 30), ("manual_steps_required", 34), ("notes", 30),
]

STATUS_VALUES = {
    "fit_for_roshan": ["yes", "weak", "no", "client_owned", "client_should_own"],
    "lane": ["api", "browser_script", "assisted", "manual", "skip"],
    "auth_method": ["google_sso", "email_password", "github_oauth", "api_token", "oauth_app", "unknown"],
    "account_status": ["not_started", "signup_in_progress", "needs_email_verify", "needs_phone_or_2fa",
                       "needs_captcha_human", "ready", "needs_reauth", "blocked", "banned",
                       "client_owned_exists", "client_to_claim", "skip_not_relevant"],
    "automation_allowed": ["unknown", "yes", "no"],
    "run_status": ["", "queued", "drafted", "approved", "executing", "published", "verified",
                   "needs_human", "failed"],
    "link_rel": ["", "dofollow", "nofollow", "ugc", "sponsored", "removed"],
    "indexed": ["", "yes", "no", "unknown"],
}

PACK = [
    ("Field", "Value", "Source"),
    ("Business name", "Roshan", "MarkGrid job 3aafa254"),
    ("Website", "https://www.roshan.af/", "MarkGrid job"),
    ("Instagram", "https://www.instagram.com/roshanconnects/", "MarkGrid job"),
    ("LinkedIn", "https://www.linkedin.com/company/roshan/", "MarkGrid job"),
    ("Category", "Telecommunications", "analysis_brand_positioning"),
    ("Country / market", "Afghanistan (all 34 provinces)", "analysis_brand_positioning"),
    ("Short bio (<=160)", "Roshan is Afghanistan's leading total communications provider, "
     "covering all 34 provinces with mobile, internet and business services.", "written from positioning"),
    ("Medium bio (~300)", "Roshan is Afghanistan's leading and most extensive total communications "
     "provider. It offers mobile internet plans, SMS bundles, international plans, value-added services "
     "and business solutions (connectivity, cloud, hosting) to people and businesses across all 34 "
     "provinces.", "written from positioning"),
    ("Long description", "Roshan's purpose is to advance Afghanistan's growth by providing innovative and "
     "accessible telecommunications services. It reaches more than 91% of the population, was the first "
     "company in Afghanistan certified as a B-Corp, and was the first telecom to complete the national SIM "
     "registration process. Beyond connectivity, Roshan supports communities through Roshan Community and "
     "Roshan Academy, and is the biggest supporter of sports in Afghanistan.", "analysis_brand_foundation + positioning"),
    ("Services", "Mobile internet plans; SMS bundles; international plans; value-added services; "
     "My Roshan App; business connectivity, cloud, on-premises and hosting", "analysis_brand_positioning"),
    ("Keywords", "Afghanistan telecom, mobile internet Afghanistan, Roshan, B-Corp Afghanistan, "
     "business connectivity Kabul", "draft - review"),
    ("Logo (square, png)", "NEEDED from client", "not in MarkGrid"),
    ("Cover image", "NEEDED from client", "not in MarkGrid"),
    ("Street address", "NEEDED from client (only for map/citation listings)", "not in MarkGrid"),
    ("Public phone", "NEEDED from client", "not in MarkGrid"),
    ("Public email", "NEEDED from client", "not in MarkGrid"),
    ("Founded year", "NEEDED - verify with client", "not in MarkGrid"),
    ("Login identity", "TBD: which mailbox owns these accounts (proposed two99seo@gmail.com = Roshan's MarkGrid login)", "decision"),
    ("Authorisation", "Written OK from Roshan that the agency may create branded profiles in its name", "needed before signup"),
]

CREDS = [
    ("platform", "account (login_identity)", "credential_type", "vault_ref (where it lives)", "status", "created_at", "notes"),
    ("Dev.to", "kunaltomar597 (personal, NOT Roshan)", "api_key", "backlink-runner/.env DEVTO_API_KEY", "created, value not yet pasted into .env", TODAY,
     "Key name markgrid-backlink-runner. Test: backlink-runner/test-devto-draft.sh (unpublished draft)."),
    ("Blogger", "kunaltomar597 (personal, NOT Roshan)", "oauth_app", "backlink-runner/.env BLOGGER_BLOG_ID + OAuth token (TBD)", "needs Google Cloud OAuth client + Blogger API enabled", "",
     "Blog: markgrid-seo-ops.blogspot.com (914196422469108659)"),
    ("Hashnode", "none", "api_token", "backlink-runner/.env HASHNODE_TOKEN", "account not created", "", "Sign up by hand, then token from hashnode.com/settings/developer"),
]

GUIDE = [
    ("Column", "Meaning"),
    ("fit_for_roshan", "yes = do it; weak = later/low value; no = skip (fake or off-topic link); client_owned = Roshan already has it; client_should_own = official profile Roshan must own/claim itself"),
    ("lane", "api = publish by official API (fully automatic); browser_script = recorded Playwright flow with saved session; assisted = system prefills, a person submits; skip = not doing it"),
    ("adapter_id", "Which code path runs this row"),
    ("capabilities", "What the account can do: can_post_article, can_build_page, document_upload, media_upload, profile_link_only, listing_form, bookmark_link, community_post, press_release, channel_post"),
    ("automation_allowed", "Does the site's terms allow automation? unknown until someone checks"),
    ("login_identity", "Mailbox that owns the account. Never put passwords in this sheet"),
    ("session_ref", "Name of the secret (vault/.env key or storageState file) - never the secret itself"),
    ("account_status", "not_started -> signup_in_progress -> needs_email_verify / needs_phone_or_2fa / needs_captcha_human -> ready; later needs_reauth, blocked, banned"),
    ("signup_url", "Pre-filled with a search link; replace with the real signup URL once found"),
    ("run_status", "Per placement: queued -> drafted -> approved -> executing -> published -> verified, or needs_human / failed"),
    ("link_rel", "From the live page: dofollow (no rel), nofollow, ugc, sponsored, removed"),
    ("failure_reason / manual_steps_required", "Exact reason and what a person must do; every row must end with a final state"),
    ("Rules", "Secrets never in this sheet. Unique content per platform. Max a few posts per platform per day. No captcha-solving services. Approval before publish."),
]


def main():
    src = openpyxl.load_workbook(SRC, read_only=True)["Platforms"]
    rows = list(src.iter_rows(values_only=True))[1:]
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Accounts & placements"
    head_font, head_fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F3A5F")
    ws.append([c for c, _ in ACCOUNT_COLS])
    counts = {}
    for i, r in enumerate(rows, 1):
        _, cat, btype, name, q, lt, cost, _os, _signup, _st, *_rest = r
        batch = r[15] if len(r) > 15 else ""
        fitv, reason = fit(name, cat)
        ln, adapter = lane(name, btype, fitv)
        counts[(fitv, ln)] = counts.get((fitv, ln), 0) + 1
        auth = "api_token" if ln == "api" else "unknown"
        if name in ("Blogger", "Google Sites", "YouTube", "Google Business Profile", "Google Docs/Slides (published)", "Looker Studio public reports", "Google Drive shared files"):
            auth = "google_sso"
        existing = EXISTING.get(name, CLIENT_OWNED.get(name, ""))
        signup = "https://www.google.com/search?q=" + urllib.parse.quote(f"{name} sign up")
        acct_st = account_status(fitv)
        if name in SITE_CREATION_HOSTS:
            acct_st = "skip_not_relevant"
        row_notes = ""
        if name in SITE_CREATION_HOSTS:
            row_notes = "Site creation host (static site signup); skip API credential / blog API lane"
        ws.append([
            i, slug(name), name, cat, btype, q, lt, cost, batch,
            fitv, reason, ln, adapter, capability(btype), "unknown",
            CLIENT["client"], CLIENT["client_job_id"],
            "" if fitv in ("no", "client_owned") else CLIENT["login_identity"], auth,
            acct_st, "" if ln == "skip" else f"roshan/{slug(name)}", existing, "" if ln == "skip" else signup,
            CLIENT_OWNED.get(name, ""), "", "", "",
            "" if ln == "skip" else CLIENT["target_url"], "", "", "", "", "", "", "", "", "", "", "", row_notes,
        ])
    n = ws.max_row
    for j, (_, w) in enumerate(ACCOUNT_COLS, 1):
        c = ws.cell(row=1, column=j)
        c.font, c.fill, c.alignment = head_font, head_fill, Alignment(wrap_text=True, vertical="top")
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(ACCOUNT_COLS))}{n}"
    names = [c for c, _ in ACCOUNT_COLS]
    for col, vals in STATUS_VALUES.items():
        letter = get_column_letter(names.index(col) + 1)
        dv = DataValidation(type="list", formula1='"' + ",".join(v for v in vals if v) + '"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"{letter}2:{letter}{n}")
    fills = {"yes": "D9EAD3", "weak": "FFF2CC", "no": "EEEEEE", "client_owned": "CFE2F3", "client_should_own": "CFE2F3"}
    fi = names.index("fit_for_roshan") + 1
    for r in range(2, n + 1):
        v = ws.cell(row=r, column=fi).value
        ws.cell(row=r, column=fi).fill = PatternFill("solid", fgColor=fills.get(v, "FFFFFF"))

    for title, data, widths in (("Roshan signup pack", PACK, (24, 110, 34)),
                                ("API credentials", CREDS, (12, 34, 14, 46, 44, 12, 70)),
                                ("Column guide", GUIDE, (34, 140))):
        s = wb.create_sheet(title)
        for row in data:
            s.append(list(row))
        for j, w in enumerate(widths, 1):
            s.column_dimensions[get_column_letter(j)].width = w
            s.cell(row=1, column=j).font, s.cell(row=1, column=j).fill = head_font, head_fill
        for row in s.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")

    summ = wb.create_sheet("Summary", 0)
    summ.append(["Roshan backlink accounts - built " + TODAY, "", "", ""])
    summ.append(["Source: Yash's final_free_backlink_platforms.xlsx (555 platforms). Client: Roshan, MarkGrid job 3aafa254."])
    summ.append([])
    summ.append(["fit_for_roshan", "lane", "rows", ""])
    for k in sorted(counts, key=lambda k: (-counts[k])):
        summ.append([k[0], k[1], counts[k]])
    summ.column_dimensions["A"].width = 22
    summ.column_dimensions["B"].width = 18
    summ.cell(row=1, column=1).font = Font(bold=True, size=14)
    tmp = OUT + ".tmp.xlsx"
    wb.save(tmp)
    os.replace(tmp, OUT)
    print("wrote", OUT, "rows", n - 1)
    for k in sorted(counts, key=lambda k: (-counts[k])):
        print(f"  {k[0]:18} {k[1]:15} {counts[k]}")


if __name__ == "__main__":
    sys.exit(main())
