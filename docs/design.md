# Unattended off-page runner: design

## Context
The founder wants a service that creates accounts, publishes content and checks the links on a long list of platforms (Yash's 555, Roshan first) **with no person in the loop**. It must work again for other clients. It sits **outside MarkGrid** (not in the dashboard, frontend or orchestrator), built by us on Playwright, not on off-the-shelf backlink or browser-cloud vendors. Approved 2026-11-13. Build order is in "Steps" below.

What exists today (`markgrid-new/backlink-runner/`):
- `build_sheet.py` → `roshan-backlink-accounts.xlsx`. It has 555 rows, of which 223 are not skipped: 126 browser, 37 API, 53 form. It already has the right columns (`lane`, `adapter_id`, `capabilities`, `account_status`, `session_ref`, `run_status`, `live_url`, `link_rel`, `screenshot_ref`, `failure_reason`).
- `.env` holds working credentials for 16 APIs (Dev.to, Hashnode, Tumblr, Mastodon, Notion, HackMD, GitBook, Telegra.ph, Mataroa, Buttondown, Raindrop, Netlify, Vercel, CF Pages, GitLab, Codeberg). `patch_env.py`, `tumblr_oauth_exchange.py` and `google-oauth-desktop-client.json` are reusable.
- What the non-skipped rows need to do: build a page (56), post an article (26), upload a document (24), set up a profile link (20), upload media (19), bookmark (16), fill a listing form (16), post a press release (9), post in a community (7).

## Core idea: learn a site once, replay it forever, for any client
Don't hand-write 500 scripts. Build **one engine** that:
1. **Probes** each site and works out which route it can take.
2. On the first visit, **drives the page with an LLM** (Claude) that reads the Playwright accessibility snapshot and a screenshot, and picks actions from a small fixed set.
3. **Records** each successful run as a **recipe**: steps with stable locators (role + name, label, placeholder, then CSS as a fallback). Values are stored as identity fields (`{brand.name}`, `{brand.bio_short}`, `{email}`), never as Roshan's literal text.
4. **Replays** the recipe for the next client with no LLM. When a step fails, it calls the LLM for that one step only, fixes it and saves the new version (self-healing).

Recipes belong to the platform, not the client. So client #2 costs almost nothing on any site that client #1 already went through.

## The pieces that remove the human
| Human step today | Unattended replacement |
|---|---|
| Typing a signup form, DOB widgets, dropdowns | LLM form driver first, then recipe replay |
| Email verification / magic link / emailed OTP | **Own mail domain with catch-all**: an alias per client per platform (`devto.roshan@ops-domain`), inbound webhook or IMAP poller, link/OTP pulled out automatically, Playwright opens it |
| Signup captcha + email verify on SSO-capable sites | **"Sign in with Google/GitHub/Microsoft"** from a **persistent Chrome profile per client** that is signed in to that client's Google account once at onboarding. SSO signup usually skips both the site's captcha and its email check. This is the biggest unlock and the probe measures exactly how many rows it covers |
| 2FA codes | Save the TOTP secret at enrolment, generate codes with `pyotp` |
| Passkey walls (e.g. GitHub PAT) | Playwright CDP **WebAuthn virtual authenticator**: register a passkey on the account once, keep its key in the vault, and the runner answers passkey prompts itself |
| SMS OTP | One real number per client (Twilio/Plivo), inbound SMS webhook gives the code to the runner |
| OAuth token exchanges (Blogger, WP.com, Vimeo, Imgur) | Local callback server plus a scripted consent click in the logged-in profile; refresh tokens saved to the vault |
| Unstable editors (rich text, uploads) | After the first LLM run, capture the site's **own XHR/JSON calls** (HAR) and replay them directly with the session cookies. Faster and steadier than clicking through the page |
| Checking the link | Logged-out fetch of `live_url`: anchor present, `rel`, `noindex`/robots, screenshot. Rechecked automatically on day 7 and day 30 |

**Not in this design:** captcha-solving services, fingerprint spoofing, rotating proxies and throwaway SMS numbers. A run that still hits a visible challenge after the SSO route is marked `blocked_challenge` and the runner moves on. It never waits for a person. The probe will show how many rows that actually is.

## Service layout (Python + Playwright)
**Location:** a new folder at the workspace root, `/Users/kunaltomar/Desktop/markgrid-new/offpage-runner/`. It is standalone, not inside `backlink-runner/` and not inside any MarkGrid repo. `backlink-runner/` stays as it is. The new service reads its workbook, `.env` and helper scripts by path or copies them; it never edits them.
```
offpage-runner/
  probe/            # step 0: visit every signup_url, classify route
  engine/
    driver.py       # LLM page driver (accessibility snapshot + screenshot → action)
    actions.py      # fill, select, check, click, upload, wait_email, wait_sms, totp, passkey, done, blocked
    recipes/        # learned per-platform recipes (YAML, versioned)
    replay.py       # deterministic replay + per-step self-heal
    xhr_replay.py   # replay the site's own API calls from HAR
  lanes/api/        # 16 ready API adapters (Dev.to, Hashnode, ... from .env)
  identity/         # client packs: brand fields, logo, mail alias rule, phone, Google profile
  inbox/            # catch-all receiver, link/OTP extraction
  vault/            # encrypted secrets per client × platform (not git)
  profiles/         # persistent Chrome profiles per client (volume, encrypted backup)
  content/          # unique text per placement (Claude), per-platform format (md/html/plain)
  verify/           # live check + rechecks
  store/            # Postgres: jobs, accounts, placements, runs; queue via SKIP LOCKED
  workers/          # N Playwright workers; one live session per account; per-domain rate limit
```
- **State machine.** Use the workbook enums as they are. `account_status`: not_started → signing_up → verifying → ready / blocked_*. `run_status`: queued → drafting → published → verified / removed. Every step checks first ("account exists?", "content_id already published?") so a rerun is always safe.
- **Evidence for every run.** Keep the Playwright trace zip, screenshots and a video on failure. The workbook (or a CSV export) becomes a report built from Postgres.
- **Where it runs.** One Docker host of our own, with headed Chrome under Xvfb so profiles act like a normal browser. It does **not** run on the MarkGrid VPS.

## Steps when we build (later, all inside `markgrid-new/offpage-runner/`)
0. **Probe (1–2 days).** A read-only crawl of the 223 non-skipped `signup_url`s. For each site it records: SSO buttons, captcha script present (recaptcha/hcaptcha/turnstile), email/phone fields, passkey, paywall and editor type. Output: a route for each row plus the real count of unattended vs `blocked_challenge` rows. **This number decides the rest.**
1. **Core (≈1 week).** Postgres store, worker, vault, catch-all inbox, the 16 API adapters publishing one placement each, plus the verifier.
2. **Engine (≈2 weeks).** LLM driver, recipe recorder and replay, SSO route through persistent profiles, TOTP, virtual passkey and XHR replay. Start with the SSO-capable browser rows and grow from there.
3. **Second client.** Onboard a test client with its own identity pack and replay Roshan's recipes, to prove the per-client cost is near zero.

## Decisions (my defaults)
- **Account owner per client.** A dedicated Google account and mail aliases per client on an ops domain. Roshan's written OK is still pending.
- **LLM.** Claude Sonnet (`anthropic/claude-sonnet-5.5`) through **OpenRouter** as the page driver, called only on first runs and repairs. Model per role is set in `.env` (`OPENROUTER_MODEL_DRIVER`, `OPENROUTER_MODEL_CONTENT`), so it can be swapped without code changes. Updated 2026-11-16.
- **Language.** Python, which matches the existing scripts.

## Verification (when built)
- Probe: a route table for all 223 rows, with 10 rows spot-checked by hand.
- Core: 16 API placements go live and the verifier passes on each (anchor + rel recorded).
- Engine: 10 browser rows run end-to-end from a cold start with no input. The same 10 then replay for a second client with zero LLM calls. A deliberately broken locator self-heals.
