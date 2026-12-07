#!/bin/bash
cd /root/offpage-cursor
export OFFPAGE_CURSOR_MAX_ACTIONS=250
LIST=/root/offpage-runner/out/queue-cursor-169-cap250.txt
SUM=/root/offpage-runner/out/queue-cursor-169-summary.txt
N=$(wc -l < "$LIST")
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$N parallel=5 cap=250" >> "$SUM"
xargs -P 5 -a "$LIST" -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-cursor-169-summary.txt
  ./cursor-signup.sh roshan "$p" > "/root/offpage-runner/out/cursor-169-$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-cursor-169-summary.txt
' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
