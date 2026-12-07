# Recipe: wykop

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T20:39:06.951Z
- Run: /root/offpage-runner/out/signup/roshan/wykop-20261118-203319

## What happened / how to repeat

Wykop registration requires a phone number, and I had none to give. No account was created, so there is no profile, article or public URL, and the website link is not visible anywhere.

What I tried:
1. Opened https://wykop.pl/ and accepted the cookie banner. A full-screen OLX ad blocked clicks until I closed it by clicking its "Zamknij x" button by coordinates.
2. Clicked "Zarejestruj się", which opens /rejestracja. The page offers Google, Facebook and Apple sign-up plus a form with Login, Password, E-mail, Phone, a terms checkbox, a newsletter checkbox and a "this account represents a company" checkbox.
3. Tried "Sign up with Google" twice. I picked r.osha.n.187323@gmail.com, entered the Google password and clicked Continue on the consent screen. Both times the flow returned to wykop.pl still logged out and no account was created. Google also showed the account as signed out the first time.
4. Filled the form by hand with login "roshan", a password, the Gmail address, the terms box ticked and the company box ticked, then clicked "ZAREJESTRUJ SIĘ". The Telefon field turned red with "To pole jest obowiązkowe" (this field is required). The form has no skip option or email-only alternative.

Recipe, which would need an SMS-capable phone:
1. Open https://wykop.pl/rejestracja and accept cookies.
2. Fill Login = {brand.handle}, Password, E-mail = {brand.email}, Phone = a real number.
3. Tick the terms box and the company-account box, then click ZAREJESTRUJ SIĘ.
4. Confirm the SMS and email codes, then post the article with the link {brand.url} using the anchor text "{brand.name}".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_look
14. mcp__browser__browser_click
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_look
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_type
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_type
29. mcp__browser__browser_press
30. mcp__browser__browser_click
31. mcp__browser__browser_click
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_press
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
