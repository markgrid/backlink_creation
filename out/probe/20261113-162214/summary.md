# Probe summary (2026-11-13 17:56)

220 platforms probed in 54.2 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 81 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 59 (other SSO, invisible checks)
- **Runner skips today:** 1 visible captcha, 23 bot wall
- **Needs a fix to the catalog:** 50; dead sites: 6

| Route | Rows | Meaning |
|---|---:|---|
| `api_ready` | 16 | API credentials already in backlink-runner/.env |
| `google_account` | 4 | The product is a Google account itself (Sites, Docs, Drive...): the client's Google profile is the account |
| `sso_google` | 39 | Sign up with Google offered: unattended via the client's logged-in Chrome profile |
| `sso_other` | 44 | Only other SSO (GitHub/Microsoft/Apple/Facebook/LinkedIn) offered |
| `form_clean` | 22 | Plain signup form, no captcha seen: unattended form fill + catch-all inbox |
| `form_invisible_check` | 15 | Form with an invisible/background check script (reCAPTCHA v3, Turnstile managed...): try unattended, outcome unproven |
| `blocked_challenge` | 1 | Visible captcha on the signup form and no SSO: runner skips |
| `blocked_botwall` | 23 | Bot wall (Cloudflare/DataDome/Akamai, or a fake 403/404) even in a visible browser: runner skips |
| `needs_review` | 41 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |
| `unreachable` | 9 | Page failed to load |
| `dead_site` | 6 | Site no longer exists (marked dead in the catalog) |

Signup forms with a phone field: 7. Text flags: asks_card 8, magic_link 1.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## api_ready (16)
Buttondown, Cloudflare Pages, Codeberg Pages, Dev.to, GitBook, GitLab Pages, HackMD, Hashnode, Mastodon, Mataroa, Netlify, Notion, Raindrop.io, Telegra.ph, Tumblr, Vercel

## google_account (4)
Blogger, Google Docs/Slides (published), Google Drive shared files, Google Sites

## sso_google (39)
Answers.com, Archive.org, Bing Places, Canva (published sites), Crunchbase, Disqus, Dropbox Paper, Eventbrite, Fandom, Feedspot, Giphy, Glide, Google Business Profile, Imgur, Infogram, Issuu, LinkedIn Articles, LinkedIn Newsletters, Linktree, Looker Studio public reports, Miro public boards, Mix, OpenStreetMap, Padlet, Piktochart, Pitch, Prezi, Reddit, Simdif, Sitejabber, Spreaker, uCoz, Venngage, Vimeo, Wix, WordPress.com, Xing, Yola, Zoho Sites

## sso_other (44)
Appy Pie, Behance, BizSugar, Bravenet, Campsite.bio, Craft.co, Dorik, FlipHTML5, Foursquare, Framer, Genially, Gravatar, Growth.org, HackerNoon, Hive Blog, i-Newswire, Instapaper, Jimdo, Joomag, Listen Notes, Minds, Mozello, OneDrive shared files, Owler, Podbean, Podchaser, PRFree, Scoop.it, Scribd, SimpleSite, Site123, SoundCloud, Strikingly, Tapatalk, Taplink, Tildes, Trustpilot, Ucraft, Visme, Voog, Webador, Webnode, Webwave, Yumpu

## form_clean (22)
About.me, Audioboom, Beacons, Brownbook, Buzzsprout, Calameo, Docdroid, Dun & Bradstreet, Facebook, Lemmy, Pinterest, Pressbox, PRLog, Quora, Rentry, Rumble, Substack, Threads, Tilda, uKit, Wikidot, ZoomInfo

## form_invisible_check (15)
BibSonomy, Bit.ai, Carrd, Dribbble, Flickr, Flipboard, GrowthHackers, Mailchimp Landing Pages, NewsWireToday, OpenPR, Pearltrees, Plurk, PodOmatic, Waze, Weebly

## blocked_challenge (1)
PR.com

## blocked_botwall (23)
Bear Blog, Beehiiv, Bio.link, ChamberofCommerce.com, Comparably, Cylex, Diigo, Dreamwidth, Europages, Fark, Folkd, GitHub Pages, Kompass, Lnk.bio, Medium, Pastebin, Pixelfed, ResearchGate, Speaker Deck, Start.me, Vocal Media, Webflow, Wellfound

## needs_review (41)
500px, Academia.edu, AllEvents, AmbitionBox, Apple Business Connect, Bluesky, Castbox, ClickPress, Dailymotion, Diaspora, Digg, Discord, Evernote public notes, Gamma, Glassdoor, HERE WeGo, Hotfrog, HubSpot Free CMS, IM Creator, Indeed Company Pages, Mapcarta, MapQuest, Mixcloud, NewsBreak, Odysee, Opendi, Paragraph, PeakD, PeerTube, PubHTML5, SlideShare, Softr, Symbaloo, Telegram, VK, WebStarts, Wikimapia, Wistia, Write.as, X, YouTube

## unreachable (9)
AuthorSTREAM, Bubble, Coda, HubPages, LiveJournal, Over-blog, Slides.com, Spiceworks, TikTok

## dead_site (6)
Angelfire, Ask.fm, Bloglovin, Free-Press-Release.com, Tripod, Webs
