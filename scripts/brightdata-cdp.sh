#!/usr/bin/env bash
# Echo the Bright Data CDP WebSocket URL, or exit 2 if misconfigured.
# Sources vault/brightdata.env when present. Safe to source or exec.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [[ -f "$ROOT/vault/brightdata.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "$ROOT/vault/brightdata.env"
  set +a
fi
if [[ -n "${BRIGHTDATA_BROWSER_WS:-}" ]]; then
  printf '%s\n' "$BRIGHTDATA_BROWSER_WS"
  exit 0
fi
AUTH="${BRIGHTDATA_AUTH:-}"
if [[ -z "$AUTH" ]]; then
  USERNAME="${BRIGHTDATA_USERNAME:-}"
  if [[ -z "$USERNAME" && -n "${BRIGHTDATA_CUSTOMER:-}" && -n "${BRIGHTDATA_ZONE:-}" ]]; then
    USERNAME="brd-customer-${BRIGHTDATA_CUSTOMER}-zone-${BRIGHTDATA_ZONE}"
  fi
  PASSWORD="${BRIGHTDATA_PASSWORD:-}"
  if [[ -n "$USERNAME" && -n "$PASSWORD" ]]; then
    AUTH="${USERNAME}:${PASSWORD}"
  fi
fi
if [[ -z "$AUTH" || "$AUTH" != *:* ]]; then
  echo "Bright Data credentials incomplete. Set BRIGHTDATA_PASSWORD (zone password) in $ROOT/vault/brightdata.env" >&2
  exit 2
fi
# URL-encode user and pass (minimal: @ : / #)
python3 - "$AUTH" << 'PY'
import sys, urllib.parse
auth = sys.argv[1]
user, password = auth.split(":", 1)
print(f"wss://{urllib.parse.quote(user, safe='')}:{urllib.parse.quote(password, safe='')}@brd.superproxy.io:9222")
PY
