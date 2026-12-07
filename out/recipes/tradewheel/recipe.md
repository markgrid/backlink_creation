# Recipe: tradewheel

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:58:40.971Z
- Run: /root/offpage-runner/out/signup/roshan/tradewheel-20261119-025732

## What happened / how to repeat

Not finished: no Tradewheel account or listing was created, and no public URL or username exists. Cloudflare's "Just a moment… Performing security verification" page blocked the site. It showed up on /login/ and again on the home page across four loads (Ray IDs a5cbf3e8…, a5cbf404…, a5cbf41c…). It never cleared and showed no checkbox to click.

What I tried:
1. Opened the home page. It loaded once, showing a "Get Your Company Listed" form. That form needs full name, phone, email, company name, country, password, messenger type and ID. There was no Google sign-in button.
2. Clicked "Join Free". The click timed out, and the page showed a "Please fill out this field" validation tooltip.
3. Typed the full name into the form. I did not submit it.
4. Opened /login/ and then the home page again. Each load hit the Cloudflare challenge and stayed there.

Recipe for another brand once Cloudflare lets the page through (not verified here, since I never got past the form):
1. Open the home page and fill the "Get Your Company Listed" form: Supplier, {brand.name}, company {brand.name}, country {brand.country}, email {brand.email}, phone, and a password.
2. Submit "Join Now" and confirm through the Gmail message.
3. Log in and open Member's Area.
4. Fill the company profile with {brand.bio}, category Telecommunications, and the logo.
5. Put {brand.url} in the website field, and confirm it shows on the public company page.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_look
8. mcp__browser__browser_goto
9. mcp__browser__browser_look
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
