# Probe summary (2026-11-13 18:45)

220 platforms probed in 41.3 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 94 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 62 (other SSO, invisible checks)
- **Runner skips today:** 1 visible captcha, 26 bot wall; phone only 2, paid only 1, Apple ID 1
- **Needs a fix to the catalog:** 27; dead sites: 6

| Route | Rows | Meaning |
|---|---:|---|
| `api_ready` | 16 | API credentials already in backlink-runner/.env |
| `google_account` | 5 | The product is a Google account itself (Sites, Docs, Drive...): the client's Google profile is the account |
| `apple_account` | 1 | Needs an Apple ID (Apple ID creation needs a phone and an Apple device check) |
| `sso_google` | 47 | Sign up with Google offered: unattended via the client's logged-in Chrome profile |
| `sso_other` | 46 | Only other SSO (GitHub/Microsoft/Apple/Facebook/LinkedIn) offered |
| `form_clean` | 26 | Plain signup form, no captcha seen: unattended form fill + catch-all inbox |
| `form_invisible_check` | 16 | Form with an invisible/background check script (reCAPTCHA v3, Turnstile managed...): try unattended, outcome unproven |
| `blocked_challenge` | 1 | Visible captcha on the signup form and no SSO: runner skips |
| `blocked_botwall` | 26 | Bot wall (Cloudflare/DataDome/Akamai, or a fake 403/404) even in a visible browser: runner skips |
| `phone_only` | 2 | Signup is by phone number only: needs the client's real number |
| `paid_only` | 1 | Accounts are paid: skipped unless the client pays |
| `needs_review` | 20 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |
| `unreachable` | 7 | Page failed to load |
| `dead_site` | 6 | Site no longer exists (marked dead in the catalog) |

Signup forms with a phone field: 7. Text flags: asks_card 8, magic_link 1.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## api_ready (16)
Buttondown, Cloudflare Pages, Codeberg Pages, Dev.to, GitBook, GitLab Pages, HackMD, Hashnode, Mastodon, Mataroa, Netlify, Notion, Raindrop.io, Telegra.ph, Tumblr, Vercel

## google_account (5)
Blogger, Google Docs/Slides (published), Google Drive shared files, Google Sites, YouTube

## apple_account (1)
Apple Business Connect

## sso_google (47)
Academia.edu, AllEvents, AmbitionBox, Answers.com, Archive.org, Bing Places, Canva (published sites), Crunchbase, Disqus, Dropbox Paper, Eventbrite, Evernote public notes, Fandom, Feedspot, Giphy, Glide, Google Business Profile, Imgur, Infogram, Issuu, LinkedIn Articles, LinkedIn Newsletters, Linktree, Looker Studio public reports, Miro public boards, Mix, OpenStreetMap, Padlet, Piktochart, Pitch, Prezi, Reddit, Simdif, Sitejabber, Slides.com, SlideShare, Spreaker, uCoz, Venngage, Vimeo, Wistia, Wix, WordPress.com, X, Xing, Yola, Zoho Sites

## sso_other (46)
Appy Pie, Behance, BizSugar, Bravenet, Campsite.bio, Craft.co, Dorik, FlipHTML5, Foursquare, Framer, Genially, Gravatar, Growth.org, HackerNoon, Hive Blog, i-Newswire, Instapaper, Jimdo, Joomag, Listen Notes, Minds, Mozello, OneDrive shared files, Owler, PeakD, Podbean, Podchaser, PRFree, Scoop.it, Scribd, SimpleSite, Site123, SoundCloud, Spiceworks, Strikingly, Tapatalk, Taplink, Tildes, Trustpilot, Ucraft, Visme, Voog, Webador, Webnode, Webwave, Yumpu

## form_clean (26)
About.me, Audioboom, Beacons, Brownbook, Buzzsprout, Calameo, Discord, Docdroid, Dun & Bradstreet, Facebook, Lemmy, Mixcloud, Odysee, Pinterest, Pressbox, PRLog, Quora, Rentry, Rumble, Substack, Threads, Tilda, uKit, Wikidot, Wikimapia, ZoomInfo

## form_invisible_check (16)
500px, BibSonomy, Bit.ai, Carrd, Dribbble, Flickr, Flipboard, GrowthHackers, Mailchimp Landing Pages, NewsWireToday, OpenPR, Pearltrees, Plurk, PodOmatic, Waze, Weebly

## blocked_challenge (1)
PR.com

## blocked_botwall (26)
Bear Blog, Beehiiv, Bio.link, ChamberofCommerce.com, Comparably, Cylex, Diigo, Dreamwidth, Europages, Fark, Folkd, GitHub Pages, Glassdoor, Indeed Company Pages, Kompass, Lnk.bio, Mapcarta, Medium, Pastebin, Pixelfed, ResearchGate, Speaker Deck, Start.me, Vocal Media, Webflow, Wellfound

## phone_only (2)
Telegram, VK

## paid_only (1)
Write.as

## needs_review (20)
Bluesky, Castbox, ClickPress, Dailymotion, Diaspora, Digg, Gamma, HERE WeGo, Hotfrog, HubSpot Free CMS, IM Creator, MapQuest, NewsBreak, Opendi, Paragraph, PeerTube, PubHTML5, Softr, Symbaloo, WebStarts

## unreachable (7)
AuthorSTREAM, Bubble, Coda, HubPages, LiveJournal, Over-blog, TikTok

## dead_site (6)
Angelfire, Ask.fm, Bloglovin, Free-Press-Release.com, Tripod, Webs
