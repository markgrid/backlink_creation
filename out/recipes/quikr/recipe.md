# Recipe: quikr

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T02:56:39.964Z
- Run: /root/offpage-runner/out/signup/roshan/quikr-20261119-025357

## What happened / how to repeat

Account created, but the listing needs an Indian mobile number, so no listing or website link was posted. Quikr only accepts a 10-digit Indian mobile number, and the brand has none. I did not invent one.

What I did:
1. Opened quikr.com, dismissed the notifications popup, clicked Login/Register, then Google.
2. Chose r.osha.n.187323@gmail.com, typed the Google password and clicked Continue. This logged in as user 209324433 at /MyQuikr.
3. Clicked Post Free Ad, then Services, then Internet Broadband. This opened https://www.quikr.com/services/create-business-listing?serviceTypeId=10010.
4. Filled step 1, Contact Details, with company "Roshan", owner "Roshan Team" and the email. A proxy_error appeared once, and reloading the page fixed it.
5. Typed the brand's Afghan number +93 799971333 in the Mobile field. The page showed "Invalid Phone Number". The "Select Category" field was still empty and I did not click NEXT.

No public profile URL exists and no username was set. Link visible: no.

Recipe for another brand:
1. Open the site and click Login/Register, then Google, then {brand.email}, and enter the Google password.
2. Click Post Free Ad, then Services, then the closest category.
3. On the business-listing form, fill Company {brand.name}, Owner {brand.author}, Mobile (an Indian 10-digit number is required), Email {brand.email}, and a category.
4. Continue through Business, Service and Additional Details and add {brand.url} and {brand.bio}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_goto
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_click
20. mcp__browser__browser_look
21. mcp__browser__browser_click
22. mcp__browser__browser_goto
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_type
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
