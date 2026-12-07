# Recipe: zomato

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:43:33.513Z
- Run: /root/offpage-runner/out/signup/roshan/zomato-20261118-144248

## What happened / how to repeat

No Zomato profile or website link was created. The signup is a restaurant-registration flow that can't take a Roshan listing.
1. The script's URL had a trailing period (https://www.zomato.com/partner-with-us.), which returned a 404. I opened https://www.zomato.com/partner-with-us without it, and it redirected to /partner-with-us/new/.
2. That page is "Partner with Zomato – Grow Your Restaurant". Its form widget stayed on a loading spinner after two page loads. Clicking "Register your restaurant" and "Login" did nothing, so I never saw the form.
3. The page text says registration needs a PAN card, GST number, FSSAI food licence, bank account details and a menu with a food image. It is for restaurants in India and has no free-text brand profile or website-link field. Roshan is a telecom company and has none of these.
4. Zomato has no public brand-page route here, and the only path is a restaurant onboarding that would need invented documents. I stopped rather than make any up.
Username: none. Public URL: none. Website link visible: no.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
