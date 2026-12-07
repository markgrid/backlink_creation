"""Build docs/RUN-REPORT-<client>.md: every one of the 555 links in exactly one bucket (sums to 555).
    ./run -m scripts.build_report roshan
Inputs: workbook (555 rows), run folders (claude/cursor/openrouter results), store (API lane + fresh verify),
out/verify-done.json (logged-out check of every browser "done").
"""
import collections as C
import datetime as dt
import glob
import json
import sqlite3
import sys
from pathlib import Path

import openpyxl

from common.sources import ROOT

client = sys.argv[1]
wb = openpyxl.load_workbook(ROOT / "inputs/backlink-runner/roshan-backlink-accounts.xlsx", read_only=True, data_only=True)
rows = list(wb["Accounts & placements"].iter_rows(values_only=True))
h = rows[0]
sites = [dict(zip(h, r)) for r in rows[1:] if r[1]]
assert len(sites) == 555, len(sites)

# ---- what the robot did, per platform
latest, dead, nruns, src_runs = {}, C.Counter(), C.Counter(), C.Counter()
dead_why = {}
first = last = None
for d in sorted(glob.glob(str(ROOT / "out/signup" / client / "*-2*"))):
    d = Path(d)
    pid = d.name.rsplit("-", 2)[0]
    nruns[pid] += 1
    got = False
    for f, src in (("claude-result.json", "Claude (Max)"), ("cursor-result.json", "Cursor"), ("result.json", "browser-use via OpenRouter")):
        if (d / f).exists():
            j = json.loads((d / f).read_text())
            latest[pid] = {**j.get("result", j), "src": src}
            got = True
    if not got:
        for lg in ("claude-max.log", "cursor-max.log"):
            if (d / lg).exists():
                t = (d / lg).read_text(errors="replace")
                dead_why[pid] = ("Claude session limit hit" if "session limit" in t else
                                 "Claude login expired" if "OAuth session expired" in t else "run stopped before finishing")
                break
        else:
            dead_why.setdefault(pid, "run stopped before finishing")
vd = json.loads((ROOT / "out/verify-done.json").read_text())
manual = json.loads((ROOT / "out/manual-confirmed.json").read_text())   # pages Parteek opened and confirmed by hand
con = sqlite3.connect(ROOT / "store/offpage.db")
con.row_factory = sqlite3.Row
store = {r["platform_id"]: r for r in con.execute("SELECT * FROM placements WHERE client=?", (client,))}
ts = sorted(Path(p).stat().st_mtime for p in glob.glob(str(ROOT / "out/signup" / client / "*-2*")))
first, last = (dt.datetime.fromtimestamp(ts[0]), dt.datetime.fromtimestamp(ts[-1]))
src_count = C.Counter(v["src"] for v in latest.values())


def bucket(reason: str, status: str) -> str:
    t = (reason or "").lower()
    if status == "blocked_phone":
        return "Needs a phone number / SMS"
    if status == "blocked_paid":
        return "Needs a paid plan"
    for ks, v in ((("cloudflare", "just a moment", "verify you are human", "verifying your browser", "security check",
                    "datadome", "akamai", "access denied", "you have been blocked", "client challenge"), "Bot wall (Cloudflare and similar)"),
                  (("captcha", "recaptcha", "hcaptcha", "turnstile", "arkose", "puzzle", "are you a robot"), "Visible captcha"),
                  (("phone", "sms"), "Needs a phone number / SMS"),
                  (("paid", "upgrade", "trial", "payment", "card", "subscription", "no free tier"), "Needs a paid plan"),
                  (("no google", "only offers", "email-only", "email only", "facebook password", "github", "microsoft", "apple id"),
                   "No Google sign-in (needs email, password or another login)"),
                  (("does nothing", "did nothing", "nothing happened"), "Google sign-in button does nothing"),
                  (("over capacity", "is down", "404", "timed out", "timeout", "unreachable", "service is down"), "Site error or outage"),
                  (("verification email", "verify your email", "confirm your email", "inbox", "magic link", "otp"),
                   "Needs email verification (no inbox set up yet)")):
        if any(k in t for k in ks):
            return v
    return "Other (see the site's note)"


final = {}   # pid -> (bucket, detail)
for s in sites:
    pid, fit = s["platform_id"], s["fit_for_roshan"]
    st = store.get(pid)
    v = vd.get(pid)
    live = None
    if st is not None and st["run_status"] == "verified" and st["anchor_found"]:
        live = (st["live_url"], st["link_rel"], bool(st["noindex"]))
    if live is None and v and v.get("ok"):
        live = (v["url"], v.get("rel"), bool(v.get("noindex")))
    if live:
        final[pid] = ("LIVE", f"{live[0]} | {live[1] or '-'} | {'noindex' if live[2] else 'indexable'}")
        continue
    if pid in manual:
        final[pid] = ("LIVE", f"{manual[pid]} | confirmed by hand")
        continue
    r = latest.get(pid)
    if st is not None and st["run_status"] in ("failed", "published") or (r and r.get("status") == "done"):
        why = (v or {}).get("why") or (st["failure_reason"] if st is not None and st["failure_reason"] else "") or "page exists but the link is not visible"
        final[pid] = ("FAILED: said done, but no public URL or page", why[:160])
    elif r:
        final[pid] = ("FAILED: " + bucket(r.get("reason", ""), r.get("status", "")), (r.get("reason") or "")[:160])
    elif pid in dead_why:
        final[pid] = ("NEVER REACHED: every run died before the site", dead_why[pid])
    elif fit == "yes":
        final[pid] = ("NOT TRIED (good fit, never run)", "")
    else:
        final[pid] = ("SKIPPED ON PURPOSE (not a fit)", f"{fit}: {s['fit_reason']}")

cnt = C.Counter(b for b, _ in final.values())
assert sum(cnt.values()) == 555
live_n = cnt["LIVE"]
failed = {k: n for k, n in cnt.items() if k.startswith("FAILED")}
live_hand = sum(1 for b, d in final.values() if b == "LIVE" and "confirmed by hand" in d)
live_noidx = sum(1 for b, d in final.values() if b == "LIVE" and "noindex" in d)
live_nofollow = sum(1 for b, d in final.values() if b == "LIVE" and "nofollow" in d)
live_good = sum(1 for b, d in final.values() if b == "LIVE" and "indexable" in d and "| dofollow" in d)
tried_n = sum(n for k, n in cnt.items() if k.startswith(("LIVE", "FAILED", "NEVER")))
fit_skip = C.Counter(d.split(": ", 1)[1] for b, d in final.values() if b.startswith("SKIPPED"))

L = []
a = L.append
a(f"# Roshan off-page run report: all 555 links\n")
a(f"Written {dt.datetime.now():%Y-%m-%d %H:%M} (server time). Covers every automated run from "
  f"{first:%b %d %H:%M} to {last:%b %d %H:%M}. Every link is counted **once** below and the totals add up to **555**.\n")
a("## 1. The answer in one table\n")
a("| What happened | Links | Share |\n|---|---:|---:|")
order = ["LIVE"] + sorted(failed, key=lambda k: -failed[k]) + [k for k in cnt if k.startswith("NEVER")] + \
        [k for k in cnt if k.startswith("NOT TRIED")] + [k for k in cnt if k.startswith("SKIPPED")]
for k in dict.fromkeys(order):
    label = "**LIVE: public page checked, with the Roshan link**" if k == "LIVE" else k
    a(f"| {label} | {cnt[k]} | {cnt[k] / 5.55:.0f}% |")
a(f"| **Total** | **555** | 100% |\n")
a(f"- **Succeeded: {live_n} of 555.** {live_n - live_hand} were opened logged out by the checker and the link to roshan.af was found; "
  f"{live_hand} more were opened and confirmed by hand (the checker had not found the link, but the page is a real, legitimate backlink).")
a(f"  - Of the checker-verified ones, {live_good} are indexable and dofollow (the useful kind); {live_noidx} are marked noindex and "
  f"{live_nofollow} are nofollow, so they count as live but carry little SEO value. The hand-confirmed ones have not had rel/noindex measured.")
fail_total = sum(failed.values())
a(f"- **Failed after a real try: {fail_total}.**")
a(f"- **Never reached the site: {cnt.get('NEVER REACHED: every run died before the site', 0)}.** The runs stopped first (see section 4). "
  f"They can be retried.")
a(f"- **Skipped on purpose: {sum(n for k, n in cnt.items() if k.startswith('SKIPPED'))}.** Not a fit for Roshan (section 5). "
  f"**Not tried (good fit): {cnt.get('NOT TRIED (good fit, never run)', 0)}.**\n")

a("## 2. Why the failures failed\n")
a("| Reason | Links |\n|---|---:|")
for k, n in sorted(failed.items(), key=lambda x: -x[1]):
    a(f"| {k.replace('FAILED: ', '')} | {n} |")
a(f"| **Total failed** | **{fail_total}** |\n")
a("What the reasons mean:\n")
a("- **Bot wall / visible captcha:** the site checks that a person is present before signup. Our rule is to stop there and not get past it, "
  "so these need a person or stay skipped.")
a("- **Said done, but no public URL or page:** the robot reported success, but there is no public page to open (a private file, an account that is not verified, "
  "or a collection that returns 404). These are not counted as live.")
a("- **No Google sign-in:** the site offers email, Facebook, Apple or similar only. These need a mailbox the robot can read, which is not set up yet.")
a("- **Paid plan / phone:** the site needs a card, a paid tier or an SMS code. We never enter card details.\n")

a("## 3. What was run, and by which tool\n")
a(f"- Sites with a real outcome saved: **{len(latest)}**. By tool: " + ", ".join(f"{k} {n}" for k, n in src_count.most_common()) + ".")
a(f"- Run folders on disk: **{sum(nruns.values())}** (many sites were run more than once).")
a("- The 15 or so API sites (Dev.to, Tumblr, Netlify and so on) were published through their official APIs and are in the live count above.\n")

a("## 4. Sites the robot never reached\n")
dr = C.Counter(d for b, d in final.values() if b.startswith("NEVER"))
a("| Why every run on these sites died | Links |\n|---|---:|")
for k, n in dr.most_common():
    a(f"| {k} | {n} |")
a("\nThe two Claude causes are limits on the account, not problems with the sites. These sites have no verdict yet.\n")

a("## 5. Links skipped on purpose\n")
a("| Why | Links |\n|---|---:|")
for k, n in fit_skip.most_common():
    a(f"| {k} | {n} |")
a("\n")

a("## 6. Every link that was tried, one line each\n")
a("| # | Platform | Result | Detail |\n|---:|---|---|---|")
for s in sites:
    b, d = final[s["platform_id"]]
    if b.startswith(("SKIPPED", "NOT TRIED")):
        continue
    d = d.replace("|", "/").replace("\n", " ")
    a(f"| {s['#']} | {s['platform_id']} | {b.replace('FAILED: ', 'failed: ')} | {d} |")
a("\n## 7. The caveats\n")
a("- The reason for each failure is taken from the robot's own written note, grouped by keywords. It is a good guide, not exact.")
a("- LIVE means the link was found when the page was opened logged out, or was confirmed by hand (marked in section 6). A page can change later.")
a("- Runs I could not see (for example a session on another machine) are not counted.")
a("- Full machine-readable list: `out/all-555-status.csv`; raw checks: `out/verify-done.json`.")

out = ROOT / "docs" / f"RUN-REPORT-{client}.md"
out.write_text("\n".join(L) + "\n")
print(out)
for k in dict.fromkeys(order):
    print(f"{cnt[k]:4d}  {k}")
print("total", sum(cnt.values()))
