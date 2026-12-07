# LOCAL HANDOFF — offpage-runner (server → PC)

**Read this first** if you opened this folder after a download from the VPS.  
Written **2026-11-17**. Supersedes the “status” sections of the older `HANDOFF.md` / `README.md` for *what we are doing right now*. Keep `docs/design.md` for architecture; keep `docs/RUN-REPORT-roshan.md` for the big Roshan scoreboard.

**Sibling folder (required):** `offpage-cursor/` must sit next to this folder. Cursor signup prep and Chrome profiles live here; the Cursor agent lives there.

---

## 0. One-sentence mission

Automate **Roshan (roshan.af)** free-plan off-page placements: create accounts on third-party sites, publish one public item linking to `https://www.roshan.af/`, verify the link — with as little human work as possible.

**Current focus (why you are on a PC):** beat **Cloudflare / bot walls** using **local Chrome + a working residential/datacenter proxy** on a real desktop network. The VPS hit plan/KYC/quota walls on every paid proxy path we wired.

---

## 1. What we are building

| Piece | Role |
|---|---|
| **offpage-runner** (this folder) | Catalog, probe, API publish lane, Claude Max signup driver (`claude-signup.sh` + `engine/`), Chrome profiles, vault secrets, scrape/proxy helpers |
| **offpage-cursor** (sibling) | Parallel signup driver using Cursor Agent SDK + local browser MCP (`cursor-signup.sh`, ports 9400–9499) |
| **Client** | Roshan — Google `r.osha.n.187323@gmail.com` (password in `vault/roshan-google.password`; injected into per-run `task.txt`) |
| **Catalog** | `catalog/platforms.yaml` (~220) + `catalog/platforms-171.yaml` (extra queue). Brand: `identity/roshan.yaml` |

**Drivers (do not merge them):**

1. **Claude Max** — `./claude-signup.sh <client> <platform>` → `engine/signup.py` (browser-use) + `vault/claude-offpage` OAuth.
2. **Cursor** — sibling `./cursor-signup.sh` → prepares task via `python -m engine.claude_task` here, then Cursor agent + MCP.
3. **API lane** — `./run publish …` for platforms with keys in `.env` (ops/Kunal accounts for some; still count as posted).

---

## 2. What has happened (server chronology, high level)

1. **Probe + catalog** done earlier (see older `HANDOFF.md`).
2. **Large Roshan browser batches** (Claude Max + Cursor) ran on the VPS. Scoreboard: `docs/RUN-REPORT-roshan.md` (~**61 live** / 555 workbook rows; many CF/captcha/phone/paid skips).
3. Claude queue hit **catalog gaps** (`no_result` when id missing from `platforms.yaml`) and Max/account limits on some “never reached” sites.
4. Cursor queue: large share finished; some `[result] error` ≠ proven usage exhaustion.
5. **Cloudflare** became the main remaining blocker for “good fit” sites still failing.
6. **Bright Data Browser API** wired (`vault/brightdata.env`, zone `offpage_browser`). CF batch started with `OFFPAGE_BROWSER=brightdata` — **password typing forbidden** until KYC → Google SSO dead. Batch **stopped**.
7. Switched strategy: **`OFFPAGE_BROWSER=local`** + HTTP proxy in front of Chrome (`engine/scrape_proxy.py` → `ProxiedChrome` via Playwright CDP + Roshan `user_data_dir`).
8. Keys saved and tried:
   - **Scrape.do** — sequential CF trial → **401 monthly limit**.
   - **ScrapingBee** — same CF sites → **monthly API calls limit (1000)**.
   - **Apify** — token OK, Actors OK; **Proxy external access disabled on FREE** (CONNECT 403). Starter (~$19) or support needed for external proxy.
9. Server work paused for **download to local PC** to continue CF + local proxies.

**Do not disturb live VPS batches** unless the human asks — assume server queues are stopped for this handoff.

---

## 3. What is happening / paused state (as of handoff)

| Setting | Value | Meaning |
|---|---|---|
| `vault/scrape.env` → `OFFPAGE_BROWSER` | `local` | Use Roshan Chrome profile (Google password typing works) |
| `vault/scrape.env` → `OFFPAGE_HTTP_PROXY` | `off` | No paid proxy active (Scrape.do/Bee exhausted; Apify external blocked) |
| `vault/brightdata.env` → `OFFPAGE_BROWSER` | also documents `local` | scrape.env is sourced last by `./run` so local wins |
| Apify | FREE / `$5` credits | Actors work; external proxy does **not** |
| Live CF retry batches | **stopped** | Ready to resume **locally** with a working proxy |

Helper already in tree (for when Apify external access flips on):

- `out/enable-apify-proxy-when-ready.sh` — polls `PROXY_EXTERNAL_ACCESS`, smoke-tests CONNECT, sets `OFFPAGE_HTTP_PROXY=apify` + DC group `BUYPROXIES94952`.
- `out/apify-external-proxy-support-request.txt` — draft email to `support@apify.com`.

---

## 4. What we have tried (proxy / CF matrix)

| Approach | Config | Result |
|---|---|---|
| Local Chrome, no proxy | `OFFPAGE_BROWSER=local`, `OFFPAGE_HTTP_PROXY=off` | Google SSO works; many sites still **CF / bot wall** on VPS IP |
| Bright Data Scraping Browser | `OFFPAGE_BROWSER=brightdata` | Can open sites; **cannot type Google password** (“Forbidden action: password typing”) until account KYC |
| Scrape.do as Chrome proxy | `OFFPAGE_HTTP_PROXY=scrape_do` | Wired + trial on diigo/folkd/feedspot/brownbook → **401 monthly limit** mid-run |
| ScrapingBee as Chrome proxy | `OFFPAGE_HTTP_PROXY=scrapingbee` | Same sites → **API monthly limit 1000** |
| ScrapingBee/Scrape.do HTML-only fetch | `OFFPAGE_HTML_PROVIDER=…` | Useful pre-check; burns quota; not a full signup |
| Apify Proxy external | `OFFPAGE_HTTP_PROXY=apify` | **403** — `PROXY_EXTERNAL_ACCESS` disabled on Free |
| Apify Actor `website-content-crawler` | API run on Diigo | **SUCCEEDED** (~$0.005) — read-only, not interactive Google signup |
| Apify Cheerio/web-scraper Actors | API | **403** until user approves Actor permissions in Console |

**Engineering note:** browser-use 1.0 cannot attach a proxy to `Browser('chromium')`. Fix: `ProxiedChrome` in `engine/scrape_proxy.py` launches Google Chrome with Playwright `launch_persistent_context(proxy=…, user_data_dir=…)` and browser-use attaches over CDP.

---

## 5. What we are doing next (local PC)

**Goal:** run the same signup automation on the human’s machine with **local proxies** (or topped-up Scrape.do / ScrapingBee / paid Apify) so Cloudflare is less likely to wall us, while keeping Google password typing on a **real local Chrome profile**.

Suggested order for the local agent:

1. **Layout folders** side by side; set `OFFPAGE_RUNNER` to the absolute path of this folder (defaults still say `/root/offpage-runner`).
2. **Confirm secrets** present (see §6). Do not commit them; do not paste them into chat logs.
3. **Refresh / verify Roshan Chrome profile** — `profiles/roshan` must be logged into Google. On a new machine you may need `./login.sh roshan` (headed).
4. **Pick a proxy that actually works from this PC:**
   - Prefer a residential HTTP proxy the human already has locally, **or**
   - Top up Scrape.do / ScrapingBee, **or**
   - Upgrade Apify to Starter / enable external proxy, then run `out/enable-apify-proxy-when-ready.sh`.
5. Set in `vault/scrape.env`:
   - `OFFPAGE_BROWSER=local`
   - `OFFPAGE_HTTP_PROXY=scrape_do` \| `scrapingbee` \| `apify` (once CONNECT works)
6. **Smoke-test one CF site** (e.g. `diigo`, `padlet`, `brownbook`) with Claude or Cursor driver before any big queue.
7. Only then queue remaining CF / `blocked_botwall` platforms from the run report.

**Policy note:** Older `AGENTS.md` / `WORKFLOW.md` say “no rotating proxies” by default. **Parteek authorized paid proxy experiments specifically to get past Cloudflare for this Roshan work.** Prefer free/cheap plans; do not buy captcha-solving APIs or SMS farms unless asked. Never enter card numbers for the *target websites*.

---

## 6. Secrets & credentials (included in this download)

Treat this tree as **secret**. Do not push to a public git remote.

| Path | Contents |
|---|---|
| `.env` | Platform API keys (Dev.to, Tumblr, Netlify, …) + OpenRouter |
| `vault/roshan-google.password` | Roshan Google password |
| `vault/claude-offpage/` | Claude Max OAuth for the signup driver |
| `vault/brightdata.env` | Bright Data Browser API zone `offpage_browser` |
| `vault/scrape.env` | ScrapingBee + Scrape.do keys; `OFFPAGE_HTTP_PROXY` / `OFFPAGE_BROWSER` |
| `vault/apify.env` | Apify API token + proxy password (quirky_quay / FREE) |
| `google-oauth-desktop-client.json` | Google OAuth desktop client |
| `profiles/roshan/` | Persistent Chrome profile (signed-in Google) — **large; required** |
| `profiles/roshan.sites/<platform>/` | Per-site profile copies |

**Apify account:** username `quirky_quay`, email `kunaltomar597@gmail.com`, plan FREE ($5). External proxy feature flag off until paid/support.

**Cursor API key** lives in **sibling** `offpage-cursor/vault/cursor.env`, not here.

---

## 7. How to run (after paths are fixed)

```bash
# From this folder
export OFFPAGE_RUNNER="$(pwd)"   # or absolute path on the PC

# Claude Max one site
./claude-signup.sh roshan diigo

# Or via container wrapper (needs Docker + image build)
./run --build
./run -m engine.signup --client roshan --platform diigo   # if that entrypoint is used in your scripts

# Cursor one site (from sibling folder)
cd ../offpage-cursor
export OFFPAGE_RUNNER="$(cd ../offpage-runner && pwd)"
./cursor-signup.sh roshan diigo
```

**Windows note:** scripts are bash. Use Git Bash/WSL, or port the env loading. Chrome path in `scrape_proxy.py` is `/usr/bin/google-chrome` — change for macOS/Windows when enabling ProxiedChrome locally.

**Hardcoded `/root/offpage-runner`:** appears in `cursor-signup.sh`, `src/brightdata.mjs`, some queue scripts. Always set `OFFPAGE_RUNNER`. Patch defaults if needed.

---

## 8. Key code map (CF / proxy work)

```
engine/scrape_proxy.py   ProxiedChrome, Scrape.do / ScrapingBee / Apify proxy URLs, HTML check helpers
engine/brightdata.py     OFFPAGE_BROWSER=brightdata → WSS CDP
engine/signup.py         Chooses Bright Data vs ProxiedChrome vs plain local
engine/driver.py         Claude browser-use driver entry
engine/claude_task.py    Builds task.txt + copies profile/assets (used by both drivers)
claude-signup.sh         Host entry for Claude Max
run                      Docker wrapper; sources vault/*.env (scrape last)
vault/*.env              Live credentials
out/queue-cf-*-*         CF trial queues, outcomes, logs
docs/RUN-REPORT-roshan.md  Full 555-link scoreboard
```

---

## 9. Evidence files for “what failed”

- `out/queue-cf-claude-5h-outcomes.tsv` — Bright Data: password typing blocked (academia-edu, padlet, …).
- `out/queue-cf-proxy-trial-outcomes.tsv` — Scrape.do 401 limit.
- `out/queue-cf-bee-3-outcomes.tsv` — ScrapingBee monthly limit.
- `out/apify-external-proxy-support-request.txt` — support ask draft.
- Per-run folders: `out/signup/roshan/<platform>-<timestamp>/` (`result.json`, `claude-result.json`, `proxy-meta.json`, screenshots).

---

## 10. Rules for the local agent

1. **Start here** (`LOCAL-HANDOFF.md`), then sibling `offpage-cursor/LOCAL-HANDOFF.md`.
2. Do not start huge VPS-style queues until **one CF site succeeds** with local+proxy.
3. Keep Claude and Cursor drivers separate; share profiles/vault via `OFFPAGE_RUNNER`.
4. Prefer free-plan product paths on target sites; never enter payment cards on those sites.
5. Secrets stay in `vault/` and `.env` — never echo them into logs or commits.
6. If proxy CONNECT fails, leave `OFFPAGE_HTTP_PROXY=off` rather than burning broken runs.

---

## 11. Success criteria for this local phase

- [ ] Roshan Google session works in local Chrome (password typing OK).
- [ ] At least one previously CF-blocked site completes signup + public roshan.af link **through a proxy**.
- [ ] `OFFPAGE_HTTP_PROXY` documented for the working provider.
- [ ] Optional: small queue of remaining CF sites with outcomes TSV like the server trials.

---

*Older docs (`HANDOFF.md`, `SESSION-NOTES.md`) describe earlier probe/API work and may say “signup not started” — that is outdated. Browser signup has been running at scale; this file is the truth for Nov 17 local transfer.*
