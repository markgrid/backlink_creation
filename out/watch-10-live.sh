#!/usr/bin/env bash
set -uo pipefail
ROOT="/root/offpage-runner"
cd "$ROOT"
LOG="$ROOT/out/watch-10-live.log"
CDP="http://127.0.0.1:9222"
export OFFPAGE_BROWSER=local
export CLAUDE_CONFIG_DIR="$ROOT/vault/claude-offpage"
PLATFORMS=(ucraft voog im-creator webador webstarts dorik hackernoon livejournal steemit edublogs)
exec >>"$LOG" 2>&1
echo "=== start2 $(date) ==="
host_path() { echo "$ROOT/${1#/app/}"; }
open_tab() {
  (
    cd "$ROOT/claude-max"
    CDP_URL="$CDP" node --input-type=module << 'JS'
import { chromium } from "playwright-core";
const browser = await chromium.connectOverCDP(process.env.CDP_URL);
const ctx = browser.contexts()[0] || await browser.newContext();
const page = await ctx.newPage();
await page.goto("about:blank", { waitUntil: "domcontentloaded", timeout: 20000 }).catch(() => {});
await page.bringToFront().catch(() => {});
await browser.close();
JS
  )
}
for p in "${PLATFORMS[@]}"; do
  echo "BEGIN $p $(date)"
  PREP="$(docker run --rm -v "$ROOT":/app -w /app offpage-runner:latest python -m engine.claude_task --client roshan --platform "$p")" || { echo "PREP_FAIL $p"; continue; }
  TASK="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["task"])' "$PREP")")"
  RUNDIR="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["rundir"])' "$PREP")")"
  echo "TASK $TASK"
  open_tab || echo "TAB_FAIL $p"
  (
    cd "$ROOT/claude-max"
    node src/prelude.mjs --task "$TASK" --out "$RUNDIR" --cdp "$CDP" || true
    if [[ ! -f "$RUNDIR/claude-result.json" ]]; then
      node src/signup.mjs --task "$TASK" --out "$RUNDIR" --cdp "$CDP" || true
    fi
  )
  echo "END $p $(date)"
done
echo "=== batch done $(date) ==="
