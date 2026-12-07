#!/usr/bin/env bash
# Run browser signups for many platforms, N at a time, each in its own container with its own profile copy.
#   ./batch.sh <client> <parallel> <platform> [<platform> ...]
# The 2 CPU / 4 GB cap applies per container; keep <parallel> at 3 or less on this VPS.
set -uo pipefail
cd "$(dirname "$0")"
CLIENT="$1"; P="$2"; shift 2
STAMP="$(date +%Y%m%d-%H%M%S)"; LOGDIR="out/batch/$CLIENT-$STAMP"; mkdir -p "$LOGDIR"
echo "logs: $LOGDIR"
export OFFPAGE_CPUS="$(awk -v p="$P" 'BEGIN{printf "%.2f", 2/p}')" OFFPAGE_MEM="$((4096 / P))m"   # whole robot stays within 2 CPU / 4 GB
echo "per container: $OFFPAGE_CPUS CPU, $OFFPAGE_MEM"
printf '%s\n' "$@" | xargs -P "$P" -I{} sh -c \
  './run signup --client "$0" --platform "$1" --parallel > "$2/$1.log" 2>&1; echo "$1 exit=$?" | tee -a "$2/summary.txt"' \
  "$CLIENT" {} "$LOGDIR"
echo "all done" >> "$LOGDIR/summary.txt"
