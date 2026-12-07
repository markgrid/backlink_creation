#!/bin/bash
# One site at a time. The script does the ordinary clicks; Sonnet medium runs only if the page is still unfinished.
cd /root/offpage-runner
export OFFPAGE_CLAUDE_MODEL=claude-sonnet-5-5
export OFFPAGE_CLAUDE_EFFORT=medium
export OFFPAGE_CLAUDE_MAX_TURNS=150
LIST=out/queue-claude-fast-cap150.txt
SUM=out/queue-claude-fast-summary.txt
N=$(wc -l < "$LIST")
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$N parallel=1 model=claude-sonnet-5-5 effort=medium turns=150" >> "$SUM"
while read -r p; do
  [ -n "$p" ] || continue
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> "$SUM"
  ./claude-signup.sh roshan "$p" > "out/claude-fast-$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> "$SUM"
done < "$LIST"
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
