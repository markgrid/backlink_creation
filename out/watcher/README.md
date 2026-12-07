# Claude remaining-555 watcher

Separate from the live primary batch (`out/run-claude-remaining-555.sh`).

## Behavior

1. **monitor_primary** — only watches; never starts Claude jobs while the primary 3-wide batch is alive.
2. **retry** — after `batch done` (or primary process exits), retries every non-done platform up to 8 attempts, parallel 3, with rotating notes/effort.
3. **session limit** — parses `You've hit your session limit · resets … (UTC)` and sleeps until that time, then resumes.
4. **idle_complete** — heartbeats; resumes if anything is still unfinished.

## Files

| Path | Role |
|---|---|
| `watch-claude-remaining.py` | Daemon |
| `status.txt` / `decisions.log` | Latest pulse |
| `state.json` | Phase, attempts, done, wait_until |
| `notes/<platform>.txt` | Injected into next run as `script-note.txt` |

## Start

```bash
nohup python3 /root/offpage-runner/out/watcher/watch-claude-remaining.py \
  >> /root/offpage-runner/out/watcher/watcher.nohup 2>&1 &
```
