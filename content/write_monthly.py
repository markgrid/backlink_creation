"""Write one month of articles with OpenRouter, from the client pack only.

A draft that fails `article_check` is sent back with the reasons, up to MAX_TRIES times.
Nothing here publishes, and nothing here sets `approved`.
"""
from __future__ import annotations

import json
import re

import requests

from common import llm
from common.env import need
from content.article_check import check
from content.monthly import Piece, allowed_anchors, allowed_text, fact_lines

MAX_TRIES = 3
GENERIC_TAGS = ["coverage", "network", "services", "ownership", "customer care", "investment"]


def tag_pool(pack: dict) -> list[str]:
    """Tags the model may use. Taken from the pack, plus a few plain words. No superlatives."""
    raw = [str(t).strip() for t in (pack["brand"].get("tags") or [])]
    out: list[str] = []
    for tag in raw + GENERIC_TAGS:
        if tag and tag not in out and "fastest" not in tag.lower():
            out.append(tag)
    return out[:10]


class WriterError(RuntimeError):
    pass


def _where(link_at: str) -> str:
    return {"early": "in the first third", "middle": "in the middle third", "end": "in the last third"}[link_at]


def prompt(pack: dict, piece: Piece) -> tuple[str, str]:
    brand = pack["brand"]
    facts = "\n".join(f"- {line}" for line in fact_lines(pack, piece.facts))
    background = (
        f"- {brand['name']} is based in {brand.get('city', '')}, {brand.get('country', '')}; "
        f"legal name {brand.get('legal_name', '')}; founded {brand.get('founded', '')}. "
        f"Sole shareholder, as the company states it: {brand.get('owner', '')}."
    )
    system = (
        f"You write a useful article for a general reader. You are an editor, not an advertiser. "
        "You write plain, specific English. You never invent facts, numbers, awards or quotes."
    )
    user = f"""Write ONE article of about 500 words (between 450 and 540 words).

ANGLE: {piece.angle}
FORMAT: {piece.fmt}
VOICE: {piece.voice}
OPENING: {piece.opener}
TITLE STYLE: {piece.title_style}

The article uses {brand['name']} as a worked example. Attribute every figure ("{brand['name']} says", "the company reports"). Do not call any network the fastest. Do not write the word TODO.

FACTS YOU MAY USE (only these, and only where they help this angle; no other number, date, award, price, speed or quote):
{facts}
{background}

THE LINK: include exactly one Markdown link, written as [{piece.anchor}]({brand['target_url']}), placed {_where(piece.link_at)} of the article inside a natural sentence. The link text must be exactly "{piece.anchor}". No other links and no bare URLs.

STYLE:
- Use 3 to 5 sections with "## " headings. Do not put a "# " title in the body.
- Do not say that you or anyone tested, surveyed or measured anything.
- Words to work in where they fit: {", ".join(piece.use_words)}.
- Words and phrases to avoid: {", ".join(piece.avoid_words)}, "in today's", "delve", "landscape", "game-changer", "in conclusion".
- Tags must be chosen only from: {", ".join(tag_pool(pack))}. Use 3 to 5 of them.
- Vary sentence length. Do not copy sentences from these instructions.

Return ONLY JSON:
{{"title": "...", "tags": ["3 to 5 tags from the list"], "markdown": "the body in Markdown"}}"""
    return system, user


def _call(system: str, user: str, temperature: float) -> tuple[dict, float | None]:
    (key,) = need("OPENROUTER_API_KEY")
    body = {
        "model": llm.model("content"),
        "temperature": temperature,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "response_format": {"type": "json_object"},
    }
    r = requests.post(
        f"{llm.BASE_URL}/chat/completions",
        json=body,
        timeout=240,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "X-Title": "offpage-runner monthly"},
    )
    if r.status_code >= 400:
        raise WriterError(f"OpenRouter HTTP {r.status_code}: {r.text[:200]}")
    data = r.json()
    if "error" in data:
        raise WriterError(f"OpenRouter error: {str(data['error'])[:200]}")
    text = data["choices"][0]["message"].get("content") or ""
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        raise WriterError(f"model did not return valid JSON: {exc}") from exc
    return parsed, (data.get("usage") or {}).get("cost")


def write_piece(pack: dict, piece: Piece, others: list[dict], call=_call) -> dict:
    """Returns {draft, tries, cost_usd, problems}. `problems` is empty when the draft passed."""
    system, user = prompt(pack, piece)
    anchors = allowed_anchors(pack)
    allowed = allowed_text(pack)
    cost, problems, draft = 0.0, [], {}
    for attempt in range(1, MAX_TRIES + 1):
        msg = user if not problems else (
            user + "\n\nYour previous draft was rejected. Fix every reason and write it again from scratch:\n"
            + "\n".join(f"- {p}" for p in problems)
        )
        try:
            draft, spent = call(system, msg, piece.temperature)
        except WriterError as exc:
            problems = [str(exc)]
            continue
        cost += spent or 0.0
        pool = tag_pool(pack)
        by_lower = {t.lower(): t for t in pool}
        kept: list[str] = []
        for tag in draft.get("tags") or []:
            text = str(tag).strip()
            low = text.lower()
            if not text or "fastest" in low or any(phrase in low for phrase in ("todo", "game-changer", "delve")):
                continue
            canon = by_lower.get(low, text if 2 <= len(text) <= 40 else "")
            if canon and canon not in kept:
                kept.append(canon)
        for extra in pool:
            if len(kept) >= 3:
                break
            if extra not in kept:
                kept.append(extra)
        draft["tags"] = kept[:6]
        draft["markdown"] = str(draft.get("markdown") or "")
        draft["title"] = str(draft.get("title") or "")
        problems = check(
            draft, target_url=pack["brand"]["target_url"], anchor=piece.anchor,
            allowed_anchors=anchors, allowed_text=allowed, others=others, avoid_words=piece.avoid_words,
        )
        if not problems:
            return {"draft": draft, "tries": attempt, "cost_usd": round(cost, 4), "problems": []}
    return {"draft": draft, "tries": MAX_TRIES, "cost_usd": round(cost, 4), "problems": problems}
