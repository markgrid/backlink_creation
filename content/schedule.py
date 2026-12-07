"""Monthly pace: 3 items per platform, on different days, one new item per platform per day."""
from __future__ import annotations

import calendar
import re
from datetime import date

# Days of the month for articles a, b and c. Spread out; never the same day.
SLOT_DAYS = {"a": 4, "b": 14, "c": 24}
LETTERS = ("a", "b", "c")
LIVE_STATUSES = ("drafted", "published", "verified")


class PaceError(RuntimeError):
    pass


def month_of(content_key: str) -> str | None:
    m = re.fullmatch(r"(\d{4}-\d{2})-([abc])", content_key or "")
    return m.group(1) if m else None


def article_keys(month: str) -> list[str]:
    return [f"{month}-{letter}" for letter in LETTERS]


def slot_date(content_key: str) -> date | None:
    m = re.fullmatch(r"(\d{4})-(\d{2})-([abc])", content_key or "")
    if not m:
        return None
    year, month, letter = int(m.group(1)), int(m.group(2)), m.group(3)
    last = calendar.monthrange(year, month)[1]
    return date(year, month, min(SLOT_DAYS[letter], last))


def next_key(month: str, today: date, done: set[str]) -> str | None:
    """Earliest article for `month` whose day has arrived and which is not in `done`.

    At most one key. A later key waits even if several days have passed, so a catch-up
    does not publish the whole month in one run.
    """
    year_s, month_s = month.split("-")
    if (today.year, today.month) < (int(year_s), int(month_s)):
        return None
    for key in article_keys(month):
        if key in done:
            continue
        slot = slot_date(key)
        if slot and today >= slot:
            return key
    return None


def pace_reason(rows: list[dict], platform_id: str, content_key: str, today: date) -> str | None:
    """Why this monthly item must not be published now, or None if it may.

    `rows` are placement dicts for one client (platform_id, content_key, run_status, created_at).
    """
    month = month_of(content_key)
    if month is None:
        return None
    same = [
        r for r in rows
        if r.get("platform_id") == platform_id
        and month_of(r.get("content_key") or "") == month
        and r.get("run_status") in LIVE_STATUSES
    ]
    if any(r.get("content_key") == content_key for r in same):
        return None
    if len(same) >= 3:
        return f"{platform_id}: already has 3 items in {month}"
    today_s = today.isoformat()
    if any((r.get("created_at") or "")[:10] == today_s for r in same):
        return f"{platform_id}: a {month} item was already added today; the next one waits until tomorrow"
    return None
