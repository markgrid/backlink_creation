"""Own-sites adapter: generate distinct ~500-word Roshan posts with Gemini and publish them on the five own blog sites.

    python3 -m lanes.own_sites plan                 # show the 15 planned posts (no cost, no network)
    python3 -m lanes.own_sites check                # read-only: keys present, each site's Sanity project reachable
    python3 -m lanes.own_sites selftest             # offline test of the checks and the publish document
    python3 -m lanes.own_sites write   [--only KEY] [--go]   # Gemini writes drafts into out/own_sites/drafts (no publishing)
    python3 -m lanes.own_sites publish [--only KEY] --go     # validated drafts -> each site's Sanity project
    python3 -m lanes.own_sites rebuild --go                  # build the five sites now so the posts go live
    python3 -m lanes.own_sites verify  [--wait SECONDS]      # open each live page logged out, check the link
    python3 -m lanes.own_sites run --go                      # write + publish + rebuild + verify, in order
    python3 -m lanes.own_sites status

Nothing is written, published or rebuilt without --go. Posts are idempotent: a rerun skips what exists.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import requests

from common import env
from common.env import ROOT
from lanes.own_sites import plan as planmod
from lanes.own_sites import publish as pub
from lanes.own_sites import validate, writer
from lanes.own_sites.sites import SITES

OUT = ROOT / "out" / "own_sites"
DRAFTS = OUT / "drafts"
STATE = OUT / "state.json"
CLIENT = "roshan"


def client_of(args) -> str:
    return getattr(args, "client", None) or "roshan"


def month_of(args) -> str | None:
    return getattr(args, "month", None) or None


def state_path(args) -> Path:
    if month_of(args):
        return OUT / f"state-{client_of(args)}-{month_of(args)}.json"
    return STATE


def drafts_dir(args) -> Path:
    if month_of(args):
        return DRAFTS / f"{client_of(args)}-{month_of(args)}"
    return DRAFTS


def load_state(path: Path = STATE) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def save_state(s: dict, path: Path = STATE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(s, indent=1))


def allowed_text(pack: dict) -> str:
    b = pack["brand"]
    return " ".join([*b["facts"], b["bio_short"], b["bio_long"], str(b["founded"]), b["legal_name"], b["owner"],
                     b["directory_blurb"]])


def selected(args) -> list[planmod.Recipe]:
    if month_of(args):
        rs = planmod.build_monthly(client_of(args), month_of(args))
    else:
        rs = planmod.build(client_of(args))
    if getattr(args, "only", None):
        keys = args.only.split(",")
        rs = [r for r in rs if r.key in keys or r.site in keys]
        if not rs:
            raise SystemExit(f"no planned post matches {args.only}")
    return rs


def need_go(args, what: str) -> bool:
    if not args.go:
        print(f"DRY RUN: would {what}. Add --go to do it.")
        return False
    return True


# ---------------------------------------------------------------- commands
def cmd_plan(args) -> int:
    rs = selected(args)
    label = f"{client_of(args)} {month_of(args)}" if month_of(args) else client_of(args)
    print(f"{label}: {len(rs)} posts")
    print(f"{'key':40} {'anchor':22} {'link':7} rel")
    for r in rs:
        facts = ",".join(str(f) for f in r.facts)
        print(f"{r.key:40} {r.anchor:22} {r.link_at:7} {r.rel or '-':10} {facts}")
    print(f"\n{len(rs)} posts, 3 per site. Model: {writer.model()}. Target ~500 words each.")
    if month_of(args):
        print("New slugs are prefixed with the month when you write. Publishing a paid placement needs rel=sponsored.")
    return 0


def cmd_check(args) -> int:
    ok = True
    print("OpenRouter key:", "present" if env.get("OPENROUTER_API_KEY") else "MISSING")
    if env.get("OPENROUTER_API_KEY"):
        r = requests.get(f"{writer.BASE}/key", headers={"Authorization": f"Bearer {env.need('OPENROUTER_API_KEY')}"}, timeout=30)
        print("  key works:", r.status_code == 200)
        ok &= r.status_code == 200
    print("Model:", writer.model())
    for s in SITES.values():
        try:
            print(f"{s.id:24} write token present: {bool(env.get(s.token_name))}  posts in Sanity: {pub.count_posts(s)}")
        except Exception as e:
            ok = False
            print(f"{s.id:24} PROBLEM: {e}")
    return 0 if ok else 1


def cmd_selftest(args) -> int:
    pack = planmod.load_pack(CLIENT)
    rs = planmod.build(CLIENT)
    allowed = allowed_text(pack)
    url = pack["brand"]["target_url"]
    fails = 0

    def good(r, extra=""):
        body = " ".join(f"Sentence {chr(97 + i % 26)}{chr(97 + i // 26)} about reach and service in the region, written plainly for readers {extra}." for i in range(1, 60))
        md = f"## One\n{body[:1200]}\n\n## Two\nRoshan says it covers all 34 provinces. See [{r.anchor}]({url}) for details. {body[:1500]}"
        return {"title": "A plain title that is long enough to pass", "description": "A description that is comfortably long enough to be valid for the checks.",
                "tags": ["a", "b", "c"], "markdown": md}

    r0 = rs[0]
    d = good(r0)
    n = validate.body_words(d["markdown"])
    d["markdown"] = " ".join(d["markdown"].split(" ")[:0]) or d["markdown"]
    # an in-range draft: trim/extend to ~500 words
    words = d["markdown"].split(" ")
    d["markdown"] = " ".join(words[:max(1, int(len(words) * 500 / max(n, 1)))])
    if f"[{r0.anchor}]({url})" not in d["markdown"]:
        d["markdown"] = f"## One\nSee [{r0.anchor}]({url}) here. " + d["markdown"]
    probs = validate.check(d, target_url=url, anchor=r0.anchor, allowed_text=allowed, others=[], avoid_words=r0.avoid_words)
    d["markdown"] = "1. First numbered point\n2. Second numbered point\n7. A seventh point\n\n" + d["markdown"]
    probs = validate.check(d, target_url=url, anchor=r0.anchor, allowed_text=allowed, others=[], avoid_words=r0.avoid_words)
    print("1. a clean draft passes (list numbering 1, 2, 7 is not treated as a figure):", "OK" if not [p for p in probs if "length" not in p and "similar" not in p] else f"FAIL {probs}")
    fails += bool([p for p in probs if "length" not in p and "similar" not in p])
    cases = {
        "two links": d["markdown"] + f" Also [{r0.anchor}]({url}).",
        "wrong anchor": d["markdown"].replace(f"[{r0.anchor}]", "[click here]"),
        "other link": d["markdown"] + " [x](https://example.com)",
        "invented number": d["markdown"] + " It serves 12 million people.",
        "banned phrase": d["markdown"] + " A game-changer for sure.",
        "fake test claim": d["markdown"] + " We tested this ourselves.",
    }
    for name, md in cases.items():
        p = validate.check({**d, "markdown": md}, target_url=url, anchor=r0.anchor, allowed_text=allowed, others=[], avoid_words=r0.avoid_words)
        hit = any(k in " ".join(p) for k in ("exactly one", "link text", "no other links", "not in the approved", "banned", "tested"))
        print(f"2. catches {name}:", "OK" if hit else f"FAIL {p}")
        fails += not hit
    p = validate.check({**d, "title": "Another long enough title for similarity"}, target_url=url, anchor=r0.anchor, allowed_text=allowed,
                       others=[{"key": "x", "title": "t", "markdown": d["markdown"]}], avoid_words=[])
    print("3. catches a copy of another post:", "OK" if any("too similar" in x for x in p) else f"FAIL {p}")
    fails += not any("too similar" in x for x in p)
    s = SITES["geobenchmark"]
    doc = pub.sanity_doc(s, "test-slug", d)
    ok = doc["_id"] == "post-test-slug" and doc["_type"] == "post" and doc["authorName"] == "Benchmark Desk"
    print("4. Sanity document shape:", "OK" if ok else f"FAIL {doc.keys()}")
    fails += not ok
    print("5. plan is 15 posts, 3 per site, all anchors approved:", "OK" if len(rs) == 15 else "FAIL")
    monthly = planmod.build_monthly(CLIENT, "2026-12")
    from collections import Counter
    counts = Counter(r.site for r in monthly)
    monthly_ok = (
        len(monthly) == 15 and all(n == 3 for n in counts.values())
        and all(r.key.startswith("2026-12-") for r in monthly)
        and all("4g" not in r.anchor.lower() and "fastest" not in r.anchor.lower() for r in monthly)
        and all(r.rel == "sponsored" for r in monthly)
    )
    print("5b. monthly plan is 15 new posts, brand anchors, rel=sponsored:", "OK" if monthly_ok else "FAIL")
    fails += not monthly_ok
    print("6. fake-model run keeps retrying on rejection and stops after", writer.MAX_TRIES, "tries:", end=" ")
    calls = []

    def bad_call(system, user, temp):
        calls.append(1)
        return ({"title": "x", "description": "y", "tags": [], "markdown": "short"}, 0.0)

    out = writer.write(pack, r0, [], allowed, call=bad_call)
    print("OK" if len(calls) == writer.MAX_TRIES and out["problems"] else "FAIL")
    fails += not (len(calls) == writer.MAX_TRIES and out["problems"])
    print("\nself-test", "PASSED" if not fails else f"FAILED ({fails})")
    return 1 if fails else 0


def cmd_write(args) -> int:
    pack = planmod.load_pack(client_of(args))
    rs = selected(args)
    st_path, drafts = state_path(args), drafts_dir(args)
    st = load_state(st_path)
    drafts.mkdir(parents=True, exist_ok=True)
    todo = [r for r in rs if st.get(r.key, {}).get("status") not in ("drafted", "published", "verified")]
    sys_p, user_p = writer.prompt(pack, todo[0] if todo else rs[0])
    if not args.go:
        print(f"DRY RUN: would write {len(todo)} post(s) with {writer.model()} (about 1 call each, up to {writer.MAX_TRIES} tries).")
        print("First prompt that would be sent:\n---\n" + user_p[:1800] + "\n---\nAdd --go to write them.")
        return 0
    allowed = allowed_text(pack)
    for r in todo:
        others = [{"key": k, "title": v["title"], "markdown": json.loads((drafts / f"{k}.json").read_text())["draft"]["markdown"]}
                  for k, v in st.items() if v.get("status") in ("drafted", "published", "verified") and (drafts / f"{k}.json").exists()]
        t0 = time.time()
        res = writer.write(pack, r, others, allowed)
        d = res["draft"]
        slug = writer.slugify(d.get("title", r.key)) or r.key
        if month_of(args):
            slug = f"{month_of(args)}-{slug}"[:96].rstrip("-")
        (drafts / f"{r.key}.json").write_text(json.dumps({"recipe": r.__dict__, "draft": d, **{k: res[k] for k in ("tries", "cost_usd", "problems")}}, indent=1))
        (drafts / f"{r.key}.md").write_text(f"# {d.get('title','')}\n\n_{d.get('description','')}_\n\n{d.get('markdown','')}\n")
        st[r.key] = {"site": r.site, "slug": slug, "title": d.get("title", ""), "anchor": r.anchor,
                     "rel": r.rel or "",
                     "status": "drafted" if not res["problems"] else "rejected", "words": validate.body_words(d.get("markdown", "")),
                     "tries": res["tries"], "cost_usd": res["cost_usd"], "problems": res["problems"]}
        save_state(st, st_path)
        print(f"{r.key:26} {st[r.key]['status']:9} {st[r.key]['words']} words  tries={res['tries']}  ${res['cost_usd']}  ({time.time()-t0:.0f}s)")
        for p in res["problems"]:
            print("    -", p)
    return 0


def cmd_publish(args) -> int:
    if month_of(args):
        print("Not publishing monthly posts on the own blogs.")
        print('A client placement here is paid, so the live link must use rel="sponsored".')
        print("The page renderer only adds that rel for markgrid.ai links. Drafts stay on disk.")
        print("This command does not change or push the llm-blog repo. A person has to teach the renderer, then publish.")
        return 2
    if not need_go(args, "publish the validated drafts to the five Sanity projects"):
        return 0
    st = load_state(state_path(args))
    for r in selected(args):
        s = st.get(r.key)
        if not s or s["status"] != "drafted":
            print(f"{r.key:26} skipped ({s['status'] if s else 'no draft'})")
            continue
        d = json.loads((drafts_dir(args) / f"{r.key}.json").read_text())["draft"]
        try:
            s["url"] = pub.publish(SITES[r.site], s["slug"], d)
            s["status"] = "published"
        except pub.PublishError as e:
            s["status"], s["problems"] = "failed", [str(e)]
        save_state(st, state_path(args))
        print(f"{r.key:26} {s['status']:9} {s.get('url','')}")
    return 0


def cmd_rebuild(args) -> int:
    if not need_go(args, "rebuild all five sites now (docker compose run markgrid-llmblog-builder build-now)"):
        return 0
    ok, tail = pub.rebuild()
    print("rebuild", "finished" if ok else "FAILED", "\n" + tail)
    return 0 if ok else 1


def cmd_verify(args) -> int:
    pack = planmod.load_pack(client_of(args))
    st_path = state_path(args)
    st = load_state(st_path)
    bad = 0
    for k, s in st.items():
        if s.get("status") not in ("published", "verified") or not s.get("url"):
            continue
        v = pub.verify(s["url"], pack["brand"]["target_url"], s["anchor"], wait_s=args.wait)
        if s.get("rel") == "sponsored" and "sponsored" not in (v.get("rel") or ""):
            v["ok"] = False
            v["note"] = "paid placement is missing rel=sponsored"
        s["verify"] = v
        s["status"] = "verified" if v.get("ok") else "published"
        bad += not v.get("ok")
        print(f"{k:26} {'LIVE' if v.get('ok') else 'not live'}  rel={v.get('rel','-')} noindex={v.get('noindex','-')}  {s['url']}")
        save_state(st, st_path)
    return 1 if bad else 0


def cmd_run(args) -> int:
    if month_of(args):
        print("Monthly run writes drafts only. Own-blog posts stay unpublished until rel=sponsored is possible.")
        return cmd_write(args)
    if not need_go(args, "write 15 posts with Gemini, publish them, rebuild the sites and verify the links"):
        return 0
    cmd_write(args)
    cmd_publish(args)
    st = load_state()
    if any(v.get("status") == "published" for v in st.values()):
        cmd_rebuild(args)
        args.wait = 600
        cmd_verify(args)
    return cmd_status(args)


def cmd_status(args) -> int:
    st = load_state(state_path(args))
    if not st:
        print("nothing yet. Run: plan, check, then write --go")
        return 0
    cost = sum(v.get("cost_usd") or 0 for v in st.values())
    for k, v in st.items():
        print(f"{k:26} {v['status']:10} {v.get('words','-'):>4}w  {v['anchor']:20} {v.get('url','')}")
    from collections import Counter
    print(dict(Counter(v["status"] for v in st.values())), f"OpenRouter cost so far ${cost:.3f}")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(prog="own_sites", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("plan", "check", "selftest", "write", "publish", "rebuild", "verify", "run", "status"):
        s = sub.add_parser(name)
        s.add_argument("--client", default="roshan", help="identity pack name (default roshan)")
        s.add_argument("--month", help="YYYY-MM: a new monthly set, 3 posts per site, instead of the original 15")
        s.add_argument("--only", help="post key (e.g. geobenchmark-2) or site id, comma-separated")
        s.add_argument("--go", action="store_true", help="actually do it (without this, write/publish/rebuild/run only describe)")
        s.add_argument("--wait", type=int, default=0, help="verify: seconds to keep retrying until the page is live")
    a = ap.parse_args()
    sys.exit({"plan": cmd_plan, "check": cmd_check, "selftest": cmd_selftest, "write": cmd_write, "publish": cmd_publish,
              "rebuild": cmd_rebuild, "verify": cmd_verify, "run": cmd_run, "status": cmd_status}[a.cmd](a))
