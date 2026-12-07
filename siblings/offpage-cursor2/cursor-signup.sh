#!/usr/bin/env bash
# One platform signup using the Cursor agent and a browser (local Chrome or Bright Data).
#   ./cursor-signup.sh <client> <platform>
# Does not modify or call the Claude driver. Local Chrome uses ports 9400-9499.
# Requires CURSOR_API_KEY and the offpage-runner checkout (profiles + task preparer).
set -euo pipefail
cd "$(dirname "$0")"
HERE="$PWD"
OFFPAGE="${OFFPAGE_RUNNER:-/root/offpage-runner}"
CLIENT="${1:?usage: ./cursor-signup.sh <client> <platform>}"
PLATFORM="${2:?usage: ./cursor-signup.sh <client> <platform>}"
if [[ -z "${CURSOR_API_KEY:-}" && -f "$HERE/vault/cursor.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "$HERE/vault/cursor.env"
  set +a
fi
if [[ -f "$OFFPAGE/vault/brightdata.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "$OFFPAGE/vault/brightdata.env"
  set +a
fi
if [[ -z "${CURSOR_API_KEY:-}" ]]; then
  echo "CURSOR_API_KEY is not set. Put it in the environment or in $HERE/vault/cursor.env"
  exit 2
fi
if [[ ! -d "$HERE/node_modules" ]]; then
  (cd "$HERE" && npm install --omit=dev)
fi
if [[ ! -d "$OFFPAGE/profiles/$CLIENT/Default" ]]; then
  echo "No signed-in Chrome profile at $OFFPAGE/profiles/$CLIENT. Run ./login.sh $CLIENT in offpage-runner first."
  exit 2
fi
# The 171-site list lives in its own catalog. The main catalog does not have those ids.
CATALOG_ARGS=()
if grep -q "^${PLATFORM}:" "$OFFPAGE/catalog/platforms-171.yaml" 2>/dev/null; then
  CATALOG_ARGS=(-e OFFPAGE_CATALOG=/app/catalog/platforms-171.yaml)
fi
PREP="$(docker run --rm "${CATALOG_ARGS[@]}" -v "$OFFPAGE":/app -w /app offpage-runner:latest python -m engine.claude_task --client "$CLIENT" --platform "$PLATFORM")"
host_path() { echo "$OFFPAGE/${1#/app/}"; }
RUNDIR="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["rundir"])' "$PREP")")"
PROFILE="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["profile"])' "$PREP")")"
TASK="$(host_path "$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["task"])' "$PREP")")"
PROFILE_IN_CONTAINER="/app/${PROFILE#$OFFPAGE/}"
SAFE="$(printf '%s' "$PLATFORM" | tr -cd 'A-Za-z0-9-')"
NAME="offpage-cursor-${SAFE}"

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

CDP=""
cleanup() { :; }
if [[ "$USE_BD" -eq 1 ]]; then
  echo "Browser: Bright Data Scraping Browser"
  echo "Run folder: $RUNDIR"
  CDP="$("$OFFPAGE/scripts/brightdata-cdp.sh")"
  cleanup() { :; }
  trap cleanup EXIT
else
  echo "Chrome profile: $PROFILE"
  echo "Run folder: $RUNDIR"
  exec 9>/tmp/offpage-cursor-cdp.lock
  flock 9
  PORT=""
  for p in $(seq 9400 9499); do
    if ! ss -ltn | grep -q ":${p} " && ! docker ps --format '{{.Ports}}' | grep -q "127.0.0.1:${p}->"; then PORT="$p"; break; fi
  done
  [[ -n "$PORT" ]] || { flock -u 9; echo "no free debugging port"; exit 1; }
  docker rm -f "$NAME" >/dev/null 2>&1 || true
  docker run -d --init --name "$NAME" \
    --label project=offpage-cursor --hostname offpage-cursor \
    --cpus 1 --memory 2g --shm-size 1g \
    -p "127.0.0.1:${PORT}:9223" \
    -v "$OFFPAGE":/app -w /app \
    offpage-runner:latest bash -c "
      Xvfb :99 -screen 0 1440x900x24 -nolisten tcp &
      export DISPLAY=:99
      sleep 1
      python -m engine.tcp_forward 9223 9222 &
      exec google-chrome --no-sandbox --no-first-run --no-default-browser-check \
        --remote-debugging-port=9222 --remote-allow-origins=* \
        --user-data-dir='$PROFILE_IN_CONTAINER' --window-size=1440,900 about:blank
    "
  flock -u 9
  cleanup() { docker rm -f "$NAME" >/dev/null 2>&1 || true; }
  trap cleanup EXIT
  for _ in $(seq 1 120); do
    curl -sf "http://127.0.0.1:${PORT}/json/version" >/dev/null && break
    sleep 0.5
  done
  curl -sf "http://127.0.0.1:${PORT}/json/version" >/dev/null || { echo "Chrome did not open a debugging port"; exit 1; }
  CDP="http://127.0.0.1:${PORT}"
fi

node "$HERE/src/run.mjs" --task "$TASK" --out "$RUNDIR" --cdp "$CDP"
