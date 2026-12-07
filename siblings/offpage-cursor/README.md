# Offpage Cursor

> **Teammate picking this up (December 2026)? Read [TEAM-HANDOFF.md](TEAM-HANDOFF.md) first.** Lists and recorded backlinks are in [share/](share/) and, in more detail, in `offpage-runner`.
>
> Older download notes: [LOCAL-HANDOFF.md](LOCAL-HANDOFF.md).

Separate signup driver for Cursor. The Claude Max driver in `offpage-runner` (set `OFFPAGE_RUNNER`) is not changed by this folder.

One site:

```bash
export CURSOR_API_KEY="cursor_..."   # or put that one line in vault/cursor.env
./cursor-signup.sh roshan <platform>
```

`vault/cursor.env` is not committed. Chrome for this driver uses ports 9400–9499 and containers named `offpage-cursor-<platform>`, so it does not take the Claude driver's ports.

The workflow, brand file, catalog, and probe summary are in `WORKFLOW.md` and `memory/`. The Google password stays in `/root/offpage-runner/vault/` and is written into the per-run task by the existing preparer. It is not copied into this folder.

This folder is set up and has not been started.
