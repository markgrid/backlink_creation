#!/usr/bin/env bash
# Claude-only batch for the 164 never-touched platforms.
# Distinct per-site copy is injected in engine/signup.py (unique_copy_for_platform).
# Skip any site that runs longer than 30 minutes.
set -uo pipefail
cd /root/offpage-runner

export OFFPAGE_BROWSER=local
export OFFPAGE_HTTP_PROXY=off
export OFFPAGE_CLAUDE_MODEL="${OFFPAGE_CLAUDE_MODEL:-claude-sonnet-5-5}"
export OFFPAGE_CLAUDE_EFFORT="${OFFPAGE_CLAUDE_EFFORT:-medium}"
export OFFPAGE_CLAUDE_MAX_TURNS="${OFFPAGE_CLAUDE_MAX_TURNS:-250}"
export OFFPAGE_CATALOG="${OFFPAGE_CATALOG:-/app/catalog/platforms-164.yaml}"
PARALLEL="${OFFPAGE_CLAUDE_PARALLEL:-3}"
TIMEOUT_SEC="${OFFPAGE_SITE_TIMEOUT_SEC:-1800}"  # 30 minutes

QUEUE="${OFFPAGE_QUEUE:-out/queue-claude-164.txt}"
SUM="${OFFPAGE_SUM:-out/queue-claude-164-summary.txt}"
OUT="${OFFPAGE_OUT:-out/queue-claude-164-outcomes.tsv}"
mkdir -p out/recipes out/signup/roshan

if [[ ! -s "$QUEUE" ]]; then
  echo "empty $QUEUE — run: docker run --rm -v \$PWD:/app -w /app offpage-runner:latest python3 out/build-catalog-164.py" >&2
  exit 2
fi

# Fresh header only when starting a new outcomes file (or empty)
if [[ ! -s "$OUT" ]] || [[ "${OFFPAGE_OUT_RESET:-0}" == "1" ]]; then
  echo -e "platform\tdriver\texit\tstatus\turl\treason\trecipe" > "$OUT"
fi
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < "$QUEUE" | tr -d ' ') parallel=$PARALLEL max_turns=$OFFPAGE_CLAUDE_MAX_TURNS timeout_sec=$TIMEOUT_SEC catalog=$OFFPAGE_CATALOG queue=$QUEUE" >> "$SUM"

run_one() {
  local p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> "$SUM"
  # timeout skips hung sites; 124 = timed out
  timeout --signal=TERM --kill-after=60 "$TIMEOUT_SEC" \
    env OFFPAGE_CATALOG="$OFFPAGE_CATALOG" OFFPAGE_BROWSER=local OFFPAGE_HTTP_PROXY=off \
        OFFPAGE_CLAUDE_MAX_TURNS="$OFFPAGE_CLAUDE_MAX_TURNS" \
        OFFPAGE_CLAUDE_MODEL="$OFFPAGE_CLAUDE_MODEL" \
        OFFPAGE_CLAUDE_EFFORT="$OFFPAGE_CLAUDE_EFFORT" \
    ./claude-signup.sh roshan "$p" > "out/claude-164-$p.log" 2>&1
  local ec=$?
  # Clean Chrome if timeout left it behind
  local SAFE
  SAFE="$(printf '%s' "$p" | tr -cd 'A-Za-z0-9-')"
  if [[ "$ec" -eq 124 ]] || [[ "$ec" -eq 137 ]]; then
    docker rm -f "offpage-claude-${SAFE}" >/dev/null 2>&1 || true
    pkill -KILL -f "claude-signup.sh roshan ${p}$" >/dev/null 2>&1 || true
  fi
  echo "END $p exit=$ec $(date -u +%H:%M:%S)" >> "$SUM"
  local RUN
  RUN=$(ls -td "out/signup/roshan/${p}-"* 2>/dev/null | head -1)
  python3 - "$p" "$ec" "$RUN" >> "$OUT" <<'PY'
import json, os, sys
p, ec, run = sys.argv[1:4]
status = url = reason = recipe = ""
ec_i = int(ec)
rf = os.path.join(run, "claude-result.json") if run else ""
if rf and os.path.isfile(rf):
    r = json.load(open(rf))
    status = r.get("status") or ""
    url = (r.get("profile_url") or "").replace("\t", " ")[:500]
    reason = (r.get("reason") or "").replace("\t", " ").replace("\n", " ")[:800]
elif ec_i == 124:
    status, reason = "no_result", "skipped: exceeded 30-minute site timeout"
elif ec_i != 0:
    status, reason = "no_result", "exit %s, no claude-result.json" % ec
else:
    status, reason = "no_result", "finished with exit 0 but no claude-result.json"
rec = os.path.join(run, "recipe.md") if run else ""
central = os.path.join("out", "recipes", p, "recipe.md")
if rec and os.path.isfile(rec):
    recipe = rec
elif os.path.isfile(central):
    recipe = central
print("%s\tclaude\t%s\t%s\t%s\t%s\t%s" % (p, ec, status, url, reason, recipe), flush=True)
PY
}

export -f run_one
export SUM OUT TIMEOUT_SEC OFFPAGE_CATALOG OFFPAGE_BROWSER OFFPAGE_HTTP_PROXY
export OFFPAGE_CLAUDE_MAX_TURNS OFFPAGE_CLAUDE_MODEL OFFPAGE_CLAUDE_EFFORT

xargs -P "$PARALLEL" -a "$QUEUE" -I{} bash -c 'run_one "$1"' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
