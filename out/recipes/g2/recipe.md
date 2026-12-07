# Recipe: g2

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:11:17.258Z
- Run: /root/offpage-runner/out/signup/roshan/g2-20261118-140032

## What happened / how to repeat

Not finished. No profile or website link exists yet. The browser tab crashed ("Target crashed") partway through, and goto, look and click all kept failing afterwards.

What happened:
1. https://www.g2.com/claim returns 404. The working path is https://sell.g2.com/create-a-profile -> Get Started -> https://my.g2.com/signup. That page offers only an email one-time login link, with no Google button.
2. I entered r.osha.n.187323@gmail.com and clicked "Email one-time login link". Gmail needed the Google password (nopassword143); I typed it and it signed in.
3. The G2 email link led to "Create Your Account" (first and last name), but Continue did nothing. After the link expired, it led to the full signup form instead.
4. On that form I filled email, First Name "Roshan", Last Name "Team" and a password I chose myself (RoshanG2-Profile#2026x), and ticked the Terms checkbox. The password hints only turned green after I pressed a key in the field, so typed values may not register until a real keypress. Enter submitted the form.
5. G2 then showed "Thank you for signing up! Check your email" with an 8-character code box. The Gmail message "G2 Email Verification" contained the code OVUM AXAI, and also a "Verify your email" button. Clicking the button crashed the tab before I could enter the code.

To resume: open https://my.g2.com/signup?login=true, request a login link or enter the code OVUM AXAI on the verification page, and then continue with onboarding (username, free plan, logo, product listing for Roshan with website https://www.roshan.af/, anchor "Roshan Afghanistan").

Reusable recipe:
1. Go to https://sell.g2.com/create-a-profile, click Get Started to reach my.g2.com/signup.
2. Click the Email field by coordinates, type {brand.email}, click "Email one-time login link".
3. Open https://mail.google.com, sign in with the Google password if asked, and open "G2 Email Verification".
4. Expand the newest message and click "Log-in to G2" or "Verify your email".
5. On the signup form, fill email, first name "{brand.name}", last name "Team" and a 12+ character password with upper and lower case and a digit. Press a key in the password field, tick the Terms box, then press Enter.
6. Type the 8-character code from the Gmail message into the verification page, then continue with onboarding.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_look
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_goto
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_click
27. mcp__browser__browser_look
28. mcp__browser__browser_press
29. mcp__browser__browser_goto
30. mcp__browser__browser_goto
31. mcp__browser__browser_click
32. mcp__browser__browser_look
33. mcp__browser__browser_type
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_type
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_type
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_type
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_type
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_look
46. mcp__browser__browser_goto
47. mcp__browser__browser_goto
48. mcp__browser__browser_look
49. mcp__browser__browser_goto
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_type
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_goto
54. mcp__browser__browser_click_xy
55. mcp__browser__browser_look
56. mcp__browser__browser_goto
57. mcp__browser__browser_look
58. mcp__browser__browser_look
59. mcp__browser__browser_goto
60. mcp__browser__browser_click
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_click
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_click
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_click
67. mcp__browser__browser_click
68. mcp__browser__browser_type
69. mcp__browser__browser_press
70. mcp__browser__browser_type
71. mcp__browser__browser_press
72. mcp__browser__browser_press
73. mcp__browser__browser_look
74. mcp__browser__browser_click
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_type
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_goto
79. mcp__browser__browser_click_xy
80. mcp__browser__browser_look
81. mcp__browser__browser_goto
82. mcp__browser__browser_click_xy
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_click
85. mcp__browser__browser_click_xy
86. mcp__browser__browser_type
87. mcp__browser__browser_click_xy
88. mcp__browser__browser_type
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_type
91. mcp__browser__browser_click_xy
92. mcp__browser__browser_type
93. mcp__browser__browser_click_xy
94. mcp__browser__browser_click
95. mcp__browser__browser_click_xy
96. mcp__browser__browser_click
97. mcp__browser__browser_click_xy
98. mcp__browser__browser_press
99. mcp__browser__browser_press
100. mcp__browser__browser_press
101. mcp__browser__browser_click
102. mcp__browser__browser_press
103. mcp__browser__browser_goto
104. mcp__browser__browser_look
105. mcp__browser__browser_click_xy
106. mcp__browser__browser_click
107. mcp__browser__browser_look
108. mcp__browser__browser_goto
109. mcp__browser__browser_goto
110. mcp__browser__browser_goto
111. mcp__browser__browser_click
112. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
