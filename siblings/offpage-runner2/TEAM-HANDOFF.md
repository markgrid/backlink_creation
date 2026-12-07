# Team handoff — Roshan off-page automation

Written **7 December 2026**. This is the document to read first.

The client is **Roshan** (Telecom Development Company Afghanistan). The public site every placement should link to is **https://www.roshan.af/**. A backlink counts only after someone opens the page **logged out** and sees a clickable link to that URL. A filled form, a saved pitch, or a robot saying “done” is not a live backlink.

This file is the map. The lists, the recorded live URLs, the 555-row scoreboard, the guest-post queue, and the live-desk log are copied into **`share/`** so they travel with the repo. Raw Chrome profiles, API keys, and the 2.7 GB of per-run screenshots stay out of git on purpose. See [Secrets](#secrets).

Older notes (`HANDOFF.md`, `LOCAL-HANDOFF.md`, `README.md`) describe the state on **17 November 2026**. Use them for history. Use this file for what exists now.

---

## 1. Which folder is which

There are four folders. They are **not** four copies of the same thing.

| Folder | What it is | Use it for |
|---|---|---|
| **`offpage-runner`** | The live system. Catalogs, API publishers, Claude Max signup bot, Chrome profile, vault, recipes, and the live desk. | Running anything. This is the source of truth. |
| **`offpage-cursor`** | The Cursor Agent signup bot. It prepares each task by calling into `offpage-runner`, then drives its own Chrome. | The second browser bot. Do not merge it into the runner. |
| **`offpage-runner2`** | A **17 November 2026 snapshot** of an earlier runner, plus the own-site blog lane (`lanes/own_sites/`), plus a copy of this December handoff and `share/`. | The five owned blogs. It does **not** contain the December desk, the Claude signup engine, or the current Chrome profile. |
| **`offpage-cursor2`** | A **17 November 2026 snapshot** of the Cursor bot, plus this handoff and `share/`. | Reading. The runnable Cursor bot is `offpage-cursor`. |

If you only clone `offpage-runner2` and `offpage-cursor2`, you get the lists, the scoreboard, and the old snapshot code. You do **not** get `engine/`, `handoff/`, `profiles/roshan`, or `vault/`. Those live in `offpage-runner` and `offpage-cursor` on the server. Copy those two folders as well, or the teammate cannot continue a run.

Suggested layout on a new machine:

```
offpage-runner/     live code + vault + profiles
offpage-cursor/     Cursor bot
```

`offpage-runner2` and `offpage-cursor2` are the packs prepared so the lists and this write-up can be pushed even before the full live trees are.

---

## 2. What “done” means, in one page

Three different numbers get mixed up. They are not the same.

| Number | What it actually is | Where |
|---:|---|---|
| **147 listed URLs** | The shareable inventory of pages we recorded as Roshan placements: 71 newer platform URLs, 61 earlier “LIVE” platform URLs, 15 posts on five owned blogs. Eight of the older 61 have **no URL stored**. Several were not re-checked logged out after 26 November. | `share/results/Roshan-backlinks-share.md` |
| **61 LIVE of 555** | The 17 November scoreboard of the original workbook. 34 were opened logged out and the link was found. 27 more were confirmed by hand. Of the checker-verified ones, 21 were indexable dofollow. | `share/results/RUN-REPORT-roshan.md` |
| **654 expansion rows** | A later pass over guest-post and directory pages. **77** say `submitted`. **120** are `pitch saved, not sent`. **279** had no open form. A submit is not a published link. | `share/results/expansion-push.csv` |
| **114 desk sites** | The captcha and Cloudflare leftovers from that expansion. The desk walked all 114 and stopped. **10** presses of submit (`form sent`), **8** filled without a finished submit. The queue index is 114. Nothing else is queued. | `share/desk/handoff-log.csv` |
| **909 places** | The agency-style target list of free places a person *could* still create a link. Many lines say **Not tried yet**. Failed sites from our runs were removed from the body of the list. | `share/lists/final-backlink-places.md` |

The original workbook had **555** rows. **240** were skipped on purpose (wrong niche, wrong country, or the site needs a real product, a real repo, or a real business we do not have). **314** were marked tried. **1** was still `NOT_TRIED`. File: `share/results/all-555-status.csv`.

---

## 3. The brand the bots post

| Item | Value |
|---|---|
| Client id | `roshan` |
| Company | Telecom Development Company Afghanistan LLC |
| Public URL | https://www.roshan.af/ |
| Google account the Chrome profile uses | `r.osha.n.187323@gmail.com` |
| Public brand email | `media.relations@roshan.af` |
| Brand file (runner) | `identity/roshan.yaml` |
| Brand file (Cursor bot) | `offpage-cursor/memory/roshan.yaml` |
| Google password | `vault/roshan-google.password` in **offpage-runner** (not in git) |

Rules every bot was given:

- Free plan only. Never type a card number on a target site.
- One public item per site, with one link to https://www.roshan.af/.
- Prefer “Continue with Google” on the signed-in Chrome profile.
- Stop on a phone/SMS wall, a paid wall, or an Apple-only signup.
- Do not buy captcha-solving APIs, fingerprint spoofing, or throwaway SMS numbers.
- Paid HTTP proxies were tried only to get past Cloudflare. They are **off** now. See [Proxies](#proxies).

---

## 4. Every bot and automation

### 4.1 Probe (read-only)

`probe/probe.py`. Opens each signup URL, follows up to two “sign up” hops, and records SSO buttons, captcha vendors, bot walls, and form fields. It does not type or submit.

Output pattern: `out/probe/<timestamp>/` (`summary.md`, `results.csv`, screenshots). The big probe runs are from **13 November 2026**. Routes you will see in the catalogs: `api_ready`, `google_account`, `sso_google`, `sso_other`, `form_clean`, `form_invisible_check`, `blocked_challenge`, `blocked_botwall`, `needs_review`, `unreachable`.

### 4.2 API publish lane

`lanes/api/` plus `./run`. Publishes through official APIs when a key exists. Adapters in the tree:

`blogger`, `buttondown`, `cloudflare_pages`, `devto`, `gitbook`, `gitlab_pages`, `hackmd`, `hashnode`, `mastodon`, `mataroa`, `netlify`, `notion`, `raindrop`, `telegraph`, `tumblr`, `vercel`, `wpcom`.

```bash
cd /root/offpage-runner
./run check-keys
./run check-publish
./run publish --client roshan --platform dev-to --dry-run
```

`common/env.py` reads `vault/clients/<client>.env` when a client is active. Platform tokens do **not** fall back to the shared `.env`. There is **no** `vault/clients/roshan.env` yet, so the monthly pipeline will not post for Roshan on the shared keys.

Platforms that were live and dofollow as of the 26 November check: Mataroa, Netlify, Vercel, Tumblr, Cloudflare Pages, Dev.to, GitBook, Telegraph, Firebase Hosting, Surge, SourceHut Pages. GitLab Pages has a working key and no stored live placement. Blogger and WordPress.com publishers exist and have **no token**, so no draft was sent. Hashnode needs a paid plan. Notion needs `NOTION_PARENT_PAGE_ID`.

### 4.3 Claude Max signup bot

Host entry: `./claude-signup.sh <client> <platform>`.

It builds a task with `engine/claude_task.py`, copies the Roshan Chrome profile and brand files into `out/signup/roshan/<platform>-<timestamp>/`, and drives the page with `engine/signup.py` and `engine/driver.py` (browser-use). Claude Max OAuth is in `vault/claude-offpage/` (not in git).

Related scripts: `claude-login.sh`, `batch.sh`, `queue-171.sh`, `queue-171-openclaw.sh`.

Per-site logs from the large waves are files named `out/claude-164-*.log`, `out/claude-220-*.log`, and `out/claude-rem-*.log`. Those logs are **not** in `share/` (hundreds of files). The verdicts are in the scoreboard and `all-555-status.csv`.

### 4.4 Cursor signup bot

Lives in **`offpage-cursor`**, not in this folder.

```bash
export OFFPAGE_RUNNER=/root/offpage-runner
cd /root/offpage-cursor
./cursor-signup.sh roshan <platform>
```

Path: `cursor-signup.sh` sources `vault/cursor.env`, asks the runner to write `task.txt`, starts Chrome on ports **9400–9499** (container name `offpage-cursor-<platform>`), then `node src/run.mjs` with MCP tools in `src/browser-mcp.mjs`. Bright Data CDP is optional via `src/brightdata.mjs`. Default model in the old notes is `composer-2.5`.

Memory the agent reads: `memory/roshan.yaml`, `memory/platforms.yaml`, `memory/probe-summary.md`, `memory/system-prompt.md`, `memory/agent-rules.md`. Product rules: `WORKFLOW.md`.

On 17 November the scoreboard said real outcomes were Cursor 162, Claude Max 58, browser-use via OpenRouter 9. Many sites were attempted more than once (691 run folders under `out/signup/`).

### 4.5 OpenClaw / browser-use queue

`queue-171-openclaw.sh` and `third_party/browser-use/`. This was another way to drive the same signup task. It is not the desk. Do not start it in parallel with the desk or with Cursor against the same Chrome profile. The profile locks.

### 4.6 Expansion push (guest posts and directories)

`out/push_expansion.py` (imported by the desk as `push_expansion`). It reads a page, finds a submission form, and fills a Roshan pitch. Saved pitch bodies are in `share/pitches/expansion-drafts/` (198 files).

`share/results/expansion-push.csv` columns: `site`, `url`, `kind`, `niche`, `read`, `action`, `detail`.

| action | rows |
|---|---:|
| no open form | 279 |
| pitch saved, not sent | 120 |
| captcha | 94 |
| submitted | 77 |
| not a submission page | 38 |
| blocked | 20 |
| error | 20 |
| gone | 5 |
| submit failed | 1 |
| **total** | **654** |

`submitted` means the bot believed it sent a form or the row was marked that way. It does **not** mean the editor published a link.

### 4.7 Live desk (the browser you can watch)

This is the automation that is actually up on the server on 7 December 2026.

| Piece | Where |
|---|---|
| Desk server | `handoff/server.py` inside Docker container `offpage-desk` (port 6090) |
| Page | `handoff/desk.html` |
| Screen | Docker container `offpage-view` (noVNC on 6080) attached to X display `:99` |
| Chrome the desk drives | PID listening on `[::1]:9222`, profile `profiles/roshan`, started with the Roshan window |
| CDP bridge | Host process `handoff/server.py --bridge` exposes `/tmp/roshan-cdp.sock`. The container dials that and forwards to Chrome. |
| Queue | Rows of `expansion-push.csv` whose action is `captcha` or `blocked` (114 sites) |
| Progress | `out/handoff-state.json` is `{"index": 114}` — past the end |

Public page (password on the screen if noVNC asks):

**https://staging.markgrid.ai/5b65gsb4y/desk/**

Screen password: **Markgrid@55555**

Left side is the live Chrome. Right side is the guide: site name, why it stopped, and Run / Pause / Continue / Skip.

How one site goes through:

1. Run opens the next URL in that Chrome.
2. If the page is a normal form, the desk types the Roshan name and https://www.roshan.af/ and tries to submit.
3. If it sees Cloudflare, a captcha, a login, or a paid listing, it records the reason and moves on. It does **not** solve captchas.
4. Continue re-checks the open page. Pause holds the queue. Skip leaves the site.

**Status on 7 December 2026:** the desk process is up, the screen is up, and the queue is **finished**. Pressing Run does nothing until a new queue is loaded and `handoff-state.json` is reset. The Chrome window was last on `https://writershelpingwriters.net/guest-post-policy/` and that tab was showing Chrome’s “Aw, Snap!” crash page. Other old tabs (Gmail, Freelancer, WordPress login, Softr) are still open in the same profile.

Desk log results (`share/desk/handoff-log.csv`):

| result | count |
|---|---:|
| needs you | 45 |
| no form | 39 |
| form sent | 10 |
| filled | 8 |
| skipped | 5 |
| retry | 5 |
| still waiting | 1 |
| did not open | 1 |

`form sent` (submit pressed, not proof of a live link):

- aitoolnet.com — https://www.aitoolnet.com/submit
- poweredbyai.app — https://poweredbyai.app/submit-tool
- bizzvenue.com — https://bizzvenue.com/write-for-us/
- blog.playerauctions.com — https://blog.playerauctions.com/write-for-us/
- brandignity.com — https://www.brandignity.com/contribute-content/
- clickdo.co.uk — https://www.clickdo.co.uk/write-for-us/
- healthtransformation.net — https://www.healthtransformation.net/write-for-us/
- publiclibrariesonline.org — https://publiclibrariesonline.org/write-for-us/
- traveltipsor.com — https://www.traveltipsor.com/write-for-us/

`filled` (fields typed, submit did not finish):

- api2cart.com, bellydanceatanysize.com, dailyartmagazine.com, iconshots.com, megaincomestream.com, techwyse.com, thegardengranny.com, worldexecutivesdigest.com

Human-readable notes for those stops: `share/desk/site-notes.txt` and `share/desk/needs-you.txt`.

There is a **second** Chrome on the same display, profile `/tmp/roshan-real`, debugging port `127.0.0.1:9222`. The desk’s bridge talks to the **IPv6** Chrome (`profiles/roshan`), not that second window. Do not point a new bot at both.

### 4.8 Monthly articles (written, not published)

`content/monthly.py`, `content/write_monthly.py`, `content/article_check.py`, `content/schedule.py`, `docs/MONTHLY-PUBLISHING.md`.

December 2026 pack is in `identity/roshan.yaml` with `review: TODO`. Nothing from this pack was posted.

| Key | Title |
|---|---|
| 2026-12-a | A telecom operator's coverage and subscriber figures are claims, not an audit |
| 2026-12-b | Why Awards, Big Investment and a Single Shareholder Don't Settle the Question |
| 2026-12-c | Five Checks for Describing a Telecom's Services and Support |

Six platform variants were drafted (Mataroa, Netlify, GitLab Pages, Vercel, Tumblr, Cloudflare Pages). Dry run: `out/roshan-2026-12-dry-run.txt`. Full notes: `share/results/automation-setup-summary.md`.

To publish later, a person deletes the `TODO` lines, creates `vault/clients/roshan.env` with Roshan’s own tokens, then:

```bash
./run monthly --client roshan --month 2026-12 --go --public
```

That posts one article on the 4th, the 14th, and the 24th. Do not run it while `TODO` is still in the file.

### 4.9 Owned blogs (offpage-runner2)

Five sites we control, three posts each, **15 live URLs**. Verified logged out on the November check: link present, no nofollow, no noindex.

| Site | Example |
|---|---|
| aicitationreport.blog | three posts |
| airesearchguide.info | three posts |
| geobenchmark.info | three posts |
| marketingsignaljournal.info | three posts |
| socialsignalreview.info | three posts |

Full URLs and anchors: section 3 of `share/results/Roshan-backlinks-share.md`.

Code: `offpage-runner2/lanes/own_sites/` (`plan.py`, `publish.py`, `writer.py`, `sites.py`). Verify file on that snapshot: `offpage-runner2/out/own_sites/verify.json`.

A December set can be planned (`python3 -m lanes.own_sites plan --client roshan --month 2026-12`) and must **not** be published yet. A paid link on these sites has to be `rel="sponsored"`, and the live renderer only does that for markgrid.ai. Publishing is refused on purpose.

### 4.10 Recipes

When a Claude run finished a platform, it saved how it did it under `out/recipes/<platform>/recipe.md`. There are **386** recipe folders. They are not copied into `share/` (about 2.5 MB, and they sit next to run logs). On the server they are at `/root/offpage-runner/out/recipes/`. The 71 newer URLs in the share list point at these recipes. The older 61 LIVE rows do not have recipes.

### 4.11 Login helper

`./login.sh roshan` opens a headed Chrome so a person can sign the Google account into `profiles/roshan`. Required on any new machine. The profile is large and contains session cookies. It is gitignored.

---

## 5. Catalogs (what the bots were allowed to open)

Copied into `share/catalog/` from the live tree on 7 December 2026.

| File | Role |
|---|---|
| `platforms.yaml` | Original probed catalog, about 220 platforms. Homepage and signup URL per id. |
| `platforms-171.yaml` | Extra queue used by `queue-171.sh`. |
| `platforms-164.yaml` | The “never touched” batch that was run after the 555 scoreboard. |
| `known-164-urls.yaml` | Known URLs for that 164 batch. |

The Cursor bot’s copy of the old 220 list is `offpage-cursor/memory/platforms.yaml`. If you edit a URL, edit the runner catalog. The Cursor memory file is a copy for the agent prompt.

---

## 6. Every list, and how to read it

All of these are in `share/` so a git push of this folder includes them. `out/` itself is gitignored and will **not** be on GitHub.

| File | What it is |
|---|---|
| `share/lists/final-backlink-places.md` | **The working target list.** 909 free places, sorted by method, most valuable to Google first. Built like an agency off-page plan. “Not tried yet” means we have no run evidence. “Contributor page found 26 Nov” means the submit page existed that day, not that we earned a link. |
| `share/lists/final-backlink-places.csv` | Same list in columns. |
| `share/lists/backlink-sources-by-value.md` | Longer source notes behind that plan. |
| `share/lists/backlink-methods.md` | Short method notes. |
| `share/lists/backlink-sites-review.csv` | Review sheet of candidate sites. |
| `share/lists/ayautomate-backlink-sites.md` | Separate scraped candidate list (Ayautomate-style directory of “write for us” sites). Not the same as the 909, and not a list of links we created. |
| `share/results/Roshan-backlinks-share.md` | **URLs we claim were created.** 71 + 61 + 15. Open these logged out before telling anyone a link is live. |
| `share/results/roshan-new-backlinks-71.tsv` | The 71 newer URLs as a table. |
| `share/results/RUN-REPORT-roshan.md` | Full 555-row scoreboard, one line per platform, written 17 November 2026. |
| `share/results/all-555-status.csv` | One row per workbook platform: fit, probe route, `tried` / `skipped_by_fit` / `NOT_TRIED`. |
| `share/results/expansion-push.csv` | 654 guest-post and directory attempts and the action taken. |
| `share/results/automation-setup-summary.md` | December article pipeline and which API platforms were live on 26 November. |
| `share/desk/handoff-log.csv` | What the live desk did to each of the 114 stopped sites. |
| `share/desk/site-notes.txt` | Longer note per desk site. |
| `share/desk/needs-you.txt` | Sites that still need a person. |
| `share/desk/site-suggestions.txt` | The suggestion text the desk showed. |
| `share/desk/handoff-state.json` | `{"index": 114}` — queue finished. |
| `share/pitches/expansion-drafts/` | 198 saved pitch markdown files. These were **not all sent**. |

### How `final-backlink-places.md` is organized

| # | Method | Sites in the file | What a real outcome looks like |
|---:|---|---:|---|
| 1 | Guest posts and contributor articles | 512 | An editor publishes an article with the link |
| 2 | Journalist requests and expert quotes | 7 | A reporter quotes Roshan and links |
| 3 | Startup, product, and SaaS directories | 195 | One free listing, only if Roshan is honestly a software/product fit |
| 4 | Business citations | 50 | One listing |
| 5 | Review and reputation profiles | 10 | One profile |
| 6 | Q&A and communities | 15 | An answer that deserves the link |
| 7 | Blog and article platforms | 23 | A post on Blogger, WordPress.com, Mataroa, and similar |
| 8 | Free website builders | 20 | One small site |
| 9 | Document and slide sharing | 11 | One public file |
| 10 | Image, design, and video | 17 | One public media page |
| 11 | Social bookmarking | 10 | A bookmark |
| 12 | Profile backlinks | 22 | Website field on a profile |
| 13 | Events | 8 | A real event |
| 14 | Free press releases | 9 | Only for real news |

The monthly plan in that file (citations first, then a few articles a week) is the recommended pace. It is not what the bots already finished.

---

## 7. Links we recorded as created

Open `share/results/Roshan-backlinks-share.md` for every URL. Summary:

**71 newer platform URLs** from the Claude waves after the first scoreboard. Examples of the kind of page: a Behance profile, a WordPress.org profile, a Neocities site, a Dev-style community profile, a Zenodo record. Each has a recipe folder on the server at `out/recipes/<platform>/`.

**61 earlier LIVE rows** from the 17 November report. Stronger ones that were checked as indexable dofollow include Carrd, Google Sites, WordPress.com, Netlify, Vercel, Cloudflare Pages, Firebase Hosting, and Surge. The report’s exact rel/noindex notes are in `RUN-REPORT-roshan.md`, not repeated here. These eight have **no URL in the share file** and need a manual lookup before anyone cites them: `buttondown`, `firebase-hosting`, `gitbook`, `mastodon`, `surge-sh`, `telegra-ph`, `tumblr`, `vercel`. Some of those do have URLs in the November report even though the later share file missed them (for example Surge `https://roshanaf.surge.sh/`, Vercel `https://roshan-intro-2026-11.vercel.app`, Cloudflare Pages in the report is `https://roshan-intro-2026-11.pages.dev` while the share file lists `https://roshan-ba8.pages.dev`). Trust a logged-out check over either file when they disagree.

**15 owned-blog posts.** All 15 URLs are in section 3 of the share file. Anchors used: “Roshan”, “Roshan Afghanistan”, “roshan.af”, “Roshan 4G network”.

Do not add the expansion `submitted` rows or the desk `form sent` rows to this list until the public page shows the link.

---

## 8. Proxies

Cloudflare on the VPS IP was the main wall. What was tried, all **stopped**:

| Approach | Result |
|---|---|
| Local Chrome, no proxy | Google sign-in works. Many sites still show Cloudflare on the server IP. |
| Bright Data Scraping Browser (`vault/brightdata.env`, zone `offpage_browser`) | Opens pages. **Cannot type the Google password** until the Bright Data account finishes KYC. Batch was stopped. |
| Scrape.do as Chrome’s HTTP proxy | Wired, then **401 monthly limit**. |
| ScrapingBee as Chrome’s HTTP proxy | **Monthly API limit (1000)**. |
| Apify | Actors work on the free plan. **External proxy is disabled** on free (CONNECT 403). Apify was later dropped from the Cursor workspace. Do not re-add it unless someone asks. |

Current intended settings, in `vault/scrape.env`: `OFFPAGE_BROWSER=local` and `OFFPAGE_HTTP_PROXY=off`. The code that attaches a proxy to Chrome is `engine/scrape_proxy.py` (`ProxiedChrome`). browser-use itself cannot set a proxy on `Browser('chromium')`.

---

## 9. Secrets

These files are on the server inside `offpage-runner` and `offpage-cursor`. `.gitignore` excludes them. **Do not paste them into this markdown, and do not push them to a public GitHub repo.** Send them to the teammate in a private zip if she must run the bots.

| Path | What it is |
|---|---|
| `offpage-runner/.env` | Shared platform API keys and OpenRouter |
| `offpage-runner/vault/roshan-google.password` | Google password for the Roshan Chrome profile |
| `offpage-runner/vault/claude-offpage/` | Claude Max OAuth |
| `offpage-runner/vault/brightdata.env` | Bright Data browser zone |
| `offpage-runner/vault/scrape.env` | Scrape.do, ScrapingBee, `OFFPAGE_BROWSER`, `OFFPAGE_HTTP_PROXY` |
| `offpage-runner/vault/apify.env` | Apify token (unused for the live desk) |
| `offpage-runner/vault/awardspace.password` | One site password |
| `offpage-runner/google-oauth-desktop-client.json` | Google OAuth client (gitignored) |
| `offpage-runner/profiles/roshan/` | Signed-in Chrome profile |
| `offpage-cursor/vault/cursor.env` | `CURSOR_API_KEY` |

`offpage-runner2/vault/` only has an old `scrape.env`. It is not the live secret set.

The desk URL path `5b65gsb4y` and the screen password are in `handoff/desk.html`. If the GitHub repo is public, anyone can open the live Chrome. Make the repo **private**, or change that path and password before pushing.

---

## 10. What is running on the server right now

Checked 7 December 2026.

| Thing | State |
|---|---|
| `offpage-desk` container | Up. Serves the guide page. |
| `offpage-view` container | Up. Serves the noVNC screen. |
| Xvfb `:99` | Up. |
| Roshan Chrome (`profiles/roshan`) | Up, since 27 November. |
| Desk queue | Finished, index 114 of 114. |
| Claude / Cursor queues | Not running. Do not assume a batch is in progress. |
| December articles | Written, not published. |
| Owned-blog December plan | Can be generated. Must not be published. |

---

## 11. What to do next

In this order, unless Parteek says otherwise.

1. Read `share/results/Roshan-backlinks-share.md` and spot-check the important URLs logged out. Drop any that 404 or do not show the link. Fix the eight missing URLs from the November report where the page still exists.
2. Treat `share/lists/final-backlink-places.md` as the remaining map. Do not re-run the 114 desk sites unless a person is sitting on the screen to pass a captcha. The desk already logged why each one stopped.
3. Guest posts (method 1) need a real article and an editor. The 198 files in `share/pitches/expansion-drafts/` are starting copy, not published posts. `pitch saved, not sent` means the text is on disk only.
4. Directories (method 3) only where a software or product listing is honest for a telecom. The old 555 run skipped a lot of these on purpose. Read the `fit_reason` column in `all-555-status.csv` before turning them back on.
5. Monthly API posts: remove `TODO` in `identity/roshan.yaml` only after a person approves the sentences, then add `vault/clients/roshan.env`.
6. New machine: `./login.sh roshan` so `profiles/roshan` is signed into Google, then one site (`./claude-signup.sh roshan <id>` or the Cursor script) before any queue.
7. Do not run Claude, Cursor, and the desk at the same time against `profiles/roshan`.

---

## 12. Code map (live runner)

```
TEAM-HANDOFF.md          this file
share/                   lists and results that should be committed
catalog/                 platforms.yaml and the 164 / 171 queues
identity/roshan.yaml     brand facts and the unpublished December articles
inputs/backlink-runner/  original 555 workbook and API tracker
probe/                   read-only signup classifier
lanes/api/               official API publishers
engine/                  Claude task prep, signup, Bright Data, proxy Chrome
content/                 monthly article writer and schedule
handoff/server.py        live desk
handoff/desk.html        the page with the browser and the guide
common/env.py            vault and per-client keys
docs/design.md           original architecture (still useful, status is old)
docs/RUN-REPORT-roshan.md
docs/MONTHLY-PUBLISHING.md
docs/CHECK-BY-HAND-roshan.md
claude-signup.sh         Claude Max entry
login.sh                 sign Google into the profile
run                      Docker wrapper
out/                     gitignored working data (logs, recipes, signup evidence)
profiles/                gitignored Chrome profiles
vault/                   gitignored secrets
```

Cursor bot:

```
offpage-cursor/cursor-signup.sh
offpage-cursor/src/run.mjs
offpage-cursor/src/browser-mcp.mjs
offpage-cursor/src/brightdata.mjs
offpage-cursor/memory/
offpage-cursor/WORKFLOW.md
```

Owned blogs:

```
offpage-runner2/lanes/own_sites/
```

Evidence that is only on the server, under `offpage-runner/out/`:

- `signup/roshan/<platform>-<timestamp>/` — `result.json`, screenshots, `task.txt` (about 2.7 GB).
- `recipes/<platform>/recipe.md` — 386 folders.
- `claude-164-*.log`, `claude-220-*.log`, `claude-rem-*.log` — raw bot logs.
- `probe/` — November probe runs (about 55 MB).

---

## 13. Rules for the next person

1. Start with this file, then the share list that matches the question (created URLs, remaining places, or the 555 scoreboard).
2. Count a link only after a logged-out check.
3. Keep Claude (`offpage-runner`) and Cursor (`offpage-cursor`) as separate drivers. They share the profile and the vault through `OFFPAGE_RUNNER`.
4. Never commit `.env`, `vault/`, `profiles/`, or `google-oauth-desktop-client.json`.
5. Never type a card, buy a captcha solve, or rent an SMS number unless Parteek changes that rule in writing.
6. Leave `OFFPAGE_HTTP_PROXY=off` until a proxy is confirmed from the machine you are on.
7. The live desk is finished. Loading a new queue means editing the CSV the desk reads and setting `out/handoff-state.json` back to `{"index": 0}` before pressing Run. Do that only when someone is watching the screen.
