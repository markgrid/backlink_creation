# Probe summary (2026-11-13 15:59)

220 platforms probed in 49.0 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 61 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 49 (other SSO, invisible checks)
- **Runner skips today:** 1 visible captcha, 21 bot wall
- **Needs a fix to the catalog:** 84; dead sites: 4

| Route | Rows | Meaning |
|---|---:|---|
| `api_ready` | 16 | API credentials already in backlink-runner/.env |
| `google_account` | 4 | The product is a Google account itself (Sites, Docs, Drive...): the client's Google profile is the account |
| `sso_google` | 25 | Sign up with Google offered: unattended via the client's logged-in Chrome profile |
| `sso_other` | 37 | Only other SSO (GitHub/Microsoft/Apple/Facebook/LinkedIn) offered |
| `form_clean` | 16 | Plain signup form, no captcha seen: unattended form fill + catch-all inbox |
| `form_invisible_check` | 12 | Form with an invisible/background check script (reCAPTCHA v3, Turnstile managed...): try unattended, outcome unproven |
| `blocked_challenge` | 1 | Visible captcha on the signup form and no SSO: runner skips |
| `blocked_botwall` | 21 | Bot wall (Cloudflare/DataDome/Akamai, or a fake 403/404) even in a visible browser: runner skips |
| `needs_review` | 77 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |
| `unreachable` | 7 | Page failed to load |
| `dead_site` | 4 | Site no longer exists (marked dead in the catalog) |

Signup forms with a phone field: 5. Text flags: asks_card 8.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## api_ready (16)
Buttondown, Cloudflare Pages, Codeberg Pages, Dev.to, GitBook, GitLab Pages, HackMD, Hashnode, Mastodon, Mataroa, Netlify, Notion, Raindrop.io, Telegra.ph, Tumblr, Vercel

## google_account (4)
Blogger, Google Docs/Slides (published), Google Drive shared files, Google Sites

## sso_google (25)
Canva (published sites), Crunchbase, Disqus, Fandom, Feedspot, Giphy, Glide, Google Business Profile, Imgur, Infogram, Issuu, LinkedIn Articles, LinkedIn Newsletters, Looker Studio public reports, OpenStreetMap, Padlet, Piktochart, Prezi, Simdif, Spreaker, Venngage, Vimeo, Wix, Xing, Zoho Sites

## sso_other (37)
Appy Pie, Behance, BizSugar, Bravenet, Campsite.bio, Craft.co, Dorik, Foursquare, Framer, Genially, Gravatar, Growth.org, Hive Blog, i-Newswire, Jimdo, Joomag, Listen Notes, Mozello, Owler, Podbean, Podchaser, PRFree, Scoop.it, Scribd, SimpleSite, Site123, SoundCloud, Strikingly, Tapatalk, Taplink, Tildes, Trustpilot, Ucraft, Visme, Voog, Webnode, Webwave

## form_clean (16)
About.me, Audioboom, Beacons, Brownbook, Buzzsprout, Docdroid, Dun & Bradstreet, Facebook, Pinterest, Pressbox, PRLog, Quora, Rentry, Substack, Tilda, Wikidot

## form_invisible_check (12)
Carrd, Dribbble, Flickr, Flipboard, GrowthHackers, Mailchimp Landing Pages, NewsWireToday, Pearltrees, Plurk, PodOmatic, Waze, Weebly

## blocked_challenge (1)
PR.com

## blocked_botwall (21)
Bear Blog, Beehiiv, Bio.link, ChamberofCommerce.com, Comparably, Cylex, Diigo, Dreamwidth, Fark, Folkd, GitHub Pages, Kompass, Lnk.bio, Medium, Pastebin, Pixelfed, Speaker Deck, Start.me, Vocal Media, Webflow, Wellfound

## needs_review (77)
500px, Academia.edu, AllEvents, AmbitionBox, Answers.com, Apple Business Connect, Archive.org, BibSonomy, Bing Places, Bit.ai, Bloglovin, Bluesky, Calameo, Castbox, ClickPress, Coda, Dailymotion, Diaspora, Digg, Discord, Dropbox Paper, Europages, Eventbrite, Evernote public notes, FlipHTML5, Gamma, Glassdoor, HackerNoon, HERE WeGo, Hotfrog, HubSpot Free CMS, IM Creator, Indeed Company Pages, Instapaper, Lemmy, Linktree, Mapcarta, MapQuest, Minds, Miro public boards, Mix, Mixcloud, NewsBreak, Odysee, OneDrive shared files, Opendi, OpenPR, Paragraph, PeakD, PeerTube, Pitch, PubHTML5, Reddit, ResearchGate, Rumble, Sitejabber, Slides.com, SlideShare, Softr, Spiceworks, Symbaloo, Telegram, Threads, uCoz, uKit, VK, Webador, Webs, WebStarts, Wikimapia, Wistia, WordPress.com, Write.as, X, Yola, YouTube, Yumpu

## unreachable (7)
AuthorSTREAM, Bubble, HubPages, LiveJournal, Over-blog, TikTok, ZoomInfo

## dead_site (4)
Angelfire, Ask.fm, Free-Press-Release.com, Tripod
