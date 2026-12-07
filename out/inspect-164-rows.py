from openpyxl import load_workbook
from pathlib import Path

never = list(Path("out/pause/never-touched.txt").read_text().split())[:10]
wb = load_workbook(
    "inputs/backlink-runner/roshan-backlink-accounts.xlsx", read_only=True, data_only=True
)
ws = wb["Accounts & placements"]
rows = ws.iter_rows(values_only=True)
headers = [str(h).strip() if h else "" for h in next(rows)]
idx = {h: i for i, h in enumerate(headers)}
want = set(never)
for row in rows:
    if not row or str(row[idx["platform_id"]]).strip() not in want:
        continue
    pid = str(row[idx["platform_id"]]).strip()
    print("====", pid)
    for h in ("Platform", "Category", "Backlink type", "signup_url", "profile_url", "dashboard_url", "notes", "manual_steps_required", "lane"):
        v = row[idx[h]] if h in idx else None
        print(f"  {h}: {v!r}")
