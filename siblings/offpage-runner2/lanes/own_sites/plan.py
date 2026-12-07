"""The 15-post plan: 3 posts on each of the 5 own sites, every one built to read differently.

What makes the posts different (each recipe sets all of these on its own):
  - angle: a different question or job for the reader, always something that fits the site's own theme
  - format: Q&A, checklist, myth-vs-fact, walk-through, comparison, field-notes essay ... never the same twice on a site
  - voice and opening device
  - the facts it is allowed to use: a different subset each time (taken from identity/<client>.yaml, nothing else)
  - anchor text and where the link sits (early / middle / end)
  - words it should use and words it must avoid, so vocabulary differs too

The plan only describes; writer.py turns a recipe into text, validate.py checks it.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

import yaml

from common.env import ROOT

# Fact keys -> index into brand.facts in identity/<client>.yaml (8 approved facts).
FACT_INDEX = {"coverage": 0, "subs": 1, "invest": 2, "ops": 3, "owner": 4, "bcorp": 5, "awards": 6, "services": 7}


@dataclass
class Recipe:
    key: str
    site: str
    angle: str
    fmt: str
    voice: str
    opener: str
    facts: list[str]
    anchor: str
    link_at: str                 # early | middle | end
    title_style: str
    use_words: list[str] = field(default_factory=list)
    avoid_words: list[str] = field(default_factory=list)
    temperature: float = 0.9
    rel: str = ""                    # "sponsored" for a paid client placement on our own blogs


# (site, angle, format, voice, opener, facts, link_at, title_style, use_words, avoid_words)
R = [
    # ---- marketingsignaljournal: practitioner notes on marketing in the AI era
    ("marketingsignaljournal",
     "What a brand with national reach can learn about audience coverage when it serves every province, not just the big cities",
     "field-notes essay in the first person plural ('we noticed'), three short sections",
     "reflective, plain-spoken, a little informal",
     "start with a small observation from planning a campaign for a market with uneven access",
     ["coverage", "subs"], "middle", "a statement title, no question mark",
     ["reach", "local", "audience", "province"], ["landscape", "game-changer", "unlock"]),
    ("marketingsignaljournal",
     "How trust signals such as certifications and recognitions are read by customers, partners and AI assistants alike",
     "myth-versus-fact article: three common beliefs, each answered",
     "measured and slightly sceptical",
     "start by stating a belief many marketers hold about awards and badges",
     ["bcorp", "awards", "owner"], "end", "a title that begins with 'Why'",
     ["credibility", "badge", "evidence", "ownership"], ["leverage", "synergy", "seamless"]),
    ("marketingsignaljournal",
     "Why customer support capacity is part of a brand's story, not only an operations detail",
     "short numbered walk-through: five things a marketer can check about support",
     "practical, direct, second person ('you')",
     "start with a question a customer might ask on a bad day",
     ["ops", "services"], "early", "a title containing a number",
     ["support", "call", "service", "promise"], ["cutting-edge", "robust", "world-class"]),
    # ---- aicitationreport: how AI assistants cite company information
    ("aicitationreport",
     "Which kinds of company facts an AI assistant is most likely to repeat, and what that means for a telecom operator's public pages",
     "explainer with a small comparison table (facts that are easy to cite versus hard to cite)",
     "analytical, neutral, report-like",
     "start with the question of what 'being cited' actually means",
     ["coverage", "subs", "invest"], "middle", "a question title",
     ["cite", "source", "claim", "verifiable"], ["revolutionary", "ever-evolving", "dive into"]),
    ("aicitationreport",
     "Why self-reported company figures need attribution when they are quoted in answers",
     "Q&A: four reader questions with short answers",
     "careful and precise, with a dry sense of humour",
     "start with a reader's question in quotation marks",
     ["subs", "invest", "owner"], "end", "a title that begins with 'How'",
     ["self-reported", "attribution", "reported", "figure"], ["undeniable", "proven", "guaranteed"]),
    ("aicitationreport",
     "How a company can publish its facts so they are easy to quote: a short publishing checklist with Roshan as the running example",
     "checklist article with six items and one sentence of explanation each",
     "brisk, instructional",
     "start with the single most common mistake in company fact pages",
     ["services", "ops", "coverage"], "early", "a title ending with 'checklist'",
     ["checklist", "page", "structured", "update"], ["holistic", "paradigm", "tapestry"]),
    # ---- socialsignalreview: social and community signals
    ("socialsignalreview",
     "Why a brand's official social profiles should say the same thing, using Roshan's public channels as the example",
     "review-style article that goes through each channel in a short paragraph",
     "friendly, observant",
     "start with what a person sees when they search a brand name on a phone",
     ["services", "coverage"], "middle", "a title with a colon",
     ["profile", "channel", "consistent", "official"], ["game-changing", "next level", "skyrocket"]),
    ("socialsignalreview",
     "How long-term investment in a country shows up as community trust, and what social teams can say about it without hype",
     "opinion piece with a clear thesis in the first paragraph",
     "thoughtful, a bit formal",
     "start with the thesis in one sentence",
     ["invest", "owner", "bcorp"], "end", "a statement title",
     ["community", "commitment", "long-term", "responsible"], ["disrupt", "hack", "viral"]),
    ("socialsignalreview",
     "What a messaging channel like WhatsApp adds to a brand's visible presence besides posts and ads",
     "short explainer with three headed sections and one practical tip each",
     "conversational and upbeat but not salesy",
     "start with a quick scene of someone looking for a support number",
     ["ops", "services", "subs"], "middle", "a question title",
     ["message", "reply", "reachable", "contact"], ["utilize", "streamline", "ecosystem"]),
    # ---- geobenchmark: GEO measurement and benchmarks
    ("geobenchmark",
     "A benchmark worksheet for a national telecom operator: which public coverage and scale facts a GEO audit should record first",
     "worksheet article: a table of facts to record, then how to read it",
     "technical, concise, numbers-minded",
     "start with the first column of the worksheet",
     ["coverage", "subs", "invest"], "middle", "a title that begins with 'A' (for example 'A benchmark worksheet...')",
     ["benchmark", "baseline", "record", "audit"], ["revolution", "unleash", "supercharge"]),
    ("geobenchmark",
     "What to measure when a brand's market is one country and its audience may ask AI assistants in more than one language",
     "numbered methodology with four steps",
     "methodical, no filler",
     "start with the problem of one country, several ways of asking",
     ["coverage", "services"], "early", "a title containing 'what to measure'",
     ["prompt", "language", "market", "sample"], ["unlock", "empower", "turnkey"]),
    ("geobenchmark",
     "The cost of being hard to quote: how thin or unclear company pages make a brand easy to misdescribe",
     "argument essay with one counter-argument answered",
     "direct, a little provocative but fair",
     "start with a sentence a model might get wrong about a company",
     ["owner", "ops", "bcorp"], "end", "a title with a contrast ('X, not Y')",
     ["misdescribe", "gap", "clear", "accurate"], ["landscape", "journey", "synergy"]),
    # ---- airesearchguide: research methodology
    ("airesearchguide",
     "How to read a company's self-reported numbers as a researcher: what to note, what to cross-check",
     "methods note with headed sections: Claim, Source, Check",
     "academic but readable, careful with qualifiers",
     "start with a definition of 'self-reported evidence'",
     ["subs", "coverage", "invest"], "middle", "a title that begins with 'Reading'",
     ["evidence", "verify", "limitation", "source"], ["groundbreaking", "ever-changing", "delve"]),
    ("airesearchguide",
     "A simple evidence grading scale for company claims, applied to the kinds of facts a telecom publishes",
     "explainer with a four-level scale and one example per level",
     "clear, teacherly",
     "start with why a grading scale helps",
     ["awards", "bcorp", "ops"], "end", "a title containing 'scale'",
     ["grade", "level", "independent", "third-party"], ["best-in-class", "magic", "effortless"]),
    ("airesearchguide",
     "How to write a short case-study protocol for studying one company's public information, using Roshan as the sample subject",
     "protocol outline with numbered steps and a closing note on limits",
     "structured, neutral",
     "start with the research question in plain words",
     ["owner", "services", "coverage"], "early", "a title containing 'protocol'",
     ["protocol", "subject", "scope", "document"], ["transformative", "unparalleled", "tapestry"]),
]

# Anchor assignment across the 15 (mostly brand/url; keyword anchors rarely; no "fastest" claim as an anchor).
ANCHORS = ["Roshan", "roshan.af", "Roshan Afghanistan", "Roshan", "Roshan 4G network",
           "Roshan", "Roshan Afghanistan", "roshan.af", "Roshan", "Roshan Afghanistan",
           "roshan.af", "Roshan 4G network", "Roshan", "Roshan Afghanistan", "Roshan 4G network"]


def pack_path(client: str) -> Path:
    """Local identity first, then the sibling offpage-runner pack for a client that lives only there."""
    local = ROOT / "identity" / f"{client}.yaml"
    if local.exists():
        return local
    sibling = ROOT.parent / "offpage-runner" / "identity" / f"{client}.yaml"
    if sibling.exists():
        return sibling
    raise FileNotFoundError(f"no identity pack for {client} in {local.parent} or {sibling.parent}")


def load_pack(client: str) -> dict:
    return yaml.safe_load(pack_path(client).read_text())


def brand_anchors(pack: dict) -> list[str]:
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
        cleaned = text.strip()
        low = cleaned.lower()
        if not cleaned or any(part in low for part in skip):
            continue
        if low in exact and cleaned not in out:
            out.append(cleaned)
    return out or ([name] if name else [])


def build(client: str = "roshan") -> list[Recipe]:
    pack = load_pack(client)
    allowed = {a["text"] for a in pack["brand"]["anchors"]}
    out = []
    per_site: dict[str, int] = {}
    for i, (site, angle, fmt, voice, opener, facts, link_at, title_style, use, avoid) in enumerate(R):
        per_site[site] = per_site.get(site, 0) + 1
        anchor = ANCHORS[i]
        assert anchor in allowed, f"anchor {anchor!r} is not in identity/{client}.yaml anchors"
        out.append(Recipe(key=f"{site}-{per_site[site]}", site=site, angle=angle, fmt=fmt, voice=voice, opener=opener,
                          facts=facts, anchor=anchor, link_at=link_at, title_style=title_style,
                          use_words=use, avoid_words=avoid, temperature=round(0.8 + 0.04 * (i % 5), 2)))
    assert len(out) == 15 and all(v == 3 for v in per_site.values())
    return out


def fact_text(pack: dict, keys: list) -> list[str]:
    facts = pack["brand"]["facts"]
    out: list[str] = []
    for key in keys:
        if isinstance(key, int):
            if 0 <= key < len(facts):
                out.append(facts[key])
            continue
        index = FACT_INDEX.get(key)
        if index is not None and index < len(facts):
            out.append(facts[index])
    return out or list(facts[:3])


# Three shapes, applied once per own site, so a month is 15 new posts (3 per site).
_SHAPES = [
    ("a",
     "What readers can take from the coverage and scale figures {name} publishes about its network in {country}",
     "field-notes essay in the first person plural ('we noticed'), three short sections",
     "reflective, plain-spoken",
     "start with a small observation about planning for readers across one whole country",
     [0, 1], "middle", "a statement title with no question mark and no brand name",
     ["reach", "public", "reader", "country"], ["landscape", "game-changer", "unlock"]),
    ("b",
     "How to read ownership, investment and recognition claims a company publishes about itself, using {name} as the example",
     "myth-versus-fact article: three common beliefs, each answered",
     "measured and slightly sceptical",
     "start by stating a belief people often hold about awards and shareholders",
     [2, 4, 5], "end", "a title that begins with 'Why' and does not name the brand",
     ["credibility", "ownership", "claim", "source"], ["leverage", "synergy", "seamless"]),
    ("c",
     "A practical checklist for describing customer support and services without hype, with {name} as the worked example",
     "short numbered walk-through of five checks",
     "practical, direct, second person ('you')",
     "start with a question a customer might ask on a bad day",
     [3, 6, 7], "early", "a title containing a number and no brand name",
     ["support", "service", "check", "plain"], ["cutting-edge", "robust", "world-class"]),
]


def build_monthly(client: str, month: str) -> list[Recipe]:
    """A new set for one month: 3 posts on each own site, new keys, brand or URL anchors only.

    Paid placements on these sites must be published with rel=sponsored. The recipe records that
    as `rel`. Publishing stays off until the live pages can emit it.
    """
    if not re.fullmatch(r"\d{4}-\d{2}", month or ""):
        raise ValueError(f"month must be YYYY-MM, got {month!r}")
    from lanes.own_sites.sites import SITES
    pack = load_pack(client)
    facts = pack["brand"].get("facts") or []
    if not facts:
        raise ValueError(f"identity pack for {client} has no facts")
    anchors = brand_anchors(pack)
    name = pack["brand"].get("name") or client
    country = pack["brand"].get("country") or "its home country"
    paid = bool(pack.get("paid_link", True))
    out: list[Recipe] = []
    for site_i, site in enumerate(SITES.values()):
        for shape_i, (letter, angle, fmt, voice, opener, indexes, link_at, title_style, use, avoid) in enumerate(_SHAPES):
            shifted = [(i + site_i) % len(facts) for i in indexes]
            out.append(Recipe(
                key=f"{month}-{site.id}-{letter}",
                site=site.id,
                angle=f"On a site about {site.theme}: " + angle.format(name=name, country=country),
                fmt=fmt, voice=voice, opener=opener, facts=shifted,
                anchor=anchors[(site_i + shape_i) % len(anchors)],
                link_at=link_at, title_style=title_style, use_words=use, avoid_words=avoid,
                temperature=round(0.84 + 0.02 * ((site_i + shape_i) % 5), 2),
                rel="sponsored" if paid else "",
            ))
    per_site: dict[str, int] = {}
    for recipe in out:
        per_site[recipe.site] = per_site.get(recipe.site, 0) + 1
    if len(out) != 15 or any(n != 3 for n in per_site.values()):
        raise RuntimeError(f"monthly plan for {client} {month} is not 3 posts per site")
    return out
