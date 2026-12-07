"""Logged-out check of every platform whose newest browser result says done (read-only, no AI, no cost).
    ./run -m scripts.verify_done roshan   -> out/verify-done.json
"""
import glob, json, sys
from pathlib import Path
from common.sources import ROOT
from content.build import load_pack
from verify.check import check

client = sys.argv[1]
pack = load_pack(client); target = pack["brand"]["target_url"]
latest = {}
for d in sorted(glob.glob(str(ROOT / "out/signup" / client / "*-2*"))):
    d = Path(d); pid = d.name.rsplit("-", 2)[0]
    for f in ("claude-result.json", "cursor-result.json", "result.json"):
        if (d / f).exists():
            j = json.loads((d / f).read_text()); r = j.get("result", j)
            latest[pid] = r
out = {}
for pid, r in sorted(latest.items()):
    if r.get("status") != "done":
        continue
    url = r.get("profile_url") or ""
    if not url.startswith("http"):
        out[pid] = {"url": url, "ok": False, "why": "robot said done but gave no public URL"}; continue
    try:
        c = check(url, target, client, pid)
        out[pid] = {"url": url, "ok": c.anchor_found, "rel": c.link_rel, "noindex": c.noindex, "http": c.http_status, "why": c.note}
    except Exception as e:
        out[pid] = {"url": url, "ok": False, "why": f"check error: {str(e)[:100]}"}
    print(pid, out[pid]["ok"], out[pid].get("rel"), flush=True)
(ROOT / "out/verify-done.json").write_text(json.dumps(out, indent=1))
print("done", len(out))
