# Recipe: speaker-deck

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T12:34:03.049Z
- Run: /root/offpage-runner/out/signup/roshan/speaker-deck-20261118-123245

## What happened / how to repeat

https://speakerdeck.com/signup never got past the Cloudflare "Just a moment... Performing security verification" page. The home page loaded, but "Sign up for free" led to the same challenge. I tried: 1) reload of /signup (the script's URL had a trailing dot and returned a 404), 2) the home page, then clicking Sign up for free, 3) several waits and rechecks. The challenge showed only a spinner with no checkbox to click, and it never resolved. No account, profile, upload or website link was created. A proxy (see LOCAL-HANDOFF.md) may be needed.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_look
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_look
15. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
