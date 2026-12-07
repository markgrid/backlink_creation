# Recipe: freelancer-com

- Status: done
- Public URL: https://www.freelancer.com/u/roshana465
- Username: roshana465
- Link added: true
- Saved: 2026-11-19T03:15:55.624Z
- Run: /root/offpage-runner/out/signup/roshan/freelancer-com-20261119-030816

## What happened / how to repeat

Account created, logo uploaded, and the profile summary with the website link saved. The link shows in the logged-in view at https://www.freelancer.com/u/roshana465. Freelancer says public updates can take up to 24 hours to show to signed-out visitors, and I did not check the signed-out view. The email address is still unverified. The cover photo needs a paid plan, so I skipped it. The link is plain text ("Roshan https://www.roshan.af/") in the summary, because there is no separate website field.

Username: roshan, roshanaf and roshanofficial were taken; roshanafghanistan is over the 16-character limit. I used the suggested roshana465.

Recipe:
1. Open https://www.freelancer.com/signup. Google sign-in popup did not persist a session, so use the form instead.
2. Fill First Name {brand.name}, Last Name (any word, e.g. Afghanistan), Email {brand.email}, Password (a new strong password). Tick the agree checkbox and click Join Freelancer.
3. On "Choose a username", type the handle and click Next. Names must be 3–16 letters/digits and are often taken, so use a suggested one if needed.
4. Pick "Earn money freelancing" on the account-type screen. The redirect spinner can hang; open https://www.freelancer.com/u/{username} directly and wait for it to render.
5. Click the pencil on the avatar and upload the logo file ({brand.logo}) into the file input. Click "Set as profile picture".
6. Click Edit profile. Set Hourly rate to 10 (the minimum is 2) and Professional headline to at most 50 characters ({brand.short_tagline}). Put the bio plus "Roshan {brand.url}" in Summary. Click Save changes.
7. Reload /u/{username} and confirm the link text appears in the summary.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_goto
11. mcp__browser__browser_goto
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_type
22. mcp__browser__browser_type
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click
27. mcp__browser__browser_type
28. mcp__browser__browser_click
29. mcp__browser__browser_type
30. mcp__browser__browser_click
31. mcp__browser__browser_look
32. mcp__browser__browser_goto
33. mcp__browser__browser_look
34. mcp__browser__browser_click
35. mcp__browser__browser_type
36. mcp__browser__browser_type
37. mcp__browser__browser_click
38. mcp__browser__browser_goto
39. mcp__browser__browser_look
40. mcp__browser__browser_goto
41. mcp__browser__browser_type
42. mcp__browser__browser_type
43. mcp__browser__browser_type
44. mcp__browser__browser_type
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_click
47. mcp__browser__browser_type
48. mcp__browser__browser_click
49. mcp__browser__browser_type
50. mcp__browser__browser_click
51. mcp__browser__browser_type
52. mcp__browser__browser_click
53. mcp__browser__browser_type
54. mcp__browser__browser_click
55. mcp__browser__browser_click
56. mcp__browser__browser_look
57. mcp__browser__browser_goto
58. mcp__browser__browser_look
59. mcp__browser__browser_goto
60. mcp__browser__browser_look
61. mcp__browser__browser_goto
62. mcp__browser__browser_goto
63. mcp__browser__browser_look
64. mcp__browser__browser_goto
65. mcp__browser__browser_look
66. mcp__browser__browser_goto
67. mcp__browser__browser_click
68. mcp__browser__browser_look
69. mcp__browser__browser_click
70. mcp__browser__browser_click
71. mcp__browser__browser_goto
72. mcp__browser__browser_look
73. mcp__browser__browser_click
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_click
76. mcp__browser__browser_goto
77. mcp__browser__browser_goto
78. mcp__browser__browser_goto
79. mcp__browser__browser_goto
80. mcp__browser__browser_look
81. mcp__browser__browser_goto
82. mcp__browser__browser_look
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_goto
85. mcp__browser__browser_look
86. mcp__browser__browser_goto
87. mcp__browser__browser_look
88. mcp__browser__browser_look
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_look
91. mcp__browser__browser_click_xy
92. mcp__browser__browser_click_xy
93. mcp__browser__browser_look
94. mcp__browser__browser_goto
95. mcp__browser__browser_look
96. mcp__browser__browser_look
97. mcp__browser__browser_look
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_upload
100. mcp__browser__browser_upload
101. mcp__browser__browser_look
102. mcp__browser__browser_click
103. mcp__browser__browser_click
104. mcp__browser__browser_click_xy
105. mcp__browser__browser_press
106. mcp__browser__browser_click_xy
107. mcp__browser__browser_type
108. mcp__browser__browser_type
109. mcp__browser__browser_type
110. mcp__browser__browser_click
111. mcp__browser__browser_type
112. mcp__browser__browser_click
113. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
