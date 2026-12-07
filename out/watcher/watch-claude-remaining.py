#!/usr/bin/env python3
"""
Standalone watcher for the Claude-only remaining-555 batch.

- NEVER starts competing Claude jobs while the primary
  out/run-claude-remaining-555.sh / its xargs is alive.
- After that batch finishes, keeps retrying non-done platforms (parallel 3)
  with rotating strategies, until each has been pushed hard or succeeds.
- If Claude Max session limit hits, records the reset time and sleeps until then.
- Writes status to out/watcher/ status files. Safe to leave running overnight.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path("/root/offpage-runner")
OUT = ROOT / "out"
WATCH = OUT / "watcher"
STATE = WATCH / "state.json"
STATUS = WATCH / "status.txt"
DECISIONS = WATCH / "decisions.log"
NOTES = WATCH / "notes"
PRIMARY_SUM = OUT / "queue-claude-remaining-555-summary.txt"
PRIMARY_OUT = OUT / "queue-claude-remaining-555-outcomes.tsv"
PRIMARY_QUEUE = OUT / "queue-claude-remaining-555.txt"
RETRY_SUM = OUT / "queue-claude-watcher-retry-summary.txt"
RETRY_OUT = OUT / "queue-claude-watcher-retry-outcomes.tsv"
SIGNUP = OUT / "signup" / "roshan"

PARALLEL = int(os.environ.get("OFFPAGE_WATCHER_PARALLEL", "3"))
MAX_ATTEMPTS = int(os.environ.get("OFFPAGE_WATCHER_MAX_ATTEMPTS", "8"))
POLL_SEC = int(os.environ.get("OFFPAGE_WATCHER_POLL_SEC", "60"))
MAX_TURNS = int(os.environ.get("OFFPAGE_CLAUDE_MAX_TURNS", "250"))

# Outcomes we treat as success (stop retrying).
DONE_STATUSES = {"done", "success", "live"}
# Still retry these; rotate strategy.
RETRYABLE = {
    "blocked_challenge",
    "blocked_other",
    "blocked_phone",
    "blocked_paid",
    "failed",
    "no_result",
    "",
}

SESSION_RE = re.compile(
    r"session limit.*?resets?\s+(\d{1,2}:\d{2}\s*[ap]m|\d{1,2}:\d{2})\s*(?:\(UTC\))?",
    re.I,
)
SESSION_RE2 = re.compile(r"resets?\s+(\d{1,2}:\d{2}\s*[ap]m)\s*\(UTC\)", re.I)


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def log_decision(msg: str) -> None:
    WATCH.mkdir(parents=True, exist_ok=True)
    line = f"{utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')} {msg}\n"
    with DECISIONS.open("a") as f:
        f.write(line)
    STATUS.write_text(line + state_blurb())


def state_blurb() -> str:
    st = load_state()
    return (
        f"phase={st.get('phase')} attempts={len(st.get('attempts', {}))} "
        f"done={len(st.get('done', []))} waiting_until={st.get('wait_until') or '-'}\n"
    )


def load_state() -> dict:
    if STATE.exists():
        try:
            return json.loads(STATE.read_text())
        except Exception:
            pass
    return {
        "phase": "monitor_primary",
        "attempts": {},
        "done": [],
        "exhausted": [],
        "wait_until": None,
        "strategies_used": {},
        "primary_seen_batch_done": False,
    }


def save_state(st: dict) -> None:
    WATCH.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=2) + "\n")


def sh(cmd: str, timeout: int | None = None) -> str:
    try:
        return subprocess.run(
            cmd, shell=True, text=True, capture_output=True, timeout=timeout
        ).stdout
    except Exception as e:
        return f"ERR {e}"


def primary_batch_alive() -> bool:
    out = sh("pgrep -af 'run-claude-remaining-555|queue-claude-remaining-555.txt' || true")
    lines = [
        ln
        for ln in out.splitlines()
        if ln.strip()
        and "pgrep" not in ln
        and "watch-claude-remaining" not in ln
    ]
    return bool(lines)


def primary_batch_done() -> bool:
    if not PRIMARY_SUM.exists():
        return False
    text = PRIMARY_SUM.read_text(errors="replace")
    return "batch done" in text


def parse_outcomes(path: Path) -> dict[str, dict]:
    """platform -> latest row."""
    latest: dict[str, dict] = {}
    if not path.exists():
        return latest
    for i, line in enumerate(path.read_text(errors="replace").splitlines()):
        if i == 0 and line.startswith("platform"):
            continue
        parts = line.split("\t")
        if len(parts) < 4:
            continue
        platform = parts[0].strip()
        if not platform:
            continue
        latest[platform] = {
            "platform": platform,
            "driver": parts[1] if len(parts) > 1 else "",
            "exit": parts[2] if len(parts) > 2 else "",
            "status": (parts[3] if len(parts) > 3 else "").strip().lower(),
            "url": parts[4] if len(parts) > 4 else "",
            "reason": parts[5] if len(parts) > 5 else "",
            "recipe": parts[6] if len(parts) > 6 else "",
        }
    return latest


def latest_run(platform: str) -> Path | None:
    dirs = sorted(SIGNUP.glob(f"{platform}-*"))
    return dirs[-1] if dirs else None


def scan_session_limit() -> datetime | None:
    """Find newest 'session limit · resets … (UTC)' across recent Claude logs."""
    best: datetime | None = None
    # Prefer active run logs + rem logs
    candidates = list(OUT.glob("claude-rem-*.log"))[-40:]
    for run in sorted(SIGNUP.glob("*"), key=lambda p: p.stat().st_mtime, reverse=True)[:80]:
        log = run / "claude-max.log"
        if log.exists():
            candidates.append(log)
    for path in candidates:
        try:
            text = path.read_text(errors="replace")[-8000:]
        except Exception:
            continue
        m = SESSION_RE2.search(text) or SESSION_RE.search(text)
        if not m:
            continue
        stamp = parse_reset_stamp(m.group(1))
        if stamp and (best is None or stamp > best):
            best = stamp
    return best


def parse_reset_stamp(s: str) -> datetime | None:
    s = s.strip()
    now = utcnow()
    for fmt in ("%I:%M%p", "%I:%M %p", "%H:%M"):
        try:
            t = datetime.strptime(s.replace(" ", ""), fmt) if " " not in s and "m" in s.lower() else datetime.strptime(s, fmt)
            # normalize
            if fmt.startswith("%I"):
                t = datetime.strptime(re.sub(r"\s+", "", s.upper()), "%I:%M%p")
            cand = now.replace(hour=t.hour, minute=t.minute, second=0, microsecond=0)
            if cand < now - timedelta(minutes=5):
                cand += timedelta(days=1)
            return cand
        except Exception:
            continue
    # try loose
    m = re.match(r"(\d{1,2}):(\d{2})\s*([ap]m)", s, re.I)
    if m:
        h, mi, ap = int(m.group(1)), int(m.group(2)), m.group(3).lower()
        if ap == "pm" and h != 12:
            h += 12
        if ap == "am" and h == 12:
            h = 0
        cand = now.replace(hour=h, minute=mi, second=0, microsecond=0)
        if cand < now - timedelta(minutes=5):
            cand += timedelta(days=1)
        return cand
    return None


def is_done_row(row: dict) -> bool:
    st = (row.get("status") or "").lower()
    url = row.get("url") or ""
    if st in DONE_STATUSES and url.startswith("http"):
        return True
    if st in DONE_STATUSES and url:
        return True
    # Also check latest claude-result.json
    run = latest_run(row["platform"])
    if run and (run / "claude-result.json").exists():
        try:
            data = json.loads((run / "claude-result.json").read_text())
            if (data.get("status") or "").lower() in DONE_STATUSES and (
                data.get("profile_url") or ""
            ).startswith("http"):
                return True
        except Exception:
            pass
    return False


def strategy_for(platform: str, attempt: int, last: dict) -> dict:
    """Rotate approach; write a script-note for signup.mjs."""
    reason = (last.get("reason") or "")[:900]
    status = (last.get("status") or "").lower()
    notes = [
        f"Watcher retry #{attempt} for {platform}. Previous status={status}.",
        "Do not give up early. Stay on free plan. Never enter a card.",
        "Prefer Google sign-in when available; otherwise email form for the Google account, then confirm in Gmail.",
        "If a rate-limit or 'try again in a few minutes' appeared before, wait on the page ~60s (look/wait loops) then retry the same action.",
        "If a hold-to-confirm bot check appears, try click_xy on the button repeatedly with short waits; also try login vs signup URLs.",
        "If the niche seems wrong for the brand, still create a minimal free profile and put {brand.url} on it.",
        f"Previous reason (learn from it, do not repeat a dead path blindly):\n{reason}",
    ]
    effort = "medium"
    if attempt >= 3:
        effort = "high"
        notes.append("Use a different entry URL if the last path failed (login vs signup vs homepage CTA).")
    if attempt >= 5:
        notes.append(
            "Try creating any public artifact the site allows (profile bio, about page, board, paste, short post) that can hold the website link."
        )
    if "rate" in reason.lower() or "few minutes" in reason.lower() or "too many" in reason.lower():
        notes.insert(1, "RATE LIMIT last time — open the page, wait with several browser_look pauses, then continue site creation.")
    if "captcha" in reason.lower() or "human-check" in reason.lower() or "cloudflare" in reason.lower():
        notes.append("Bot check: reload once, try Google SSO first (sometimes skips the wall), then email path.")
    if status == "blocked_phone":
        notes.append("Look for Skip / Later / Email instead of phone. Only finish blocked_phone if phone is truly required.")
    if status == "blocked_paid":
        notes.append("Decline upgrades; hunt for Free / Starter / Skip trial. Never type card numbers.")

    NOTES.mkdir(parents=True, exist_ok=True)
    note_path = NOTES / f"{platform}.txt"
    note_path.write_text("\n".join(notes) + "\n")
    return {
        "effort": effort,
        "max_turns": MAX_TURNS,
        "note": str(note_path),
        "label": f"attempt{attempt}_{effort}",
    }


def inject_note_into_latest_prep(platform: str, note_path: Path) -> None:
    """Best-effort: if a brand-new run dir appears without note, watcher copies before agent — 
    claude-signup is patched to pull from out/watcher/notes/<platform>.txt automatically."""
    # Handled by claude-signup.sh patch; keep note file fresh.
    dest = NOTES / f"{platform}.txt"
    if note_path.resolve() != dest.resolve():
        dest.write_text(note_path.read_text())


def build_retry_list(st: dict) -> list[str]:
    primary = parse_outcomes(PRIMARY_OUT)
    retry_hist = parse_outcomes(RETRY_OUT)
    # Prefer retry outcome if newer attempt recorded
    merged = dict(primary)
    merged.update(retry_hist)

    # Platforms that were in the original queue
    queued = [
        ln.strip()
        for ln in PRIMARY_QUEUE.read_text().splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    need: list[str] = []
    done = set(st.get("done") or [])
    exhausted = set(st.get("exhausted") or [])
    attempts: dict = st.setdefault("attempts", {})

    for pid in queued:
        row = merged.get(pid) or {"platform": pid, "status": "no_result", "url": "", "reason": "never finished"}
        if is_done_row(row):
            if pid not in done:
                done.add(pid)
            continue
        n = int(attempts.get(pid, 0))
        # Primary batch counts as attempt 1 once we have any outcome row
        if pid in primary and n < 1:
            attempts[pid] = 1
            n = 1
        if n >= MAX_ATTEMPTS:
            exhausted.add(pid)
            continue
        if (row.get("status") or "").lower() in RETRYABLE or pid not in merged:
            need.append(pid)

    st["done"] = sorted(done)
    st["exhausted"] = sorted(exhausted)
    save_state(st)
    return need


def run_retry_wave(platforms: list[str], st: dict) -> None:
    if not platforms:
        return
    # Respect session wait
    wait_until = st.get("wait_until")
    if wait_until:
        try:
            until = datetime.fromisoformat(wait_until.replace("Z", "+00:00"))
            if utcnow() < until:
                log_decision(f"session wait until {wait_until}; not starting retry wave")
                return
            st["wait_until"] = None
            save_state(st)
        except Exception:
            st["wait_until"] = None

    wave = platforms[: max(3, PARALLEL * 4)]  # feed a chunk; xargs parallel inside
    wave_file = WATCH / "retry-wave.txt"
    wave_file.write_text("\n".join(wave) + "\n")
    log_decision(f"starting retry wave size={len(wave)} parallel={PARALLEL} sample={wave[:5]}")

    env = os.environ.copy()
    env["OFFPAGE_BROWSER"] = "local"
    env["OFFPAGE_HTTP_PROXY"] = "off"
    env["OFFPAGE_CLAUDE_MAX_TURNS"] = str(MAX_TURNS)
    env["OFFPAGE_CLAUDE_MODEL"] = env.get("OFFPAGE_CLAUDE_MODEL", "claude-sonnet-5-5")

    # Prepare notes + per-platform effort via a wrapper script
    wrapper = WATCH / "run-one-retry.sh"
    wrapper.write_text(
        f"""#!/usr/bin/env bash
set -uo pipefail
cd "{ROOT}"
p="$1"
NOTE="{NOTES}/$p.txt"
ATT_FILE="{WATCH}/attempts/$p"
mkdir -p "{WATCH}/attempts"
n=1
if [[ -f "$ATT_FILE" ]]; then n=$(cat "$ATT_FILE"); n=$((n+1)); fi
echo "$n" > "$ATT_FILE"
# Default note if missing
if [[ ! -f "$NOTE" ]]; then
  echo "Watcher retry for $p. Finish free account + public website link. Stay free; no cards." > "$NOTE"
fi
export OFFPAGE_CLAUDE_MAX_TURNS={MAX_TURNS}
if [[ "$n" -ge 3 ]]; then export OFFPAGE_CLAUDE_EFFORT=high; else export OFFPAGE_CLAUDE_EFFORT=medium; fi
echo "BEGIN $p attempt=$n effort=$OFFPAGE_CLAUDE_EFFORT $(date -u +%H:%M:%S)" >> "{RETRY_SUM}"
./claude-signup.sh roshan "$p" > "{OUT}/claude-watch-$p.log" 2>&1
ec=$?
echo "END $p exit=$ec attempt=$n $(date -u +%H:%M:%S)" >> "{RETRY_SUM}"
RUN=$(ls -td "{SIGNUP}/${{p}}-"* 2>/dev/null | head -1)
python3 - "$p" "$ec" "$RUN" "$n" >> "{RETRY_OUT}" <<'PY'
import json, os, sys
p, ec, run, n = sys.argv[1:5]
status = url = reason = recipe = ""
rf = os.path.join(run, "claude-result.json") if run else ""
if rf and os.path.isfile(rf):
    r = json.load(open(rf))
    status = r.get("status") or ""
    url = (r.get("profile_url") or "").replace("\\t", " ")[:500]
    reason = (r.get("reason") or "").replace("\\t", " ").replace("\\n", " ")[:800]
elif int(ec) != 0:
    status, reason = "no_result", "exit %s" % ec
else:
    status, reason = "no_result", "no claude-result.json"
rec = os.path.join(run, "recipe.md") if run else ""
print("%s\\tclaude\\t%s\\t%s\\t%s\\t%s\\t%s\\tattempt=%s" % (p, ec, status, url, reason, rec if rec and os.path.isfile(rec) else "", n), flush=True)
PY
"""
    )
    wrapper.chmod(0o755)
    if not RETRY_OUT.exists():
        RETRY_OUT.write_text(
            "platform\tdriver\texit\tstatus\turl\treason\trecipe\tattempt\n"
        )
    RETRY_SUM.touch()

    # Refresh strategy notes before wave
    outcomes = parse_outcomes(PRIMARY_OUT)
    outcomes.update(parse_outcomes(RETRY_OUT))
    attempts = st.setdefault("attempts", {})
    for p in wave:
        n = int(attempts.get(p, 1)) + 1  # next attempt number
        last = outcomes.get(p) or {"platform": p, "status": "no_result", "reason": ""}
        strategy_for(p, n, last)

    # Run wave with xargs -P; this blocks until wave finishes
    cmd = f'xargs -P {PARALLEL} -a "{wave_file}" -I{{}} bash "{wrapper}" {{}}'
    proc = subprocess.run(cmd, shell=True, cwd=str(ROOT), env=env)

    # Update attempts from ATT files + outcomes; detect session limit
    for p in wave:
        att_file = WATCH / "attempts" / p
        if att_file.exists():
            try:
                attempts[p] = int(att_file.read_text().strip() or "0")
            except Exception:
                attempts[p] = attempts.get(p, 0) + 1
        else:
            attempts[p] = attempts.get(p, 0) + 1

    reset = scan_session_limit()
    if reset and reset > utcnow():
        # pad 2 minutes
        until = reset + timedelta(minutes=2)
        st["wait_until"] = until.strftime("%Y-%m-%dT%H:%M:%SZ")
        log_decision(f"Claude session limit detected; pause retries until {st['wait_until']}")

    # Refresh done set
    build_retry_list(st)
    save_state(st)
    log_decision(f"retry wave finished exit={proc.returncode} done={len(st.get('done', []))} exhausted={len(st.get('exhausted', []))}")


def monitor_primary(st: dict) -> None:
    alive = primary_batch_alive()
    done = primary_batch_done()
    outcomes = parse_outcomes(PRIMARY_OUT)
    n_out = len(outcomes)
    n_done = sum(1 for r in outcomes.values() if is_done_row(r))
    log_decision(
        f"monitor primary alive={alive} batch_done_marker={done} outcomes={n_out} success_so_far={n_done}"
    )
    # Session limit during primary — record wait but do not kill primary
    reset = scan_session_limit()
    if reset and reset > utcnow():
        st["wait_until"] = (reset + timedelta(minutes=2)).strftime("%Y-%m-%dT%H:%M:%SZ")
        save_state(st)
        log_decision(f"session limit seen during primary; will honor wait_until={st['wait_until']} after primary ends")

    if done or (not alive and n_out > 0):
        # Primary finished (or died after producing outcomes)
        st["primary_seen_batch_done"] = True
        st["phase"] = "retry"
        # Seed attempts=1 for anyone with a primary outcome
        attempts = st.setdefault("attempts", {})
        for pid, row in outcomes.items():
            attempts.setdefault(pid, 1)
            if is_done_row(row):
                done_set = set(st.get("done") or [])
                done_set.add(pid)
                st["done"] = sorted(done_set)
        save_state(st)
        log_decision("primary batch finished → entering retry phase")


def retry_phase(st: dict) -> None:
    if primary_batch_alive():
        log_decision("primary still alive — staying hands-off")
        st["phase"] = "monitor_primary"
        save_state(st)
        return

    wait_until = st.get("wait_until")
    if wait_until:
        try:
            until = datetime.fromisoformat(wait_until.replace("Z", "+00:00"))
            now = utcnow()
            if now < until:
                secs = min(900, max(30, int((until - now).total_seconds())))
                log_decision(f"sleeping {secs}s for Claude session reset ({wait_until})")
                time.sleep(secs)
                return
            st["wait_until"] = None
            save_state(st)
            log_decision("session wait over — resuming retries")
        except Exception:
            st["wait_until"] = None

    need = build_retry_list(st)
    if not need:
        st["phase"] = "idle_complete"
        save_state(st)
        log_decision(
            f"nothing left to retry. done={len(st.get('done', []))} exhausted={len(st.get('exhausted', []))}"
        )
        return

    # Prefer never-succeeded, fewer attempts first
    attempts = st.get("attempts") or {}
    need.sort(key=lambda p: (int(attempts.get(p, 0)), p))
    run_retry_wave(need, st)


def idle_complete(st: dict) -> None:
    """Keep a light pulse: if new failures appear or user resets exhausted, resume."""
    need = build_retry_list(st)
    if need:
        st["phase"] = "retry"
        save_state(st)
        log_decision(f"idle woke: {len(need)} platforms still need work")
        return
    log_decision(
        f"idle_complete heartbeat done={len(st.get('done', []))} exhausted={len(st.get('exhausted', []))}"
    )
    time.sleep(max(POLL_SEC, 120))


def main() -> None:
    WATCH.mkdir(parents=True, exist_ok=True)
    NOTES.mkdir(parents=True, exist_ok=True)
    (WATCH / "attempts").mkdir(parents=True, exist_ok=True)
    log_decision(
        f"watcher start parallel={PARALLEL} max_attempts={MAX_ATTEMPTS} max_turns={MAX_TURNS}"
    )
    while True:
        if (ROOT / "out" / "pause" / "PAUSED").exists():
            log_decision("PAUSED flag present — sleeping (no retries)")
            st = load_state()
            st["phase"] = "paused_for_night"
            save_state(st)
            time.sleep(max(POLL_SEC, 120))
            continue
        st = load_state()
        phase = st.get("phase") or "monitor_primary"
        try:
            if phase == "monitor_primary":
                monitor_primary(st)
                time.sleep(POLL_SEC)
            elif phase == "retry":
                retry_phase(st)
                time.sleep(15)
            elif phase == "idle_complete":
                idle_complete(st)
            else:
                st["phase"] = "monitor_primary"
                save_state(st)
                time.sleep(POLL_SEC)
        except Exception as e:
            log_decision(f"watcher error: {type(e).__name__}: {e}")
            time.sleep(60)


if __name__ == "__main__":
    main()
