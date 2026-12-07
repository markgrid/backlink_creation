# Recipe: yellow-pages-australia

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:36:33.961Z
- Run: /root/offpage-runner/out/signup/roshan/yellow-pages-australia-20261118-143604

## What happened / how to repeat

Not completed. The free listing form needs an Australian ABN (required field) and an Australian business address. Roshan is an Afghan company with no ABN, and I won't invent one. No account or profile was created, and there is no Google sign-in option. Steps tried: 1) On https://www.yellowpages.com.au/ I clicked "Get a free listing" in the footer. 2) That opened https://view.yellow.com.au/online-signup, which asks for Business name*, ABN*, Business Address*, Phone*, Email*, Website URL, Category*, First and Last name*, and agreement to the Thryv Customer Terms, with reCAPTCHA. The page also mentions "a minimum period of 6 months applies to these products", which may be a paid term. Recipe if a brand has an ABN: 1) Click "Get a free listing" in the footer. 2) Fill {brand.name}, {brand.abn}, {brand.address}, {brand.phone}, {brand.email}, {brand.url}, and the category. 3) Fill the contact first and last name. 4) Tick the terms box and click "Create Listing". 5) Confirm by email if asked.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
