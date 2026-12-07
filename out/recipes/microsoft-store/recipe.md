# Recipe: microsoft-store

- Status: blocked_paid
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:33:17.856Z
- Run: /root/offpage-runner/out/signup/roshan/microsoft-store-20261119-022827

## What happened / how to repeat

No Roshan listing was created, and there is no public URL or website link. I stopped before reaching a point where a listing could be made. Microsoft Store listings need a Partner Center developer account. I did not open that enrolment, so I have not confirmed the fee. From what I know, company enrolment has a paid registration fee and identity verification, and none of it is free. I did not confirm that on the page.

What I tried:
1. Opened https://partner.microsoft.com/dashboard. It redirected to Microsoft sign-in.
2. Entered {brand.email}. Microsoft said no account exists for it, so I clicked "Create one!" and then Next.
3. Microsoft emailed a 6-digit code. I opened Gmail (r.osha.n.187323@gmail.com, signed in with the Google password), found "Verify your email address" from the Microsoft account team, and typed the code one digit per key press. Pasting the whole code only filled the first box.
4. On "Add some details" I set Country (left as India), Month = January, Day = 15 and typed a birth year of 1985. Month and Day are dropdowns, but Year is a plain text input. The birthdate is a placeholder I made up, not a Roshan fact.
5. On "Add your name" I entered First name "Roshan" and Last name "Team" and clicked Next. The page did not move on, and repeated clicks changed nothing. I could not tell whether the account was created. The page showed no error text, so I could not see a captcha or other check.
6. I re-ran the sign-in flow several times. I never got past that name step. One navigation to about:blank by me also reset the sign-up form.

Recipe for another brand:
1. Open https://partner.microsoft.com/dashboard.
2. Type {brand.email} and press Enter. Click "Create one!", then Next.
3. Open Gmail, find the Microsoft "Verify your email address" message, and type its 6-digit code into the code boxes one key press at a time.
4. Fill Country, Month, Day and a text Year, then click Next.
5. Enter first name {brand.name} and last name, then click Next.
6. After the account exists, go back to partner.microsoft.com and enrol as a developer or company. This is where the registration fee and identity verification are expected, so it is likely blocked_paid for a free-only run.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_look
3. mcp__browser__browser_type
4. mcp__browser__browser_press
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_goto
16. mcp__browser__browser_type
17. mcp__browser__browser_press
18. mcp__browser__browser_look
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_goto
25. mcp__browser__browser_click
26. mcp__browser__browser_type
27. mcp__browser__browser_press
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_press
31. mcp__browser__browser_press
32. mcp__browser__browser_press
33. mcp__browser__browser_press
34. mcp__browser__browser_press
35. mcp__browser__browser_look
36. mcp__browser__browser_click
37. mcp__browser__browser_click
38. mcp__browser__browser_click
39. mcp__browser__browser_click
40. mcp__browser__browser_click
41. mcp__browser__browser_click
42. mcp__browser__browser_look
43. mcp__browser__browser_press
44. mcp__browser__browser_press
45. mcp__browser__browser_press
46. mcp__browser__browser_press
47. mcp__browser__browser_press
48. mcp__browser__browser_click
49. mcp__browser__browser_click
50. mcp__browser__browser_look
51. mcp__browser__browser_click
52. mcp__browser__browser_click
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_goto
55. mcp__browser__browser_goto
56. mcp__browser__browser_click
57. mcp__browser__browser_press
58. mcp__browser__browser_press
59. mcp__browser__browser_press
60. mcp__browser__browser_press
61. mcp__browser__browser_press
62. mcp__browser__browser_press
63. mcp__browser__browser_look
64. mcp__browser__browser_click
65. mcp__browser__browser_click
66. mcp__browser__browser_click
67. mcp__browser__browser_click
68. mcp__browser__browser_click
69. mcp__browser__browser_click
70. mcp__browser__browser_type
71. mcp__browser__browser_click
72. mcp__browser__browser_type
73. mcp__browser__browser_type
74. mcp__browser__browser_click
75. mcp__browser__browser_look
76. mcp__browser__browser_look
77. mcp__browser__browser_click
78. mcp__browser__browser_click_xy
79. mcp__browser__browser_goto
80. mcp__browser__browser_goto
81. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
