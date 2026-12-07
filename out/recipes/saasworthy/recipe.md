# Recipe: saasworthy

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:23:45.937Z
- Run: /root/offpage-runner/out/signup/roshan/saasworthy-20261119-022249

## What happened / how to repeat

Cloudflare IP block on saasworthy.com. Steps tried: 1) Home page loaded; clicking "Get Listed" timed out. 2) Opened /list-your-product and then the home page again; both showed the Cloudflare "Sorry, you have been blocked – You are unable to access saasworthy.com" page. No account, profile or link was created. Needs a different IP or proxy (see LOCAL-HANDOFF.md). Recipe once access works: 1. Open {site}, click Get Listed / Vendor Portal. 2. Sign in with Google ({brand.email}). 3. Fill product name {brand.name}, website {brand.url}, description {brand.bio}, category Telecommunications. 4. Upload logo. 5. Save on the free plan and check the public listing shows the link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
