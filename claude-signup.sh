#!/usr/bin/env bash
# Sign up on one platform using Claude Max and a browser (local Chrome or Bright Data).
#   ./claude-signup.sh <client> <platform>
# Does not use OpenRouter. Requires vault/claude-offpage (./claude-login.sh) and ./login.sh <client> already done.
set -euo pipefail
cd "$(dirname "$0")"
ROOT="$PWD"
CLIENT="${1:?usage: ./claude-signup.sh <client> <platform>}"
PLATFORM="${2:?usage: ./claude-signup.sh <client> <platform>}"
export CLAUDE_CONFIG_DIR="${CLAUDE_CONFIG_DIR:-$PWD/vault/claude-offpage}"
if [[ -f "$ROOT/vault/brightdata.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "$ROOT/vault/brightdata.env"
  set +a
fi
# The Max login in ~/.claude is refreshed by the CLI. The vault copy goes stale, and a stale
# refresh token cannot be renewed. Take the newer file before this run starts.
python3 - "$CLAUDE_CONFIG_DIR/.credentials.json" "$HOME/.claude/.credentials.json" << 'PY'
import json, shutil, sys
from pathlib import Path
vault, home = Path(sys.argv[1]), Path(sys.argv[2])
def exp(p):
    try:
        v = int(json.loads(p.read_text())["claudeAiOauth"]["expiresAt"])
        return v / 1000 if v > 10_000_000_000 else float(v)
    except Exception:
        return 0.0
if home.exists() and exp(home) > exp(vault) + 30:
    vault.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(home, vault)
    vault.chmod(0o600)
PY
if [[ ! -f "$CLAUDE_CONFIG_DIR/.credentials.json" ]]; then
  echo "No Claude login in $CLAUDE_CONFIG_DIR — run ./claude-login.sh first."
  exit 2
fi
if ! command -v node >/dev/null; then
  echo "node is required on the host"
  exit 2
fi
if [[ ! -d claude-max/node_modules ]]; then
  (cd claude-max && npm install --omit=dev)
fi
# Extra catalogs (171 / never-touched 164) live beside platforms.yaml.
CATALOG_ARGS=()
if [[ -n "${OFFPAGE_CATALOG:-}" ]]; then
  # Host path or /app path both OK; normalize to /app/... inside the container.
  cat_in="$OFFPAGE_CATALOG"
  [[ "$cat_in" == "$ROOT/"* ]] && cat_in="/app/${cat_in#$ROOT/}"
  [[ "$cat_in" != /app/* ]] && cat_in="/app/${cat_in#./}"
  CATALOG_ARGS=(-e "OFFPAGE_CATALOG=$cat_in")
elif grep -q "^${PLATFORM}:" "$ROOT/catalog/platforms-164.yaml" 2>/dev/null; then
  CATALOG_ARGS=(-e OFFPAGE_CATALOG=/app/catalog/platforms-164.yaml)
elif grep -q "^${PLATFORM}:" "$ROOT/catalog/platforms-171.yaml" 2>/dev/null; then
  CATALOG_ARGS=(-e OFFPAGE_CATALOG=/app/catalog/platforms-171.yaml)
fi
PREP="$(docker run --rm "${CATALOG_ARGS[@]}" -v "$PWD":/app -w /app offpage-runner:latest python -m engine.claude_task --client "$CLIENT" --platform "$PLATFORM")"
# The image sees the project at /app; the host sees it at $PWD.
host_path() { echo "$PWD/${1#/app/}"; }
RUNDIR="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["rundir"])' "$PREP")")"
PROFILE="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["profile"])' "$PREP")")"
TASK="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["task"])' "$PREP")")"
PROFILE_IN_CONTAINER="/app/${PROFILE#$PWD/}"
SAFE="$(printf '%s' "$PLATFORM" | tr -cd 'A-Za-z0-9-')"
NAME="offpage-claude-${SAFE}"

# Watcher retry notes (out/watcher/notes/<platform>.txt) → script-note for signup.mjs.
# Does not affect runs that already started; only new invocations.
WATCH_NOTE="$ROOT/out/watcher/notes/${PLATFORM}.txt"
if [[ -f "$WATCH_NOTE" ]]; then
  cp -f "$WATCH_NOTE" "$RUNDIR/script-note.txt"
fi

MODE="${OFFPAGE_BROWSER:-local}"
MODE="$(printf '%s' "$MODE" | tr '[:upper:]' '[:lower:]')"
USE_BD=0
case "$MODE" in brightdata|bright|bd|scraping_browser)
  if [[ -n "${BRIGHTDATA_BROWSER_WS:-}" || -n "${BRIGHTDATA_AUTH:-}" || -n "${BRIGHTDATA_PASSWORD:-}" ]]; then
    USE_BD=1
  else
    echo "OFFPAGE_BROWSER=brightdata but BRIGHTDATA_PASSWORD (zone password) is empty in vault/brightdata.env" >&2
    echo "Create a Browser API zone in Bright Data, paste its password into BRIGHTDATA_PASSWORD, then retry." >&2
    echo "Customer id on this key: ${BRIGHTDATA_CUSTOMER:-unknown}. Or set OFFPAGE_BROWSER=local to use Docker Chrome." >&2
    exit 2
  fi
  ;;
esac

# Own Claude config copy so parallel runs do not share one session folder.
RUN_CLAUDE="${RUNDIR}/.claude-config"
mkdir -p "$RUN_CLAUDE"
cp -a "$CLAUDE_CONFIG_DIR/.credentials.json" "$RUN_CLAUDE/.credentials.json"
chmod 700 "$RUN_CLAUDE"
export CLAUDE_CONFIG_DIR="$RUN_CLAUDE"

CDP=""
cleanup() { :; }
if [[ "$USE_BD" -eq 1 ]]; then
  echo "Browser: Bright Data Scraping Browser"
  echo "Run folder: $RUNDIR"
  CDP="$("$ROOT/scripts/brightdata-cdp.sh")"
  trap cleanup EXIT
else
  # Each platform gets its own Chrome and its own port, so two ./claude-signup.sh runs do not kill each other.
  exec 9>/tmp/offpage-cdp.lock
  flock 9
  PORT=""
  for p in $(seq 9300 9399); do
    if ! ss -ltn | grep -q ":${p} " && ! docker ps --format '{{.Ports}}' | grep -q "127.0.0.1:${p}->"; then PORT="$p"; break; fi
  done
  [[ -n "$PORT" ]] || { flock -u 9; echo "no free debugging port"; exit 1; }
  docker rm -f "$NAME" >/dev/null 2>&1 || true
  echo "Chrome profile: $PROFILE"
  echo "Run folder: $RUNDIR"
  docker run -d --init --name "$NAME" \
    --label project=offpage-runner --hostname offpage-runner \
    --cpus 1 --memory 2g --shm-size 1g \
    -p "127.0.0.1:${PORT}:9223" \
    -v "$PWD":/app -w /app \
    offpage-runner:latest bash -c "
      Xvfb :99 -screen 0 1440x900x24 -nolisten tcp &
      export DISPLAY=:99
      sleep 1
      python -m engine.tcp_forward 9223 9222 &   # Chrome only listens on 127.0.0.1 inside the container
      exec google-chrome --no-sandbox --no-first-run --no-default-browser-check \
        --remote-debugging-port=9222 --remote-allow-origins=* \
        --user-data-dir='$PROFILE_IN_CONTAINER' --window-size=1440,900 about:blank
    "
  flock -u 9
  cleanup() { docker rm -f "$NAME" >/dev/null 2>&1 || true; }
  trap cleanup EXIT
  for _ in $(seq 1 120); do   # up to 60 s: a cold Chrome start can be slow
    curl -sf "http://127.0.0.1:${PORT}/json/version" >/dev/null && break
    sleep 0.5
  done
  curl -sf "http://127.0.0.1:${PORT}/json/version" >/dev/null || { echo "Chrome did not open a debugging port"; exit 1; }
  CDP="http://127.0.0.1:${PORT}"
fi

cd claude-max
# Ordinary clicks happen here. Sonnet runs only when this leaves the page unfinished.
node src/prelude.mjs --task "$TASK" --out "$RUNDIR" --cdp "$CDP" || true
if [[ ! -f "$RUNDIR/claude-result.json" ]]; then
  node src/signup.mjs --task "$TASK" --out "$RUNDIR" --cdp "$CDP"   # no exec: the EXIT trap must still remove Chrome
fi
# If this run refreshed the login, keep that newer token for the next platform.
python3 - "$RUN_CLAUDE/.credentials.json" "$ROOT/vault/claude-offpage/.credentials.json" << 'PY'
import json, shutil, sys
from pathlib import Path
run, vault = Path(sys.argv[1]), Path(sys.argv[2])
def exp(p):
    try:
        v = int(json.loads(p.read_text())["claudeAiOauth"]["expiresAt"])
        return v / 1000 if v > 10_000_000_000 else float(v)
    except Exception:
        return 0.0
if run.exists() and exp(run) > exp(vault) + 30:
    shutil.copy2(run, vault)
    vault.chmod(0o600)
PY
