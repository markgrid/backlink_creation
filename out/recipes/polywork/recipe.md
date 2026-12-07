# Recipe: polywork

- Status: failed
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T01:22:44.490Z
- Run: /root/offpage-runner/out/signup/roshan/polywork-20261118-011532

## What happened / how to repeat

Polywork did not load, so no account, profile or link was made. 1) I opened https://www.polywork.com/ and it timed out after 90s (ERR_CONNECTION_TIMED_OUT). 2) I opened https://polywork.com/ and it timed out the same way. The previous script run had also timed out on the same URL. I did not get to the signup page. No username was set and no website link was added. The cause looks like a network or proxy block, not a page challenge. A retry from a different network or proxy may work. See LOCAL-HANDOFF.md for the proxy option.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
