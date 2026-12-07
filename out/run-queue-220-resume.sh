#!/bin/bash
cd /root/offpage-runner
echo "resume $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < out/queue-220-resume.txt)" >> out/queue-220-resume-summary.txt
xargs -P 2 -a out/queue-220-resume.txt -I{} bash -c '
  p="$1"
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> out/queue-220-resume-summary.txt
  ./claude-signup.sh roshan "$p" > "out/claude-resume-$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> out/queue-220-resume-summary.txt
' _ {}
echo "queue done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> out/queue-220-resume-summary.txt
