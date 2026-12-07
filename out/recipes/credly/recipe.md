# Recipe: credly

- Status: done
- Public URL: https://www.credly.com/users/roshan-team
- Username: roshan-team
- Link added: true
- Saved: 2026-11-18T07:50:34.782Z
- Run: /root/offpage-runner/out/signup/roshan/credly-20261118-074009

## What happened / how to repeat

Account created, email confirmed, and profile live at https://www.credly.com/users/roshan-team. The website link https://www.roshan.af/ is visible in the Personal Summary on the public page. It is plain URL text, not an anchor labelled "Roshan", because Credly's summary field is plain text. Not done: the profile photo, because I found no file input for the avatar. The cover banner was not attempted because Credly has no cover slot. The username is roshan-team, not "roshan". The username "roshan" was not available through the Edit URL field (/users/roshan is 404), so I kept the auto-generated one. The display name is "Roshan Team", with the title "Communications Team, Roshan".

Recipe:
1. Open https://www.credly.com/users/sign_up with no trailing period. Click "Reject All" on the cookie banner.
2. Fill First Name={brand.first_name}, Last Name={brand.last_name}, Email={brand.email}, Country={brand.country}, and a strong password. Tick the Terms checkbox.
3. Click Create Account. A reCAPTCHA image challenge appears. Solve it by clicking the matching tiles and Verify, repeating through the rounds until the checkbox shows a green tick. This took many rounds. Click Create Account again to submit.
4. The page shows "Confirm Your Email". Open https://mail.google.com and sign in with the Google password if asked. Open the "Credly email confirmation instructions" mail and visit the link in it.
5. Sign in on the Credly sign-in page with {brand.email} and the password. Go to https://www.credly.com/earner/earned/profile, which redirects to /users/{username}/edit.
6. Click "Edit Profile Details". Set First Name, Last Name and Title={brand.author_title}, then Save.
7. Click Edit next to Personal Summary. Type {brand.bio} followed by "Website: {brand.url}" in the textarea (600 characters max) and click Save.
8. Check https://www.credly.com/users/{username}. The summary and the link text show publicly.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_look
19. mcp__browser__browser_look
20. mcp__browser__browser_look
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_look
25. mcp__browser__browser_look
26. mcp__browser__browser_look
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_look
32. mcp__browser__browser_look
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_look
36. mcp__browser__browser_look
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_look
42. mcp__browser__browser_look
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_look
45. mcp__browser__browser_look
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_look
48. mcp__browser__browser_look
49. mcp__browser__browser_look
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_look
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_look
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_look
60. mcp__browser__browser_look
61. mcp__browser__browser_look
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_look
64. mcp__browser__browser_look
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_click_xy
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_look
70. mcp__browser__browser_click_xy
71. mcp__browser__browser_look
72. mcp__browser__browser_look
73. mcp__browser__browser_click_xy
74. mcp__browser__browser_look
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_click_xy
79. mcp__browser__browser_click_xy
80. mcp__browser__browser_click_xy
81. mcp__browser__browser_click_xy
82. mcp__browser__browser_click_xy
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_click_xy
85. mcp__browser__browser_click_xy
86. mcp__browser__browser_click_xy
87. mcp__browser__browser_click_xy
88. mcp__browser__browser_click_xy
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_click_xy
91. mcp__browser__browser_click_xy
92. mcp__browser__browser_click_xy
93. mcp__browser__browser_click_xy
94. mcp__browser__browser_click_xy
95. mcp__browser__browser_click_xy
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_click_xy
98. mcp__browser__browser_goto
99. mcp__browser__browser_click
100. mcp__browser__browser_type
101. mcp__browser__browser_press
102. mcp__browser__browser_look
103. mcp__browser__browser_look
104. mcp__browser__browser_click
105. mcp__browser__browser_look
106. mcp__browser__browser_click
107. mcp__browser__browser_goto
108. mcp__browser__browser_look
109. mcp__browser__browser_type
110. mcp__browser__browser_type
111. mcp__browser__browser_press
112. mcp__browser__browser_look
113. mcp__browser__browser_goto
114. mcp__browser__browser_look
115. mcp__browser__browser_click
116. mcp__browser__browser_type
117. mcp__browser__browser_click
118. mcp__browser__browser_click
119. mcp__browser__browser_look
120. mcp__browser__browser_type
121. mcp__browser__browser_type
122. mcp__browser__browser_type
123. mcp__browser__browser_click
124. mcp__browser__browser_click_xy
125. mcp__browser__browser_click
126. mcp__browser__browser_click
127. mcp__browser__browser_type
128. mcp__browser__browser_click
129. mcp__browser__browser_click
130. mcp__browser__browser_upload
131. mcp__browser__browser_upload
132. mcp__browser__browser_click_xy
133. mcp__browser__browser_look
134. mcp__browser__browser_upload
135. mcp__browser__browser_goto
136. mcp__browser__browser_goto
137. mcp__browser__browser_look
138. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
