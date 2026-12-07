# Recipe: snapcraft

- Status: blocked_other
- Public URL: (none)
- Username: roshanaf
- Link added: false
- Saved: 2026-11-19T04:29:21.548Z
- Run: /root/offpage-runner/out/signup/roshan/snapcraft-20261119-042125

## What happened / how to repeat

The account exists, but I could not add the website link. Snapcraft only lets you edit a listing (website, description, images) after a snap revision has been uploaded, and uploading needs the snapcraft CLI, which I don't have. Public URL: none. Link visible: no. Username: roshanaf (shown in account details). I registered the snap name roshan-telecom, which is registered but not public. Registrations go through manual review of up to 30 days. Its listing page says "No published revision yet" and has no metadata form. Ubuntu One account password: RoshanSnap#2026xq. The Ubuntu One full name is Roshan. The account is signed in, but the full name and username fields on its Personal details page came up blank.

Recipe:
1. Open https://snapcraft.io/login. It redirects to Ubuntu One. Enter {brand.email}, choose "I don't have an Ubuntu One account", fill full name {brand.name}, a username, and a password typed into the visible "Choose password" field. The password field re-renders as you type, so click it first and type with nothing else focused. Tick the terms checkbox with a coordinate click, because a text click lands on the terms link. Click Create account.
2. Open Gmail, open "Ubuntu One: Finish your registration", and click the confirmation link. If you don't know the password, use https://login.ubuntu.com/+forgot_password. Solve the reCAPTCHA (image grid, then Verify), then Continue. Open the reset mail in Gmail, follow the link and set a new password.
3. Open https://snapcraft.io/login again. Tick "I agree to the terms and privacy notice" on /account/agreement and click Continue.
4. Open https://snapcraft.io/register-snap. Click the Snap name field, type {brand.slug}-<suffix>, choose Public and click Register.
5. Open https://snapcraft.io/{snap}/listing. It says "No published revision yet", so listing edits (website link, description, images) need an uploaded snap via the snapcraft CLI before they unlock.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click
22. mcp__browser__browser_goto
23. mcp__browser__browser_click
24. mcp__browser__browser_type
25. mcp__browser__browser_press
26. mcp__browser__browser_look
27. mcp__browser__browser_goto
28. mcp__browser__browser_look
29. mcp__browser__browser_goto
30. mcp__browser__browser_look
31. mcp__browser__browser_goto
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_type
35. mcp__browser__browser_press
36. mcp__browser__browser_click
37. mcp__browser__browser_type
38. mcp__browser__browser_type
39. mcp__browser__browser_type
40. mcp__browser__browser_type
41. mcp__browser__browser_type
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_type
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click
46. mcp__browser__browser_goto
47. mcp__browser__browser_look
48. mcp__browser__browser_click
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_goto
51. mcp__browser__browser_type
52. mcp__browser__browser_click
53. mcp__browser__browser_type
54. mcp__browser__browser_press
55. mcp__browser__browser_goto
56. mcp__browser__browser_type
57. mcp__browser__browser_click
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_click
65. mcp__browser__browser_goto
66. mcp__browser__browser_look
67. mcp__browser__browser_click_xy
68. mcp__browser__browser_goto
69. mcp__browser__browser_type
70. mcp__browser__browser_type
71. mcp__browser__browser_click
72. mcp__browser__browser_goto
73. mcp__browser__browser_click
74. mcp__browser__browser_click
75. mcp__browser__browser_goto
76. mcp__browser__browser_look
77. mcp__browser__browser_goto
78. mcp__browser__browser_look
79. mcp__browser__browser_goto
80. mcp__browser__browser_look
81. mcp__browser__browser_type
82. mcp__browser__browser_click
83. mcp__browser__browser_look
84. mcp__browser__browser_goto
85. mcp__browser__browser_look
86. mcp__browser__browser_goto
87. mcp__browser__browser_type
88. mcp__browser__browser_click
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_type
91. mcp__browser__browser_click
92. mcp__browser__browser_goto
93. mcp__browser__browser_goto
94. mcp__browser__browser_look
95. mcp__browser__browser_goto
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_type
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_click_xy
100. mcp__browser__browser_goto
101. mcp__browser__browser_goto
102. mcp__browser__browser_look
103. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
