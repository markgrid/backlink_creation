# Recipe: ratemds

- Status: failed
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T02:50:06.788Z
- Run: /root/offpage-runner/out/signup/roshan/ratemds-20261119-024945

## What happened / how to repeat

RateMDs did not load. I tried https://www.ratemds.com/, https://ratemds.com/ and https://www.ratemds.com/doctor-ratings/. Each one returned "This page isn't working, HTTP ERROR 406" (Chrome error page). The server is rejecting the requests, so I could not reach signup. No account, profile or link was created. Steps tried: 1. Open {brand.signup_url}. 2. Retry on the bare domain. 3. Retry on a sub-path. All returned 406.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
