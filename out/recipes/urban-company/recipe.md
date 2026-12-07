# Recipe: urban-company

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T02:53:32.340Z
- Run: /root/offpage-runner/out/signup/roshan/urban-company-20261119-025233

## What happened / how to repeat

Urban Company is a home-services marketplace with no public brand/company listing or profile pages. Steps tried: 1) opened urbancompany.com/mumbai; 2) clicked the account icon, then "Log in or sign up", which goes to /auth and only asks for a phone number (+91) with an SMS code, with no Google or email option; 3) the "Register as a professional" link did not respond to a click. No profile can be made without a phone number, so no public URL, username, or website link exists.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_click
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
