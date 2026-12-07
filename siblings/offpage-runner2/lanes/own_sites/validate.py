"""Checks a draft must pass before it can be published. Pure functions, no network.

Every check returns a short failure message; an empty list means the draft passes.
"""
from __future__ import annotations

import re

WORDS_MIN, WORDS_MAX = 440, 580          # target is about 500
SIMILARITY_MAX = 0.10                    # share of identical 5-word runs allowed between two posts
BANNED = [
    "in today's fast-paced", "in today's digital", "ever-evolving", "ever-changing", "delve", "tapestry", "game-changer",
    "game-changing", "cutting-edge", "world-class", "best-in-class", "revolutionary", "groundbreaking", "unlock the",
    "in conclusion", "it's important to note", "at the end of the day", "navigate the", "landscape of", "synergy",
    "seamless", "supercharge", "unleash", "the fastest 4g network in afghanistan", "number one", "#1",
]
CLAIM_VERBS = ("we tested", "we measured", "we surveyed", "our study", "our survey", "our data shows", "we analysed",
               "we analyzed", "our research found", "we found that")


def body_words(md: str) -> int:
    text = re.sub(r"```.*?```", " ", md, flags=re.S)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)      # keep link text, drop the URL
    text = re.sub(r"[#>*_`|\-]{1,}", " ", text)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,%$]*", text))


def links(md: str) -> list[tuple[str, str]]:
    return re.findall(r"\[([^\]]*)\]\((https?://[^)\s]+)\)", md)


def numbers(text: str) -> set[str]:
    return {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*\.?\d*", text)}


def shingles(md: str, n: int = 5) -> set[tuple[str, ...]]:
    w = re.findall(r"[a-z0-9']+", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md.lower()))
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def similarity(a: str, b: str) -> float:
    sa, sb = shingles(a), shingles(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / min(len(sa), len(sb))


def first_words(md: str, n: int = 7) -> str:
    return " ".join(re.findall(r"[a-z0-9']+", md.lower())[:n])


def check(draft: dict, *, target_url: str, anchor: str, allowed_text: str, others: list[dict],
          avoid_words: list[str]) -> list[str]:
    """draft: {title, description, markdown, tags}. others: earlier drafts {key, title, markdown}."""
    bad: list[str] = []
    md = draft.get("markdown", "")
    title = draft.get("title", "")
    n = body_words(md)
    if not WORDS_MIN <= n <= WORDS_MAX:
        bad.append(f"length is {n} words; must be {WORDS_MIN}-{WORDS_MAX} (aim for about 500)")
    if not 20 <= len(title) <= 95:
        bad.append(f"title is {len(title)} characters; keep it between 20 and 95")
    if not 60 <= len(draft.get("description", "")) <= 160:
        bad.append("description must be 60-160 characters")
    if not 3 <= len(draft.get("tags", [])) <= 6:
        bad.append("give 3 to 6 tags")
    ls = links(md)
    to_target = [l for l in ls if l[1].rstrip("/") == target_url.rstrip("/")]
    if len(to_target) != 1:
        bad.append(f"must contain exactly one link to {target_url}; found {len(to_target)}")
    elif to_target[0][0] != anchor:
        bad.append(f"the link text must be exactly '{anchor}', found '{to_target[0][0]}'")
    if len(ls) != len(to_target):
        bad.append("no other links are allowed")
    if re.search(r"https?://|www\.", re.sub(r"\[[^\]]*\]\([^)]*\)", "", md)):
        bad.append("no bare URLs in the text")
    low = md.lower() + " " + title.lower()
    for b in BANNED + [w.lower() for w in avoid_words]:
        if b in low:
            bad.append(f"banned phrase: '{b}'")
    for v in CLAIM_VERBS:
        if v in low:
            bad.append(f"do not claim the site tested or measured anything ('{v}')")
    allowed_nums = numbers(allowed_text)
    prose = re.sub(r"^\s*\d+[.)]\s", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md), flags=re.M)   # list numbering is not a figure
    for num in sorted(numbers(prose)):
        try:
            small = float(num) <= 5
        except ValueError:
            small = False
        if num not in allowed_nums and not small:
            bad.append(f"number '{num}' is not in the approved facts")
    h2 = re.findall(r"^##\s+\S", md, flags=re.M)
    if not 2 <= len(h2) <= 6:
        bad.append(f"use 2 to 6 '##' section headings; found {len(h2)}")
    for o in others:
        s = similarity(md, o["markdown"])
        if s > SIMILARITY_MAX:
            bad.append(f"too similar to '{o['key']}' ({s:.0%} identical 5-word runs; limit {SIMILARITY_MAX:.0%})")
        if first_words(md) == first_words(o["markdown"]):
            bad.append(f"opens the same way as '{o['key']}'")
        if title.strip().lower() == o["title"].strip().lower():
            bad.append(f"same title as '{o['key']}'")
    return bad
