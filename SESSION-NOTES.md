# Session notes: Parteek taking over offpage-runner

Carry-over from the 2026-11-16 onboarding session. Read this after HANDOFF.md; it records what that session found and decided, so a new session doesn't redo it.

**To continue in a new session, paste:**
> Read offpage-runner/HANDOFF.md, docs/design.md and offpage-runner/SESSION-NOTES.md. I own this project and make all decisions. Continue from "Next steps" in SESSION-NOTES.md.

---

## 1. Who owns what
- **Parteek owns offpage-runner end to end and makes every decision.** Where HANDOFF.md says "ask the founder, Kunal", that no longer applies: bring the decision to Parteek with a recommendation.
- The teammate who built it handed it over on 2026-11-16 as a folder (not git) at `/Users/parteek/MarkGrid/seo backlink/offpage-runner/`.

## 2. What the project is (short)
A standalone Python + Playwright service, separate from the MarkGrid app. For any client it will create accounts on backlink platforms, publish content with the client's link, and verify the link, with no person involved. The first client is Roshan (roshan.af, Afghan telecom).

Pipeline: Yash's 555 sites → `build_sheet.py` → workbook (220 sites to do) → `catalog/platforms.yaml` (signup URLs) → **probe** (classifies each site's route) → **API lane** (16 sites with keys) or **browser lane** (LLM-driven Chrome; each successful run saved as a reusable "recipe" with `{brand.*}` placeholders and replayed for later clients) → **verify** (logged-out fetch: anchor, `rel`, noindex, screenshot).

The two biggest unlocks in the browser lane:
- a per-client Chrome profile logged into the client's Google account, for "Continue with Google" (47 sites)
- a catch-all mail domain the robot reads, for email verification (26 plain-form sites)

## 3. Current state (verified 2026-11-16)
- **Done:** design approved; catalog of 220 platforms; Step 0 probe built and run; API keys for 16 platforms in `.env`.
- **Not done:** Step 1 (API publisher + verifier + store + CLI), Step 2 (browser engine), Step 3 (second client). **Nothing has been published; no code creates accounts or posts.**
- **The keys are on the wrong identity:** Kunal's personal Google account and the ops identity `markgridseoops` (Mastodon, Mataroa, Codeberg `markgrid-seo-ops`). Anything published with them shows under those names, not Roshan's.
- **Half-set-up keys:** WordPress.com (no site, no user token), Blogger (no refresh token), Vimeo (upload scope under review). Blocked: GitHub (passkey), Bluesky, Flickr, Disqus, Eventbrite, Archive.org (captchas). See `inputs/backlink-runner/browser-api-sweep-log.md`.
- **Roshan brand text** is in MarkGrid prod Supabase, job `3aafa254-ed4a-415a-bcb3-3cc15c3e1c23`, tables `analysis_brand_foundation` and `analysis_brand_positioning`. Logo, address and phone are not there.

## 4. Problems found in the handoff folder
1. **The final probe run is missing.** HANDOFF.md cites `out/probe/20261113-180349/` and the symlink `out/probe/latest`. Neither exists. The newest folder is `20261113-162214` (older numbers: 41 needs_review instead of 20). `--rerun` depends on `latest`. **Action:** get the 180349 folder from the teammate, or re-run the probe from a server.
2. **The local machine can't run it yet.** It has Python 3.9.6 (3.11+ required), and playwright, openpyxl and pyyaml aren't installed.
3. **The helper scripts look for `.env` in the wrong folder.** `inputs/backlink-runner/test-devto-draft.sh`, `tumblr_oauth_exchange.py` and `scripts/update-api-tracker.py` expect `.env` inside `inputs/backlink-runner/`, but it's at `offpage-runner/.env`. Fix the paths or symlink before using them.
4. **`.env` and the OAuth JSON files hold live keys.** Never print, commit or share them. Rotate them if the folder spreads.

## 5. Open decisions (Parteek decides) and the recommendations given
| Decision | Recommendation |
|---|---|
| Whose accounts | A new Google account for Roshan plus a catch-all mail domain (`<platform>.roshan@ops-domain`). This is the decision that unblocks everything, because the Google sign-in route can't work for Roshan without it. |
| Roshan's written OK | Get it before anything public goes live under their brand. Drafts and test posts are fine meanwhile. |
| LLM key | **Decided 2026-11-16: OpenRouter, not a direct Anthropic key.** `OPENROUTER_API_KEY` in `.env` (placeholder added). Default model for both roles is `anthropic/claude-sonnet-5.5` (`OPENROUTER_MODEL_DRIVER`, `OPENROUTER_MODEL_CONTENT`); swap either in `.env`. Code: `common/llm.py`. Check with `python -m runner check-llm`. |
| Where it runs | A small Linux server with Docker and headed Chrome under Xvfb. Not the MarkGrid VPS. Step 1 can run on the Mac. |
| Content | Claude drafts unique text per platform from Roshan's brand data, and Parteek approves it at first. |

Status when this session ended: Parteek was "getting the required" (accounts and keys). No decision was final yet.

## 5b. Progress on 2026-11-16 (second part of the session)
- The missing probe run `out/probe/20261113-180349/` arrived, and `out/probe/latest` was recreated to point at it. Its numbers match HANDOFF.md, so §4 items 1 and 2 are resolved.
- Python 3.12 venv at `.venv/` (made with `uv`), with all dependencies installed. Run everything as `.venv/bin/python -m ...`.
- **Step 1 skeleton built and dry-run tested:** `runner/` (CLI), `lanes/api/` (Dev.to, Hashnode and Tumblr publish adapters; read-only key checks for the other 13), `content/build.py` (client pack → post), `identity/roshan.yaml` (client pack, still TODO), `store/db.py` (SQLite at `store/offpage.db`), `verify/check.py` (logged-out Playwright check: link, rel, noindex, screenshot).
- **Safety guard:** no real API call (not even a draft) runs until `identity/roshan.yaml` has `approved: true` and no TODO fields.
- **Key check (`python -m runner check-keys`, read-only): 14/16 work.**
  - Codeberg: the token lacks the `read:user` scope.
  - Hashnode: `gql.hashnode.com` returns its HTML site instead of GraphQL. The API may have moved, or it may now need Hashnode Pro.
  - Accounts behind the working keys: kunaltomar597 (Buttondown, GitLab, Raindrop, Vercel), "K T" (GitBook, Netlify), Dev.to user `k_t_5abbe686ef6027cb53c95`, Tumblr `kunal789`, and ops identities for HackMD, Mastodon, Mataroa and Telegra.ph ("MarkGrid SEO").
- **Untested against the real APIs:** the Dev.to, Hashnode and Tumblr publish/exists code, because nothing has been sent yet. Drafts are the first real test.

## 5c. Progress on 2026-11-16 (third part, on the VPS)
- The folder was copied to the MarkGrid VPS at `/root/offpage-runner/`. HANDOFF.md §6.4 says not to run it there; where it runs is still open.
- The `.venv/` is a Mac (arm64) build and does not run on Linux. Google Chrome isn't installed on the VPS.
- `out/probe/latest` arrived as a copied folder, not a symlink.
- **LLM provider decided: OpenRouter.** Added `common/llm.py` (OpenAI-compatible `chat()` with tool calls, `model(role)`, `key_info()`), the `check-llm` CLI command (read-only, free), and the `OPENROUTER_*` placeholders in `.env` and `.env.example`. Key pasted and `check-llm` passed on 2026-11-16 (spending limit $1000 set on the key).

## 5d. Decisions made by Parteek on 2026-11-16 (these replace the open questions in §5)
1. **Accounts:** test on the existing Kunal / ops-identity keys. Post one or two, and move to Roshan-owned accounts only once satisfied.
2. **Roshan's OK:** covered. Roshan has an agreement with MarkGrid allowing them to be used to test the new system.
3. **Where it runs:** on the MarkGrid VPS, **completely separate from MarkGrid**: its own Docker image `offpage-runner:latest`, run through `./run`, with no ports, no compose project, the default bridge network only, and capped at 2 CPU and 4 GB RAM. Nothing is installed on the host.
4. **Content approval:** Parteek approves manually during testing (`approved: true` in the client pack is his step). **Later it must have a fully automatic option** (no manual approval), so keep approval a setting, not hard-wired.
5. **LLM:** OpenRouter (see §5c).

## 5e. Setup done on 2026-11-16 (B items)
- **Runtime:** `Dockerfile` (Python 3.12, Google Chrome 157 stable, Xvfb, Noto fonts) plus the `./run` wrapper. `./run check-llm`, `./run check-keys`, `./run publish ...`, `./run -m probe.probe ...`, `./run --build`. Chrome tested headless and headed. The Mac `.venv/` was deleted; the image replaces it.
- `out/probe/latest` is a symlink again (to `20261113-180349`). Before this, the probe would have crashed, since it calls `unlink()` on `latest`.
- `inputs/backlink-runner/.env` is now a symlink to the project `.env`, so the helper scripts find the keys. Note: `patch_env.py` takes `KEY=VAL` pairs, not the `.env KEY value` form HANDOFF §5 shows.
- `.env` and the two OAuth JSON files were world-readable; they are now `chmod 600`.
- **`identity/roshan.yaml` filled** from roshan.af (About, Contact, schema.org): bios, legal name, logo URL, email, phone, address, socials, plus the first article (drafted by Claude via OpenRouter from site facts only, facts checked by hand). `approved: false` until Parteek reviews it. Dry run OK for Dev.to and Tumblr.
- The Supabase brand data was **not** used. Reading prod DB credentials from other projects needs Parteek's explicit OK.
- `check-keys` from the container: 14/16 (Codeberg scope, Hashnode endpoint), as before.

## 5f. API lane adapters, 2026-11-16 (all written, dry-run tested, nothing published yet)
- **15 publish adapters** in `lanes/api/` (`./run check-publish` lists them): dev-to, tumblr, telegra-ph, mataroa, hackmd, mastodon, notion, gitbook, buttondown, raindrop-io, netlify, vercel, cloudflare-pages, gitlab-pages, hashnode. Shared helpers in `lanes/api/site.py` (HTML page for static hosts, Telegraph nodes, Notion blocks).
- **What "public" means per platform:** Telegra.ph has no drafts at all. Mastodon posts a short status, not the article. Buttondown uses status `imported` + `archive_only`, so it appears in the public archive and is **never emailed** to subscribers. Raindrop makes a bookmark in a public "Roshan" collection. Netlify, Vercel, Cloudflare Pages and GitLab Pages each get one small site per article (`roshan-intro-2026-11`). GitBook gets a new space plus a public "Roshan" site; it never touches the existing "MarkGrid Docs" site.
- **check-publish result: 13/15 ready.**
  - **Hashnode:** since 2026-05-13 every API call (and their CLI) needs a paid **Pro plan**. The code can't fix it. Either buy Pro or move Hashnode to the browser lane.
  - **Notion:** needs `NOTION_PARENT_PAGE_ID` in `.env` (placeholder added). The API can't publish to the web: a person makes a page, uses Share > Connections to add the integration, and Share > Publish for public posts.
- **Telegra.ph from this VPS:** ~75% of connections to Telegram's servers (149.154.x) are reset (IPv6 always fails). The adapter retries up to 10 times and checks the page list before re-sending, so it never double-posts.
- `lanes/api/base.call()` retries dropped connections for reads only; writes are never auto-retried.
- `blake3` was added to requirements (Cloudflare Pages upload hashing); the image was rebuilt.
- **Not yet proven live:** every adapter is written against the official API docs/OpenAPI specs, but none has been sent. The first live run is the real test; expect a fix or two (most likely GitBook URLs, GitLab shared-runner verification, HackMD public link format).

## 5g. FIRST LIVE RUN, 2026-11-16 (public, on Kunal / ops accounts)
**12 published, 11 verified live with the Roshan link.** Logs: `out/live-run-1.log`, `out/verify-run-*.log`; screenshots in `out/evidence/roshan/`. A rerun skipped all 12 (no double posts).

| Platform | Result | rel | Note |
|---|---|---|---|
| Dev.to, Mataroa, Telegra.ph, Tumblr, Netlify, Vercel, Cloudflare Pages, GitBook | verified | dofollow | indexable |
| Mastodon | verified | checker says dofollow | Mastodon normally adds nofollow to status links; confirm by hand |
| Buttondown | link live | dofollow | **page is noindex** (Buttondown archive setting/plan) |
| HackMD | link live | nofollow ugc | **page is noindex**: low SEO value |
| Raindrop | bookmark created, public collection 404 | - | collection is public via API but the page 404s; free account 3 days old. Check in the Raindrop app |
| GitLab Pages | not live | - | "pipeline failed due to the user not being verified": **Kunal must verify his GitLab account** (phone/card), then rerun |
| Hashnode | not attempted | - | needs paid Pro |
| Notion | not attempted | - | needs NOTION_PARENT_PAGE_ID (published page) |

Fixes made during the run: GitBook space title is max 50 chars, and the article now goes into the space's default page; Netlify turns off account-wide visitor SSO per site; Raindrop sets `public` after creating the collection; Tumblr's public URL is `www.tumblr.com/<blog>/<id>` (the blog has no public subdomain); verify retries once in visible Chrome on 401/403/429/503; the GitLab adapter reports the pipeline-level failure reason.

## 5h. Step 2 started: browser lane with browser-use, 2026-11-16
- **Decisions (Parteek):** use the open-source **browser-use** library as the AI page driver; sign up as Roshan with the Google account `r.osha.n.187323@gmail.com` (in `identity/roshan.yaml` under `accounts.google`).
- **Updated 2026-11-16:** agent rules in `engine/agent_rules.py` tell browser-use to **try to pass** captcha/bot checks on the page (not stop immediately). HANDOFF §7 still applies to third-party captcha APIs, proxies and SMS farms.
- **browser-use 1.0.5** pinned in requirements (1.0.6 not on PyPI yet); source cloned for reference at `third_party/browser-use/`. 1.0 drives Chrome over raw CDP, not Playwright. Runs local only: our Chrome, OpenRouter model, no Browser Use key/cloud, telemetry and auto-login off (Dockerfile ENV). Its captcha solver exists only for its cloud browsers, which we never use.
- **Google login:** `./login.sh <client>` starts the robot's Chrome on a virtual screen with a noVNC viewer on the server's **127.0.0.1:6080 only** (open via VS Code port forward), random one-time password; stop the container when signed in. The session lives in `profiles/<client>/` (gitignored). Roshan signed in 2026-11-16.
- Containers now use `--hostname offpage-runner`, and `engine/signup.py` clears stale `Singleton*` locks: a lock from another container made Chrome refuse to start (first Linktree try failed on this, before reaching the site).
- **CLI:** `./run signup --client roshan --platform <id>` (`engine/signup.py`): Google SSO signup, onboarding, display name, bio, one link to the target, free plan; agent tries through captcha walls where possible. Result in `out/signup/<client>/<platform>-<stamp>/result.json` and the store.
- **First run, Linktree: done.** https://linktr.ee/roshanaf (handle `roshan` was taken). Name, bio and a "Roshan" link to roshan.af are live; verify: link present, dofollow, **but the page is noindex**. No avatar (uploader needs a file, not a URL). 24 steps, 166 s, **$1.10** OpenRouter.
- To fix: the browser-use "judge" call fails with HTTP 400 through OpenRouter (result.judgement is None); logo upload needs a downloaded file in the workspace; cost per first run is high, so recipe record/replay matters.

## 6. Next steps
1. Get the missing `20261113-180349` probe folder.
2. Set up Python 3.11+ in a venv, run `pip install -r requirements.txt`, and fix the helper scripts' `.env` path.
3. Settle the account decision.
4. Build **Step 1** per HANDOFF.md §9: `lanes/api/<platform>.py` adapters with `publish()` and `exists()` (no double posts), a `content/` builder, `verify/`, a SQLite `store/`, and the CLI `python3 -m runner publish --client roshan --platform dev-to [--dry-run]`. Start with Dev.to, Hashnode and Tumblr. **Drafts or test posts only** until Roshan-owned accounts exist.
5. Then Step 2, starting with the `sso_google` and `form_clean` rows.

## 7. Rules (still binding except agent captcha attempt — see 5h)
No third-party captcha-solving services, fingerprint spoofing, rotating proxies or throwaway SMS numbers. The browser agent should attempt on-page challenges; report `blocked_*` only when stuck. Use real Chrome only (`channel="chrome"`). Keep secrets only in `.env` or `vault/`. Every placement needs evidence: `live_url`, `rel` and a screenshot. Keep the service out of the MarkGrid repos.
