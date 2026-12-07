#!/bin/bash
# Remaining catalog sites only. No overlap with the Claude split batch.
set -uo pipefail
cd /root/offpage-cursor
export OFFPAGE_CURSOR_MAX_ACTIONS="${OFFPAGE_CURSOR_MAX_ACTIONS:-250}"
SUM=/root/offpage-runner/out/queue-split-cursor-summary.txt
OUT=/root/offpage-runner/out/queue-split-outcomes.tsv
PARALLEL="${OFFPAGE_CURSOR_PARALLEL:-5}"
touch "$OUT"
if ! head -1 "$OUT" | grep -q $'^platform'; then
  echo -e "platform\tdriver\texit\tstatus\turl\treason" > "$OUT"
fi
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < /root/offpage-runner/out/queue-split-cursor.txt | tr -d ' ') parallel=$PARALLEL max_actions=$OFFPAGE_CURSOR_MAX_ACTIONS" >> "$SUM"
xargs -P "$PARALLEL" -a /root/offpage-runner/out/queue-split-cursor.txt -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-split-cursor-summary.txt
  ./cursor-signup.sh roshan "$p" > "/root/offpage-runner/out/cursor-split-$p.log" 2>&1
  ec=$?
  echo "END $p exit=$ec $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-split-cursor-summary.txt
  RUN=$(ls -td "/root/offpage-runner/out/signup/roshan/${p}-"* 2>/dev/null | head -1)
  python3 - "$p" cursor "$ec" "$RUN" >> /root/offpage-runner/out/queue-split-outcomes.tsv << PY
import json, sys, os
p, driver, ec, run = sys.argv[1:5]
status = url = reason = ""
rf = os.path.join(run, "cursor-result.json") if run else ""
if rf and os.path.isfile(rf):
    r = json.load(open(rf))
    status = r.get("status") or ""
    url = (r.get("profile_url") or "").replace("\t", " ")[:500]
    reason = (r.get("reason") or "").replace("\t", " ").replace("\n", " ")[:800]
elif ec != 0:
    status = "no_result"
    reason = "exit %s, no cursor-result.json" % ec
else:
    status = "no_result"
    reason = "finished with exit 0 but no cursor-result.json"
print("%s\t%s\t%s\t%s\t%s\t%s" % (p, driver, ec, status, url, reason), flush=True)
PY
' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"