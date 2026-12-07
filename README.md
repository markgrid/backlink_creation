# offpage-runner

> **Teammate picking this up (December 2026)? Read [TEAM-HANDOFF.md](TEAM-HANDOFF.md) first.** The lists, the recorded live URLs, and the desk log are in [share/](share/).
>
> Older download notes: [LOCAL-HANDOFF.md](LOCAL-HANDOFF.md) (17 November 2026). Older onboarding: [HANDOFF.md](HANDOFF.md).

A standalone service that creates platform accounts, publishes client content and checks the links with no person in the loop, for any client. It is **not** part of MarkGrid (no dashboard, frontend or orchestrator code). Full design: [docs/design.md](docs/design.md).

## Status
| Step | What | State |
|---|---|---|
| 0 | Probe: classify every platform's signup route | **built** (`probe/`) |
| 1 | Core: job store, workers, vault, catch-all inbox, 16 API adapters, link verifier | **in progress** (15 publish adapters written, 13 ready, none live yet; see SESSION-NOTES §5f): `python -m runner` CLI, SQLite store, verifier, Dev.to/Hashnode/Tumblr adapters, key check for all 16 (see SESSION-NOTES.md) |
| 2 | Engine: LLM page driver, recipe record/replay, Google SSO profiles, TOTP, virtual passkey, XHR replay | not started |
| 3 | Second client on the same recipes | not started |

## Inputs (read-only)
- `inputs/backlink-runner/roshan-backlink-accounts.xlsx`: the 555-row workbook (220 non-skipped rows). Override the folder with `BACKLINK_DIR`.
- `inputs/backlink-runner/api-lane-38-tracker.csv`: which APIs already have credentials.
- `catalog/platforms.yaml`: homepage plus known signup URL for each `platform_id`. This file is ours to edit.

These are copies of the original `backlink-runner/` folder, bundled for the handoff.

## Run it (on the VPS: inside its own container)
```bash
cd /root/offpage-runner
./run --build                                   # build the image (Python 3.12 + Chrome + Xvfb), once
./run check-llm                                 # OpenRouter key
./run check-keys                                # the 16 platform keys
./run publish --client roshan --platform dev-to --dry-run
./run -m probe.probe --only dev-to,wix          # any other module
```
The commands below are the original Mac instructions; on the VPS put `./run -m` in front of the module instead of `python3 -m`.

## Run the probe
```bash
cd offpage-runner
pip3 install -r requirements.txt     # Playwright uses the installed Google Chrome (channel="chrome")
python3 -m probe.probe                         # all 220 rows, ~15 min
python3 -m probe.probe --only wix,medium       # some rows
python3 -m probe.probe --headed --limit 5      # watch it
```
The probe opens each signup page, follows a "Sign up"/"Log in" link or button for up to two hops, and records SSO buttons, captcha vendors (loaded vs visible), bot walls, form fields and text flags. It **never types or submits**. Rows that hit a bot wall or fail to load in headless are re-checked automatically in a visible Chrome with the window parked off-screen.

### Stop and resume
Every finished row is saved to `out/probe/<run>/partial.jsonl` right away, and the run's settings are kept in `run.json`. To stop, press Ctrl-C or `pkill -f probe.probe`. To continue where it stopped:
```bash
python3 -m probe.probe --resume <run-folder>        # e.g. --resume 20261113-162214
```
A finished run has a `COMPLETE` file. To re-probe only some routes of the last full run and merge them in: `--rerun needs_review,unreachable`.

**Run history (2026-11-13):**
- `20261113-151031`: full 220-row run.
- `20261113-162214`: re-probe of its 84 unclassified rows, merged in. Result: 81 unattended, 59 probable, 24 blocked, 50 unclassified, 6 dead.
- `20261113-180349`: re-probe of those 50 with cookie-banner handling, post-click modal wait, blank-page re-check and catalog hints. If it was stopped, resume it with `python3 -m probe.probe --resume 20261113-180349 --concurrency 2`.

On this Mac and office network, heavy apps take 20–40 s to render, so use `--concurrency 2` or `3`. The office web filter (Fortinet) intercepts some sites; those show as `local_network_block`.

Output goes to `out/probe/<timestamp>/` (`latest` points at the newest finished run):
- `summary.md`: counts per route and the platforms in each.
- `results.csv` / `results.jsonl`: one row per platform, with the evidence (which captcha URL matched, steps taken, final URL).
- `shots/<platform_id>.png`: what the page looked like.

### Routes
| Route | Meaning |
|---|---|
| `api_ready` | API credentials already exist |
| `google_account` | The product *is* a Google account (Sites, Docs, Drive) |
| `sso_google` | "Sign up with Google": unattended through the client's logged-in Chrome profile |
| `sso_other` | Only GitHub/Microsoft/Apple/Facebook/LinkedIn SSO |
| `form_clean` | Plain form with no captcha seen: form fill plus catch-all inbox |
| `form_invisible_check` | Form with a background check script (reCAPTCHA v3, Turnstile): try it, outcome unproven |
| `blocked_challenge` | Visible captcha and no SSO: the runner skips it |
| `blocked_botwall` | Bot wall (Cloudflare, DataDome, disguised 403/404) even in visible Chrome |
| `needs_review` | No signup form found: fix the URL in `catalog/platforms.yaml` |
| `unreachable` | Page failed to load |

## Rules
- No captcha-solving services, fingerprint spoofing, rotating proxies or throwaway SMS numbers. A challenge the SSO route can't avoid is recorded and skipped, never waited on.
- Secrets live in `vault/` and `.env` (both gitignored), never in the workbook or the catalog.
