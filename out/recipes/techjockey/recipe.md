# Recipe: techjockey

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:28:24.596Z
- Run: /root/offpage-runner/out/signup/roshan/techjockey-20261119-022357

## What happened / how to repeat

Not finished: Techjockey's seller signup rejected both the email and the phone number, so no account, profile or website link was created. No public URL and no username.

The consumer site www.techjockey.com has no profile or listing signup. Its "Become a Seller" link goes to esellerhub.techjockey.com, the only way to list a company.

1. Opened https://www.techjockey.com/ and clicked "Become a Seller". That led to https://esellerhub.techjockey.com/. Clicking "List for Free" opened a modal with First Name, Last Name, Business Email, Phone No., "Do you have Software Product?" (Yes/No), Password, "List for Free" and "Continue with Linkedin". There is no Google sign-in.
2. Filled First Name "Roshan", Last Name "Team", Email r.osha.n.187323@gmail.com and Phone +93799971333.
3. The form showed "Please Enter Valid Business Email", so it appears to reject free-mail addresses like Gmail.
4. It also showed "Please enter a valid 10-digit mobile number", so it appears to accept only 10-digit Indian-style numbers. Roshan's +93 number does not fit.
5. A company-domain email such as media.relations@roshan.af might pass the email check, but the confirmation mail could not be read, because only the Gmail inbox is available. Using LinkedIn sign-in would mean connecting a social account, which the rules forbid. I did not try either route.

Recipe for another brand, if their contact details fit:
1. Open https://www.techjockey.com/ and click "Become a Seller" (esellerhub.techjockey.com), then "List for Free".
2. Fill the modal with {brand.name}, a last name, a business-domain {brand.email}, a 10-digit mobile number, "Software Product" Yes, and a password.
3. Click "List for Free", confirm the email, then add the product listing with {brand.url} and {brand.bio}.
Tip: in the modal, click each field by coordinates and then type. CSS selectors match duplicate hidden fields behind it and time out.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_type
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_type
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
