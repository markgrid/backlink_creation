# Recipe: moz-community

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T16:17:53.378Z
- Run: /root/offpage-runner/out/signup/roshan/moz-community-20261118-161709

## What happened / how to repeat

No account or profile was created. Moz's Cloudflare "Just a moment… Performing security verification" check never cleared on the signup page, so no signup form was reachable. Steps tried: 1) Opened https://moz.com/community/q/account/signup, with and without the trailing period. Both gave a "Not Found" page. 2) Opened https://moz.com/community and clicked "Sign up", which went to https://moz.com/community/join. 3) Reloaded /community/join four times and re-read the page several times. Each time it showed the Cloudflare check, with no checkbox or other control to click, and the page stayed blank. The public forum at /community/q loads, but it has no signup form. Nothing was filled in, no website link was added, and there is no public profile URL.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_look
8. mcp__browser__browser_goto
9. mcp__browser__browser_look
10. mcp__browser__browser_look
11. mcp__browser__browser_goto
12. mcp__browser__browser_look
13. mcp__browser__browser_look
14. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
