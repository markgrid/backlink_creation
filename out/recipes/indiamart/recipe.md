# Recipe: indiamart

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:26:21.276Z
- Run: /root/offpage-runner/out/signup/roshan/indiamart-20261118-142556

## What happened / how to repeat

Site returned "403 Forbidden" (blank page, no text) for https://seller.indiamart.com/ and https://www.indiamart.com/. Tried: 1) looked at the stopped page (403), 2) reloaded seller.indiamart.com three times, 3) opened www.indiamart.com (403). No signup form was reachable, so no account, profile or website link was created. Likely IP/bot block on the site's side (a proxy may be needed, see LOCAL-HANDOFF.md).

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
