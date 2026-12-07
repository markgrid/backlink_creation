#!/bin/bash
cd /root/offpage-runner
echo "restart $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < out/queue-220.txt)" >> out/queue-220-summary.txt
xargs -P 2 -a out/queue-220.txt -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> out/queue-220-summary.txt
  ./claude-signup.sh roshan "$p" > "out/claude-220-$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> out/queue-220-summary.txt
' _ {}
echo "queue done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> out/queue-220-summary.txt
