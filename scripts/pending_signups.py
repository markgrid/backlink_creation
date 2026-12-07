"""Which platforms of a signup batch still lack a confirmed live profile.

A platform counts as done only if its newest result.json under out/signup/<client>/<platform>-*/ (or the store) has
status=done and a public profile_url. Folders without result.json (crashed/killed runs) count as not done.
    python3 scripts/pending_signups.py roshan linktree padlet slides-com ...   -> prints pending ids, one per line
"""
import json, sqlite3, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
client, pids = sys.argv[1], sys.argv[2:]


def done_in_runs(pid: str) -> bool:
    for d in sorted((ROOT / "out" / "signup" / client).glob(f"{pid}-2*"), reverse=True):
        f = d / "result.json"
        if not f.exists():
            continue
        r = json.loads(f.read_text()).get("result") or {}
        if json.loads(f.read_text()).get("only"):
            continue                      # a fix-only run says nothing about the signup itself
        return r.get("status") == "done" and bool(r.get("profile_url"))
    return False


def done_in_store(pid: str) -> bool:
    con = sqlite3.connect(ROOT / "store" / "offpage.db")
    a = con.execute("SELECT account_status FROM accounts WHERE client=? AND platform_id=?", (client, pid)).fetchone()
    p = con.execute("SELECT live_url FROM placements WHERE client=? AND platform_id=? AND live_url IS NOT NULL",
                    (client, pid)).fetchone()
    return bool(a and a[0] == "ready" and p)


for pid in pids:
    if not (done_in_runs(pid) or done_in_store(pid)):
        print(pid)
