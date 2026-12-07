"""offpage-runner CLI (step 1: API lane).

    python -m runner check-keys                                  # read-only: which .env keys work, and as whom
    python -m runner check-publish                               # read-only: can each platform publish?
    python -m runner check-llm                                   # read-only: OpenRouter key works, which models
    python -m runner publish --client roshan --platform dev-to --dry-run
    python -m runner publish --client roshan --platform dev-to   # creates a DRAFT
    python -m runner publish --client roshan --platform dev-to --public
    python -m runner verify --client roshan [--platform dev-to]  # logged-out check of published placements
    python -m runner status --client roshan
    python -m runner signup --client roshan --platform linktree    # step 2: browser signup via Google (browser-use)

Rules: a real call needs `approved: true` and no TODO left in identity/<client>.yaml.
(client, platform, article key) is published at most once; a rerun skips it.
"""
from __future__ import annotations

import argparse
import sys
import textwrap

from datetime import date

from content.build import PackError, build_post, load_pack, todo_fields
from content.schedule import pace_reason
from lanes.api import PUBLISHERS, WHOAMI
from lanes.api.base import ApiError
from common.env import MissingKey, client_env
from store import db

ENV_CLIENT = "_env"   # accounts table rows for the shared .env credentials (not yet per-client)


def cmd_check_keys(args) -> int:
    con = db.connect()
    pids = args.platform.split(",") if args.platform else sorted(WHOAMI)
    bad = 0
    for pid in pids:
        fn = WHOAMI.get(pid)
        if fn is None:
            print(f"{pid:18} no check for this platform")
            continue
        try:
            who = fn()
            db.set_account(con, ENV_CLIENT, pid, "ready", identity=who)
            print(f"{pid:18} OK      {who}")
        except (ApiError, MissingKey, KeyError) as e:
            bad += 1
            db.set_account(con, ENV_CLIENT, pid, "key_broken", note=str(e)[:300])
            print(f"{pid:18} BROKEN  {str(e)[:150]}")
        except Exception as e:  # noqa: BLE001 - network errors etc. are a row result
            bad += 1
            db.set_account(con, ENV_CLIENT, pid, "key_broken", note=f"{type(e).__name__}: {e}"[:300])
            print(f"{pid:18} ERROR   {type(e).__name__}: {str(e)[:120]}")
    db.log_run(con, "check-keys", f"{len(pids) - bad}/{len(pids)} ok")
    print(f"\n{len(pids) - bad}/{len(pids)} keys work. Saved to store/offpage.db (accounts, client '{ENV_CLIENT}').")
    return 1 if bad else 0


def cmd_publish(args) -> int:
    pack = load_pack(args.client)
    # The Roshan test phase posts on the ops accounts already in .env. A client file still wins
    # when use_shared_accounts is not set.
    if pack.get("use_shared_accounts"):
        print(f"{args.client}: posting with the shared ops accounts")
        return _cmd_publish(args)
    with client_env(args.client):
        return _cmd_publish(args)


def _cmd_publish(args) -> int:
    pack = load_pack(args.client)
    todos = todo_fields(pack)
    con = db.connect()
    rows = [dict(r) for r in con.execute("SELECT * FROM placements WHERE client = ?", (args.client,))]
    today = date.today()
    rc = 0
    for pid in args.platform.split(","):
        adapter = PUBLISHERS.get(pid)
        if adapter is None:
            print(f"{pid}: no publish adapter yet (have: {', '.join(sorted(PUBLISHERS))})")
            rc = 1
            continue
        post = build_post(pack, pid, args.article)
        mode = "public" if args.public else "draft"
        if args.dry_run:
            print(f"--- {pid} [{mode}, dry run: nothing sent] ---")
            print(f"title: {post.title}\ntags:  {post.tags}\nkey:   {post.content_key}")
            if hasattr(adapter, "preview"):
                print("sends: " + adapter.preview(post))
            print(textwrap.indent(post.body_markdown[:300], "  | "))
            if todos:
                print(f"  ! not publishable yet, TODO left in: {', '.join(todos)}")
            if not pack.get("approved"):
                print(f"  ! not publishable yet: approved is false in identity/{args.client}.yaml")
            reason = pace_reason(rows, pid, post.content_key, today)
            if reason:
                print(f"  ! {reason}")
            continue
        reason = pace_reason(rows, pid, post.content_key, today)
        if reason:
            print(reason)
            rc = 1
            continue
        if todos or not pack.get("approved"):
            print(f"{pid}: refused. identity/{args.client}.yaml needs approved: true and no TODO "
                  f"(TODO in: {', '.join(todos) or 'none'}).")
            return 2
        row = db.get_placement(con, args.client, pid, post.content_key)
        if row and row["content_id"]:
            if adapter.exists(row["content_id"]):
                print(f"{pid}: already {row['run_status']} as {row['content_id']} ({row['url'] or 'no url'}); skipped")
                continue
            print(f"{pid}: stored post {row['content_id']} no longer exists on the platform; publishing again")
        try:
            res = adapter.publish(post, draft=not args.public)
        except Exception as e:  # noqa: BLE001 - one platform failing must not stop the others
            e = e if isinstance(e, (ApiError, MissingKey)) else f"{type(e).__name__}: {e}"
            db.upsert_placement(con, args.client, pid, post.content_key, run_status="failed", failure_reason=str(e)[:300])
            print(f"{pid}: FAILED {e}")
            rc = 1
            continue
        db.upsert_placement(con, args.client, pid, post.content_key, content_id=res.content_id, url=res.url,
                            live_url=res.url if res.public else None,
                            run_status="published" if res.public else "drafted", failure_reason=None)
        print(f"{pid}: {'published' if res.public else 'draft created'} id={res.content_id} {res.url or ''}")
    db.log_run(con, f"publish {args.client} {args.platform} {'public' if args.public else 'draft'}"
                    f"{' dry-run' if args.dry_run else ''}", f"rc={rc}")
    return rc


def cmd_verify(args) -> int:
    from verify.check import check  # imports Playwright; only needed here

    pack = load_pack(args.client)
    con = db.connect()
    q = "SELECT * FROM placements WHERE client = ? AND live_url IS NOT NULL AND run_status IN ('published', 'verified', 'failed')"
    params: list = [args.client]
    if args.platform:
        q += f" AND platform_id IN ({','.join('?' * len(args.platform.split(',')))})"
        params += args.platform.split(",")
    rows = con.execute(q, params).fetchall()
    if not rows:
        print("nothing to verify (no published placements with a live_url)")
        return 0
    rc = 0
    for r in rows:
        try:
            c = check(r["live_url"], pack["brand"]["target_url"], args.client, r["platform_id"])
        except Exception as e:  # noqa: BLE001
            db.upsert_placement(con, args.client, r["platform_id"], r["content_key"], failure_reason=f"verify: {e}"[:300])
            print(f"{r['platform_id']}: verify error {e}")
            rc = 1
            continue
        ok = c.anchor_found and not c.noindex
        db.upsert_placement(con, args.client, r["platform_id"], r["content_key"],
                            anchor_found=int(c.anchor_found), link_rel=c.link_rel, noindex=int(c.noindex),
                            screenshot_ref=c.screenshot, verified_at=db.now(),
                            run_status="verified" if c.anchor_found else "failed",
                            failure_reason=None if ok else ("link not found" if not c.anchor_found else "page is noindex"))
        print(f"{r['platform_id']}: {'OK' if ok else 'PROBLEM'} rel={c.link_rel or '-'} noindex={c.noindex} "
              f"http={c.http_status} {c.note} -> {c.screenshot}")
        rc |= 0 if ok else 1
    db.log_run(con, f"verify {args.client}", f"rc={rc}")
    return rc


def cmd_check_publish(args) -> int:
    """Read-only: for every platform with a publish adapter, check the key and the platform's prerequisites."""
    pids = args.platform.split(",") if args.platform else list(PUBLISHERS)
    bad = 0
    for pid in pids:
        m = PUBLISHERS.get(pid)
        if m is None:
            print(f"{pid:18} no publish adapter")
            bad += 1
            continue
        try:
            print(f"{pid:18} OK      {(m.preflight if hasattr(m, 'preflight') else m.whoami)()}")
        except Exception as e:  # noqa: BLE001
            bad += 1
            print(f"{pid:18} BLOCKED {str(e)[:220]}")
    print(f"\n{len(pids) - bad}/{len(pids)} platforms ready to publish.")
    return 1 if bad else 0


def cmd_check_llm(args) -> int:
    from common import llm
    try:
        info = llm.key_info()
    except (llm.LlmError, MissingKey) as e:
        print(f"openrouter  BROKEN  {str(e)[:200]}")
        return 1
    limit = info.get("limit")
    print(f"openrouter  OK      key '{info.get('label', '?')}', used ${info.get('usage', 0):.2f}"
          f"{f' of ${limit:.2f}' if limit is not None else ' (no limit set)'}")
    print(f"  driver model:  {llm.model('driver')}")
    print(f"  content model: {llm.model('content')}")
    return 0


def cmd_status(args) -> int:
    con = db.connect()
    print("accounts:")
    for r in con.execute("SELECT * FROM accounts WHERE client IN (?, ?) ORDER BY client, platform_id", (args.client, ENV_CLIENT)):
        print(f"  {r['client']:8} {r['platform_id']:18} {r['account_status']:11} {r['identity'] or r['note'] or ''}")
    print("placements:")
    for r in con.execute("SELECT * FROM placements WHERE client = ? ORDER BY platform_id", (args.client,)):
        print(f"  {r['platform_id']:18} {r['content_key']:16} {r['run_status']:9} rel={r['link_rel'] or '-'} "
              f"{r['live_url'] or r['url'] or ''} {r['failure_reason'] or ''}")
    return 0


def cmd_signup(args) -> int:
    """Step 2 test: browser signup with the client's Google account and brand profile setup."""
    from engine.signup import signup
    pack = load_pack(args.client)
    if not pack.get("approved") or todo_fields(pack):
        print(f"refused: identity/{args.client}.yaml needs approved: true and no TODO")
        return 2
    con = db.connect()
    row = con.execute("SELECT account_status FROM accounts WHERE client=? AND platform_id=?", (args.client, args.platform)).fetchone()
    if row and row["account_status"] == "ready" and not args.force and not args.only:
        print(f"{args.platform}: account already ready for {args.client} (use --force to run again)")
        return 0
    if not args.only:
        db.set_account(con, args.client, args.platform, "signing_up", note="browser-use run started")
    res, meta = signup(pack, args.platform, max_steps=args.max_steps, only=args.only, parallel=args.parallel)
    status = "ready" if res.status == "done" else res.status
    if args.only and res.status != "done":
        status = "ready"   # a failed fix leaves the existing account as it was
    db.set_account(con, args.client, args.platform, status, identity=res.username, note=res.reason[:300])
    if res.status == "done" and res.profile_url and not args.only:
        db.upsert_placement(con, args.client, args.platform, "profile", url=res.profile_url, live_url=res.profile_url,
                            run_status="published")
    db.log_run(con, f"signup {args.client} {args.platform}", f"status={res.status}")
    print(f"{args.platform}: {res.status}  user={res.username}  url={res.profile_url}  link_added={res.link_added}")
    print(f"  {res.reason}")
    cost = meta.get("cost_usd")
    print(f"  model={meta['model']}  cost_usd={cost}")
    return 0 if res.status == "done" else 1


def cmd_onboard(args) -> int:
    from runner.onboard import main as onboard_main
    return onboard_main(args.client)


def cmd_monthly(args) -> int:
    from runner.monthly_cmd import main as monthly_main
    return monthly_main(args.client, args.month, args.go, args.public, publish=cmd_publish, verify=cmd_verify)


def cmd_oauth(args) -> int:
    from runner.oauth_cmd import main as oauth_main
    return oauth_main(args.client, args.platform, args.code)


def cmd_selftest(args) -> int:
    from content.selftest import main as selftest_main
    return selftest_main()


def main() -> None:
    ap = argparse.ArgumentParser(prog="python -m runner", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("check-keys", help="read-only check of every .env key")
    s.add_argument("--platform", help="comma-separated platform ids (default: all 16)")
    s = sub.add_parser("check-publish", help="read-only: can each platform publish? (key + prerequisites)")
    s.add_argument("--platform", help="comma-separated platform ids (default: all with an adapter)")
    sub.add_parser("check-llm", help="read-only check of the OpenRouter key (free, no model call)")
    s = sub.add_parser("publish", help="publish one article (draft unless --public)")
    s.add_argument("--client", required=True)
    s.add_argument("--platform", required=True, help="comma-separated platform ids")
    s.add_argument("--article", help="article key in the client pack (default: the first)")
    s.add_argument("--public", action="store_true", help="publish publicly instead of as a draft")
    s.add_argument("--dry-run", action="store_true", help="print what would be sent; send nothing")
    s = sub.add_parser("verify", help="logged-out check of published placements")
    s.add_argument("--client", required=True)
    s.add_argument("--platform")
    s = sub.add_parser("signup", help="step 2: browser signup via the client's Google account (browser-use)")
    s.add_argument("--client", required=True); s.add_argument("--platform", required=True)
    s.add_argument("--max-steps", type=int, default=60); s.add_argument("--force", action="store_true")
    s.add_argument("--parallel", action="store_true", help="use a per-site copy of the client's Chrome profile")
    s.add_argument("--only", help="fix on an existing account: do just this instruction, change nothing else")
    s = sub.add_parser("status", help="accounts and placements in the store")
    s.add_argument("--client", required=True)
    s = sub.add_parser("onboard", help="what a person still has to create for this client")
    s.add_argument("--client", required=True)
    s = sub.add_parser("monthly", help="plan a month, write drafts, publish one article a day after approval")
    s.add_argument("--client", required=True)
    s.add_argument("--month", required=True, help="YYYY-MM")
    s.add_argument("--go", action="store_true", help="write drafts; publish only after TODO is gone and approved is true")
    s.add_argument("--public", action="store_true", help="with --go, after approval, publish publicly instead of a draft")
    s = sub.add_parser("oauth", help="one-time Blogger or WordPress.com approval; saves the token to the client file")
    s.add_argument("--client", required=True)
    s.add_argument("--platform", required=True, help="blogger or wordpress-com")
    s.add_argument("--code", help="code from the approval redirect; omit to print the URL only")
    sub.add_parser("selftest", help="offline checks for the monthly pipeline")
    args = ap.parse_args()
    try:
        sys.exit({
            "check-keys": cmd_check_keys, "check-llm": cmd_check_llm, "check-publish": cmd_check_publish,
            "publish": cmd_publish, "verify": cmd_verify, "status": cmd_status, "signup": cmd_signup,
            "onboard": cmd_onboard, "monthly": cmd_monthly, "oauth": cmd_oauth, "selftest": cmd_selftest,
        }[args.cmd](args))
    except PackError as e:
        sys.exit(f"client pack: {e}")


if __name__ == "__main__":
    main()
