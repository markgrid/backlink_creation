# Recipe: sulekha

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:26:20.020Z
- Run: /root/offpage-runner/out/signup/roshan/sulekha-20261118-142510

## What happened / how to repeat

Sulekha's listing signup could not be reached, so no account, profile or website link was created. 1. Opened https://www.sulekha.com/free-listing. It redirected to /404?ref=/free-listing ("The page you were looking for could not be found."). 2. Opened the homepage, where a country picker showed. I clicked "Stay in Sulekha India", then the "List Your Business FREE" button. That led to https://www.sulekha.com/403?ref=list-your-business&country=US with "403 Forbidden – you are not authorized to access this page". The country=US in that URL suggests the block is based on the client's location. 3. Opened /list-your-business directly and got the same 403. 4. Opened /business-listing and got a 404. No other listing path was visible on the site. No public URL and no username.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_goto
7. mcp__browser__browser_goto
8. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
