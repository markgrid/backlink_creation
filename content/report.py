"""Monthly report: one Markdown file a person can read without opening the database."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path


def render_report(client: str, month: str, rows: list[dict], *, notes: list[str] | None = None) -> str:
    """`rows` are placement dicts: platform_id, content_key, url, live_url, link_rel, noindex, run_status, failure_reason."""
    lines = [f"# {client} monthly report {month}", ""]
    if notes:
        lines.append("## Notes")
        for note in notes:
            lines.append(f"- {note}")
        lines.append("")
    by_platform: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        key = row.get("content_key") or ""
        if key.startswith(month + "-"):
            by_platform[row.get("platform_id") or "?"].append(row)
    if not by_platform:
        lines.append("No placements recorded for this month yet.")
        lines.append("")
    verified = 0
    websites: set[str] = set()
    for platform in sorted(by_platform):
        lines.append(f"## {platform}")
        lines.append("")
        lines.append("| Article | URL | rel | noindex | Verified | Failure |")
        lines.append("|---|---|---|---|---|---|")
        for row in by_platform[platform]:
            url = row.get("live_url") or row.get("url") or ""
            rel = row.get("link_rel") or "-"
            noindex = row.get("noindex")
            noindex_s = "-" if noindex is None else ("yes" if noindex else "no")
            ok = row.get("run_status") == "verified"
            verified += int(ok)
            if url and ok:
                websites.add(platform)
            fail = (row.get("failure_reason") or "").replace("|", "/")
            lines.append(
                f"| {row.get('content_key')} | {url or '-'} | {rel} | {noindex_s} | "
                f"{'yes' if ok else 'no'} | {fail or '-'} |"
            )
        lines.append("")
    lines.append("## Totals")
    lines.append("")
    lines.append(f"- New links verified this month: {verified}")
    lines.append(f"- New linking websites (a platform with at least one verified link): {len(websites)}")
    lines.append("")
    return "\n".join(lines)


def write_report(path: Path, client: str, month: str, rows: list[dict], *, notes: list[str] | None = None) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_report(client, month, rows, notes=notes))
    return path
