#!/bin/bash
cd /root/offpage-runner
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=10" >> out/queue-shot-10-summary.txt
xargs -P 2 -a out/queue-shot-10.txt -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> out/queue-shot-10-summary.txt
  ./claude-signup.sh roshan "$p" > "out/claude-shot-$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> out/queue-shot-10-summary.txt
' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> out/queue-shot-10-summary.txt
