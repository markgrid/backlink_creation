"""Plan three articles for one client and one month, using only the client pack.

Keys are permanent: `2026-12-a`, `2026-12-b`, `2026-12-c`. Each topic has its own angle.
Platform overrides are a different wording of that same topic, not a second campaign.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

import yaml

from content.build import IDENTITY_DIR, load_pack
from content.tier_a import MONTHLY_PLATFORMS

# Fact indexes into brand.facts. Topics use different subsets so the three articles do not repeat.
TOPICS = [
    {
        "letter": "a",
        "angle": "How to read a telecom operator's published coverage and subscriber figures without treating them as an independent audit",
        "fmt": "explainer in three sections, then a short list of what a reader can and cannot conclude",
        "voice": "plain, careful, neutral",
        "opener": "start with the question of what a coverage claim actually tells a reader",
        "facts": [0, 1],
        "title_style": "a statement title, no question mark, no superlative",
        "use_words": ["coverage", "published", "reader", "province"],
        "avoid_words": ["landscape", "game-changer", "unlock"],
    },
    {
        "letter": "b",
        "angle": "What ownership, long-term investment and outside recognition do and do not prove about a company",
        "fmt": "myth-versus-fact: three common beliefs, each answered in its own section",
        "voice": "measured and slightly sceptical",
        "opener": "start by stating a belief people often hold about awards and shareholders",
        "facts": [2, 4, 5, 6],
        "title_style": "a title that begins with 'Why'",
        "use_words": ["ownership", "investment", "recognition", "shareholder"],
        "avoid_words": ["leverage", "synergy", "seamless"],
    },
    {
        "letter": "c",
        "angle": "How to describe a telecom's public services and support setup so the description stays useful and sourced",
        "fmt": "numbered walk-through of five checks a reader can make on a company's own pages",
        "voice": "practical, direct, second person",
        "opener": "start with a question a customer might ask when a service fails",
        "facts": [3, 7],
        "title_style": "a title containing a number",
        "use_words": ["support", "service", "check", "call"],
        "avoid_words": ["cutting-edge", "robust", "world-class"],
    },
]

# Override shape per platform. The topic angle stays; the telling of it changes.
PLATFORM_STYLES = {
    "mataroa": {
        "fmt": "field notes in the first person plural, three short sections",
        "voice": "reflective and a little informal",
        "opener": "start with a small observation from planning a piece about a national market",
        "link_at": "middle",
    },
    "netlify": {
        "fmt": "guide with four headed sections and one concrete takeaway each",
        "voice": "instructional and calm",
        "opener": "start with the search a person types when they want the company's own numbers",
        "link_at": "end",
    },
    "gitlab-pages": {
        "fmt": "Q&A with four reader questions and short answers",
        "voice": "precise, with a dry tone",
        "opener": "start with a reader's question in quotation marks",
        "link_at": "middle",
    },
    "vercel": {
        "fmt": "checklist of six items, one sentence of explanation each, then a closing paragraph",
        "voice": "brisk and practical",
        "opener": "start with the single most common mistake when quoting a company page",
        "link_at": "early",
    },
    "tumblr": {
        "fmt": "three headed notes written to a general reader, conversational but not salesy",
        "voice": "friendly and observant",
        "opener": "start with what a person sees first when they look up the brand",
        "link_at": "end",
    },
    "cloudflare-pages": {
        "fmt": "argument essay with one counter-argument answered",
        "voice": "direct and fair",
        "opener": "start with a sentence a short summary might get wrong about the company",
        "link_at": "middle",
    },
    "blogger": {
        "fmt": "explainer with a worked example and three sections",
        "voice": "clear and teacherly",
        "opener": "start by defining the term the post is about, in plain words",
        "link_at": "early",
    },
    "wordpress-com": {
        "fmt": "short essay with a thesis in the first paragraph and three sections",
        "voice": "thoughtful and a bit formal",
        "opener": "start with the thesis in one sentence",
        "link_at": "end",
    },
}


@dataclass
class Piece:
    """One wording: the article body, or one platform's override."""
    key: str                 # overlap id, e.g. 2026-12-a or 2026-12-a/mataroa
    article_key: str
    platform_id: str | None  # None for the base body
    angle: str
    fmt: str
    voice: str
    opener: str
    facts: list[int]
    anchor: str
    link_at: str
    title_style: str
    use_words: list[str] = field(default_factory=list)
    avoid_words: list[str] = field(default_factory=list)
    temperature: float = 0.9


def allowed_anchors(pack: dict) -> list[str]:
    """Brand name, brand plus country, and the site host. Keyword anchors are left out."""
    brand = pack["brand"]
    name = str(brand.get("name") or "").strip()
    country = str(brand.get("country") or "").strip()
    host = (urlsplit(str(brand.get("target_url") or "")).hostname or "").removeprefix("www.")
    raw: list[str] = []
    if brand.get("anchor_text"):
        raw.append(str(brand["anchor_text"]))
    for item in brand.get("anchors") or []:
        raw.append(item["text"] if isinstance(item, dict) else str(item))
    if host:
        raw.append(host)
    if name and country:
        raw.append(f"{name} {country}")
    exact = {name.lower(), host.lower()}
    if name and country:
        exact.add(f"{name} {country}".lower())
    skip = ("fastest", "best", "number one", "#1", "4g")
    out: list[str] = []
    for text in raw:
        t = text.strip()
        low = t.lower()
        if not t or any(s in low for s in skip):
            continue
        if low in exact and t not in out:
            out.append(t)
    return out or ([name] if name else [])


def _fact_indexes(pack: dict, indexes: list[int], shift: int = 0) -> list[int]:
    facts = pack["brand"].get("facts") or []
    if not facts:
        return []
    return [(i + shift) % len(facts) for i in indexes]


def plan(pack: dict, month: str, platforms: list[str] | None = None) -> list[Piece]:
    """Three base articles plus one override piece per platform."""
    if not re.fullmatch(r"\d{4}-\d{2}", month or ""):
        raise ValueError(f"month must be YYYY-MM, got {month!r}")
    anchors = allowed_anchors(pack)
    if not anchors:
        raise ValueError("client pack has no brand or URL anchor")
    if not (pack["brand"].get("facts") or []):
        raise ValueError("client pack has no facts")
    use_platforms = [p for p in (platforms or MONTHLY_PLATFORMS) if p in PLATFORM_STYLES]
    pieces: list[Piece] = []
    for t_i, topic in enumerate(TOPICS):
        article_key = f"{month}-{topic['letter']}"
        anchor = anchors[t_i % len(anchors)]
        pieces.append(Piece(
            key=article_key, article_key=article_key, platform_id=None,
            angle=topic["angle"], fmt=topic["fmt"], voice=topic["voice"], opener=topic["opener"],
            facts=_fact_indexes(pack, topic["facts"]), anchor=anchor, link_at="middle",
            title_style=topic["title_style"], use_words=list(topic["use_words"]),
            avoid_words=list(topic["avoid_words"]), temperature=round(0.85 + 0.03 * t_i, 2),
        ))
        for p_i, pid in enumerate(use_platforms):
            style = PLATFORM_STYLES[pid]
            # Shift the fact window so the override is not a paraphrase of the same sentences.
            shift = 1 + (p_i + t_i) % max(1, len(pack["brand"]["facts"]) - 1)
            pieces.append(Piece(
                key=f"{article_key}/{pid}", article_key=article_key, platform_id=pid,
                angle=topic["angle"], fmt=style["fmt"], voice=style["voice"], opener=style["opener"],
                facts=_fact_indexes(pack, topic["facts"], shift),
                anchor=anchors[(t_i + p_i + 1) % len(anchors)],
                link_at=style["link_at"], title_style=topic["title_style"],
                use_words=list(topic["use_words"]), avoid_words=list(topic["avoid_words"]),
                temperature=round(0.88 + 0.02 * ((t_i + p_i) % 4), 2),
            ))
    return pieces


def fact_lines(pack: dict, indexes: list[int]) -> list[str]:
    facts = pack["brand"]["facts"]
    return [facts[i] for i in indexes if 0 <= i < len(facts)]


def allowed_text(pack: dict) -> str:
    brand = pack["brand"]
    parts = [
        *(brand.get("facts") or []),
        brand.get("bio_short") or "",
        brand.get("bio_long") or "",
        str(brand.get("founded") or ""),
        brand.get("legal_name") or "",
        brand.get("owner") or "",
        brand.get("name") or "",
        brand.get("city") or "",
        brand.get("country") or "",
    ]
    return " ".join(str(p) for p in parts if p)


class Literal(str):
    """YAML block scalar."""


def _literal_representer(dumper, data):
    return dumper.represent_scalar("tag:yaml.org,2002:str", str(data), style="|")


yaml.add_representer(Literal, _literal_representer)


def article_dict(article_key: str, base: dict, overrides: dict[str, dict]) -> dict:
    """One pack article. `review` contains TODO so the publish gate stays closed."""
    body = {
        "key": article_key,
        "review": "TODO: a person must approve this article before it can be published",
        "title": base["title"],
        "tags": list(base["tags"]),
        "body": Literal(base["markdown"].rstrip() + "\n"),
    }
    if overrides:
        dumped = {}
        for pid, draft in overrides.items():
            dumped[pid] = {
                "title": draft["title"],
                "tags": list(draft["tags"]),
                "body": Literal(draft["markdown"].rstrip() + "\n"),
            }
        body["overrides"] = dumped
    else:
        body["overrides"] = {}
    return body


def render_articles(articles: list[dict]) -> str:
    text = yaml.dump(articles, sort_keys=False, allow_unicode=True, width=100)
    return "\n".join(("  " + line if line else "") for line in text.splitlines()) + "\n"


def insert_articles(path: Path, articles: list[dict]) -> list[str]:
    """Append articles whose keys are not already in the pack. Leaves the rest of the file as it is."""
    text = path.read_text()
    existing = {a.get("key") for a in (yaml.safe_load(text).get("articles") or [])}
    add = [a for a in articles if a["key"] not in existing]
    if not add:
        return []
    block = render_articles(add)
    marker = "\n# Base copy the robot adapts per site"
    if marker not in text:
        marker = "\ntemplates:"
    if marker not in text:
        raise RuntimeError(f"{path} has no templates section to insert articles before")
    path.write_text(text.replace(marker, "\n" + block + marker[1:], 1))
    loaded = {a.get("key") for a in (yaml.safe_load(path.read_text()).get("articles") or [])}
    missing = [a["key"] for a in add if a["key"] not in loaded]
    if missing:
        raise RuntimeError(f"insert failed for {missing}")
    return [a["key"] for a in add]


def existing_article_keys(client: str) -> set[str]:
    arts = load_pack(client).get("articles") or []
    return {a.get("key") for a in arts}


def insert_client_articles(client: str, articles: list[dict]) -> list[str]:
    return insert_articles(IDENTITY_DIR / f"{client}.yaml", articles)
