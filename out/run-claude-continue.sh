#!/bin/bash
cd /root/offpage-runner
SUM=out/queue-claude-continue-summary.txt
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=1" >> "$SUM"
while read -r p; do
  [ -n "$p" ] || continue
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> "$SUM"
  ./claude-signup.sh roshan "$p" > "out/claude-continue-$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> "$SUM"
done < out/queue-claude-continue.txt
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
