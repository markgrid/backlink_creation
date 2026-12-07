"""Write one ~500-word post with Gemini through OpenRouter, from a plan.Recipe.

Model: OFFPAGE_OWN_MODEL in .env (default google/gemini-3.8-flash). Key: OPENROUTER_API_KEY (never printed).
The prompt carries only facts from identity/<client>.yaml. A draft that fails validate.check is sent back with the
reasons, up to MAX_TRIES times.
"""
from __future__ import annotations

import json
import re
import unicodedata

import requests

from common import env
from lanes.own_sites import validate
from lanes.own_sites.plan import Recipe, fact_text
from lanes.own_sites.sites import SITES

BASE = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "google/gemini-3.8-flash"
MAX_TRIES = 3


class WriterError(RuntimeError):
    pass


def model() -> str:
    return env.get("OFFPAGE_OWN_MODEL", DEFAULT_MODEL) or DEFAULT_MODEL


def slugify(title: str) -> str:
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:90].rstrip("-")


def prompt(pack: dict, r: Recipe) -> tuple[str, str]:
    b, site = pack["brand"], SITES[r.site]
    facts = "\n".join(f"- {f}" for f in fact_text(pack, r.facts))
    background = f"- {b['name']} is based in {b['city']}, {b['country']}; legal name {b['legal_name']}; founded {b['founded']}."
    where = {"early": "in the first third", "middle": "in the middle third", "end": "in the last third"}[r.link_at]
    system = (
        f"You write for {site.name}, a blog about {site.theme}. You are an editor, not an advertiser. "
        "You write plain, specific English for working professionals. You never invent facts."
    )
    user = f"""Write ONE blog post of about 500 words (between 470 and 540 words) for {site.name} ({site.origin}).

ANGLE: {r.angle}
FORMAT: {r.fmt}
VOICE: {r.voice}
OPENING: {r.opener}
TITLE STYLE: {r.title_style}

The post mentions {b['name']} as an example, not as the subject of an advertisement. Readers come to {site.name} for {site.theme}; give them something useful for that.

FACTS YOU MAY USE (use only these, and only the ones that help; do not use any other number, date, award, price, speed or quote):
{facts}
{background}
When you state a figure or recognition, attribute it ("Roshan says", "the company reports"). Never call the network "the fastest" as a fact.

THE LINK: include exactly one link, written as [{r.anchor}]({b['target_url']}), placed {where} of the article inside a natural sentence. The link text must be exactly "{r.anchor}". No other links, no bare URLs.

STYLE RULES:
- Use 3 to 5 sections with "## " headings (no "# " title inside the body).
- Do not say that you, the blog or anyone tested, surveyed or measured anything.
- No statistics except those in the facts above. No customer stories, no invented quotes.
- Words to work in naturally where they fit: {", ".join(r.use_words)}.
- Words and phrases to avoid: {", ".join(r.avoid_words)}, "in today's", "delve", "landscape", "game-changer", "in conclusion".
- Do not copy sentences from these instructions. Vary sentence length.

Return ONLY JSON with these keys:
{{"title": "...", "description": "one sentence, 100-155 characters", "tags": ["3 to 5 short tags"], "markdown": "the body in Markdown"}}"""
    return system, user


def _call(system: str, user: str, temperature: float) -> tuple[dict, float | None]:
    key = env.need("OPENROUTER_API_KEY")
    body = {"model": model(), "temperature": temperature,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "response_format": {"type": "json_object"}, "usage": {"include": True}}
    r = requests.post(f"{BASE}/chat/completions", json=body, timeout=240,
                      headers={"Authorization": f"Bearer {key}", "X-Title": "offpage-runner2 own-sites"})
    if r.status_code >= 400:
        raise WriterError(f"OpenRouter HTTP {r.status_code}: {r.text[:200]}")
    d = r.json()
    if "error" in d:
        raise WriterError(f"OpenRouter error: {str(d['error'])[:200]}")
    text = d["choices"][0]["message"].get("content") or ""
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise WriterError(f"model did not return valid JSON: {e}") from e
    return data, (d.get("usage") or {}).get("cost")


def write(pack: dict, r: Recipe, others: list[dict], allowed_text: str, call=_call) -> dict:
    """Returns {draft, tries, cost_usd, problems}. `problems` is empty when the draft passed. `call` is injectable for tests."""
    system, user = prompt(pack, r)
    cost, problems, draft = 0.0, [], {}
    for attempt in range(1, MAX_TRIES + 1):
        msg = user if not problems else (
            user + "\n\nYour previous draft was rejected for these reasons. Fix them all and write it again from scratch:\n"
            + "\n".join(f"- {p}" for p in problems))
        try:
            draft, c = call(system, msg, r.temperature)
        except WriterError as e:
            problems = [str(e)]
            continue
        cost += c or 0.0
        draft["tags"] = [str(t) for t in (draft.get("tags") or [])]
        problems = validate.check(draft, target_url=pack["brand"]["target_url"], anchor=r.anchor,
                                  allowed_text=allowed_text, others=others, avoid_words=r.avoid_words)
        if not problems:
            return {"draft": draft, "tries": attempt, "cost_usd": round(cost, 4), "problems": []}
    return {"draft": draft, "tries": MAX_TRIES, "cost_usd": round(cost, 4), "problems": problems}
