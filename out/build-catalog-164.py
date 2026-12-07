#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

import yaml
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]


def cap_from(btype: str, category: str) -> str:
    cl = f"{btype} {category}".lower()
    if any(k in cl for k in ("blog", "article", "publish", "post", "writing")):
        return "can_post_article"
    if any(k in cl for k in ("host", "site", "builder", "page")):
        return "can_build_page"
    if any(k in cl for k in ("document", "slide", "pdf")):
        return "document_upload"
    if any(k in cl for k in ("bookmark", "board")):
        return "bookmark_link"
    if any(k in cl for k in ("director", "list", "local", "yellow", "b2b", "trade")):
        return "listing_form"
    if any(k in cl for k in ("image", "media", "photo", "video", "music", "audio", "podcast")):
        return "media_upload"
    return "profile_link_only"


def main() -> None:
    never = [
        ln.strip()
        for ln in (ROOT / "out/pause/never-touched.txt").read_text().splitlines()
        if ln.strip()
    ]
    never_set = set(never)
    known = yaml.safe_load((ROOT / "catalog/known-164-urls.yaml").read_text()) or {}

    wb = load_workbook(
        ROOT / "inputs/backlink-runner/roshan-backlink-accounts.xlsx",
        read_only=True,
        data_only=True,
    )
    ws = wb["Accounts & placements"]
    rows = ws.iter_rows(values_only=True)
    headers = [str(h).strip() if h else "" for h in next(rows)]
    idx = {h: i for i, h in enumerate(headers)}

    entries: dict = {}
    missing = []
    for row in rows:
        if not row or not row[idx["platform_id"]]:
            continue
        pid = str(row[idx["platform_id"]]).strip()
        if pid not in never_set:
            continue
        name = str(row[idx["Platform"]] or pid).strip()
        btype = str(row[idx["Backlink type"]] or "").strip()
        category = str(row[idx["Category"]] or "").strip()
        if pid not in known:
            missing.append(pid)
            continue
        k = known[pid]
        entries[pid] = {
            "home": k["home"],
            "signup": k.get("signup") or k["home"],
            "capability": cap_from(btype, category),
            "backlink_type": btype,
            "label": name,
        }

    cat_path = ROOT / "catalog" / "platforms-164.yaml"
    cat_path.write_text(
        "# Never-touched 164 — URLs from catalog/known-164-urls.yaml\n"
        + yaml.safe_dump(entries, sort_keys=False, allow_unicode=True)
    )
    queue = [p for p in never if p in entries]
    (ROOT / "out/queue-claude-164.txt").write_text("\n".join(queue) + "\n")
    (ROOT / "out/queue-claude-164-missing-url.txt").write_text(
        "\n".join(missing) + ("\n" if missing else "")
    )
    meta = {"queued": len(queue), "missing_url_map": len(missing), "catalog": str(cat_path)}
    (ROOT / "out/queue-claude-164-meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta, indent=2))
    if missing:
        print("MISSING", missing)


if __name__ == "__main__":
    main()
