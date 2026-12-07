# Recipe: ko-fi

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T23:57:47.273Z
- Run: /root/offpage-runner/out/signup/roshan/ko-fi-20261117-235720

## What happened / how to repeat

Ko-fi is behind a Cloudflare "Just a moment... Performing security verification" check that never completes. Steps tried: 1) The script's URL had a trailing dot (https://ko-fi.com/account/register.), which gave a 404. 2) Opened https://ko-fi.com/account/register: Cloudflare check, waited and re-looked, it stayed on the check. 3) Reloaded register: same check, blank page. 4) Opened https://ko-fi.com/account/login: same check, unchanged after waiting. No form was ever shown, so no account, profile or website link was created. Nothing was changed on the Google account.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_look
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
