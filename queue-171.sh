#!/usr/bin/env bash
# Browser-use signups for the 171 sites that were left out of the main catalog.
# Separate from queue-220 / claude-signup.sh: own catalog, own logs, one site at a time,
# 1 CPU / 2 GB, so it does not take the other queue's Chrome ports or containers.
set -uo pipefail
cd "$(dirname "$0")"
export OFFPAGE_CATALOG="$PWD/catalog/platforms-171.yaml"
export OFFPAGE_CPUS="${OFFPAGE_CPUS:-1}"
export OFFPAGE_MEM="${OFFPAGE_MEM:-2g}"
mkdir -p out/queue-171
IDS=out/queue-171/ids.txt
SUM=out/queue-171/summary.txt
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ) count=$(wc -l < "$IDS")" >> "$SUM"
while IFS= read -r p; do
  [[ -n "$p" ]] || continue
  if grep -q "^END $p exit=0 " "$SUM" 2>/dev/null; then
    echo "SKIP $p already done" >> "$SUM"
    continue
  fi
  echo "BEGIN $p $(date -u +%H:%M:%S)" >> "$SUM"
  ./run signup --client roshan --platform "$p" --parallel --max-steps 60 \
    > "out/queue-171/$p.log" 2>&1
  echo "END $p exit=$? $(date -u +%H:%M:%S)" >> "$SUM"
done < "$IDS"
echo "queue done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$SUM"
