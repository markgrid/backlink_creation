# Monthly publishing setup

Roshan’s December 2026 articles are written and sitting behind the publish gate. Nothing new was posted. A person has to approve the text and put Roshan’s own platform keys in place before a public post can go out.

## What was built

| Piece | Path |
|---|---|
| Per-client keys | `common/env.py` reads `vault/clients/<client>.env` when a client is active. Platform tokens do not fall back to `.env`. OpenRouter and OAuth app ids still come from `.env`. |
| Three topics a month | `content/monthly.py` (`2026-12-a`, `2026-12-b`, `2026-12-c`) |
| Fact check | `content/article_check.py` (one link, brand or URL anchor, approved numbers only, overlap cap) |
| Writer | `content/write_monthly.py` (OpenRouter, content model, retries) |
| Pace | `content/schedule.py` (days 4, 14 and 24; one new item per platform per day; three per month) |
| Report | `content/report.py` → `out/<client>-monthly-<YYYY-MM>.md` |
| Commands | `runner/__main__.py`: `onboard`, `monthly`, `oauth`, `selftest` |
| Blogger | `lanes/api/blogger.py` (API v3, draft via `isDraft=true`) |
| WordPress.com | `lanes/api/wpcom.py` (REST, draft status) |
| How to run a client | `docs/MONTHLY-PUBLISHING.md` |
| Own blogs, next month | `offpage-runner2/lanes/own_sites/plan.py` `build_monthly`, CLI `--client` and `--month` |

Offline checks: `./run selftest` and, in offpage-runner2, `python3 -m lanes.own_sites selftest`. Both passed.

## December articles (not published)

Saved in `identity/roshan.yaml` with `review: TODO`. `approved` is still true. The old `intro-2026-11` article was left as it was.

| Key | Title | Anchor on the base article |
|---|---|---|
| 2026-12-a | A telecom operator's coverage and subscriber figures are claims, not an audit | Roshan |
| 2026-12-b | Why Awards, Big Investment and a Single Shareholder Don't Settle the Question | roshan.af |
| 2026-12-c | Five Checks for Describing a Telecom's Services and Support | Roshan Afghanistan |

Each of the six platforms has its own title and body (Mataroa, Netlify, GitLab Pages, Vercel, Tumblr, Cloudflare Pages). Full text is in the pack. The dry run, which sent nothing, is in `out/roshan-2026-12-dry-run.txt`. Every platform printed `not publishable yet, TODO left in`.

Publish stays closed until a person deletes those three `TODO` lines.

## Which platforms are live for Roshan

Checked logged out on 26 Nov 2026. A link here is an older placement, not one of the December articles.

Ready to publish on the shared ops keys (`./run check-publish`): Mataroa, Netlify, GitLab Pages, Vercel, Tumblr, Cloudflare Pages, plus Dev.to, Telegraph, HackMD, Mastodon, GitBook, Buttondown and Raindrop. OpenRouter is working. Content model is Claude Sonnet.

Live and dofollow, page not noindex:

- Mataroa, Netlify, Vercel, Tumblr, Cloudflare Pages
- Also Dev.to, GitBook, Telegraph, Firebase Hosting, Surge, SourceHut Pages

Live but not counted as a clean follow link: Buttondown, Giphy, HackMD and Linktree are noindex. HackMD is also nofollow. Issuu and Slides are nofollow. Mix and Miro showed no link. Raindrop returned 404.

GitLab Pages: the key works. There is no live placement in the store yet.

Own blogs: the original 15 posts are live, HTTP 200, noindex false, `rel="noopener noreferrer"` (not `sponsored`). Log: `out/own-sites-verify-2026-11-26.txt`.

Blogger and WordPress.com: the publishers are in the tree. Neither has a token, so no draft was sent.

## Waiting on a person

1. Read the three December articles in `identity/roshan.yaml` (and the platform overrides under each one). Delete the `TODO` on the ones you accept. Leave `approved: true`.
2. Roshan has no `vault/clients/roshan.env`. The shared `.env` keys work, and this pipeline will not use them to post for a client. Create Roshan’s own accounts and save the tokens. `./run onboard --client roshan` lists every missing name.
3. Blogger: open `./run oauth --platform blogger --client roshan`, approve once, rerun with `--code`. Then set `BLOGGER_BLOG_ID` in the client file. Roshan’s blog is `roshanaf-telecom.blogspot.com`.
4. WordPress.com: `./run oauth --platform wordpress-com --client roshan`, then set `WPCOM_SITE` (Roshan’s site is `roshan834.wordpress.com`).
5. After the TODO lines are gone and the client file has keys, run once a day: `./run monthly --client roshan --month 2026-12 --go --public`. That posts one article (the 4th, then the 14th, then the 24th) and checks links from the day before.
6. Own blogs, December set: `python3 -m lanes.own_sites plan --client roshan --month 2026-12` already works (15 new keys, 3 per site). Do not publish them yet. A paid link on these sites must be `rel="sponsored"`, and the live renderer only does that for markgrid.ai. Publishing is refused on purpose. Do not push the llm-blog repo. The daily poster picks up Sanity posts on its own schedule, which is why a sponsored link has to be possible before anything is written there.
7. Not in this pipeline, and not attempted: Google Sites, Strikingly, SimDif, Carrd, and any site that needs a captcha, a phone check or a new signup. Notion still needs `NOTION_PARENT_PAGE_ID`. Hashnode still needs a paid plan.

The Roshan fix list was not edited.
