#!/usr/bin/env bash
# Claude-only batch: remaining 555 (skip LIVE), parallel 3, maxTurns 250, save recipes.
# No Cursor. Fit skips ignored — catalog-backed remaining only.
set -uo pipefail
cd /root/offpage-runner

export OFFPAGE_BROWSER=local
export OFFPAGE_HTTP_PROXY=off
export OFFPAGE_CLAUDE_MODEL="${OFFPAGE_CLAUDE_MODEL:-claude-sonnet-5-5}"
export OFFPAGE_CLAUDE_EFFORT="${OFFPAGE_CLAUDE_EFFORT:-medium}"
export OFFPAGE_CLAUDE_MAX_TURNS="${OFFPAGE_CLAUDE_MAX_TURNS:-250}"
PARALLEL="${OFFPAGE_CLAUDE_PARALLEL:-3}"

QUEUE=out/queue-claude-remaining-555.txt
SUM=out/queue-claude-remaining-555-summary.txt
OUT=out/queue-claude-remaining-555-outcomes.tsv
mkdir -p recipes out

echo -e "platform\tdriver\texit\tstatus\turl\treason\trecipe" > "$OUT"
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < "$QUEUE" | tr -d ' ') parallel=$PARALLEL max_turns=$OFFPAGE_CLAUDE_MAX_TURNS model=$OFFPAGE_CLAUDE_MODEL browser=$OFFPAGE_BROWSER proxy=$OFFPAGE_HTTP_PROXY" >> "$SUM"

run_one() {
  local p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> "$SUM"
  ./claude-signup.sh roshan "$p" > "out/claude-rem-$p.log" 2>&1
  local ec=$?
  echo "END $p exit=$ec $(date -u +%H:%M:%S)" >> "$SUM"
  local RUN
  RUN=$(ls -td "out/signup/roshan/${p}-"* 2>/dev/null | head -1)
  python3 - "$p" "$ec" "$RUN" >> "$OUT" <<'PY'
import json, os, sys
p, ec, run = sys.argv[1:4]
status = url = reason = recipe = ""
rf = os.path.join(run, "claude-result.json") if run else ""
rec = os.path.join(run, "recipe.md") if run else ""
root_rec = os.path.join("recipes", p, "recipe.md")
if rf and os.path.isfile(rf):
    r = json.load(open(rf))
    status = r.get("status") or ""
    url = (r.get("profile_url") or "").replace("\t", " ")[:500]
    reason = (r.get("reason") or "").replace("\t", " ").replace("\n", " ")[:800]
elif int(ec) != 0:
    status = "no_result"
    reason = "exit %s, no claude-result.json" % ec
else:
    status = "no_result"
    reason = "finished with exit 0 but no claude-result.json"
if rec and os.path.isfile(rec):
    recipe = rec
elif os.path.isfile(root_rec):
    recipe = root_rec
print("%s\tclaude\t%s\t%s\t%s\t%s\t%s" % (p, ec, status, url, reason, recipe), flush=True)
PY
}

export -f run_one
export SUM OUT OFFPAGE_BROWSER OFFPAGE_HTTP_PROXY OFFPAGE_CLAUDE_MODEL OFFPAGE_CLAUDE_EFFORT OFFPAGE_CLAUDE_MAX_TURNS

xargs -P "$PARALLEL" -a "$QUEUE" -I{} bash -c 'run_one "$1"' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
