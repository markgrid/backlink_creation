"""Read-only access to the inputs that live in backlink-runner/ (workbook, API tracker) and our catalog."""
from __future__ import annotations

import csv
import os
from pathlib import Path

import openpyxl
import yaml

ROOT = Path(__file__).resolve().parent.parent
# Inputs are bundled in inputs/backlink-runner/ (copied 2026-11-16 for the handoff). Override with BACKLINK_DIR.
_BUNDLED = ROOT / "inputs" / "backlink-runner"
BACKLINK_DIR = Path(os.environ.get("BACKLINK_DIR", _BUNDLED if _BUNDLED.exists() else ROOT.parent / "backlink-runner"))
WORKBOOK = BACKLINK_DIR / "roshan-backlink-accounts.xlsx"
API_TRACKER = BACKLINK_DIR / "api-lane-38-tracker.csv"
CATALOG = ROOT / "catalog" / "platforms.yaml"


def workbook_rows(include_skipped: bool = False) -> list[dict]:
    """Rows of the 'Accounts & placements' sheet as dicts. Opened read-only; never written."""
    wb = openpyxl.load_workbook(WORKBOOK, read_only=True)
    try:
        ws = wb["Accounts & placements"]
        it = ws.iter_rows(values_only=True)
        header = [str(h) for h in next(it)]
        rows = [dict(zip(header, r)) for r in it if r and r[0] is not None]
    finally:
        wb.close()
    if not include_skipped:
        rows = [r for r in rows if r.get("lane") != "skip"]
    return rows


def api_ready_platforms() -> set[str]:
    """Platform names whose API credentials are ready per api-lane-38-tracker.csv."""
    if not API_TRACKER.exists():
        return set()
    with API_TRACKER.open(newline="") as f:
        return {r["platform"] for r in csv.DictReader(f) if r.get("credential_status") == "ready"}


def catalog() -> dict[str, dict]:
    with CATALOG.open() as f:
        return yaml.safe_load(f) or {}
