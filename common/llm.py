"""LLM access through OpenRouter (OpenAI-compatible API).

Used for content drafting (step 1) and the page driver (step 2). The key and model names
come from .env; the key is never printed or logged.

    OPENROUTER_API_KEY         required
    OPENROUTER_MODEL_DRIVER    page driver: needs image input + tool calls (default Claude Sonnet 5.5)
    OPENROUTER_MODEL_CONTENT   content drafting (default Claude Sonnet 5.5)
"""
from __future__ import annotations

import requests

from common.env import env, need

BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "anthropic/claude-sonnet-5.5"
TIMEOUT = 120


class LlmError(RuntimeError):
    pass


def model(role: str) -> str:
    """Model id for a role: 'driver' or 'content'."""
    return env().get(f"OPENROUTER_MODEL_{role.upper()}") or DEFAULT_MODEL


def _headers() -> dict:
    (key,) = need("OPENROUTER_API_KEY")
    return {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "X-Title": "offpage-runner",
    }


def chat(messages: list[dict], role: str = "content", tools: list[dict] | None = None, **params) -> dict:
    """One chat completion. Returns the first choice's message (may contain tool_calls)."""
    body = {"model": model(role), "messages": messages, **params}
    if tools:
        body["tools"] = tools
    r = requests.post(f"{BASE_URL}/chat/completions", headers=_headers(), json=body, timeout=TIMEOUT)
    if r.status_code >= 400:
        raise LlmError(f"OpenRouter HTTP {r.status_code}: {r.text[:300]}")
    d = r.json()
    if "error" in d:
        raise LlmError(f"OpenRouter error: {str(d['error'])[:300]}")
    return d["choices"][0]["message"]


def key_info() -> dict:
    """Read-only, free: label, usage and limit of the configured key."""
    r = requests.get(f"{BASE_URL}/key", headers=_headers(), timeout=30)
    if r.status_code >= 400:
        raise LlmError(f"OpenRouter HTTP {r.status_code}: {r.text[:200]}")
    return r.json().get("data", {})
