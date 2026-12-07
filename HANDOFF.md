# HANDOFF: offpage-runner

**Read this first.** It explains what this project is, what exists, where the secrets are, and what to build next. It is written for a teammate taking over, or a coding agent opening this folder cold.

Handed over on 2026-11-16. Delivered as a Drive folder, **not** a git repo, because it contains live API keys. See [Secrets](#5-secrets-read-before-doing-anything).

---

## 1. What this project is, in one paragraph

MarkGrid sells AI-visibility and SEO work. Part of that is **off-page work**: getting a client's brand and link onto many third-party websites (blogs, profiles, directories, bookmarking sites, slide hosts and so on). Yash built a list of 555 such platforms. Doing them by hand doesn't scale across clients. **offpage-runner** is a standalone service (not part of the MarkGrid app) that will, for any client, **create the accounts, publish the content, and verify the links with no person in the loop**, using Playwright browser automation plus official APIs where they exist. The first client is **Roshan** (roshan.af, an Afghan telecom).

## 2. Status: what exists vs. what doesn't

| Piece | State |
|---|---|
| Design ([docs/design.md](docs/design.md)) | ✅ Approved by the founder 2026-11-13 |
| Platform catalog ([catalog/platforms.yaml](catalog/platforms.yaml)): 220 platforms with real homepage and signup URLs plus hints | ✅ Done |
| **Step 0: Probe** ([probe/](probe/)): visits each signup page read-only and classifies how it can be automated | ✅ Built, run, results in `out/probe/latest/` |
| API credentials for 16 platforms (in `.env`) | ✅ Working keys, but on **Kunal's / ops accounts, not Roshan's** (see §6) |
| **Step 1: Core + API publisher**: post an article via API, verify the link | ❌ Not started. **This is the next job.** |
| **Step 2: Browser engine**: LLM-driven signup/post, recorded "recipes", replay | ❌ Not started |
| Step 3: Second client on the same recipes | ❌ Not started |

**Nothing in this folder creates accounts or publishes anything yet.** The probe only looks; it never types into or submits a form.

## 3. Probe results (the map)

Final run: `out/probe/20261113-180349/` (`out/probe/latest` points to it). Open `summary.md` for the full lists of platform names.

| Route | # | Meaning / how the runner will handle it |
|---|---:|---|
| `api_ready` | 16 | Keys in `.env`. Publish via API (step 1) |
| `google_account` | 5 | The product is a Google account itself (Sites, Docs, Drive, Blogger, YouTube) |
| `sso_google` | 47 | "Continue with Google": unattended via a persistent Chrome profile logged into the client's Google account |
| `form_clean` | 26 | Plain form with no captcha seen: form fill, then email verification via an inbox the robot reads |
| `sso_other` | 46 | Only Microsoft/Apple/Facebook/GitHub/LinkedIn sign-in |
| `form_invisible_check` | 16 | Form with a background bot check (reCAPTCHA v3/Turnstile). Try it; outcome unproven |
| `blocked_botwall` | 26 | Cloudflare/DataDome/Akamai wall even in a visible browser. **Skip** |
| `blocked_challenge` | 1 | Visible captcha. **Skip** |
| `phone_only` / `paid_only` / `apple_account` | 2 / 1 / 1 | Telegram and VK / Write.as / Apple Business Connect |
| `needs_review` | 20 | Probe couldn't find the signup form. Usually a wrong URL in the catalog. Fix it and re-probe |
| `unreachable` | 7 | Didn't load from the office network (TikTok, LiveJournal, Coda…). Re-probe from a server |
| `dead_site` | 6 | Site no longer exists |

**Bottom line:** 94 of 220 can run unattended by design, up to 156 including "probably". Caveat: a captcha often only appears on submit, so `form_clean` is optimistic until step 2 actually tries.

## 4. Folder map

```
offpage-runner/
  HANDOFF.md              ← you are here
  README.md               probe usage, route table, rules
  AGENTS.md / CLAUDE.md   short pointer for coding agents → this file
  docs/design.md          full approved architecture (read §"Core idea" and "Steps")
  catalog/platforms.yaml  220 platforms: home, signup, hints (account/phone_only/paid_only/dead)
  common/sources.py       reads the workbook, API tracker and catalog (read-only)
  probe/
    probe.py              step 0 runner: concurrency, render waits, checkpoint/resume, visible re-check pass
    detect.py             in-page scanner (shadow DOM + iframes), SSO/captcha/botwall detection, route()
  inputs/backlink-runner/ inputs copied from the original backlink-runner/ folder:
    roshan-backlink-accounts.xlsx   the 555-row workbook (sheet "Accounts & placements"; 220 rows not skipped)
    build_sheet.py                  rebuilds that workbook from Yash's source xlsx (fit/lane rules, no LLM)
    api-lane-38-tracker.csv         which API platforms have keys (credential_status=ready)
    browser-api-sweep-log.md        log of how each API key was obtained, and blockers
    scripts/patch_env.py            safe KEY=VAL writer for .env
    tumblr_oauth_exchange.py, test-devto-draft.sh   working examples of the OAuth exchange and a Dev.to draft post
  out/probe/<timestamp>/  probe runs: summary.md, results.csv/jsonl, shots/<platform>.png, run.json
  .env                    🔒 live API keys (see §5)
  .env.example            key names only, safe to share
  google-oauth-desktop-client.json, .tumblr_oauth_state.json   🔒 OAuth client/state files
  requirements.txt        playwright, openpyxl, pyyaml
```

Older folders in `out/probe/` (before `20261113-151031`) are debugging runs and can be deleted. The real runs are `151031` (full, first), `162214` (re-check merged), and `180349` (final).

## 5. Secrets (read before doing anything)

- **`.env`** holds live tokens for 16 platforms: Dev.to, Hashnode, Tumblr, Mastodon, Notion, HackMD, GitBook, Telegra.ph, Mataroa, Buttondown, Raindrop, Netlify, Vercel, Cloudflare Pages, GitLab and Codeberg. It also has partial setups for WordPress.com, Blogger and Vimeo. Key names are in `.env.example`.
- These keys are attached to **real accounts**: Kunal's personal Google identity and an ops identity, `markgridseoops` (Mastodon `markgridseoops@mastodon.social`, Mataroa `markgridseoops.mataroa.blog`, Codeberg `markgrid-seo-ops`). **Anything published with them appears under those names**, not Roshan's.
- **Never commit this folder to git** as is. `.gitignore` already excludes `.env`, the OAuth JSON files, `out/`, `profiles/` and `vault/`. If you ever `git init`, check `git status` before the first commit.
- **Never paste key values into chat, sheets, the catalog or logs.** Write new keys with `python3 inputs/backlink-runner/scripts/patch_env.py .env KEY value OTHER_KEY value`. Note that it needs an even number of arguments.
- If this folder is shared more widely than intended, rotate the keys. Each platform's settings page can revoke a token.

## 6. Decisions still open (ask the founder, Kunal)

1. **Account ownership:** do Roshan's accounts get their own Google account and mailbox (recommended), or do we keep posting from the ops identity? This blocks real publishing.
2. **Roshan's written OK** to create branded profiles. Not yet received.
3. ~~Anthropic API key~~ **Decided 2026-11-16: OpenRouter** (`OPENROUTER_API_KEY` in `.env`, `common/llm.py`). See SESSION-NOTES.md.
4. **Where it runs:** a server we own (Docker plus headed Chrome under Xvfb). Not the MarkGrid VPS, which is read-only by policy. The office Mac and network are slow (single-page apps take 20–40 s to render) and filtered by Fortinet.
5. **Content:** who writes or approves the article text per placement (an LLM draft plus human approval at first?). Roshan's brand text lives in MarkGrid's prod Supabase, job `3aafa254-ed4a-415a-bcb3-3cc15c3e1c23`, tables `analysis_brand_foundation` and `analysis_brand_positioning`. The logo, address and phone are not there.

## 7. Rules and boundaries (agreed with the founder)

- **Separate from MarkGrid.** Don't put this in the MarkGrid dashboard, frontend or orchestrator repos.
- **No captcha-solving services, no browser fingerprint spoofing, no rotating or residential proxies, no throwaway SMS numbers.** A site that still shows a visible challenge after the Google sign-in route is marked `blocked_*` and skipped. The runner never loops on it and never waits for a person.
- Real browsers only: Playwright with `channel="chrome"`, and headed under Xvfb on the server.
- Secrets live in `.env` or `vault/`, never in the catalog, the workbook or output files.
- Every published placement must end with evidence: `live_url`, `rel` attribute and a screenshot.

## 8. How to run what exists

```bash
cd offpage-runner
python3 -m pip install -r requirements.txt     # Python 3.11+; uses the installed Google Chrome
python3 -m playwright install chromium          # only if Chrome isn't installed

python3 -m probe.probe --only dev-to,wix        # probe a couple of sites (~1 min)
python3 -m probe.probe --concurrency 2          # full 220 (~50 min on a laptop)
python3 -m probe.probe --rerun needs_review,unreachable --concurrency 2   # re-probe some routes of `latest`, merged
python3 -m probe.probe --resume <run-folder>    # continue a stopped run (every row is checkpointed)
```
Each row is saved to `partial.jsonl` as soon as it finishes. A run with a `COMPLETE` file finished. Rows that hit a bot wall, fail to load or render blank are re-checked automatically in a visible, off-screen Chrome.

**Known probe gotchas:**
- Heavy single-page apps need up to 45 s to render (`RENDER_WAIT_S`). Use `--concurrency 2–3` on a laptop.
- `ERR_CERT_AUTHORITY_INVALID` shows up as `local_network_block`: that's the office Fortinet filter, not the site.
- Cookie banners are auto-accepted before clicking "Sign up". If a click is still covered, the probe clicks the element directly.
- Catalog hints (`account: google|apple`, `phone_only`, `paid_only`, `dead`) override probing for that row.

## 9. What to build next: step 1, Core + API publisher

Goal: **one real placement live on each of the 16 `api_ready` platforms, verified.** Suggested shape, from [docs/design.md](docs/design.md):

1. **`lanes/api/<platform>.py`**: one small adapter per platform with `publish(post) -> live_url` and `exists(content_id)` (so reruns never double-post). Start with Dev.to, Hashnode and Tumblr. `inputs/backlink-runner/test-devto-draft.sh` and `tumblr_oauth_exchange.py` are working references. Publish as **draft first** where the API allows it.
2. **`content/`**: build the post from a client pack (name, one-line and long bio, target URL, anchor text, topic). Make the text unique per platform. Formats differ: Markdown for Dev.to/Hashnode, HTML for Tumblr, Telegraph nodes, and so on.
3. **`verify/`**: fetch `live_url` logged out, confirm the anchor and `href` are present, and record `rel` (dofollow/nofollow/ugc), `noindex` and a screenshot.
4. **`store/`**: SQLite is fine to start (Postgres later). Tables: `accounts`, `placements` (client, platform, content_id, live_url, rel, status, verified_at, evidence paths), `runs`. Reuse the workbook's status names: `account_status` not_started → ready / blocked_*, and `run_status` queued → published → verified / removed.
5. **CLI:** `python3 -m runner publish --client roshan --platform dev-to [--dry-run]` and `python3 -m runner verify --all`.

**Done when:** the 16 platforms each have a verified placement row with evidence, and rerunning publishes nothing twice. **Blocked by decision §6.1:** without a Roshan-owned identity, publish only drafts or test posts.

**Then step 2** (the browser engine; details in design.md):
- An LLM driver reads the Playwright accessibility snapshot plus a screenshot and picks from a fixed action set. It records each successful run as a **recipe** (stable locators plus `{brand.*}` placeholders), replays the recipe with no LLM, and self-heals one step at a time.
- A persistent Chrome profile per client, logged into Google once by a person, unlocks the 47 `sso_google` sites.
- A catch-all mail domain plus an IMAP/webhook reader handles email verification. TOTP secrets cover 2FA, and the WebAuthn virtual authenticator covers passkeys.
- Start with the `sso_google` and `form_clean` rows.

## 10. Background and history

- **2026-11-12:** `backlink-runner/build_sheet.py` turned Yash's 555-platform list into Roshan's workbook (rules only). API keys were collected by hand in Chrome; see `browser-api-sweep-log.md` for each key's story and blockers (GitHub passkey, Disqus/Flickr/Eventbrite captchas).
- **2026-11-13:** the founder asked for a fully unattended, multi-client approach built in-house on Playwright, outside MarkGrid. Design approved; probe built and run three times (full run → re-check of 84 unclear rows → re-check of 50 with fixes).
- **2026-11-16:** packaged for handoff. Inputs and secrets copied into this folder; `common/sources.py` now reads `inputs/backlink-runner/` by default (override with `BACKLINK_DIR`).

Contact for context: Kunal (founder).
