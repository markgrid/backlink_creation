# Agent instructions

**Local PC download (Nov 2026+):** read **LOCAL-HANDOFF.md** first (CF/proxy mission). Sibling: `offpage-cursor/LOCAL-HANDOFF.md`.

Otherwise: HANDOFF.md → docs/design.md → SESSION-NOTES.md (Parteek owns decisions; lists handoff corrections).

- Never print, log or commit values from .env or the OAuth JSON files.
- Browser agents must try to complete signups (including working through captcha/bot checks on the page). Do not add third-party captcha-solving APIs, fingerprint spoofing, or throwaway SMS numbers unless Parteek changes policy. **Paid HTTP proxies for Cloudflare bypass are allowed for the local phase** — see LOCAL-HANDOFF.md.
- Keep this service separate from the MarkGrid repos.
