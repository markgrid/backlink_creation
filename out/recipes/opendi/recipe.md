# Recipe: opendi

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:33:15.572Z
- Run: /root/offpage-runner/out/signup/roshan/opendi-20261118-143215

## What happened / how to repeat

No listing was created, so there is no public URL, username or website link. The opendi.com home page (https://www.opendi.com/) has no signup or login. Its FAQ says businesses are added through the listing flow on a country service domain, for example https://service.opendi.co.uk/listings. I opened that URL three times. Each time it showed a Cloudflare "Just a moment... Performing security verification" page with no checkbox to click. Waiting and re-checking did not clear it. Steps tried: 1. Opened https://www.opendi.com/ and read the FAQ. 2. Opened https://service.opendi.co.uk/listings and waited. 3. Reloaded it twice more with the same result. Reusable recipe: 1. Open {brand.url_of_directory}. 2. Find the FAQ's "How can I register a business?" link to the country service /listings page. 3. Fill in the name {brand.name}, website {brand.url}, email {brand.email}, and description {brand.bio}. This needs a browser that gets past the Cloudflare check; this one did not.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
