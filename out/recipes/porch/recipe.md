# Recipe: porch

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:54:21.116Z
- Run: /root/offpage-runner/out/signup/roshan/porch-20261118-144425

## What happened / how to repeat

The account was not created, so there is no profile, no public URL and no website link. Signup on porch.com needs an emailed one-time code, and I could not enter a valid one with only one browser tab.

What I tried:
1. The script stopped on pro.porch.com/how-it-works, which is a consumer page with no business listing form. Its "Sign Up" link went to porch.com/signup. Later, pro.porch.com/ returned a 502 Server Error.
2. The form (First name, Last name, Phone, Email, Password, Confirm password) only took input when I clicked each field by coordinates and then typed. Selector and label clicks timed out. I used first name "Roshan", last name "Team", phone +93 79 997 1333, email r.osha.n.187323@gmail.com and the given password, then clicked SIGN UP.
3. A modal then asked for a code emailed to r.osha.n.187323@gmail.com. Porch emailed a code ("Sign in to Porch") each time I submitted the form, and only the newest code works.
4. I had to leave the page to read the code in Gmail, because I only have one tab (Ctrl+T and links did not give me a second one). Leaving closed the modal. Resubmitting the form sent a new code that replaced the one I had just read. Codes 415319 and 241226 were rejected as "Invalid OTP code". I did not try the newest code, 017807. I went round this loop three times.
5. Logging in with the email and password failed with "The username or password is incorrect", so the account was never created.

Reusable recipe, if a second tab or an inbox that can be read without leaving the page is available:
1. Open https://porch.com/signup.
2. Click each field by coordinates, then type {brand.name}, a last name, {brand.phone}, {brand.email}, the password and the password again.
3. Click SIGN UP.
4. In a second tab, open Gmail and read the newest "Sign in to Porch" code.
5. Type the code in the modal and click VERIFY.
6. Continue to the profile and website link, which I did not see. I also did not find any pro/business listing form.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_type
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_type
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_type
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_type
21. mcp__browser__browser_click
22. mcp__browser__browser_look
23. mcp__browser__browser_goto
24. mcp__browser__browser_goto
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_type
28. mcp__browser__browser_click
29. mcp__browser__browser_type
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_type
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_type
35. mcp__browser__browser_click
36. mcp__browser__browser_goto
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_type
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_type
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_type
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_type
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_type
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_type
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_goto
51. mcp__browser__browser_look
52. mcp__browser__browser_click
53. mcp__browser__browser_click
54. mcp__browser__browser_click
55. mcp__browser__browser_goto
56. mcp__browser__browser_look
57. mcp__browser__browser_goto
58. mcp__browser__browser_click
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_type
62. mcp__browser__browser_press
63. mcp__browser__browser_look
64. mcp__browser__browser_goto
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_look
67. mcp__browser__browser_click
68. mcp__browser__browser_goto
69. mcp__browser__browser_click_xy
70. mcp__browser__browser_type
71. mcp__browser__browser_click_xy
72. mcp__browser__browser_type
73. mcp__browser__browser_click_xy
74. mcp__browser__browser_type
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_type
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_type
79. mcp__browser__browser_click_xy
80. mcp__browser__browser_type
81. mcp__browser__browser_click_xy
82. mcp__browser__browser_type
83. mcp__browser__browser_click
84. mcp__browser__browser_press
85. mcp__browser__browser_goto
86. mcp__browser__browser_look
87. mcp__browser__browser_click
88. mcp__browser__browser_click_xy
89. mcp__browser__browser_goto
90. mcp__browser__browser_click_xy
91. mcp__browser__browser_type
92. mcp__browser__browser_click_xy
93. mcp__browser__browser_type
94. mcp__browser__browser_click_xy
95. mcp__browser__browser_type
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_type
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_type
100. mcp__browser__browser_click_xy
101. mcp__browser__browser_type
102. mcp__browser__browser_click_xy
103. mcp__browser__browser_type
104. mcp__browser__browser_click
105. mcp__browser__browser_goto
106. mcp__browser__browser_click_xy
107. mcp__browser__browser_click_xy
108. mcp__browser__browser_goto
109. mcp__browser__browser_press
110. mcp__browser__browser_goto
111. mcp__browser__browser_goto
112. mcp__browser__browser_click
113. mcp__browser__browser_goto
114. mcp__browser__browser_click_xy
115. mcp__browser__browser_type
116. mcp__browser__browser_click_xy
117. mcp__browser__browser_type
118. mcp__browser__browser_click
119. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
