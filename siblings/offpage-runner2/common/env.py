"""Read settings from .env files. Values are returned to callers, never printed or logged.

Order: process environment, then offpage-runner2/.env, then the extra files named in OFFPAGE_EXTRA_ENV
(colon-separated). The default extras let the own-sites adapter reuse keys that already exist elsewhere on this server
instead of copying secrets into a second place:
    /root/offpage-runner/.env                      OPENROUTER_API_KEY
    /root/markgrid-autoposter/llm-blog/.env.local  SANITY_API_WRITE_TOKEN_<SITE>
"""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_EXTRA = "/root/offpage-runner/.env:/root/markgrid-autoposter/llm-blog/.env.local"


class MissingKey(RuntimeError):
    pass


@lru_cache(maxsize=1)
def _files() -> list[dict[str, str]]:
    paths = [ROOT / ".env", *(Path(p) for p in os.environ.get("OFFPAGE_EXTRA_ENV", DEFAULT_EXTRA).split(":") if p)]
    out = []
    for p in paths:
        d: dict[str, str] = {}
        if p.exists():
            for line in p.read_text().splitlines():
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    d[k.strip()] = v.strip().strip('"').strip("'")
        out.append(d)
    return out


def get(name: str, default: str | None = None) -> str | None:
    if os.environ.get(name):
        return os.environ[name]
    for d in _files():
        if d.get(name):
            return d[name]
    return default


def need(name: str) -> str:
    v = get(name)
    if not v:
        raise MissingKey(f"missing setting: {name}")
    return v
