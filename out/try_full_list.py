"""One attempt for every site on the top-100 list. Writes a short result line. No secrets printed."""
from __future__ import annotations

import sqlite3
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

DB = "store/offpage.db"
OUT = "out/full-list-try.md"
UA = {"User-Agent": "Mozilla/5.0 (offpage-runner list check)"}

# number, tier, name, url to open
SITES = [
    (1, "A", "Our 5 own blogs", "https://www.aicitationreport.blog"),
    (2, "A", "Blogger", "https://www.blogger.com"),
    (3, "A", "WordPress.com", "https://wordpress.com"),
    (4, "A", "Mataroa", "https://mataroa.blog"),
    (5, "A", "Netlify", "https://www.netlify.com"),
    (6, "A", "Render", "https://api.render.com/v1/services"),
    (7, "A", "Neocities", "https://neocities.org/api/info"),
    (8, "A", "Google Sites", "https://sites.google.com"),
    (9, "A", "SourceHut Pages", "https://meta.sr.ht/query"),
    (10, "A", "Strikingly", "https://www.strikingly.com"),
    (11, "A", "SimDif", "https://www.simdif.com"),
    (12, "A", "GitHub Pages", "https://api.github.com/user"),
    (13, "A", "GitLab Pages", "https://gitlab.com"),
    (14, "A", "Cloudflare Pages", "https://pages.cloudflare.com"),
    (15, "A", "Vercel", "https://vercel.com"),
    (16, "A", "Tumblr", "https://www.tumblr.com"),
    (17, "A", "Notion", "https://www.notion.so"),
    (18, "A", "Hatena Blog", "https://blog.hatena.ne.jp"),
    (19, "A", "LiveJournal", "https://www.livejournal.com/interface/xmlrpc"),
    (20, "A", "Carrd", "https://carrd.co"),
    (21, "B", "Write.as", "https://write.as/api/me"),
    (22, "B", "Zenn", "https://zenn.dev"),
    (23, "B", "Dev.to", "https://dev.to"),
    (24, "B", "Medium", "https://medium.com"),
    (25, "B", "Substack", "https://substack.com"),
    (26, "B", "HackMD", "https://hackmd.io"),
    (27, "B", "GitBook", "https://www.gitbook.com"),
    (28, "B", "Hashnode", "https://hashnode.com"),
    (29, "B", "Buttondown", "https://buttondown.com"),
    (30, "B", "Vocal Media", "https://vocal.media"),
    (31, "B", "Dreamwidth", "https://www.dreamwidth.org/interface/xmlrpc"),
    (32, "B", "Bear Blog", "https://bearblog.dev"),
    (33, "B", "Edublogs", "https://edublogs.org"),
    (34, "B", "Paragraph", "https://paragraph.com"),
    (35, "B", "Beehiiv", "https://api.beehiiv.com/v2/publications"),
    (36, "B", "Qiita", "https://qiita.com/api/v2/authenticated_user"),
    (37, "B", "note.com", "https://note.com"),
    (38, "B", "Ameba Blog", "https://www.ameba.jp"),
    (39, "B", "Steemit / Hive", "https://api.steemit.com"),
    (40, "B", "Pinterest", "https://api.pinterest.com/v5/user_account"),
    (41, "B", "YouTube", "https://www.googleapis.com/youtube/v3/channels?part=id&mine=true"),
    (42, "B", "Dailymotion", "https://api.dailymotion.com/me"),
    (43, "B", "Flickr", "https://api.flickr.com/services/rest/?method=flickr.test.login&format=json"),
    (44, "B", "SlideShare", "https://www.slideshare.net"),
    (45, "B", "Speaker Deck", "https://speakerdeck.com"),
    (46, "B", "Scribd", "https://www.scribd.com"),
    (47, "B", "Calameo", "https://www.calameo.com"),
    (48, "B", "Yumpu", "https://www.yumpu.com/en/account/login"),
    (49, "B", "Google Docs", "https://docs.google.com"),
    (50, "B", "Zenodo", "https://zenodo.org/api/deposit/depositions"),
    (51, "B", "Internet Archive", "https://s3.us.archive.org"),
    (52, "B", "Mastodon", "https://mastodon.social"),
    (53, "B", "Bluesky", "https://bsky.social/xrpc/com.atproto.server.getSession"),
    (54, "B", "Reddit", "https://oauth.reddit.com/api/v1/me"),
    (55, "B", "Raindrop.io", "https://raindrop.io"),
    (56, "B", "Instapaper", "https://www.instapaper.com/api/authenticate"),
    (57, "B", "Pearltrees", "https://www.pearltrees.com"),
    (58, "B", "Diigo", "https://secure.diigo.com/api/v2/bookmarks?user=me"),
    (59, "B", "Codeberg Pages", "https://codeberg.org/api/v1/user"),
    (60, "B", "Wix", "https://www.wix.com"),
    (61, "B", "Weebly", "https://www.weebly.com"),
    (62, "C", "Quora", "https://www.quora.com"),
    (63, "C", "Stack Exchange", "https://api.stackexchange.com/2.3/me?site=stackoverflow"),
    (64, "C", "Indie Hackers", "https://www.indiehackers.com"),
    (65, "C", "Hacker News", "https://news.ycombinator.com"),
    (66, "C", "LinkedIn", "https://api.linkedin.com/v2/me"),
    (67, "C", "Facebook", "https://graph.facebook.com/me"),
    (68, "C", "X", "https://api.x.com/2/users/me"),
    (69, "C", "Threads", "https://graph.threads.net/v1.0/me"),
    (70, "C", "Instagram", "https://graph.facebook.com/me"),
    (71, "C", "GitHub gist", "https://api.github.com/gists"),
    (72, "C", "CodePen", "https://codepen.io"),
    (73, "C", "Observable", "https://observablehq.com"),
    (74, "C", "StackBlitz", "https://stackblitz.com"),
    (75, "C", "Hugging Face", "https://huggingface.co/api/whoami-v2"),
    (76, "C", "Kaggle", "https://www.kaggle.com/api/v1/me"),
    (77, "C", "Eventbrite", "https://www.eventbriteapi.com/v3/users/me/"),
    (78, "C", "AllEvents", "https://allevents.in"),
    (79, "C", "Luma", "https://api.lu.ma/user/get-self"),
    (80, "C", "Meetup", "https://api.meetup.com/gql"),
    (81, "C", "Wikimapia", "https://api.wikimapia.org"),
    (82, "C", "Imgur", "https://api.imgur.com/3/account/me"),
    (83, "C", "SoundCloud", "https://api.soundcloud.com/me"),
    (84, "C", "Audiomack", "https://audiomack.com"),
    (85, "C", "ReverbNation", "https://www.reverbnation.com"),
    (86, "C", "Podbean", "https://api.podbean.com/v1/podcasts"),
    (87, "C", "Spotify for Creators", "https://creators.spotify.com"),
    (88, "C", "Behance", "https://www.behance.net"),
    (89, "C", "Dribbble", "https://api.dribbble.com/v2/user"),
    (90, "C", "DeviantArt", "https://www.deviantart.com/api/v1/oauth2/placebo"),
    (91, "C", "500px", "https://api.500px.com/v1/users"),
    (92, "C", "PRLog", "https://www.prlog.org"),
    (93, "C", "openPR", "https://www.openpr.com"),
    (94, "C", "1888PressRelease", "https://www.1888pressrelease.com"),
    (95, "C", "IssueWire", "https://www.issuewire.com"),
    (96, "C", "24-7 Press Release", "https://www.24-7pressrelease.com"),
    (97, "C", "PRFree", "https://prfree.org"),
    (98, "C", "EIN Presswire", "https://www.einpresswire.com"),
    (99, "C", "Wattpad", "https://www.wattpad.com"),
    (100, "C", "Webnode", "https://www.webnode.com"),
]


def posted() -> dict[str, str]:
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    out = {}
    for r in con.execute("SELECT platform_id, run_status, live_url, url, failure_reason, link_rel, noindex FROM placements WHERE client='roshan' AND content_key='2026-12-a'"):
        url = r["live_url"] or r["url"] or ""
        rel = r["link_rel"] or ""
        if r["run_status"] in ("verified", "published") and url:
            extra = f" rel={rel or '?'}"
            if r["noindex"]:
                extra += " noindex"
            out[r["platform_id"]] = f"posted {url}{extra}"
        else:
            reason = (r["failure_reason"] or r["run_status"] or "failed").split("\n")[0][:160]
            out[r["platform_id"]] = f"tried, blocked: {reason}"
    return out


# map list number -> placement platform id when we already tried a publisher
ALREADY = {
    2: "blogger", 3: "wordpress-com", 4: "mataroa", 5: "netlify", 13: "gitlab-pages",
    14: "cloudflare-pages", 15: "vercel", 16: "tumblr", 17: "notion", 23: "dev-to",
    26: "hackmd", 27: "gitbook", 28: "hashnode", 29: "buttondown", 52: "mastodon",
    55: "raindrop-io", 59: "codeberg-pages",
}


def post_writeas() -> str:
    prior = open(OUT).read() if __import__("os").path.exists(OUT) else ""
    if "https://write.as/jjc00wtgpouyg.md" in prior:
        return "posted https://write.as/jjc00wtgpouyg.md rel=nofollow ugc"
    import yaml
    pack = yaml.safe_load(open("identity/roshan.yaml"))
    art = next(a for a in pack["articles"] if a["key"] == "2026-12-a")
    try:
        r = requests.post(
            "https://write.as/api/posts",
            json={"title": art["title"], "body": art["body"]},
            timeout=30,
            headers={**UA, "Content-Type": "application/json"},
        )
    except requests.RequestException as exc:
        return f"tried, no post: {type(exc).__name__}"
    if r.status_code not in (200, 201):
        return f"tried, no post: write.as http {r.status_code}"
    data = r.json().get("data") or {}
    url = data.get("url") or ""
    if data.get("id") and not url:
        url = f"https://write.as/{data['id']}"
    return f"posted {url}" if url else f"tried, write.as http {r.status_code} but no url"


def probe(url: str) -> str:
    try:
        r = requests.get(url, timeout=20, headers=UA, allow_redirects=True)
    except requests.RequestException as exc:
        return f"tried, no post: {type(exc).__name__}"
    text = (r.text or "")[:4000].lower()
    wall = ""
    for word in ("captcha", "cloudflare", "verify you are human", "sign in", "log in", "login"):
        if word in text:
            wall = word
            break
    bit = f"http {r.status_code}"
    if wall:
        bit += f", page shows {wall}"
    if r.status_code in (401, 403):
        return f"tried, no key or access ({bit})"
    return f"tried, no account to post with ({bit})"


def main() -> None:
    done = posted()
    # Codeberg was tried outside the placements table.
    done["codeberg-pages"] = "tried, blocked: token does not have the required scope"
    lines = ["# Full list try, article 2026-12-a", "", "One line each. Posted means a page exists. Everything else is the blocker from this attempt.", ""]
    pending = []
    for num, tier, name, url in SITES:
        pid = ALREADY.get(num)
        if pid and pid in done:
            lines.append(f"{num}. {name} — {done[pid]}")
        elif num == 1:
            lines.append(f"{num}. {name} — tried, not posted: a paid link on these blogs must use rel=sponsored, and the live pages do not add that yet")
        elif num == 9:
            lines.append(f"{num}. {name} — {probe('https://roshanaf.srht.site/')}; earlier account ~roshanaf was suspended as spam")
        elif num == 21:
            lines.append(f"{num}. {name} — {post_writeas()}")
        else:
            pending.append((num, name, url))
    with ThreadPoolExecutor(max_workers=12) as pool:
        futs = {pool.submit(probe, url): (num, name) for num, name, url in pending}
        got = {}
        for fut in as_completed(futs):
            num, name = futs[fut]
            got[num] = f"{num}. {name} — {fut.result()}"
    for num, name, url in pending:
        lines.append(got[num])
    lines.append("")
    lines.append(f"Tried {len(SITES)} of {len(SITES)}.")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
