#!/usr/bin/env bash
# Resume Claude-only remaining batch from the pause point (tonight).
# Uses out/queue-claude-remaining-555-RESUME.txt written when we paused.
set -uo pipefail
cd /root/offpage-runner

RESUME_Q=out/queue-claude-remaining-555-RESUME.txt
if [[ ! -s "$RESUME_Q" ]]; then
  echo "Missing or empty $RESUME_Q — check out/pause/" >&2
  exit 2
fi

# Point the main runner at the resume list for this night.
cp -f "$RESUME_Q" out/queue-claude-remaining-555.txt

export OFFPAGE_BROWSER=local
export OFFPAGE_HTTP_PROXY=off
export OFFPAGE_CLAUDE_MODEL="${OFFPAGE_CLAUDE_MODEL:-claude-sonnet-5-5}"
export OFFPAGE_CLAUDE_EFFORT="${OFFPAGE_CLAUDE_EFFORT:-medium}"
export OFFPAGE_CLAUDE_MAX_TURNS="${OFFPAGE_CLAUDE_MAX_TURNS:-250}"
export OFFPAGE_CLAUDE_PARALLEL="${OFFPAGE_CLAUDE_PARALLEL:-3}"

echo "Resuming $(wc -l < "$RESUME_Q" | tr -d ' ') platforms at $(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  | tee -a out/pause/resume-starts.log

# Clear pause flag so watcher can monitor again if restarted.
rm -f out/pause/PAUSED

nohup bash out/run-claude-remaining-555.sh >> out/run-claude-remaining-555.nohup 2>&1 &
echo "started PID=$!"
echo "Also restart watcher if needed:"
echo "  nohup python3 out/watcher/watch-claude-remaining.py >> out/watcher/watcher.nohup 2>&1 &"
