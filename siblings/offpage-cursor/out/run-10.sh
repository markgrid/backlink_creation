#!/bin/bash
cd /root/offpage-cursor
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=10" >> out/summary.txt
xargs -P 2 -a out/queue-10.txt -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> out/summary.txt
  ./cursor-signup.sh roshan "$p" > "out/$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> out/summary.txt
' _ {}
echo "batch done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> out/summary.txt
