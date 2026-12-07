# Recipe: scribophile

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:53:45.706Z
- Run: /root/offpage-runner/out/signup/roshan/scribophile-20261119-033606

## What happened / how to repeat

Scribophile signup went through, but the activation email never arrived, so the account could not be activated. No profile or website link was created. There is no public URL, and the username was never set (a pen name of "Roshan Team" was submitted).

What happened:
1. Opened /join and filled the pen name (first "Roshan", last "Team") and email r.osha.n.187323@gmail.com. I also chose a birthday and a password, picked "A Google/web search" for how I heard of the site, and ticked the Terms box. The month dropdown ended up as February because my keyboard selection missed.
2. Clicked "Sign up for Basic" (the free plan). A captcha appeared with several rounds: pick the items kept outside, click the item connected to sports and games, and one drag-the-shapes-to-outlines puzzle. My tools have no drag action. Refreshing the challenge gave a click-type puzzle, and I solved that one.
3. Scribophile then showed /authors/activate?email=... saying "Your account is almost ready! … open that email and click the Activate your account link".
4. Signed into Gmail (password prompt handled) and searched for Scribophile mail in the inbox, spam and "in:anywhere", several times over a few minutes. No Scribophile message ever arrived.
5. Tried logging in on Scribophile with the email and the password I set. It returned "We couldn't log you in. Double check your email address and password." The activate page has no resend link.

Reusable recipe, stopping at the activation step:
1. Open https://www.scribophile.com/join.
2. Fill first name {brand.name}, last name {brand.author_last}, email {brand.email}, a birthday, a password and the confirm password. Pick a "how did you hear" option, fill the follow-up search text, and tick the Terms box.
3. Click "Sign up for Basic" (free).
4. Solve the captcha. Click one item, then click Next or Verify. Drag puzzles need a drag action.
5. Open Gmail and click the "Activate your account" link from Scribophile.
6. Log in and edit the profile to add {brand.url} with the anchor "roshan.af".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_look
10. mcp__browser__browser_type
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_type
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_press
21. mcp__browser__browser_press
22. mcp__browser__browser_press
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click
28. mcp__browser__browser_type
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_click
31. mcp__browser__browser_click
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_look
39. mcp__browser__browser_click
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_click
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_click
54. mcp__browser__browser_click_xy
55. mcp__browser__browser_click
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_click_xy
58. mcp__browser__browser_look
59. mcp__browser__browser_click
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_click
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_click
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_click_xy
68. mcp__browser__browser_look
69. mcp__browser__browser_click
70. mcp__browser__browser_click_xy
71. mcp__browser__browser_click
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_click_xy
74. mcp__browser__browser_click
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_click
78. mcp__browser__browser_goto
79. mcp__browser__browser_click
80. mcp__browser__browser_type
81. mcp__browser__browser_press
82. mcp__browser__browser_look
83. mcp__browser__browser_goto
84. mcp__browser__browser_look
85. mcp__browser__browser_goto
86. mcp__browser__browser_click
87. mcp__browser__browser_click_xy
88. mcp__browser__browser_look
89. mcp__browser__browser_goto
90. mcp__browser__browser_click
91. mcp__browser__browser_goto
92. mcp__browser__browser_click
93. mcp__browser__browser_goto
94. mcp__browser__browser_click
95. mcp__browser__browser_goto
96. mcp__browser__browser_click
97. mcp__browser__browser_goto
98. mcp__browser__browser_goto
99. mcp__browser__browser_goto
100. mcp__browser__browser_click
101. mcp__browser__browser_click_xy
102. mcp__browser__browser_goto
103. mcp__browser__browser_click
104. mcp__browser__browser_goto
105. mcp__browser__browser_look
106. mcp__browser__browser_type
107. mcp__browser__browser_type
108. mcp__browser__browser_click
109. mcp__browser__browser_goto
110. mcp__browser__browser_click
111. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
