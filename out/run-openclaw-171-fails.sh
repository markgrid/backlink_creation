#!/usr/bin/env bash
# One OpenClaw retry at a time for browser-use failures that still have a page to make.
# Ports 9500-9599, containers offpage-oc-*. Does not touch Cursor or Claude Chrome.
set -uo pipefail
cd /root/offpage-runner
BIN=/root/.openclaw/bin/openclaw
LOG=out/queue-171/openclaw-summary.txt
mkdir -p out/queue-171/openclaw
SITES=(infinityfree byethost replit awardspace deno-deploy)

line="$(grep -m1 '^OPENROUTER_API_KEY=' .env || true)"
line="${line#OPENROUTER_API_KEY=}"
line="${line%\"}"; line="${line#\"}"
export OPENROUTER_API_KEY="$line"
if [[ -z "${OPENROUTER_API_KEY:-}" ]]; then
  echo "no OpenRouter key $(date -u +%H:%M:%S)" >> "$LOG"
  exit 1
fi
echo "openclaw retries start $(date -u +%Y-%m-%dT%H:%M:%SZ) sites=${SITES[*]}" >> "$LOG"

for p in "${SITES[@]}"; do
  mark="out/queue-171/openclaw/$p.done"
  if [[ -f "$mark" ]]; then
    echo "skip $p already marked $(date -u +%H:%M:%S)" >> "$LOG"
    continue
  fi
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
    exit 1
  fi
  PROFILE="/root/offpage-runner/profiles/roshan.sites/${p}"
  mkdir -p "$PROFILE"
  rm -f "$PROFILE/SingletonLock" "$PROFILE/SingletonCookie" "$PROFILE/SingletonSocket"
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
        --user-data-dir='/app/profiles/roshan.sites/${p}' --window-size=1440,900 about:blank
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
import json, sys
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
cfg["browser"].update({"enabled": True, "defaultProfile": "roshan", "noSandbox": True})
cfg["browser"]["profiles"] = {"roshan": {"cdpUrl": f"http://127.0.0.1:{port}", "attachOnly": True}}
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
    --timeout 1200 --message-file "$PWD/$task" \
    > "out/queue-171/openclaw/$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> "$LOG"
  date -u +%Y-%m-%dT%H:%M:%SZ > "$mark"
  docker rm -f "$NAME" >/dev/null 2>&1 || true
done
echo "openclaw retries done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
