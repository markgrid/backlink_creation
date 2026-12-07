# Recipe: crozdesk

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:17:19.634Z
- Run: /root/offpage-runner/out/signup/roshan/crozdesk-20261118-131604

## What happened / how to repeat

No account or listing was created. Two blockers:
1. The script's signup URL (https://crozdesk.com/users/sign_up) returns a 404. The site's own SIGN UP link goes to /community/users/sign_up. That page only offers "Signup with LinkedIn" (reviewer accounts) or Login. There is no Google or email option, and I was told not to connect other social accounts.
2. The vendor path (https://crozdesk.com/software/sign_up, reached via /vendor/users/sign_up) sits behind a Cloudflare "Just a moment... Performing security verification" page. I reloaded it about 4 times and re-checked it. It never finished and showed no checkbox to click.

Steps tried:
1. Opened /users/sign_up and got a 404.
2. Opened the home page and clicked SIGN UP, which led to the LinkedIn-only community signup.
3. Tried to click "Vendor signup" (the click timed out because the cookie banner was in the way).
4. Went directly to /vendor/users/sign_up, which redirected to /software/sign_up and the Cloudflare loop.

A later attempt could retry the vendor signup from a different network or proxy (see LOCAL-HANDOFF.md).

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_goto
7. mcp__browser__browser_look
8. mcp__browser__browser_look
9. mcp__browser__browser_goto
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
