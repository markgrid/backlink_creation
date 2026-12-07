# Top 100 repeatable backlink platforms (no editor approval)

Every site here lets **us publish new content again and again** with a link to the brand. No editor decides. Directories, citations and profiles are left out, because they give one link once.

**Ranking:** link value to Google first (follow > nofollow > noindex), then how easy it is to automate. "Proven" means a live Roshan link was found on the public page. "Typical" is my judgment for that kind of site, not tested. All 100 sites loaded on 26 Nov 2026.

## Summary

| Tier | Sites | API or git (automate) | Browser automation | Manual |
|---|---:|---:|---:|---:|
| Tier A | 20 | 16 | 4 | 0 |
| Tier B | 41 | 27 | 14 | 0 |
| Tier C | 39 | 15 | 21 | 3 |
| **Total** | **100** | **58** | **39** | **3** |

## The 50-links-a-month setup per brand

- Pick about **17 platforms from Tier A** (one account or site per brand on each).
- Publish **3 real posts or pages a month on each** = about **50 links a month**.
- Start with the ones already working: our 5 blogs, Mataroa, Netlify, GitLab Pages, Vercel, Tumblr (API keys pass). Then build Blogger and WordPress.com API scripts.
- Add Tier B for reach (Pinterest, YouTube, Medium, Write.as, documents) when the brand has the content.

**Know this before promising numbers:**
- Google gives most credit to the **first** link from each website. The 2nd and 3rd post on the same blog each month add less, but they keep the content fresh and indexed.
- Every post must be a real, useful article. Mass thin posts can get the account banned (SourceHut suspended our Roshan account as spam) and count as spam with Google.
- Each brand needs its own account or site per platform.

| # | Tier | Site | URL | What you publish | Link type | Automation route | Note |
|---:|---|---|---|---|---|---|---|
| 1 | A | Our 5 own blogs | https://www.aicitationreport.blog | Article | Follow (proven, 15/15 live) | API (Sanity) - built | Script works; needs per-client profile. Mark paid links sponsored |
| 2 | A | Blogger | https://www.blogger.com | Blog post | Follow (proven) | API (Blogger v3, Google OAuth) | One blog per brand; API script to build |
| 3 | A | WordPress.com | https://wordpress.com | Blog post | Follow (proven) | API (WordPress.com REST, OAuth) | One site per brand; API script to build |
| 4 | A | Mataroa | https://mataroa.blog | Blog post | Follow (proven) | API - key works | Publisher script exists |
| 5 | A | Netlify | https://www.netlify.com | New page on a brand mini-site | Follow (proven) | API - key works | Publisher script exists; add pages, not new sites |
| 6 | A | Render | https://render.com | New page on a static site | Follow (proven) | Git push | Deploy from a repo |
| 7 | A | Neocities | https://neocities.org | New page on a site | Follow (proven) | API (Neocities upload API) | Free 1 GB |
| 8 | A | Google Sites | https://sites.google.com | New page on a site | Follow (proven) | Browser only | No public API |
| 9 | A | SourceHut Pages | https://srht.site | New page on a site | Follow (proven) | API (hut CLI / tarball upload) | Account was suspended as spam once; keep content real |
| 10 | A | Strikingly | https://www.strikingly.com | Blog post on site | Follow (proven) | Browser only | Free plan limits |
| 11 | A | SimDif | https://www.simdif.com | New page | Follow (proven) | Browser only | Free plan page limit |
| 12 | A | GitHub Pages | https://pages.github.com | New page on a site | Follow (typical for Pages sites) | API / git | GitHub blocked our signup; person creates account |
| 13 | A | GitLab Pages | https://about.gitlab.com | New page on a site | Follow (typical) | API - key works | Publisher script exists |
| 14 | A | Cloudflare Pages | https://pages.cloudflare.com | New page on a site | Follow (typical) | API - key works | Our Roshan page timed out once; recheck |
| 15 | A | Vercel | https://vercel.com | New page on a site | Follow (typical) | API - key works | Publisher script exists |
| 16 | A | Tumblr | https://www.tumblr.com | Post | Follow in post body (typical); not confirmed | API - key works | Publisher script exists; link not yet checked |
| 17 | A | Notion public pages | https://www.notion.so | Public page | Unknown; check | API - key works (parent page ID missing) | Fill NOTION_PARENT_PAGE_ID |
| 18 | A | Hatena Blog | https://hatenablog.com | Blog post | Unknown; check | API (AtomPub) | Captcha at signup; person creates account |
| 19 | A | LiveJournal | https://www.livejournal.com | Post | Nofollow + noindex (proven) | API (XML-RPC) | Low until page gets indexed |
| 20 | A | Carrd | https://carrd.co | Section on one-page site | Follow (proven) | Browser only | Free: 3 sites; update, not many new links |
| 21 | B | Write.as | https://write.as | Post | Nofollow (proven) | API | Clean, fast |
| 22 | B | Zenn | https://zenn.dev | Article | Nofollow (proven) | Git sync from GitHub | Tech topics only |
| 23 | B | Dev.to | https://dev.to | Article | Noindex for new authors (proven) | API - key works | Improves as the account gains history |
| 24 | B | Medium | https://medium.com | Article | Nofollow (typical) | Browser (API closed to new tokens) | Huge reach; bot check |
| 25 | B | Substack | https://substack.com | Newsletter post | Follow in post (typical); not confirmed | Browser only | Not created in our run |
| 26 | B | HackMD | https://hackmd.io | Public note | Unknown; Roshan page broke | API - key works | Publish as public |
| 27 | B | GitBook | https://www.gitbook.com | Docs page | Unknown; check | API - key works | Good for guides |
| 28 | B | Hashnode | https://hashnode.com | Article | Nofollow (typical) | API needs paid Pro plan now | Browser if free |
| 29 | B | Buttondown | https://buttondown.com | Newsletter archive post | Unknown; check | API - key works | Public archive must be on |
| 30 | B | Vocal Media | https://vocal.media | Story | Nofollow (typical) | Browser only | Blocked from Afghanistan |
| 31 | B | Dreamwidth | https://www.dreamwidth.org | Post | Unknown | API (XML-RPC) | Signup refused our script |
| 32 | B | Bear Blog | https://bearblog.dev | Post | Unknown | Browser only | Lightweight blog |
| 33 | B | Edublogs | https://edublogs.org | Post | Unknown | Browser (WordPress based) | Education topics |
| 34 | B | Paragraph | https://paragraph.com | Post | Unknown | Browser only | Web3 audience |
| 35 | B | Beehiiv | https://www.beehiiv.com | Newsletter post | Unknown | API (posts on paid plans) | Browser on free |
| 36 | B | Qiita | https://qiita.com | Article | Unknown; Roshan page removed | API | Tech only; real content needed |
| 37 | B | note.com | https://note.com | Post | Unknown | Browser only | Japanese audience |
| 38 | B | Ameba Blog | https://www.ameba.jp | Post | Unknown; Roshan page removed | Browser only | Japanese audience |
| 39 | B | Steemit / Hive | https://steemit.com | Post | Unknown | API (Hive) | Crypto audience |
| 40 | B | Pinterest | https://www.pinterest.com | Pin linking to a page | Profile follow (proven); pins nofollow (typical) | API (needs app approval) | Strong for images and products |
| 41 | B | YouTube | https://www.youtube.com | Video + description link | Nofollow (proven) | API (Data API upload) | Needs real video |
| 42 | B | Dailymotion | https://www.dailymotion.com | Video | Nofollow (proven) | API | Needs real video |
| 43 | B | Flickr | https://www.flickr.com | Photo + description | Nofollow (typical) | API | Captcha at signup |
| 44 | B | SlideShare | https://www.slideshare.net | Deck | Nofollow (typical) | Browser only | Bot check |
| 45 | B | Speaker Deck | https://speakerdeck.com | Deck | Unknown | Browser only | Bot check |
| 46 | B | Scribd | https://www.scribd.com | Document | Nofollow (typical) | Browser only |  |
| 47 | B | Calameo | https://www.calameo.com | Document | Unknown | API | Captcha at signup |
| 48 | B | Yumpu | https://www.yumpu.com | Document | Unknown | API | Captcha at signup |
| 49 | B | Google Docs (published) | https://docs.google.com | Published doc | Nofollow (typical) | API (Drive/Docs) | Easy to automate |
| 50 | B | Zenodo | https://zenodo.org | Record/report | Noindex (proven) | API | Research-style content only |
| 51 | B | Internet Archive | https://archive.org | Item | Noindex (proven) | API (S3 keys) | Low value |
| 52 | B | Mastodon | https://mastodon.social | Post | Nofollow (typical) | API - key works | rel=me profile link |
| 53 | B | Bluesky | https://bsky.app | Post | Unknown | API (AT Protocol) | Captcha at signup |
| 54 | B | Reddit | https://www.reddit.com | Post in relevant subreddit | Nofollow (typical); Roshan post removed | API (strict self-promo rules) | Only genuine posts |
| 55 | B | Raindrop.io | https://raindrop.io | Public bookmark | Follow per Yash; broken in our check | API - key works |  |
| 56 | B | Instapaper | https://www.instapaper.com | Public bookmark | Follow per Yash; no link in our check | API |  |
| 57 | B | Pearltrees | https://www.pearltrees.com | Collection item | Follow per Yash; no link in our check | Browser only |  |
| 58 | B | Diigo | https://www.diigo.com | Bookmark | Unknown | API | Bot check |
| 59 | B | Codeberg Pages | https://codeberg.page | New page on a site | Follow (typical) | API (token needs repo scope) | Token currently lacks scope |
| 60 | B | Wix (blog) | https://www.wix.com | Blog post on site | Unknown; blocked in our run | Browser only | Bot check at signup |
| 61 | B | Weebly (blog) | https://www.weebly.com | Blog post on site | Unknown; blocked in our run | Browser only | Bot check at signup |
| 62 | C | Quora | https://www.quora.com | Answer | Nofollow (typical) | Browser/manual | Answers must be genuine |
| 63 | C | Stack Exchange | https://stackexchange.com | Answer | Nofollow (typical) | Manual | Real answers only |
| 64 | C | Indie Hackers | https://www.indiehackers.com | Post | Noindex/nofollow (proven) | Manual | Founder topics |
| 65 | C | Hacker News | https://news.ycombinator.com | Show HN / link post | Nofollow (typical) | Manual | Roshan item removed |
| 66 | C | LinkedIn Articles | https://www.linkedin.com | Article | Nofollow (typical) | Browser (API needs approval) | Client-owned account |
| 67 | C | Facebook Page | https://www.facebook.com | Post | Nofollow (typical) | API (Graph, app review) | Client-owned |
| 68 | C | X | https://x.com | Post | Nofollow (typical) | API (paid tiers) | Client-owned |
| 69 | C | Threads | https://www.threads.com | Post | Nofollow (typical) | API | Client-owned |
| 70 | C | Instagram | https://www.instagram.com | Post | No clickable links in posts | API (business) | Profile link only |
| 71 | C | GitHub repo / Gist | https://github.com | README or gist | Nofollow (typical) | API | Dev content only |
| 72 | C | CodePen | https://codepen.io | Pen | Unknown | Browser | Dev content only |
| 73 | C | Observable | https://observablehq.com | Notebook | Nofollow (proven) | Browser | Data content only |
| 74 | C | StackBlitz | https://stackblitz.com | Project | Nofollow (proven) | Browser | Dev content only |
| 75 | C | Hugging Face | https://huggingface.co | Space or model card | Unknown | API | AI content only |
| 76 | C | Kaggle | https://www.kaggle.com | Notebook | Profile link not allowed (proven) | API | Data content only |
| 77 | C | Eventbrite | https://www.eventbrite.com | Event page | Noindex (proven) | API | Real events only |
| 78 | C | AllEvents | https://allevents.in | Event | Follow (proven, organizer profile) | Browser | Real events only |
| 79 | C | Luma | https://lu.ma | Event page | Unknown | API | Real events only |
| 80 | C | Meetup | https://www.meetup.com | Event | Unknown | API (paid organizer) | Real events only |
| 81 | C | Wikimapia | https://wikimapia.org | Place | Nofollow (proven) | Browser | Real locations only |
| 82 | C | Imgur | https://imgur.com | Image post | Unknown | API | Login failed for our script |
| 83 | C | SoundCloud | https://soundcloud.com | Track + description | Unknown | API (restricted) | Audio content |
| 84 | C | Audiomack | https://audiomack.com | Track | Follow (proven, profile) | Browser | Audio content |
| 85 | C | ReverbNation | https://www.reverbnation.com | Track/update | Follow (proven, profile) | Browser | Music content |
| 86 | C | Podbean | https://www.podbean.com | Podcast episode | Unknown | API | Audio content |
| 87 | C | Spotify for Creators | https://creators.spotify.com | Podcast episode | Unknown | RSS | Audio content |
| 88 | C | Behance | https://www.behance.net | Project | Noindex (proven) | Browser | Design content |
| 89 | C | Dribbble | https://dribbble.com | Shot | Unknown; Roshan page removed | Browser | Design content |
| 90 | C | DeviantArt | https://www.deviantart.com | Artwork | Unknown; Roshan page removed | API | Art content |
| 91 | C | 500px | https://500px.com | Photo | Follow per Yash; no link in our check | Browser | Photo content |
| 92 | C | PRLog | https://www.prlog.org | Press release | Nofollow (typical) | Browser | Only with real news |
| 93 | C | openPR | https://www.openpr.com | Press release | Unknown | Browser (no account) | Only with real news |
| 94 | C | 1888PressRelease | https://www.1888pressrelease.com | Press release | Unknown | Browser | Only with real news |
| 95 | C | IssueWire | https://www.issuewire.com | Press release | Unknown | Browser | Only with real news |
| 96 | C | 24-7 Press Release | https://www.24-7pressrelease.com | Press release | Unknown | Browser | Only with real news |
| 97 | C | PRFree | https://prfree.org | Press release | Unknown | Browser | Only with real news |
| 98 | C | EIN Presswire (free tier) | https://www.einpresswire.com | Press release | Unknown | Browser | Free tier is limited |
| 99 | C | Wattpad | https://www.wattpad.com | Story | Unknown | Browser | Fiction audience |
| 100 | C | Webnode | https://www.webnode.com | Page on site | Unknown | Browser only | Free plan limits |
