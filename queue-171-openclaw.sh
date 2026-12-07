#!/usr/bin/env bash
# Retry a 171-queue site with OpenClaw only after browser-use has finished and failed.
# Own Chrome ports 9500-9599 and container names offpage-oc-*. Never uses 9300-9399.
set -uo pipefail
cd "$(dirname "$0")"
SUM=out/queue-171/summary.txt
DELAY="${OPENCLAW_DELAY_SEC:-1200}"
mkdir -p out/queue-171/openclaw
LOG=out/queue-171/openclaw-summary.txt

find_bin() {
  if [[ -x /root/.openclaw/bin/openclaw ]]; then echo /root/.openclaw/bin/openclaw; return; fi
  if command -v openclaw >/dev/null 2>&1; then command -v openclaw; return; fi
  echo ""
}

load_key() {
  local line
  line="$(grep -m1 '^OPENROUTER_API_KEY=' .env || true)"
  line="${line#OPENROUTER_API_KEY=}"
  line="${line%\"}"; line="${line#\"}"
  export OPENROUTER_API_KEY="$line"
  export OPENROUTER_MODEL_DRIVER="${OPENROUTER_MODEL_DRIVER:-anthropic/claude-sonnet-5.5}"
}

echo "openclaw watcher start $(date -u +%Y-%m-%dT%H:%M:%SZ) delay=${DELAY}s" >> "$LOG"

while true; do
  BIN="$(find_bin)"
  if [[ -z "$BIN" || ! -f "$SUM" ]]; then
    sleep 30
    continue
  fi
  load_key
  if [[ -z "${OPENROUTER_API_KEY:-}" ]]; then
    echo "no OpenRouter key $(date -u +%H:%M:%S)" >> "$LOG"
    sleep 60
    continue
  fi
  now=$(date -u +%s)
  while read -r p ended; do
    [[ -n "$p" ]] || continue
    mark="out/queue-171/openclaw/$p.done"
    [[ -f "$mark" ]] && continue
    end_epoch=$(date -u -d "$(date -u +%Y-%m-%d) $ended" +%s 2>/dev/null || echo 0)
    if (( now < end_epoch + DELAY )); then
      continue
    fi
    # Skip if this browser-use run is still the one in progress (no matching END yet is already filtered).
    SAFE="$(printf '%s' "$p" | tr -cd 'A-Za-z0-9-')"
    NAME="offpage-oc-${SAFE}"
    exec 8>/tmp/offpage-oc-port.lock
    flock 8
    PORT=""
    for cand in $(seq 9500 9599); do
      if ! ss -ltn | grep -q ":${cand} " && ! docker ps --format '{{.Ports}}' | grep -q "127.0.0.1:${cand}->"; then
        PORT="$cand"
        break
      fi
    done
    if [[ -z "$PORT" ]]; then
      flock -u 8
      echo "no free port for $p" >> "$LOG"
      continue
    fi
    PROFILE_IN_CONTAINER="/app/profiles/roshan.sites/${p}"
    docker rm -f "$NAME" >/dev/null 2>&1 || true
    docker run -d --init --name "$NAME" \
      --label project=offpage-runner --hostname offpage-oc \
      --cpus 1 --memory 2g --shm-size 1g \
      -p "127.0.0.1:${PORT}:9223" \
      -v "$PWD":/app -w /app \
      offpage-runner:latest bash -c "
        Xvfb :99 -screen 0 1440x900x24 -nolisten tcp &
        export DISPLAY=:99
        sleep 1
        python -m engine.tcp_forward 9223 9222 &
        exec google-chrome --no-sandbox --no-first-run --no-default-browser-check \
          --remote-debugging-port=9222 --remote-allow-origins=* \
          --user-data-dir='${PROFILE_IN_CONTAINER}' --window-size=1440,900 about:blank
      " >> "$LOG" 2>&1
    flock -u 8
    ready=0
    for _ in $(seq 1 40); do
      curl -sf "http://127.0.0.1:${PORT}/json/version" >/dev/null && { ready=1; break; }
      sleep 0.5
    done
    if [[ "$ready" != 1 ]]; then
      echo "chrome failed $p $(date -u +%H:%M:%S)" >> "$LOG"
      docker rm -f "$NAME" >/dev/null 2>&1 || true
      continue
    fi
    python3 - "$PORT" << 'PY'
import json, os, sys
from pathlib import Path
port = sys.argv[1]
path = Path.home() / ".openclaw" / "openclaw.json"
cfg = {}
if path.exists():
    try:
        cfg = json.loads(path.read_text())
    except Exception:
        cfg = {}
cfg.setdefault("browser", {})
cfg["browser"].update({
    "enabled": True,
    "defaultProfile": "roshan",
    "noSandbox": True,
})
cfg["browser"]["profiles"] = {
    "roshan": {"cdpUrl": f"http://127.0.0.1:{port}", "attachOnly": True}
}
cfg.setdefault("tools", {})
cfg["tools"]["profile"] = "coding"
also = cfg["tools"].get("alsoAllow") or []
if "browser" not in also:
    also.append("browser")
cfg["tools"]["alsoAllow"] = also
cfg.setdefault("plugins", {}).setdefault("entries", {}).setdefault("browser", {})["enabled"] = True
cfg.setdefault("agents", {}).setdefault("defaults", {}).setdefault("model", {})["primary"] = "openrouter/anthropic/claude-sonnet-5.5"
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(cfg, indent=2) + "\n")
PY
    task="out/queue-171/openclaw/$p.task.txt"
    cat > "$task" << EOF
Create a Roshan backlink on one website only. Site id: ${p}.
Catalog file: /root/offpage-runner/catalog/platforms-171.yaml (use that site's home and signup URL).
Brand facts: /root/offpage-runner/identity/roshan.yaml. Do not invent facts.
The browser profile "roshan" is already attached and is signed in to Roshan's Google account.
Open the signup page, finish the free account, and put https://www.roshan.af/ on the public profile or listing.
Stay on the free plan. Never type a card number. Do not change the Google account.
When finished, write the public URL and what the page showed.
EOF
    echo "BEGIN $p port=$PORT $(date -u +%H:%M:%S)" >> "$LOG"
    "$BIN" agent --local --session-id "offpage-171-$p" \
      --model "openrouter/anthropic/claude-sonnet-5.5" \
      --timeout 900 --message-file "$PWD/$task" \
      > "out/queue-171/openclaw/$p.log" 2>&1
    echo "END $p exit=$? $(date -u +%H:%M:%S)" >> "$LOG"
    date -u +%Y-%m-%dT%H:%M:%SZ > "$mark"
    docker rm -f "$NAME" >/dev/null 2>&1 || true
  done < <(awk '/^END / && $3 !~ /^exit=0$/ {print $2, $4}' "$SUM")
  if grep -q "^queue done " "$SUM" 2>/dev/null; then
    pending="$(awk '/^END / && $3 !~ /^exit=0$/ {print $2}' "$SUM" | while read -r p; do
      [[ -f "out/queue-171/openclaw/$p.done" ]] || echo "$p"
    done)"
    [[ -z "$pending" ]] && break
  fi
  sleep 60
done
echo "openclaw watcher done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
