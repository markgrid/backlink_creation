#!/usr/bin/env python3
"""Watch the live batches and start only the retries the rules allow."""
import calendar, json, os, re, subprocess, time
from pathlib import Path

ROOT = Path("/root/offpage-runner")
BRAIN = ROOT / "out" / "brain"
SIGNUP = ROOT / "out" / "signup" / "roshan"
CURSOR = Path("/root/offpage-cursor")
STATUS = BRAIN / "status.txt"
DECISIONS = BRAIN / "decisions.log"
CLAIMS = BRAIN / "claims.json"
LOCK = Path("/tmp/offpage-brain.lock")

CAP_LADDER = {250: 400, 400: 600}


def sh(cmd):
    return subprocess.run(cmd, shell=True, text=True, capture_output=True).stdout


def load_claims():
    if CLAIMS.exists():
        try:
            return json.loads(CLAIMS.read_text())
        except Exception:
            return {}
    return {}


def save_claims(claims):
    CLAIMS.write_text(json.dumps(claims, indent=2) + "\n")


def docker_names():
    out = sh("docker ps --format '{{.Names}}'")
    return [n.strip() for n in out.splitlines() if n.strip()]


def alive(pattern):
    out = sh(f"pgrep -af '{pattern}' | grep -v pgrep || true")
    return [ln for ln in out.splitlines() if ln.strip()]


def mem_available_gi():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1024 / 1024
    return 0.0


def load_avg():
    return float(Path("/proc/loadavg").read_text().split()[0])


def latest_run(site):
    dirs = sorted(SIGNUP.glob(f"{site}-20261116-*")) + sorted(SIGNUP.glob(f"{site}-20261117-*"))
    return dirs[-1] if dirs else None


def classify(run):
    if run is None:
        return {"status": "", "url": "", "cap": False, "cap_n": 0, "turns": False, "session": ""}
    info = {"status": "", "url": "", "cap": False, "cap_n": 0, "turns": False, "session": "", "cancelled": False}
    result = run / "cursor-result.json"
    if not result.exists():
        result = run / "claude-result.json"
    if result.exists():
        try:
            data = json.loads(result.read_text())
            info["status"] = data.get("status") or ""
            info["url"] = data.get("profile_url") or ""
        except Exception:
            pass
    for name in ("cursor-max.log", "claude-max.log"):
        log = run / name
        if not log.exists():
            continue
        text = log.read_text(errors="replace")
        m = re.search(r"\[cap\] (\d+) browser actions", text)
        if m:
            info["cap"] = True
            info["cap_n"] = int(m.group(1))
        if "error_max_turns" in text:
            info["turns"] = True
        if "[result] cancelled" in text:
            info["cancelled"] = True
        sm = re.search(r"session limit.{0,80}", text, re.I)
        if sm:
            info["session"] = sm.group(0).replace("\n", " ")[:120]
        rm = re.search(r"maxActions=(\d+)", text)
        if rm and not info["cap_n"]:
            info["cap_n"] = int(rm.group(1))
    return info


def wave_counts(summary, marker):
    text = summary.read_text() if summary.exists() else ""
    idx = text.rfind(marker)
    part = text[idx:] if idx >= 0 else text
    begins, ends = [], {}
    for line in part.splitlines():
        bits = line.split()
        if not bits:
            continue
        if bits[0] == "BEGIN" and len(bits) >= 2:
            begins.append(bits[1])
        elif bits[0] == "END" and len(bits) >= 3:
            ends[bits[1]] = bits[2]
    open_ = [b for b in begins if b not in ends]
    # unique begins in order
    seen = []
    for b in begins:
        if b not in seen:
            seen.append(b)
    return seen, ends, open_


def profile_busy(site, names):
    for n in names:
        if n.endswith("-" + site) or n == f"offpage-cursor-{site}" or n == f"offpage-claude-{site}" or n == f"offpage-oc-{site}":
            return True
    if alive(f"cursor-signup.sh roshan {site}") or alive(f"claude-signup.sh roshan {site}"):
        return True
    return False


def launch_cursor(site, cap):
    log = BRAIN / f"cursor-retry-{site}.log"
    summary = BRAIN / "cursor-retry-summary.txt"
    with summary.open("a") as fh:
        fh.write(f"BEGIN {site} cap={cap} {time.strftime('%H:%M:%S', time.gmtime())}\n")
    cmd = (
        f"cd {CURSOR} && export OFFPAGE_CURSOR_MAX_ACTIONS={cap} && "
        f"./cursor-signup.sh roshan {site} > {log} 2>&1; "
        f"echo END {site} exit=$? {time.strftime('%H:%M:%S', time.gmtime())} >> {summary}"
    )
    subprocess.Popen(["bash", "-lc", cmd], start_new_session=True)
    return f"started cursor retry {site} cap={cap}"


def main():
    BRAIN.mkdir(parents=True, exist_ok=True)
    import fcntl
    lockf = open(LOCK, "w")
    fcntl.flock(lockf, fcntl.LOCK_EX)
    names = docker_names()
    cursor_alive = bool(alive("run-cursor-169.sh"))
    claude_alive = bool(alive("run-claude-fast.sh"))
    oc_alive = bool(alive("run-openclaw-171-fails.sh"))
    avail = mem_available_gi()
    load = load_avg()
    begun, ends, open_ = wave_counts(ROOT / "out" / "queue-cursor-169-summary.txt", "cap=250")
    c_begun, c_ends, c_open = wave_counts(ROOT / "out" / "queue-claude-fast-summary.txt", "turns=150")
    cursor_chrome = [n for n in names if n.startswith("offpage-cursor-")]
    claude_chrome = [n for n in names if n.startswith("offpage-claude-")]
    oc_chrome = [n for n in names if n.startswith("offpage-oc-")]

    pages = []
    cap_ready = []
    turn_ready = []
    session = ""
    for site in begun:
        if site in open_:
            continue
        info = classify(latest_run(site))
        if info["status"] == "done" and info["url"]:
            pages.append(f"{site} {info['url']}")
        elif info["status"] in ("blocked_paid", "blocked_phone"):
            continue
        elif info["cap"] or info["cancelled"]:
            cap_ready.append((site, info["cap_n"] or 250, info["status"]))
        elif info["status"] == "done":
            pages.append(site)
    for site in c_begun:
        if site in c_open:
            continue
        info = classify(latest_run(site))
        if info["session"]:
            session = info["session"]
        if info["url"]:
            pages.append(f"{site} {info['url']}")
        if info["turns"] and info["status"] not in ("blocked_paid", "blocked_phone"):
            turn_ready.append(site)

    claims = load_claims()
    actions = []
    # Extra Cursor retries only when the machine has room. Never touch a busy profile.
    # A retry that is still clicking keeps its slot even after the claim is older than 15 minutes.
    running_extra = {
        n.removeprefix("offpage-cursor-")
        for n in cursor_chrome
        if n.removeprefix("offpage-cursor-") not in open_
    }
    pending = 0
    for key, stamp in claims.items():
        if not key.startswith("cursor:"):
            continue
        parts = key.split(":")
        site = parts[1] if len(parts) >= 3 else ""
        try:
            started = calendar.timegm(time.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ"))
        except Exception:
            continue
        # Only hold a slot for a launch whose Chrome has not appeared yet.
        if time.time() - started >= 120:
            continue
        if site in running_extra or site in open_:
            continue
        pending += 1
    occupied = len(running_extra) + pending
    split_alive = bool(alive("queue-split-cursor.txt") or alive("queue-split-claude.txt"))
    room = (
        avail >= 8
        and load < 7
        and len(cursor_chrome) + len(claude_chrome) + pending < 7
        and not split_alive
    )
    slots = max(0, 2 - occupied) if room else 0
    if slots:
        for site, cap_n, status in cap_ready:
            if slots <= 0:
                break
            nxt = CAP_LADDER.get(cap_n)
            if not nxt:
                continue
            key = f"cursor:{site}:{nxt}"
            if claims.get(key):
                continue
            if profile_busy(site, names):
                continue
            actions.append(launch_cursor(site, nxt))
            claims[key] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            slots -= 1
    save_claims(claims)

    lines = [
        f"time {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}",
        f"mem_available_gi {avail:.1f}",
        f"load {load:.2f}",
        f"cursor_queue_alive {cursor_alive}",
        f"cursor_chrome {len(cursor_chrome)} {' '.join(cursor_chrome)}",
        f"cursor_begun {len(begun)} ended {len(ends)} open {' '.join(open_) or '-'}",
        f"claude_queue_alive {claude_alive}",
        f"claude_chrome {' '.join(claude_chrome) or '-'}",
        f"claude_open {' '.join(c_open) or '-'} finished {' '.join(c_ends) or '-'}",
        f"claude_session_limit {session or 'no'}",
        f"openclaw_alive {oc_alive} chrome {' '.join(oc_chrome) or '-'}",
        f"pages {len(pages)}",
    ]
    for p in pages:
        lines.append(f"page {p}")
    lines.append(f"cap_ready {len(cap_ready)}")
    for site, cap_n, status in cap_ready:
        lines.append(f"cap {site} at {cap_n} status {status or '-'}")
    lines.append(f"claude_turn_cap {len(turn_ready)} {' '.join(turn_ready)}")
    if actions:
        lines.append("actions " + " | ".join(actions))
    else:
        lines.append("actions none")
    STATUS.write_text("\n".join(lines) + "\n")
    if actions:
        with DECISIONS.open("a") as fh:
            fh.write(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) + " poller " + " | ".join(actions) + "\n")
    print(STATUS.read_text())


if __name__ == "__main__":
    main()
