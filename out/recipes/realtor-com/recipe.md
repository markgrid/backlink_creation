# Recipe: realtor-com

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T02:50:45.652Z
- Run: /root/offpage-runner/out/signup/roshan/realtor-com-20261119-025009

## What happened / how to repeat

Realtor.com did not finish loading. The homepage (https://www.realtor.com/) and /realestateagents/ both returned a blank white page with no text, even after repeated loads. /myaccount/login returned a "couldn't find the page" 404. I could not reach any sign-in or signup form, so no account, profile or website link was created. Realtor.com profiles are also normally for licensed real-estate agents, so a telecom company probably doesn't fit it even if the page loaded. Steps tried: 1) looked at the current page (blank); 2) reloaded https://www.realtor.com/ (blank); 3) opened /myaccount/login (404); 4) opened /realestateagents/ (blank). Public URL: none. Username: none. Website link visible: no.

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
