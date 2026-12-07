# Recipe: tripadvisor

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:17:00.378Z
- Run: /root/offpage-runner/out/signup/roshan/tripadvisor-20261118-141623

## What happened / how to repeat

Tripadvisor blocked access with "Access is temporarily restricted" (unusual activity/bot detection, IP 72.60.221.59). 1) Opened /Owners: first showed the block page; a reload showed the "Claim your free business listing" page, but the "Claim your listing" and "Log in" clicks did nothing (no search box, no login form appeared). 2) Opened /GetListedNew, which redirected to /CreateListing.html and showed the block page again. No account, profile or link was created. Link not visible. Needs a different network or proxy (see LOCAL-HANDOFF.md).

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_press
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
