"""Shared helpers for adapters: a standalone HTML page (static hosts), slugs, short text, HTML -> other formats."""
from __future__ import annotations

import html
import re
from html.parser import HTMLParser

from lanes.api.base import Post


def slug(text: str, max_len: int = 40) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:max_len].rstrip("-") or "post"


def site_name(post: Post, max_len: int = 40) -> str:
    """Name for a per-article static site/project, e.g. 'roshan-intro-2026-11'. Lowercase, digits, hyphens."""
    return slug(f"{post.client}-{post.content_key}", max_len)


def first_paragraph(post: Post, max_len: int = 280) -> str:
    """First prose paragraph of the article as plain text (no Markdown), cut at a sentence end if possible."""
    for block in post.body_markdown.split("\n\n"):
        b = block.strip()
        if b and not b.startswith(("#", "-", "*", ">", "|", "```")):
            text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", b)
            text = re.sub(r"[*_`]", "", text)
            if len(text) <= max_len:
                return text
            cut = text[: max_len - 1]
            end = cut.rfind(". ")
            return cut[: end + 1] if end > 80 else cut.rstrip() + "…"
    return post.title


def html_page(post: Post) -> str:
    """A complete, indexable HTML page for static hosts (Netlify, Vercel, Cloudflare Pages, GitLab Pages)."""
    t = html.escape(post.title)
    desc = html.escape(first_paragraph(post, 160))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<style>
  body {{ font-family: Georgia, 'Times New Roman', serif; max-width: 720px; margin: 3rem auto; padding: 0 1.25rem;
         line-height: 1.65; color: #1d1d1f; background: #fff; }}
  h1 {{ font-size: 2rem; line-height: 1.25; margin-bottom: 1.5rem; }}
  h2 {{ font-size: 1.35rem; margin-top: 2.2rem; }}
  a {{ color: #0b57d0; }}
</style>
</head>
<body>
<article>
<h1>{t}</h1>
{post.body_html}
</article>
</body>
</html>
"""


# --- Telegraph: HTML -> Node list (https://telegra.ph/api#Node) ----------------------------------------------------

_TELEGRAPH_TAGS = {"a", "aside", "b", "blockquote", "br", "code", "em", "figcaption", "figure", "h3", "h4", "hr", "i",
                   "iframe", "img", "li", "ol", "p", "pre", "s", "strong", "u", "ul", "video"}
_TELEGRAPH_MAP = {"h1": "h3", "h2": "h3", "h5": "h4", "h6": "h4"}


class _NodeBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root: list = []
        self.stack: list[dict] = []

    def _children(self) -> list:
        return self.stack[-1].setdefault("children", []) if self.stack else self.root

    def handle_starttag(self, tag, attrs):
        tag = _TELEGRAPH_MAP.get(tag, tag)
        if tag not in _TELEGRAPH_TAGS:
            self.stack.append({"tag": None})          # transparent wrapper: children go to the parent
            return
        node: dict = {"tag": tag}
        a = {k: v for k, v in attrs if k in ("href", "src") and v}
        if a:
            node["attrs"] = a
        if tag in ("br", "hr", "img"):
            self._children().append(node)
            return
        self.stack.append(node)

    def handle_endtag(self, tag):
        if tag in ("br", "hr", "img") or not self.stack:
            return
        node = self.stack.pop()
        if node["tag"] is None:
            self._children().extend(node.get("children", []))
        else:
            self._children().append(node)

    def handle_data(self, data):
        if data.strip() or (self.stack and data):
            self._children().append(data if self.stack else data.strip())


def telegraph_nodes(body_html: str) -> list:
    b = _NodeBuilder()
    b.feed(body_html)
    b.close()
    return [n for n in b.root if n != ""]


# --- Notion: Markdown -> blocks ------------------------------------------------------------------------------------

_INLINE = re.compile(r"\*\*(.+?)\*\*|\[([^\]]+)\]\(([^)\s]+)\)")


def _rich(text: str) -> list[dict]:
    out: list[dict] = []
    pos = 0
    for m in _INLINE.finditer(text):
        if m.start() > pos:
            out.append({"type": "text", "text": {"content": text[pos:m.start()]}})
        if m.group(1) is not None:
            out.append({"type": "text", "text": {"content": m.group(1)}, "annotations": {"bold": True}})
        else:
            out.append({"type": "text", "text": {"content": m.group(2), "link": {"url": m.group(3)}}})
        pos = m.end()
    if pos < len(text):
        out.append({"type": "text", "text": {"content": text[pos:]}})
    # Notion caps each rich-text item at 2000 characters.
    capped: list[dict] = []
    for r in out:
        c = r["text"]["content"]
        while len(c) > 2000:
            capped.append({**r, "text": {**r["text"], "content": c[:2000]}})
            c = c[2000:]
        capped.append({**r, "text": {**r["text"], "content": c}})
    return capped


def notion_blocks(markdown_text: str) -> list[dict]:
    blocks: list[dict] = []
    for block in markdown_text.split("\n\n"):
        lines = [l for l in block.strip().splitlines() if l.strip()]
        if not lines:
            continue
        if all(re.match(r"^\s*[-*] ", l) for l in lines):
            for l in lines:
                blocks.append({"type": "bulleted_list_item",
                               "bulleted_list_item": {"rich_text": _rich(re.sub(r"^\s*[-*] ", "", l))}})
            continue
        m = re.match(r"^(#{1,6}) (.+)$", lines[0])
        if m and len(lines) == 1:
            kind = {1: "heading_1", 2: "heading_2"}.get(len(m.group(1)), "heading_3")
            blocks.append({"type": kind, kind: {"rich_text": _rich(m.group(2))}})
            continue
        blocks.append({"type": "paragraph", "paragraph": {"rich_text": _rich(" ".join(l.strip() for l in lines))}})
    return blocks
