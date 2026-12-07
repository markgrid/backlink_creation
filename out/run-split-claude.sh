#!/bin/bash
# Remaining catalog sites only. No overlap with the Cursor split batch.
set -uo pipefail
cd /root/offpage-runner
export OFFPAGE_CLAUDE_MODEL="${OFFPAGE_CLAUDE_MODEL:-claude-sonnet-5-5}"
export OFFPAGE_CLAUDE_EFFORT="${OFFPAGE_CLAUDE_EFFORT:-medium}"
export OFFPAGE_CLAUDE_MAX_TURNS="${OFFPAGE_CLAUDE_MAX_TURNS:-250}"
SUM=out/queue-split-claude-summary.txt
OUT=out/queue-split-outcomes.tsv
PARALLEL="${OFFPAGE_CLAUDE_PARALLEL:-6}"
echo -e "platform\tdriver\texit\tstatus\turl\treason" > "$OUT"
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < out/queue-split-claude.txt | tr -d ' ') parallel=$PARALLEL max_turns=$OFFPAGE_CLAUDE_MAX_TURNS" >> "$SUM"
xargs -P "$PARALLEL" -a out/queue-split-claude.txt -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-split-claude-summary.txt
  ./claude-signup.sh roshan "$p" > "/root/offpage-runner/out/claude-split-$p.log" 2>&1
  ec=$?
  echo "END $p exit=$ec $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-split-claude-summary.txt
  RUN=$(ls -td "/root/offpage-runner/out/signup/roshan/${p}-"* 2>/dev/null | head -1)
  python3 - "$p" claude "$ec" "$RUN" >> /root/offpage-runner/out/queue-split-outcomes.tsv << PY
import json, sys, os
p, driver, ec, run = sys.argv[1:5]
status = url = reason = ""
rf = os.path.join(run, "claude-result.json") if run else ""
if rf and os.path.isfile(rf):
    r = json.load(open(rf))
    status = r.get("status") or ""
    url = (r.get("profile_url") or "").replace("\t", " ")[:500]
    reason = (r.get("reason") or "").replace("\t", " ").replace("\n", " ")[:800]
elif ec != 0:
    status = "no_result"
    reason = "exit %s, no claude-result.json" % ec
else:
    status = "no_result"
    reason = "finished with exit 0 but no claude-result.json"
print("%s\t%s\t%s\t%s\t%s\t%s" % (p, driver, ec, status, url, reason), flush=True)
PY
' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"