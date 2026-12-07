# Recipe: alignable

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T19:48:07.902Z
- Run: /root/offpage-runner/out/signup/roshan/alignable-20261118-193432

## What happened / how to repeat

Alignable did not let this account in, so no profile or website link was created. After the magic-link sign-in, the site redirected to https://www.alignable.com/biz/foreign_signups, which said "Alignable is available only in the US and Canada." The site's Terms say the same: membership is limited to businesses in the US or Canada.

What I tried:
1. The /join URL ended in a stray period, which gave a 404. /join without the period redirected to an unrelated community page. I used the homepage "Get Started Free" button instead, which opened /onboarding/welcome.
2. Typed {brand.email} into the Email field, ticked the Terms box, and solved several reCAPTCHA image challenges (fire hydrants, crosswalks, cars, buses). The form then said "This email is already associated with an Alignable account."
3. Clicked Login, which opened /biz_users/sign_in. Typed {brand.email}, solved the reCAPTCHA (bicycles), and clicked Next. The page said "Check your email".
4. In Gmail (already signed in), searched subject:"Sign-in link for Alignable", opened the message from noreply@email.alignable.com, and clicked "Sign in to Alignable". This landed on the US/Canada-only page.

No username was set and no public URL exists. The website link is not visible anywhere. The Google password was not needed.

Reusable recipe:
1. Open the homepage, click "Get Started Free", and fill Email with {brand.email}.
2. Tick the Terms box and solve the reCAPTCHA. If it says the email already exists, click Login.
3. On the sign-in page, fill {brand.email}, solve the reCAPTCHA, and click Next to get the magic link.
4. Open Gmail, search for the "Sign-in link for Alignable" message, and click "Sign in to Alignable".
5. If the result is /biz/foreign_signups, the site only accepts US or Canada businesses, so stop.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_goto
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_look
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_look
24. mcp__browser__browser_click
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_look
35. mcp__browser__browser_click
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_click
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_click
50. mcp__browser__browser_click
51. mcp__browser__browser_look
52. mcp__browser__browser_look
53. mcp__browser__browser_click
54. mcp__browser__browser_type
55. mcp__browser__browser_click
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_click
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_press
60. mcp__browser__browser_press
61. mcp__browser__browser_click
62. mcp__browser__browser_type
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_click
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_press
67. mcp__browser__browser_press
68. mcp__browser__browser_press
69. mcp__browser__browser_goto
70. mcp__browser__browser_click
71. mcp__browser__browser_type
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_click
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_click
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_click
78. mcp__browser__browser_type
79. mcp__browser__browser_click_xy
80. mcp__browser__browser_click
81. mcp__browser__browser_click_xy
82. mcp__browser__browser_click_xy
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_click_xy
85. mcp__browser__browser_click_xy
86. mcp__browser__browser_click_xy
87. mcp__browser__browser_click_xy
88. mcp__browser__browser_click_xy
89. mcp__browser__browser_goto
90. mcp__browser__browser_look
91. mcp__browser__browser_goto
92. mcp__browser__browser_look
93. mcp__browser__browser_click
94. mcp__browser__browser_look
95. mcp__browser__browser_click
96. mcp__browser__browser_look
97. mcp__browser__browser_click
98. mcp__browser__browser_look
99. mcp__browser__browser_goto
100. mcp__browser__browser_click
101. mcp__browser__browser_click_xy
102. mcp__browser__browser_click
103. mcp__browser__browser_look
104. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
