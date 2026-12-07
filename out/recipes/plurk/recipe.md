# Recipe: plurk

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:12:23.792Z
- Run: /root/offpage-runner/out/signup/roshan/plurk-20261118-130340

## What happened / how to repeat

Plurk signup (https://www.plurk.com/signup) is blocked by a Cloudflare Turnstile "Verify you are human" checkbox. I could not pass it, so no account was created and there is no public URL, username or website link.

What I tried:
1. Opened /portal/ and clicked "Register your plurk account for free". The signup form has no Google sign-in. It asks for email, password, nickname, date of birth (native selects) and a terms checkbox, then Turnstile.
2. Filled email r.osha.n.187323@gmail.com and a password I chose. The nickname "roshan" was already taken, so I used "roshanaf", which was accepted. I set date of birth to 1990 / May / 5 by clicking each select and typing a value plus Enter. I ticked the terms checkbox.
3. Clicked the Turnstile checkbox several times (including a page reload and a fresh form). It showed "Verifying..." briefly, then went back to unchecked. Clicking "Sign up at Plurk!" gave "Unknown error happened, please try again".

Recipe for another brand, if Turnstile passes:
1. Open https://www.plurk.com/signup.
2. Fill Email {brand.email}, Password {password}, Nickname {handle}. If it shows "is already taken", try the next handle.
3. Click each of Year, Month and Day, type a value and press Enter.
4. Tick the terms checkbox, pass Turnstile, then click "Sign up at Plurk!".
5. Confirm the email, finish onboarding, and add {brand.url} and {brand.bio} to the profile.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_press
16. mcp__browser__browser_press
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click
19. mcp__browser__browser_press
20. mcp__browser__browser_press
21. mcp__browser__browser_press
22. mcp__browser__browser_press
23. mcp__browser__browser_press
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_press
27. mcp__browser__browser_press
28. mcp__browser__browser_press
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_press
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_press
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click
35. mcp__browser__browser_click
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_press
38. mcp__browser__browser_press
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_press
41. mcp__browser__browser_press
42. mcp__browser__browser_click
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_press
45. mcp__browser__browser_press
46. mcp__browser__browser_press
47. mcp__browser__browser_press
48. mcp__browser__browser_press
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_press
51. mcp__browser__browser_press
52. mcp__browser__browser_click
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_press
55. mcp__browser__browser_press
56. mcp__browser__browser_click
57. mcp__browser__browser_click_xy
58. mcp__browser__browser_click
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_click
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_click
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_look
65. mcp__browser__browser_click
66. mcp__browser__browser_click
67. mcp__browser__browser_goto
68. mcp__browser__browser_type
69. mcp__browser__browser_type
70. mcp__browser__browser_type
71. mcp__browser__browser_click
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_click
74. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
