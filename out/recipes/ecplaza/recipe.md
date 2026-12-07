# Recipe: ecplaza

- Status: failed
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T03:13:29.750Z
- Run: /root/offpage-runner/out/signup/roshan/ecplaza-20261119-030359

## What happened / how to repeat

ecplaza.net did not load. I tried 3 times (https://www.ecplaza.net/ twice and https://ecplaza.net/ once), and each time the navigation timed out after 90s. Chrome showed "This site can't be reached ... took too long to respond. ERR_CONNECTION_TIMED_OUT". The earlier script run hit the same timeout. No account, profile or link was created. Steps tried: 1. Open {brand.signup_url}. 2. Retry with and without www. Neither loaded. This looks like a network block or a proxy problem, since the site never responded.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
