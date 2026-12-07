# Agent instructions

Start by reading HANDOFF.md (status, secrets, rules, next step). Then docs/design.md for the architecture.

- Never print, log or commit values from .env or the OAuth JSON files.
- Do not add captcha solvers, fingerprint spoofing, rotating proxies or throwaway SMS numbers (see HANDOFF.md §7).
- Keep this service separate from the MarkGrid repos.
