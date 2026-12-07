#!/usr/bin/env bash
# Polls Apify until PROXY_EXTERNAL_ACCESS is enabled, then sets OFFPAGE_HTTP_PROXY=apify
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# shellcheck disable=SC1091
set -a; source "$ROOT/vault/apify.env"; set +a
TOKEN="${APIFY_API_TOKEN:?}"
PASS="${APIFY_PROXY_PASSWORD:?}"
for i in $(seq 1 60); do
  enabled=$(curl -fsS "https://api.apify.com/v2/users/me?token=$TOKEN" \
    | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['effectivePlatformFeatures']['PROXY_EXTERNAL_ACCESS']['isEnabled'])")
  echo "$(date -u +%H:%M:%S) PROXY_EXTERNAL_ACCESS=$enabled"
  if [[ "$enabled" == "True" || "$enabled" == "true" ]]; then
    code=$(curl -sS -o /tmp/apify_ip.json -w '%{http_code}' \
      -x "http://groups-BUYPROXIES94952:${PASS}@proxy.apify.com:8000" \
      "https://api.ipify.org?format=json" || true)
    echo "proxy_test http=$code body=$(head -c 200 /tmp/apify_ip.json 2>/dev/null)"
    if [[ "$code" == "200" ]]; then
      sed -i 's/^OFFPAGE_HTTP_PROXY=.*/OFFPAGE_HTTP_PROXY=apify/' "$ROOT/vault/scrape.env"
      # Prefer DC group we actually have IPs for
      sed -i 's/^APIFY_PROXY_USERNAME=.*/APIFY_PROXY_USERNAME=groups-BUYPROXIES94952/' "$ROOT/vault/apify.env"
      echo "WIRED OFFPAGE_HTTP_PROXY=apify (groups-BUYPROXIES94952)"
      exit 0
    fi
  fi
  sleep 15
done
echo "still disabled after ~15m"; exit 1
