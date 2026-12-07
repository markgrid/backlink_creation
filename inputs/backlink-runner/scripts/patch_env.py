#!/usr/bin/env python3
"""Set or update keys in backlink-runner/.env (values via argv, not printed)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ENV = Path(__file__).resolve().parents[1] / ".env"


def main() -> None:
    if len(sys.argv) < 2 or len(sys.argv[1:]) % 2:
        print("usage: patch_env.py KEY=VAL [KEY=VAL ...]", file=sys.stderr)
        sys.exit(1)
    updates: dict[str, str] = {}
    for part in sys.argv[1:]:
        k, v = part.split("=", 1)
        updates[k] = v
    s = ENV.read_text() if ENV.exists() else ""
    for n, v in updates.items():
        line = f"{n}={v}"
        if re.search(rf"^{re.escape(n)}=", s, re.M):
            s = re.sub(rf"^{re.escape(n)}=.*$", line, s, flags=re.M)
        else:
            s = s.rstrip("\n") + "\n" + line + "\n"
    ENV.write_text(s)
    ENV.chmod(0o600)
    print("ok", ",".join(updates.keys()))


if __name__ == "__main__":
    main()
