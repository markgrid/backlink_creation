# Recipe: merchantcircle

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:58:29.076Z
- Run: /root/offpage-runner/out/signup/roshan/merchantcircle-20261118-135710

## What happened / how to repeat

Signup page unreachable. 1. Opened https://www.merchantcircle.com/signup: first got a 404 (the script's URL had a trailing period), then a 403 "You do not have access to this page" at the correct URL. 2. Opened the homepage and /business_homepage and clicked "Learn more", "Get started" and "Claim my business". Each one went to /signup and returned the same 403. 3. The header "Log in" button did nothing (click timed out, then a coordinate click left the page unchanged), and /login returned 404. 4. Retried /signup several times with the same 403. No account or profile was created and no website link was added.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_goto
11. mcp__browser__browser_goto
12. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
