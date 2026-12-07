# Agent instructions

**Start with TEAM-HANDOFF.md** (7 December 2026: folders, bots, lists, recorded backlinks, live desk). Lists are in `share/`. Sibling driver is `offpage-cursor/`. LOCAL-HANDOFF.md is the older 17 November download note.

Otherwise start with HANDOFF.md (older probe/API status). Then docs/design.md for the architecture.

- Never print, log or commit values from .env or the OAuth JSON files.
- Browser agents must try to complete signups (including working through captcha/bot checks on the page). Do not add third-party captcha-solving APIs, fingerprint spoofing, or throwaway SMS numbers unless Parteek changes policy. **Paid HTTP proxies for Cloudflare bypass are allowed for the local phase** — see LOCAL-HANDOFF.md.
- Keep this service separate from the MarkGrid repos.
