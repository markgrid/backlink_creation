# Recipe: olx

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:54:39.636Z
- Run: /root/offpage-runner/out/signup/roshan/olx-20261119-025422

## What happened / how to repeat

OLX did not load, so no account, profile or link was created. Steps tried: 1) goto https://www.olx.in/ three times, each failed with net::ERR_HTTP2_PROTOCOL_ERROR ("This site can't be reached"). 2) goto https://olx.in/ gave the same error. 3) goto http://www.olx.in/ gave ERR_BLOCKED_BY_CLIENT. No signup page was reachable, so there is no public URL, username or visible link. Recipe if the site loads: 1) open {signup url}; 2) choose Google sign-in with {brand.email}; 3) set the display name to {brand.name}; 4) pick the free plan; 5) upload the logo; 6) create the listing with the {brand.bio} text and the link "{anchor}" → {brand.url}; 7) check the public page shows the link.

## Tool sequence (this run)

1. mcp__browser__browser_goto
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
