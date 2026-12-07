"""SQLite job store (store/offpage.db, gitignored). Postgres later; keep the SQL plain.

Status names follow the workbook:
    accounts.account_status   not_started -> ready / blocked_* / key_broken
    placements.run_status     queued -> drafted / published -> verified / removed / failed
"""
from __future__ import annotations

import datetime as dt
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent / "offpage.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS accounts (
    client TEXT NOT NULL, platform_id TEXT NOT NULL,
    identity TEXT,                    -- who the credentials act as (account name, never a secret)
    account_status TEXT NOT NULL DEFAULT 'not_started',
    note TEXT, checked_at TEXT,
    PRIMARY KEY (client, platform_id)
);
CREATE TABLE IF NOT EXISTS placements (
    id INTEGER PRIMARY KEY,
    client TEXT NOT NULL, platform_id TEXT NOT NULL, content_key TEXT NOT NULL,
    content_id TEXT, url TEXT, live_url TEXT,
    run_status TEXT NOT NULL DEFAULT 'queued',
    anchor_found INTEGER, link_rel TEXT, noindex INTEGER,
    screenshot_ref TEXT, failure_reason TEXT,
    created_at TEXT NOT NULL, updated_at TEXT NOT NULL, verified_at TEXT,
    UNIQUE (client, platform_id, content_key)
);
CREATE TABLE IF NOT EXISTS runs (
    id INTEGER PRIMARY KEY, started_at TEXT NOT NULL, command TEXT NOT NULL, result TEXT
);
"""


def now() -> str:
    return dt.datetime.now().isoformat(timespec="seconds")


def connect() -> sqlite3.Connection:
    con = sqlite3.connect(DB, timeout=60)   # parallel signups write from several containers
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def log_run(con, command: str, result: str) -> None:
    con.execute("INSERT INTO runs (started_at, command, result) VALUES (?, ?, ?)", (now(), command, result))
    con.commit()


def set_account(con, client: str, platform_id: str, status: str, identity: str | None = None, note: str | None = None) -> None:
    con.execute(
        """INSERT INTO accounts (client, platform_id, identity, account_status, note, checked_at) VALUES (?, ?, ?, ?, ?, ?)
           ON CONFLICT (client, platform_id) DO UPDATE SET identity = excluded.identity,
             account_status = excluded.account_status, note = excluded.note, checked_at = excluded.checked_at""",
        (client, platform_id, identity, status, note, now()))
    con.commit()


def get_placement(con, client: str, platform_id: str, content_key: str) -> sqlite3.Row | None:
    return con.execute("SELECT * FROM placements WHERE client = ? AND platform_id = ? AND content_key = ?",
                       (client, platform_id, content_key)).fetchone()


def upsert_placement(con, client: str, platform_id: str, content_key: str, **fields) -> None:
    fields["updated_at"] = now()
    row = get_placement(con, client, platform_id, content_key)
    if row is None:
        fields.setdefault("created_at", fields["updated_at"])
        cols = ["client", "platform_id", "content_key", *fields]
        con.execute(f"INSERT INTO placements ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})",
                    (client, platform_id, content_key, *fields.values()))
    else:
        con.execute(f"UPDATE placements SET {', '.join(f'{k} = ?' for k in fields)} WHERE id = ?", (*fields.values(), row["id"]))
    con.commit()
