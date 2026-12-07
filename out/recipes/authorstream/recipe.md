# Recipe: authorstream

- Status: failed
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T12:45:41.178Z
- Run: /root/offpage-runner/out/signup/roshan/authorstream-20261118-124034

## What happened / how to repeat

The site never loaded, so no account, profile or document was made and there is no public URL or username. The website link is not visible anywhere.
1. The script's first load of http://www.authorstream.com/ failed with net::ERR_BLOCKED_BY_CLIENT.
2. I opened https://www.authorstream.com/. It timed out after 90s and the screenshot also timed out.
3. I opened https://authorstream.com/. It timed out after 90s and Chrome showed "This site can't be reached ... took too long to respond" (ERR_CONNECTION_TIMED_OUT).
I did not retry further. Next time, check network access to the site, or use a proxy, before the signup steps.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
