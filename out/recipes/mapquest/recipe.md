# Recipe: mapquest

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:42:31.495Z
- Run: /root/offpage-runner/out/signup/roshan/mapquest-20261118-144204

## What happened / how to repeat

MapQuest never loaded, so no account, profile or link was created. Link visible: no. Public URL: none. Username: none.

What I tried:
1. Opened https://www.mapquest.com/ with browser_goto. It returned HTTP ERROR 429 ("This page isn't working"), the same error the script hit.
2. Retried the same URL twice more, clicked Reload once, and tried https://www.mapquest.com/business-listing. Every attempt returned 429.

The site is rate-limiting or blocking this browser's IP. It needs a different IP or proxy, or a retry after a wait. If it loads, the planned recipe is:
1. Open {signup_url}.
2. Sign in with Google as {brand.email}.
3. Open the business listing / add-business flow.
4. Fill name {brand.name}, category Telecommunications, address, phone, website {brand.url} (anchor "roshan.af") and description {brand.bio}.
5. Choose the free plan.
6. Open the public listing and confirm the link is visible.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_goto
6. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
