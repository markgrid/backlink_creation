#!/usr/bin/env bash
set -uo pipefail
cd "/root/offpage-runner"
p="$1"
NOTE="/root/offpage-runner/out/watcher/notes/$p.txt"
ATT_FILE="/root/offpage-runner/out/watcher/attempts/$p"
mkdir -p "/root/offpage-runner/out/watcher/attempts"
n=1
if [[ -f "$ATT_FILE" ]]; then n=$(cat "$ATT_FILE"); n=$((n+1)); fi
echo "$n" > "$ATT_FILE"
# Default note if missing
if [[ ! -f "$NOTE" ]]; then
  echo "Watcher retry for $p. Finish free account + public website link. Stay free; no cards." > "$NOTE"
fi
export OFFPAGE_CLAUDE_MAX_TURNS=250
if [[ "$n" -ge 3 ]]; then export OFFPAGE_CLAUDE_EFFORT=high; else export OFFPAGE_CLAUDE_EFFORT=medium; fi
echo "BEGIN $p attempt=$n effort=$OFFPAGE_CLAUDE_EFFORT $(date -u +%H:%M:%S)" >> "/root/offpage-runner/out/queue-claude-watcher-retry-summary.txt"
./claude-signup.sh roshan "$p" > "/root/offpage-runner/out/claude-watch-$p.log" 2>&1
ec=$?
echo "END $p exit=$ec attempt=$n $(date -u +%H:%M:%S)" >> "/root/offpage-runner/out/queue-claude-watcher-retry-summary.txt"
RUN=$(ls -td "/root/offpage-runner/out/signup/roshan/${p}-"* 2>/dev/null | head -1)
python3 - "$p" "$ec" "$RUN" "$n" >> "/root/offpage-runner/out/queue-claude-watcher-retry-outcomes.tsv" <<'PY'
import json, os, sys
p, ec, run, n = sys.argv[1:5]
status = url = reason = recipe = ""
rf = os.path.join(run, "claude-result.json") if run else ""
if rf and os.path.isfile(rf):
    r = json.load(open(rf))
    status = r.get("status") or ""
    url = (r.get("profile_url") or "").replace("\t", " ")[:500]
    reason = (r.get("reason") or "").replace("\t", " ").replace("\n", " ")[:800]
elif int(ec) != 0:
    status, reason = "no_result", "exit %s" % ec
else:
    status, reason = "no_result", "no claude-result.json"
rec = os.path.join(run, "recipe.md") if run else ""
print("%s\tclaude\t%s\t%s\t%s\t%s\t%s\tattempt=%s" % (p, ec, status, url, reason, rec if rec and os.path.isfile(rec) else "", n), flush=True)
PY
