# Recipe: microsoft-edge-add-ons

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:30:22.915Z
- Run: /root/offpage-runner/out/signup/roshan/microsoft-edge-add-ons-20261119-022549

## What happened / how to repeat

No Edge Add-ons listing was created, because Microsoft blocked creation of the account the listing needs. There is no public URL, no username, and no website link on any page.

What I tried:
1. On partner.microsoft.com I clicked Sign in. The login page has no Google sign-in. I entered r.osha.n.187323@gmail.com and Microsoft said no account exists for it.
2. I clicked "Create one!", then Next, and Microsoft emailed a verification code.
3. I opened mail.google.com and signed in with the Google password. The email had code 952985.
4. I went back to signup.live.com, clicked Next again and typed the code into the six digit boxes (typed one digit per key press). It was accepted.
5. On "Add some details" I left the country as India, set a birthdate (March 15, 1985) and clicked Next.
6. On "Add your name" I entered First name Roshan and Last name Team, unticked the marketing email box and clicked Next.
7. Microsoft then showed "Account creation has been blocked. We have detected some unusual activity and have blocked the creation of this account."
8. I went back to partner.microsoft.com and clicked Sign in again. The sign-in page asked for the email as before, and there is still no Google option. The account was not created, so I stopped. I did not try to get around the block.

Recipe for another brand:
1. Open the sign-in page from partner.microsoft.com and click "Create one!".
2. Enter {brand.email} and click Next.
3. Read the code from {brand.email}'s Gmail and enter it digit by digit.
4. Fill country and birthdate, then enter first name {brand.name} and last name Team.
5. If the account is created, continue to the Edge Add-ons developer registration and the listing with {brand.url}, as the task describes.

This needs a Microsoft account that is not flagged. It is likely to hit the same block unless the account is created from a different network or device.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_press
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_press
19. mcp__browser__browser_look
20. mcp__browser__browser_click
21. mcp__browser__browser_press
22. mcp__browser__browser_press
23. mcp__browser__browser_press
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_look
27. mcp__browser__browser_look
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_click
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_type
38. mcp__browser__browser_type
39. mcp__browser__browser_click
40. mcp__browser__browser_click
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_goto
44. mcp__browser__browser_click
45. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
