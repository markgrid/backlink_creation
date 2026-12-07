# Recipe: softwaresuggest

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:28:44.816Z
- Run: /root/offpage-runner/out/signup/roshan/softwaresuggest-20261119-022356

## What happened / how to repeat

No account was created. SoftwareSuggest's vendor signup form rejects the Gmail address. It shows "Domain with this name is not allowed for signup" under the email field, so it only accepts a business-domain email. I only have access to r.osha.n.187323@gmail.com. I did not use media.relations@roshan.af, because I can't open its inbox to confirm it. I also didn't want to use an address I can't verify. The site has no Google sign-in option on this form. No profile, public URL or username exists, and the website link is not visible anywhere.

Steps tried:
1. Opened https://www.softwaresuggest.com/ and clicked "Add a Product", which goes to /vendors.
2. Clicked "Create a Free Listing", which goes to /vendors#vendor_portal_login and shows the "List Your Product - It's Free" form.
3. Filled Name=Roshan, Email=r.osha.n.187323@gmail.com, Organization=Roshan and Website=https://www.roshan.af/.
4. Set the phone country flag to Afghanistan (+93) and entered 799971333, the brand's public number. The phone field is required.
5. Chose "Kabul" in the Company Head Office dropdown.
6. Clicked Next. The email field then showed the domain error above, so the form can't go further.

Recipe for another brand: 1. Open /vendors and click "Create a Free Listing". 2. Fill Name={brand.name}, Email={brand.email}, Organization={brand.name}, Website={brand.url}, and Phone with the country flag set to {brand.country}. 3. Pick {brand.city} as Company Head Office, then click Next. This only works with a work-domain email, such as {brand.email} on the brand's own domain, whose inbox the agent can open.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_click
20. mcp__browser__browser_type
21. mcp__browser__browser_click
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
