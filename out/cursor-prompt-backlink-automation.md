# Task: set up repeatable monthly backlink publishing (Roshan pilot, then any client)

You are working in the `offpage-runner` project. The own-blogs lane lives in the sibling folder `offpage-runner2/lanes/own_sites`.

**Goal:** turn the existing tools into a pipeline that publishes **new, real articles or pages every month** for a client on platforms where we post our own content. That means no editor and no new directory or profile listings.

**Pilot:** Roshan (target `https://www.roshan.af/`). Build it so any client can be added later.

A separate Cursor run is doing the **Roshan fix pass** (`out/roshan-fix-list.md`, `out/roshan-fix-results.csv`). Do not touch those files or the platforms in that list while it runs.

## 1. Read these first

1. `CLAUDE.md`, `LOCAL-HANDOFF.md`, `docs/design.md`: project rules and design.
2. `out/top-100-repeatable.md`: the platform list. Work only on **Tier A** in this task.
3. `runner/__main__.py`: the CLI.
   - `check-keys` and `check-publish`: read-only checks.
   - `publish --client --platform --article [--public] [--dry-run]`: draft by default. It refuses unless the client pack has `approved: true` and no `TODO`. It is idempotent per `(client, platform, content_key)`.
   - `verify --client`: logged-out link check that stores `rel` and `noindex`.
   - `status --client`
4. `lanes/api/*.py`: one publisher per platform (`PLATFORM_ID`, `whoami`, `publish`, `exists`). `lanes/api/base.py` defines `Post` and `Published`.
5. `content/build.py`: turns a client pack (`identity/<client>.yaml`) into a `Post`. Articles live under `articles:` with a permanent `key`.
6. `identity/roshan.yaml`: Roshan's approved brand texts and facts. **The only source of facts.**
7. `offpage-runner2/lanes/own_sites/README.md`: the own-blogs lane.
   - `plan`, `write --go`, `publish --go`, `verify`
   - The writer uses OpenRouter. `validate.py` enforces one link, approved facts only, and a cap on overlap with other posts.
8. `store/offpage.db`: tables `accounts`, `placements`, `runs`.

## 2. Rules (must follow)

- **Secrets:** never print, log, paste or commit values from `.env`, `vault/` or OAuth files.
- **Drafts first:** every new article is published as a **draft or dry run first**. Go public only after a person sets `approved: true` for that month's articles. Do not set `approved` yourself.
- **Content:**
  - real, useful, unique per platform, built only from facts in the client pack;
  - one link to the target URL, with brand or URL anchor text only (`Roshan`, `Roshan Afghanistan`, `roshan.af`);
  - no invented numbers or claims.
- **Pace:** at most 3 new items per platform per client per month, spread across the month. No bursts.
- **Bot checks:**
  - do not use captcha solvers, proxies, fingerprint spoofing or throwaway phone numbers;
  - if a platform needs a captcha, phone check or payment, stop and list it for a person.
- **Repos:**
  - keep this service separate from the MarkGrid repos;
  - do not push commits to the llm-blog repo (see section 3, step 6);
  - do not change the daily poster.
- **Own blogs:** if a client pays for a link on our own blogs, it must carry `rel="sponsored"`.
- **Tests:** add tests or a `selftest` for new code, and keep existing checks passing.

## 3. Phase 1: Roshan pilot on Tier A platforms that already work

1. **Environment.**
   - `./run --build`: the `offpage-runner:latest` image may be missing.
   - Then run `./run check-llm` and `./run check-publish`. Report which platforms are ready, without printing key values.
   - Last known state:
     - keys pass for `mataroa`, `netlify`, `gitlab-pages`, `vercel`, `tumblr` and `cloudflare-pages`;
     - `notion` needs `NOTION_PARENT_PAGE_ID`;
     - `hashnode` now needs a paid plan;
     - the Codeberg token lacks the needed scope.
2. **Monthly content plan.** Add a small module (for example `content/monthly.py`) that, for a client and a month, plans **3 article topics**.
   - Each topic gets its own angle, using only pack facts.
   - Each article gets a permanent key like `2026-12-a`, `2026-12-b` and `2026-12-c`.
3. **Writing.**
   - Reuse the own-sites writer and `validate.py` approach (OpenRouter, facts only, one link, overlap cap) to write the 3 articles.
   - Add per-platform `overrides` so each platform gets different wording.
   - Save them into `identity/roshan.yaml` under `articles:` with a `TODO` marker, so the publish gate stays closed.
4. **Dry run.** Run `./run publish --client roshan --platform mataroa,netlify,gitlab-pages,vercel,tumblr,cloudflare-pages --article <key> --dry-run` for each key, and show the output.
5. **STOP for human approval.** Print the 3 articles and the dry-run output. A person reviews them, removes the `TODO`, and keeps `approved: true`. Then publish with `--public`, one article per day, not all at once.
6. **Own blogs.**
   - In `offpage-runner2`, extend `lanes/own_sites` so `plan` can make a new monthly set (3 posts per site) for any client in `identity/`, with new slugs. Keep `write --go`, `publish --go` and `verify`.
   - **Going live:** the five sites are static, and they rebuild only when the llm-blog repo gets a new commit. The daily poster commits three times a day, so new posts go live after its next run. Wait for that; do not push to that repo.
7. **Verify.**
   - Run `./run verify --client roshan`, plus `python3 -m lanes.own_sites verify`.
   - A link counts only if the page returns HTTP 200, has an `<a href>` to the target URL, and is checked logged out. Record `rel` and `noindex`.

## 4. Phase 2: Blogger and WordPress.com publishers

Both are proven follow links. Roshan already has `roshanaf-telecom.blogspot.com` and `roshan834.wordpress.com`.

1. **`lanes/api/blogger.py`**
   - Blogger API v3 with Google OAuth (installed-app flow; the client JSON is `GOOGLE_OAUTH_CLIENT_JSON`).
   - A person approves access once per client account.
   - Store the refresh token in the client's key file (Phase 3), never in the repo.
   - Uses `BLOGGER_BLOG_ID`.
2. **`lanes/api/wpcom.py`**
   - WordPress.com REST API with OAuth (`WPCOM_CLIENT_ID`, `WPCOM_CLIENT_SECRET` and `WPCOM_REDIRECT_URI` exist).
   - A person approves once per client site.
3. **Same interface for both:** `PLATFORM_ID`, `whoami()`, `publish(post, draft)`, `exists(content_id)` and `preview(post)`.
   - Register them in `lanes/api/__init__.py`.
   - Draft and dry-run must work before public.
4. **Test on Roshan** with one draft each. A person approves the draft, it goes public, and you verify it.

## 5. Phase 3: make it work for any client

1. **Per-client keys.** Today `common/env.py` reads one `.env`, so every client would post through the same accounts.
   - Add per-client key files: `vault/clients/<client>.env`. Load them first, falling back to `.env` only for shared app credentials (OAuth client IDs, OpenRouter).
   - Publishers must use the client's own account or token.
2. **Onboarding command**, for example `./run onboard --client <name>`. It checks:
   - the identity pack exists and is approved;
   - which Tier A platforms have the client's own account and key;
   - what a person still has to create.

   It never creates accounts behind bot checks.
3. **Scheduler**, for example `./run monthly --client <name> [--go]`:
   - plans the month (3 items per platform);
   - writes drafts;
   - waits for approval;
   - publishes one item per day;
   - verifies each item 1–2 days later.
4. **Monthly report**, `out/<client>-monthly-<YYYY-MM>.md`:
   - per platform: new URLs, `rel`, `noindex`, verified yes/no and failures;
   - totals: new links and new linking websites.

## 6. Out of scope for this task

- Tier B and Tier C platforms.
- Browser-only Tier A sites (Google Sites, Strikingly, SimDif, Carrd).
- New sign-ups on any site.
- Guest posts, directories and profiles.
- The Roshan fix list.

## 7. Done when

- Phase 1: Roshan has 3 approved articles published on the working Tier A API platforms and the own blogs, and every placement is verified in `store/offpage.db` with `rel` and `noindex` recorded.
- Phase 2: Blogger and WordPress.com publishers exist, are tested, and each has one verified Roshan post.
- Phase 3: per-client keys, onboarding check, monthly command and report exist, with tests. A short `docs/MONTHLY-PUBLISHING.md` explains how to add a new client and run a month.
- Summary in `out/automation-setup-summary.md`:
  - what was built, with file paths;
  - which platforms are live per client;
  - what is waiting on a person: approvals, OAuth approvals, accounts to create.
