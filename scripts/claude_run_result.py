"""After ./claude-signup.sh: read the newest claude-result.json + claude-max.log for a platform and record it.

    python3 scripts/claude_run_result.py roshan padlet
Prints status, URL, reason, turns and the SDK's cost estimate (Max plan: no per-token bill), and updates the store
(accounts + a placement with the public URL so ./run verify can check it).
"""
import json, re, sqlite3, sys, datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
client, pid = sys.argv[1], sys.argv[2]
runs = sorted((ROOT / "out" / "signup" / client).glob(f"{pid}-2*"))
runs = [d for d in runs if (d / "claude-prep.json").exists()]
if not runs:
    sys.exit(f"no Claude run folder for {pid}")
d = runs[-1]
res = json.loads((d / "claude-result.json").read_text()) if (d / "claude-result.json").exists() else \
    {"status": "failed", "reason": "no claude-result.json (Claude ended without browser_finish)"}
log = (d / "claude-max.log").read_text(errors="replace") if (d / "claude-max.log").exists() else ""
m = re.findall(r"\[result\] (\S+) cost=(\S+) turns=(\S+)", log)
end, cost, turns = m[-1] if m else ("?", "?", "?")
status = "ready" if res.get("status") == "done" else res.get("status", "failed")
now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
con = sqlite3.connect(ROOT / "store" / "offpage.db", timeout=60)
con.execute("""INSERT INTO accounts (client, platform_id, identity, account_status, note, checked_at) VALUES (?,?,?,?,?,?)
               ON CONFLICT(client, platform_id) DO UPDATE SET identity=excluded.identity, account_status=excluded.account_status,
               note=excluded.note, checked_at=excluded.checked_at""",
            (client, pid, res.get("username"), status, ("claude-max: " + res.get("reason", ""))[:300], now))
if res.get("status") == "done" and res.get("profile_url"):
    row = con.execute("SELECT id FROM placements WHERE client=? AND platform_id=? AND content_key='profile'", (client, pid)).fetchone()
    if row:
        con.execute("UPDATE placements SET url=?, live_url=?, run_status='published', updated_at=? WHERE id=?",
                    (res["profile_url"], res["profile_url"], now, row[0]))
    else:
        con.execute("""INSERT INTO placements (client, platform_id, content_key, url, live_url, run_status, created_at, updated_at)
                       VALUES (?,?,?,?,?,'published',?,?)""", (client, pid, "profile", res["profile_url"], res["profile_url"], now, now))
con.execute("INSERT INTO runs (started_at, command, result) VALUES (?,?,?)",
            (now, f"claude-signup {client} {pid}", f"status={res.get('status')}"))
con.commit()
print(json.dumps({"platform": pid, "run": str(d.relative_to(ROOT)), "status": res.get("status"), "url": res.get("profile_url"),
                  "username": res.get("username"), "link_added": res.get("link_added"), "reason": res.get("reason"),
                  "sdk_end": end, "turns": turns, "sdk_cost_estimate_usd": cost}, indent=1))
