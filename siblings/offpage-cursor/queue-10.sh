#!/usr/bin/env bash
# Ten sites from the 171 list, two at a time, Cursor runner only.
# Skips the three pages browser-use already published.
set -uo pipefail
cd "$(dirname "$0")"
SUM=/root/offpage-runner/out/queue-cursor-10/summary.txt
mkdir -p /root/offpage-runner/out/queue-cursor-10
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=10" >> "$SUM"
# One at a time: another Cursor batch is already using two Chrome windows.
xargs -P 1 -a /root/offpage-runner/out/queue-cursor-10/ids.txt -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-cursor-10/summary.txt
  ./cursor-signup.sh roshan "$p" > "/root/offpage-runner/out/queue-cursor-10/$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> /root/offpage-runner/out/queue-cursor-10/summary.txt
' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
