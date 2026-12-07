"""Prepare a Claude Max signup run: task text, asset copies, Chrome profile path.

    python -m engine.claude_task --client roshan --platform padlet
Prints one JSON line: rundir, profile, task file.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil

import yaml

from common.sources import ROOT
from content.build import load_pack
from engine.signup import GOALS, RUNS, clear_stale_lock, platform, site_info, site_profile, task_text

PROFILES = ROOT / "profiles"


def existing_account_goal(client: str, pid: str) -> str | None:
    """If the store says the account already exists, only do the site's item: no second account, no profile edits."""
    import sqlite3
    con = sqlite3.connect(ROOT / "store" / "offpage.db", timeout=60)
    a = con.execute("SELECT account_status FROM accounts WHERE client=? AND platform_id=?", (client, pid)).fetchone()
    if not a or a[0] != "ready":
        return None
    u = con.execute("SELECT live_url FROM placements WHERE client=? AND platform_id=? AND content_key='profile'",
                    (client, pid)).fetchone()
    goal = GOALS.get(site_info(pid)["capability"], GOALS["profile_link_only"])
    where = f" The existing public profile is {u[0]}." if u and u[0] else ""
    return f"{goal}{where} Keep the current free plan as it is."


def prepare(client: str, pid: str) -> dict:
    pack = load_pack(client)
    plat = platform(pid)
    master = PROFILES / client
    if not (master / "Default").exists():
        raise SystemExit(f"{master} has no signed-in Chrome profile yet: run ./login.sh {client} first")
    profile = site_profile(master, pid)
    clear_stale_lock(profile)
    stamp = f"{dt.datetime.now():%Y%m%d-%H%M%S}"
    rundir = RUNS / client / f"{pid}-{stamp}"
    rundir.mkdir(parents=True, exist_ok=True)
    files: dict[str, str] = {}
    for name, rel in (pack.get("assets") or {}).items():
        src = ROOT / rel
        if src.exists():
            shutil.copy2(src, rundir / src.name)
            files[name] = str(rundir / src.name)
    only = existing_account_goal(client, pid)
    text = task_text(pack, pid, plat, files, only)
    (rundir / "task.txt").write_text(text)
    meta = {
        "client": client,
        "platform": pid,
        "rundir": str(rundir),
        "profile": str(profile),
        "task": str(rundir / "task.txt"),
        "signup": plat.get("signup") or plat["home"],
        "existing_account": only is not None,
    }
    (rundir / "claude-prep.json").write_text(json.dumps(meta, indent=2))
    return meta


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client", required=True)
    p.add_argument("--platform", required=True)
    a = p.parse_args()
    print(json.dumps(prepare(a.client, a.platform)))


if __name__ == "__main__":
    main()
