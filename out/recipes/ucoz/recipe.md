# Recipe: ucoz

- Status: blocked_challenge
- Public URL: (none)
- Username: roshan
- Link added: false
- Saved: 2026-11-17T19:33:01.758Z
- Run: /root/offpage-runner/out/signup/roshan/ucoz-20261117-193100

## What happened / how to repeat

I created the uCoz account but could not create the site, so there is no public page and no website link. Site creation is rate-limited. I tried it 4 times, with the addresses roshan, roshanaf and roshanofficial, spread across several page reloads. The page showed "Too many attempts. Please try again in a few minutes" and then "Forbidden. You sent forms too often. Please wait a few minutes. Private list deny."

What I did:
1. Opened https://www.ucoz.com/ and clicked "Create for free", which goes to /register.
2. Clicked the "Google" button and picked {brand.email}.
3. Typed the Google password and clicked Next. The login succeeded and redirected to /createsite, so the account exists.
4. On /createsite I typed a subdomain ({brand.username}) into "Website address" and clicked "Create a website". The domain is selectable (.usite.pro, .ucoz.site, and others) and the terms checkbox was already ticked. It was rejected each time with the rate-limit message above.

Remaining steps, once the block lifts:
5. Retry "Create a website" with the next username.
6. Use the site editor to create one page titled {brand.name}, with the 2-4 paragraphs from {brand.bio}, the logo, and a single link to {brand.url} with the anchor text "roshan.af".
7. Publish it on the free subdomain.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_look
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_goto
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
