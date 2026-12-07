"""Read offpage-runner/.env. Values are returned to callers, never printed or logged.

With no client active, this is the shared file (check-keys, app credentials).

With a client active (`client_env`), `vault/clients/<client>.env` is loaded on top of the
shared app credentials only. Platform tokens do not fall back to `.env`, so a client
cannot publish through another client's account.
"""
from __future__ import annotations

import os
from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path

from common.sources import ROOT

ENV_FILE = ROOT / ".env"
CLIENTS_DIR = ROOT / "vault" / "clients"

# App-level credentials. A client file may override these. Platform tokens are not listed,
# so they are never taken from the shared .env while a client is active.
SHARED_KEYS = frozenset({
    "OPENROUTER_API_KEY",
    "OPENROUTER_MODEL_DRIVER",
    "OPENROUTER_MODEL_CONTENT",
    "GOOGLE_OAUTH_CLIENT_JSON",
    "WPCOM_CLIENT_ID",
    "WPCOM_CLIENT_SECRET",
    "WPCOM_REDIRECT_URI",
    "TUMBLR_CONSUMER_KEY",
    "TUMBLR_CONSUMER_SECRET",
    "RAINDROP_CLIENT_ID",
    "RAINDROP_CLIENT_SECRET",
    "MASTODON_CLIENT_ID",
    "MASTODON_CLIENT_SECRET",
    "MASTODON_REDIRECT_URI",
    "VIMEO_CLIENT_ID",
    "VIMEO_CLIENT_SECRET",
})

_active_client: ContextVar[str | None] = ContextVar("offpage_client", default=None)
_cache: dict[str, dict[str, str]] = {}


class MissingKey(RuntimeError):
    pass


def clear_cache() -> None:
    _cache.clear()


def active_client() -> str | None:
    return _active_client.get()


@contextmanager
def client_env(client: str):
    """Make `env()` and `need()` read this client's key file for the block."""
    token = _active_client.set(client)
    try:
        yield
    finally:
        _active_client.reset(token)


def env_path() -> Path:
    override = os.environ.get("OFFPAGE_ENV_FILE")
    return Path(override) if override else ENV_FILE


def clients_dir() -> Path:
    override = os.environ.get("OFFPAGE_CLIENTS_DIR")
    return Path(override) if override else CLIENTS_DIR


def client_file(client: str) -> Path:
    return clients_dir() / f"{client}.env"


def parse_env(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def _shared() -> dict[str, str]:
    return parse_env(env_path())


def env() -> dict[str, str]:
    client = _active_client.get() or ""
    if client not in _cache:
        base = _shared()
        if not client:
            _cache[client] = base
        else:
            merged = {k: v for k, v in base.items() if k in SHARED_KEYS}
            merged.update(parse_env(client_file(client)))
            _cache[client] = merged
    return _cache[client]


def need(*keys: str) -> list[str]:
    """Values for `keys`; raises naming only the missing key names."""
    e = env()
    missing = [k for k in keys if not e.get(k)]
    if missing:
        client = _active_client.get()
        where = f"vault/clients/{client}.env" if client else ".env"
        raise MissingKey(f"missing in {where}: {', '.join(missing)}")
    return [e[k] for k in keys]


def client_has(client: str, key: str) -> bool:
    """True when the client's own file sets `key`. Does not read or return the value."""
    return bool(parse_env(client_file(client)).get(key))


def shared_has(key: str) -> bool:
    """True when the shared .env sets `key`. Does not return the value."""
    return bool(_shared().get(key))


def write_client_keys(client: str, updates: dict[str, str]) -> Path:
    """Create or update keys in the client file. Callers must not log `updates`."""
    path = client_file(client)
    path.parent.mkdir(parents=True, exist_ok=True)
    current = parse_env(path)
    current.update(updates)
    path.write_text("".join(f"{k}={v}\n" for k, v in current.items()))
    path.chmod(0o600)
    clear_cache()
    return path
