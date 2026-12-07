"""Client pack (identity/<client>.yaml) -> Post for one platform."""
from __future__ import annotations

from pathlib import Path

import markdown
import yaml

from common.sources import ROOT
from lanes.api.base import Post

IDENTITY_DIR = ROOT / "identity"


class PackError(RuntimeError):
    pass


def load_pack(client: str) -> dict:
    p = IDENTITY_DIR / f"{client}.yaml"
    if not p.exists():
        raise PackError(f"no client pack at {p.relative_to(ROOT)}")
    return yaml.safe_load(p.read_text())


def todo_fields(pack: dict, prefix: str = "") -> list[str]:
    """Paths of every string field still containing TODO."""
    out: list[str] = []
    items = pack.items() if isinstance(pack, dict) else enumerate(pack) if isinstance(pack, list) else []
    for k, v in items:
        path = f"{prefix}{k}"
        if isinstance(v, str) and "TODO" in v:
            out.append(path)
        elif isinstance(v, (dict, list)):
            out += todo_fields(v, path + ".")
    return out


def _fill(text: str, brand: dict) -> str:
    text = text.replace("[[link]]", f"[{brand['anchor_text']}]({brand['target_url']})")
    for k, v in brand.items():
        text = text.replace("{brand." + k + "}", str(v))
    return text


def build_post(pack: dict, platform_id: str, article_key: str | None = None) -> Post:
    arts = pack.get("articles") or []
    if not arts:
        raise PackError("client pack has no articles")
    art = next((a for a in arts if a["key"] == article_key), None) if article_key else arts[0]
    if art is None:
        raise PackError(f"no article with key {article_key!r}")
    brand = pack["brand"]
    over = (art.get("overrides") or {}).get(platform_id, {})
    body_md = _fill(over.get("body", art["body"]), brand)
    if brand["target_url"] not in body_md:
        raise PackError(f"article {art['key']!r} has no link to {brand['target_url']} (add [[link]] to the body)")
    return Post(
        client=pack["client"], platform_id=platform_id, content_key=art["key"],
        title=_fill(over.get("title", art["title"]), brand),
        body_markdown=body_md, body_html=markdown.markdown(body_md),
        target_url=brand["target_url"], anchor_text=brand["anchor_text"],
        tags=list(over.get("tags", art.get("tags", []))),
    )
