# LOCAL HANDOFF — offpage-cursor (server → PC)

**Read this first** when this folder is opened after download from the VPS.  
Written **2026-11-17**.

**Sibling (required):** `offpage-runner2/` must sit next to this folder. Almost everything you need for a run (Chrome profiles, catalog, Google password, Bright Data / scrape vault, task preparer) lives **there**. This folder is only the **Cursor Agent + browser MCP** signup driver. **Apify is out** — dropped; it did not bypass Cloudflare.

Also read: `../offpage-runner/LOCAL-HANDOFF.md` (full Roshan / CF / proxy story).

---

## 0. What this folder is

A **separate** signup bot from Claude Max. Same goal: for one platform at a time, open signup in Chrome already on Roshan’s Google account, create a **free** account, publish one public item linking to `https://www.roshan.af/`.

| Item | Detail |
|---|---|
| Entry | `./cursor-signup.sh <client> <platform>` |
| Agent | `@cursor/sdk` in `src/run.mjs` (default model `composer-2.5`) |
| Browser tools | MCP server `src/browser-mcp.mjs` over CDP |
| Chrome ports | **9400–9499**, container name `offpage-cursor-<platform>` (does not clash with Claude’s ports) |
| API key | `vault/cursor.env` → `CURSOR_API_KEY` |
| Memory | `memory/roshan.yaml`, `memory/platforms.yaml`, `memory/probe-summary.md`, `memory/system-prompt.md` |

It does **not** replace offpage-runner. It **calls into** runner to prepare `task.txt` and copy the Chrome profile.

---

## 1. What we are building right now

Same Roshan off-page automation as the runner. **Immediate local goal:** use this driver (or Claude’s) on a **PC** with **local proxies** to get past **Cloudflare**, because the VPS exhausted or blocked every cloud proxy path we tried.

This Cursor stack already supports:

- **Local Docker Chrome** + Roshan profile (default).
- **Bright Data Browser API** when `OFFPAGE_BROWSER=brightdata` (loads `offpage-runner/vault/brightdata.env`) — **do not use for Google SSO until KYC**; password typing is forbidden.

It does **not** yet mirror runner’s `OFFPAGE_HTTP_PROXY` / `ProxiedChrome` path. On local PC, either:

- Add the same Playwright-proxy launch pattern the runner has in `engine/scrape_proxy.py`, **or**
- Point CDP at a Chrome you started yourself with `--proxy-server=…` and the Roshan profile, **or**
- Run CF retries primarily via `offpage-runner` Claude/`engine/signup.py` which already has ProxiedChrome, and use Cursor for non-proxy sites.

---

## 2. What has happened (Cursor lane)

- Folder was built so Cursor could run in parallel with Claude Max without sharing ports.
- Large Cursor queues ran on the server (see runner `docs/RUN-REPORT-roshan.md` — Cursor drove a majority of browser attempts).
- Bright Data was wired into `cursor-signup.sh` + `src/brightdata.mjs` the same day as the runner.
- CF + Bright Data was a dead end for Google password; focus moved to **local Chrome + HTTP proxy** on the runner; Cursor left on Bright Data/local switch only.
- Server phase stopped for **download to local** to continue CF bypass with working proxies.

---

## 3. What is happening / paused

- No intentional live Cursor queue should be running on the VPS after this handoff.
- `OFFPAGE_BROWSER` currently intended as **`local`** (set in runner `vault/scrape.env` / `brightdata.env`).
- Runner `OFFPAGE_HTTP_PROXY=off` until a proxy works from the PC.
- This folder’s `vault/` only has `cursor.env`. All other secrets are in **runner** `vault/`.

---

## 4. What we have tried (relevant to this driver)

| Try | Outcome |
|---|---|
| Cursor + local Docker Chrome + Roshan profile | Works for many non-CF sites; Google password available via task text |
| Cursor + Bright Data CDP | Opens pages; Google password field → **Forbidden** (KYC) |
| Runner ProxiedChrome + Scrape.do / ScrapingBee | Quota exhausted on server trials — Cursor never got that proxy wiring |
| Apify | **Removed** from this workspace — did not bypass Cloudflare; do not re-add |

Use local Chrome (`OFFPAGE_BROWSER=local`, `OFFPAGE_HTTP_PROXY=off`) unless told otherwise.

---

## 5. What you should do locally

1. Place folders as:
   ```
   <somewhere>/offpage-runner/
   <somewhere>/offpage-cursor/
   ```
2. Export paths (defaults still hardcode `/root/...`):
   ```bash
   export OFFPAGE_RUNNER="/absolute/path/to/offpage-runner"
   cd /absolute/path/to/offpage-cursor
   # vault/cursor.env already has CURSOR_API_KEY
   ```
3. Ensure runner has Docker image / Chrome profile:
   ```bash
   cd "$OFFPAGE_RUNNER" && ./run --build   # if using Docker Chrome prep
   # Confirm profiles/roshan is signed into Google; else ./login.sh roshan
   ```
4. Install Node deps if needed: `npm install --omit=dev`
5. Smoke-test a **non-CF** site first, then a CF site once proxy exists:
   ```bash
   ./cursor-signup.sh roshan <platform>
   ```
6. For Cloudflare: prefer getting **runner** `OFFPAGE_HTTP_PROXY` working first (ProxiedChrome already exists), then either reuse that CDP pattern here or drive CF sites with Claude until Cursor has proxy parity.

---

## 6. Secrets in this folder

| Path | Contents |
|---|---|
| `vault/cursor.env` | `CURSOR_API_KEY=…` (Cursor Agent SDK) |

**Not in this folder (use runner):**

- Roshan Google password → `offpage-runner/vault/roshan-google.password` (copied into task by preparer)
- Bright Data / Scrape.do / ScrapingBee → `offpage-runner2/vault/*.env` (no Apify)
- Claude Max OAuth → `offpage-runner/vault/claude-offpage/`
- Chrome profiles → `offpage-runner/profiles/roshan/`

Treat the whole download as secret. Do not publish.

---

## 7. How a run works (code path)

```
cursor-signup.sh
  → sources vault/cursor.env + OFFPAGE_RUNNER/vault/brightdata.env
  → docker run offpage-runner:latest  python -m engine.claude_task --client --platform
       (writes task.txt, copies profile + brand uploads into a run dir under runner/out/signup/…)
  → if OFFPAGE_BROWSER=brightdata: CDP = Bright Data WSS
    else: start Docker Chrome on port 9400–9499 with Roshan site profile
  → node src/run.mjs --task … --out … --cdp …
       → Agent.create(@cursor/sdk) + MCP browser-mcp.mjs attached to CDP
```

Important files:

- `cursor-signup.sh` — orchestration
- `src/run.mjs` — Cursor agent prompt + stream
- `src/browser-mcp.mjs` — Playwright-over-CDP tools (`browser_look`, `browser_click`, …)
- `src/brightdata.mjs` — CDP URL resolution; `OFFPAGE_RUNNER` default `/root/offpage-runner`
- `WORKFLOW.md` — product rules (free plan only, no cards, stop on hard challenges)
- `memory/*` — brand + catalog copy for the agent

---

## 8. Path fixes on Windows / non-VPS

Search/replace or always export:

- `OFFPAGE_RUNNER` (required)
- Hardcoded `/root/offpage-runner` and `/root/offpage-cursor` in `queue-10.sh`, README examples, logs

Docker is assumed for Chrome on the server. On a PC you may prefer host Chrome + CDP; if so, start Chrome with remote debugging and pass `--cdp` / env accordingly (may need a small script change).

---

## 9. Rules for the local agent

1. Read **this file** + `../offpage-runner/LOCAL-HANDOFF.md` before changing behavior.
2. Do not modify Claude driver scripts “in place” to merge stacks — keep ports and entrypoints separate.
3. Never enter payment cards on target sites; free plan only.
4. Proxies for Cloudflare are **in scope** for this local phase (Parteek-approved experiments). Prefer the runner’s ProxiedChrome until this folder has the same.
5. Do not log or commit `CURSOR_API_KEY` or Google passwords.
6. If Bright Data is on, expect Google SSO to fail until KYC — use `OFFPAGE_BROWSER=local`.

---

## 10. Success criteria (Cursor-specific)

- [ ] `./cursor-signup.sh roshan <platform>` works with `OFFPAGE_RUNNER` pointed at the local runner path.
- [ ] Google password can be typed in the local Chrome session.
- [ ] Either Cursor gains HTTP-proxy CDP parity with runner, **or** CF sites are delegated to runner ProxiedChrome with a documented split.

---

*Older `README.md` / `WORKFLOW.md` still say proxies are out of policy; that default is overridden for the local Cloudflare push — see runner LOCAL-HANDOFF §5.*
