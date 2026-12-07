"""Plan a month, write drafts, and publish at most one article a day after a person approves.

`--go` writes drafts into the identity pack with a TODO marker. It does not publish while
that marker is present, and it never sets `approved`.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from common.env import client_has
from common.sources import ROOT
from content.build import load_pack, todo_fields
from content.monthly import article_dict, existing_article_keys, insert_client_articles, plan
from content.report import write_report
from content.schedule import article_keys
from content.tier_a import MONTHLY_PLATFORMS, client_ready
from content.write_monthly import write_piece
from store import db

# The pilot dry-run set. Blogger and WordPress.com are in MONTHLY_PLATFORMS and publish
# once a person has approved OAuth; they reuse the base article until an override exists.
PHASE1_PLATFORMS = ["mataroa", "netlify", "gitlab-pages", "vercel", "tumblr", "cloudflare-pages"]

DRAFT_ROOT = ROOT / "out" / "monthly"


def _draft_path(client: str, piece_key: str) -> Path:
    safe = piece_key.replace("/", "--")
    return DRAFT_ROOT / client / f"{safe}.json"


def _load_draft(path: Path) -> dict | None:
    if not path.exists():
        return None
    data = json.loads(path.read_text())
    if data.get("problems"):
        return None
    return data


def write_drafts(client: str, month: str, platforms: list[str]) -> tuple[list[str], list[str]]:
    """Write any missing articles. Returns (inserted keys, problem lines)."""
    pack = load_pack(client)
    have = existing_article_keys(client)
    if all(key in have for key in article_keys(month)):
        print(f"{month}: articles already in identity/{client}.yaml")
        return [], []
    pieces = [p for p in plan(pack, month, platforms) if p.article_key not in have]
    others: list[dict] = []
    by_article: dict[str, dict] = {}
    problems: list[str] = []
    for piece in pieces:
        path = _draft_path(client, piece.key)
        saved = _load_draft(path)
        if saved:
            result = saved
            print(f"{piece.key:32} reused draft")
        else:
            result = write_piece(pack, piece, others)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"piece": piece.key, **result}, indent=1))
            status = "drafted" if not result["problems"] else "rejected"
            print(f"{piece.key:32} {status:9} tries={result['tries']} ${result['cost_usd']}")
            for line in result["problems"]:
                print(f"    - {line}")
        if result["problems"]:
            problems.append(f"{piece.key}: " + "; ".join(result["problems"]))
            continue
        draft = result["draft"]
        others.append({"key": piece.key, "title": draft["title"], "markdown": draft["markdown"]})
        slot = by_article.setdefault(piece.article_key, {"base": None, "overrides": {}})
        if piece.platform_id is None:
            slot["base"] = draft
        else:
            slot["overrides"][piece.platform_id] = draft
    articles = []
    expected = set(platforms)
    for key in article_keys(month):
        slot = by_article.get(key)
        if not slot or not slot["base"]:
            if key not in have:
                problems.append(f"{key}: no passing base article")
            continue
        missing = expected - set(slot["overrides"])
        if missing:
            problems.append(f"{key}: not saved yet, still missing {', '.join(sorted(missing))}")
            continue
        articles.append(article_dict(key, slot["base"], slot["overrides"]))
    inserted = insert_client_articles(client, articles) if articles else []
    if inserted:
        print(f"saved into identity/{client}.yaml with a TODO marker: {', '.join(inserted)}")
    return inserted, problems


def _rows(client: str) -> list[dict]:
    con = db.connect()
    return [dict(r) for r in con.execute("SELECT * FROM placements WHERE client = ?", (client,))]


def ready_platforms(client: str) -> list[str]:
    from common.env import shared_has
    from content.build import load_pack
    if load_pack(client).get("use_shared_accounts"):
        return [pid for pid in MONTHLY_PLATFORMS if client_ready(client, pid, shared_has)]
    return [pid for pid in MONTHLY_PLATFORMS if client_ready(client, pid, lambda key: client_has(client, key))]


def due_article(client: str, month: str, today: date) -> tuple[str | None, list[str], str]:
    """Earliest due article and the platforms that may take it today.

    One article per run. Platforms that already have an item today, or already have this
    article, are left out.
    """
    from content.schedule import pace_reason, slot_date

    ready = ready_platforms(client)
    if not ready:
        return None, [], "No Tier A platform has this client's own keys yet, so nothing was published."
    year, mon = (int(part) for part in month.split("-"))
    if (today.year, today.month) < (year, mon):
        return None, [], f"Nothing is due on {today.isoformat()} for {month}."
    rows = _rows(client)
    chosen = None
    for candidate in article_keys(month):
        when = slot_date(candidate)
        if not when or today < when:
            continue
        missing = [
            pid for pid in ready
            if not any(r.get("platform_id") == pid and r.get("content_key") == candidate
                       and r.get("run_status") in ("drafted", "published", "verified") for r in rows)
        ]
        if missing:
            chosen = candidate
            break
    if chosen is None:
        return None, [], f"Nothing is due on {today.isoformat()} for {month}."
    allowed = []
    for pid in ready:
        reason = pace_reason(rows, pid, chosen, today)
        if reason:
            print(reason)
            continue
        allowed.append(pid)
    if not allowed:
        return chosen, [], f"{chosen} is due, and every ready platform is at its pace limit."
    return chosen, allowed, ""


def verify_platforms(client: str, today: date) -> list[str]:
    """Platforms with a public placement at least one day old that is not verified yet."""
    from datetime import datetime

    waiting = []
    for row in _rows(client):
        if row.get("run_status") != "published" or not row.get("live_url"):
            continue
        raw = row.get("updated_at") or row.get("created_at") or ""
        try:
            published = datetime.fromisoformat(raw).date()
        except ValueError:
            continue
        if (today - published).days >= 1:
            waiting.append(row["platform_id"])
    return sorted(set(waiting))


def main(client: str, month: str, go: bool, public: bool, today: date | None = None,
         publish=None, verify=None) -> int:
    today = today or date.today()
    platforms = PHASE1_PLATFORMS
    pieces = plan(load_pack(client), month, platforms)
    bases = [p for p in pieces if p.platform_id is None]
    print(f"{client} {month}: 3 articles, platforms {', '.join(platforms)}")
    for piece in bases:
        print(f"  {piece.article_key}  anchor {piece.anchor}  {piece.angle}")
    if not go:
        print("Add --go to write drafts into the identity pack. They stay unpublished until a person removes the TODO marker.")
        return 0
    _inserted, problems = write_drafts(client, month, platforms)
    pack = load_pack(client)
    todos = todo_fields(pack)
    notes = [
        "Drafts are in the identity pack with a TODO marker." if todos else "No TODO marker in the pack.",
        f"approved: {bool(pack.get('approved'))}.",
    ]
    notes.extend(problems)
    print("")
    if todos or not pack.get("approved"):
        print("STOP for a person. Articles are not published.")
        print(f"Review identity/{client}.yaml, remove the TODO marker on the articles you accept, and keep approved: true.")
        print(f"Then run: ./run monthly --client {client} --month {month} --go --public")
        print("That publishes one article a day, on the client's own accounts, and verifies links from the day before.")
        notes.append("Waiting on a person: remove TODO and keep approved: true before any public post.")
        _write(client, month, notes)
        return 0
    import argparse
    key, allowed, note = due_article(client, month, today)
    if note:
        notes.append(note)
        print(note)
    elif key and allowed and publish:
        args = argparse.Namespace(client=client, platform=",".join(allowed), article=key, public=public, dry_run=False)
        rc = publish(args)
        mode = "public" if public else "draft"
        line = f"Publish attempt for {key} on {', '.join(allowed)} ({mode}), exit {rc}."
        notes.append(line)
        print(line)
    if verify:
        waiting = verify_platforms(client, today)
        if waiting:
            rc = verify(argparse.Namespace(client=client, platform=",".join(waiting)))
            notes.append(f"Verify ran for {', '.join(waiting)}, exit {rc}.")
        else:
            notes.append("Nothing is ready to verify (published links are checked 1 or more days later).")
    _write(client, month, [n for n in notes if n])
    return 0


def _write(client: str, month: str, notes: list[str]) -> None:
    path = ROOT / "out" / f"{client}-monthly-{month}.md"
    write_report(path, client, month, _rows(client), notes=notes)
    print(f"report: {path.relative_to(ROOT)}")
