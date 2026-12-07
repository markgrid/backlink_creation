# Recipe: genius

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T16:01:53.251Z
- Run: /root/offpage-runner/out/signup/roshan/genius-20261118-160040

## What happened / how to repeat

Genius signup is blocked by a Cloudflare "Just a moment... / Verify you are human" check. Steps tried: 1) Opened https://genius.com/signup. The script's URL had a trailing period and gave a 404, so I reloaded without it. 2) The Cloudflare checkbox page appeared. I clicked the checkbox at about (591,306) twice and reloaded the page twice. 3) Each time the page stayed on "Just a moment..." and never reached the signup form. No account, profile or website link was created. Public URL: none. Username: none. Link visible: no.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_look
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_look
10. mcp__browser__browser_goto
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_look
13. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
