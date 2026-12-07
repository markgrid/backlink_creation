#!/bin/bash
# 5-hour Claude Max batch: Cloudflare-blocked Roshan sites, Sonnet low, Bright Data.
set -uo pipefail
cd /root/offpage-runner
set -a
# shellcheck disable=SC1091
source vault/brightdata.env
set +a
export OFFPAGE_BROWSER=brightdata
export OFFPAGE_CLAUDE_MODEL="${OFFPAGE_CLAUDE_MODEL:-claude-sonnet-5-5}"
export OFFPAGE_CLAUDE_EFFORT=low
export OFFPAGE_CLAUDE_MAX_TURNS="${OFFPAGE_CLAUDE_MAX_TURNS:-250}"
export OFFPAGE_NAV_TIMEOUT_MS="${OFFPAGE_NAV_TIMEOUT_MS:-90000}"
export OFFPAGE_ACTION_TIMEOUT_MS="${OFFPAGE_ACTION_TIMEOUT_MS:-30000}"
PARALLEL="${OFFPAGE_CLAUDE_PARALLEL:-3}"
QUEUE=out/queue-cf-claude-5h.txt
SUM=out/queue-cf-claude-5h-summary.txt
OUT=out/queue-cf-claude-5h-outcomes.tsv
DEADLINE_EPOCH=$(( $(date +%s) + 5*60*60 ))
echo -e "platform\tdriver\texit\tstatus\turl\treason" > "$OUT"
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < "$QUEUE" | tr -d ' ') parallel=$PARALLEL effort=$OFFPAGE_CLAUDE_EFFORT model=$OFFPAGE_CLAUDE_MODEL browser=$OFFPAGE_BROWSER deadline=$(date -u -d @$DEADLINE_EPOCH +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"

run_one() {
  local p="$1"
  if [[ $(date +%s) -ge $DEADLINE_EPOCH ]]; then
    echo "SKIP $p past-deadline $(date -u +%H:%M:%S)" >> "$SUM"
    return 0
  fi
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> "$SUM"
  ./claude-signup.sh roshan "$p" > "out/claude-cf-$p.log" 2>&1
  local ec=$?
  echo "END $p exit=$ec $(date -u +%H:%M:%S)" >> "$SUM"
  local RUN
  RUN=$(ls -td "out/signup/roshan/${p}-"* 2>/dev/null | head -1)
  python3 - "$p" claude "$ec" "$RUN" >> "$OUT" << 'PY'
import json, sys, os
p, driver, ec, run = sys.argv[1:5]
status = url = reason = ""
rf = os.path.join(run, "claude-result.json") if run else ""
if rf and os.path.isfile(rf):
    r = json.load(open(rf))
    status = r.get("status") or ""
    url = (r.get("profile_url") or "").replace("\t", " ")[:500]
    reason = (r.get("reason") or "").replace("\t", " ").replace("\n", " ")[:800]
elif str(ec) != "0":
    status = "no_result"
    reason = "exit %s, no claude-result.json" % ec
else:
    status = "no_result"
    reason = "finished with exit 0 but no claude-result.json"
print("%s\t%s\t%s\t%s\t%s\t%s" % (p, driver, ec, status, url, reason), flush=True)
PY
}
export -f run_one
export SUM OUT DEADLINE_EPOCH

# Feed queue until deadline; xargs parallelism.
# Stop launching new work after deadline via run_one SKIP.
xargs -P "$PARALLEL" -a "$QUEUE" -I{} bash -c 'run_one "$1"' _ {}

echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
