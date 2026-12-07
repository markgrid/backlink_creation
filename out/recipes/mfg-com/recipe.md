# Recipe: mfg-com

- Status: done
- Public URL: https://app.mfg.com/#/supplier/profile
- Username: r.osha.n.187323@gmail.com
- Link added: true
- Saved: 2026-11-19T03:16:43.271Z
- Run: /root/offpage-runner/out/signup/roshan/mfg-com-20261119-030135

## What happened / how to repeat

Account created and company profile filled, but the public directory page is not live yet. MFG says "Your profile has been sent for review", so the public URL is pending. The website link is visible only on the logged-in profile at https://app.mfg.com/#/supplier/profile. It is plain text inside the Company Description ("Official website: https://www.roshan.af/"), not a clickable anchor. MFG has no separate website field. Username: no username field exists; the login is r.osha.n.187323@gmail.com. The profile name is "Roshan". The site password I set is Roshan#Mfg2026x. No email confirmation was needed. I picked "Engineering & Design Services" as the closest capability because the site has no telecom category, and I left the employee-count dropdown at an arbitrary value, so both may need correcting. I did not upload the cover banner because there was no slot for it.

Recipe:
1. Open https://www.mfg.com/get-leads/ (reached via Get Started > Find Jobs > Register as a Manufacturer).
2. Fill Email={brand.email}, First Name={brand.name}, Last Name=Team, Phone={brand.phone}, Company Name={brand.name}. Set Country={brand.country} and Number of Employees. The selects only take keyboard input: click the select, press ArrowDown, then Enter. Set a strong password and click Register Now. It shows "Creating your account..." and then "That email address already exist" on a second try, which means the account was created.
3. Sign in at https://app.mfg.com/#/auth/login/simple. Click the fields by coordinates, type, and press Enter. The wp-login.php page gave "Invalid login details" for the same credentials.
4. On the dashboard, click "Get Started" under "Create your Company Profile". Upload the logo (browse your files / file input), fill Address={brand.address}, City={brand.city}, Postal Code={brand.postal}, State (pick the matching option from the dropdown, e.g. Kabul), and Company Description={unique bio text including {brand.url}}. Click Save.
5. Click Profile in the left menu, open the Capabilities tab, click Add Capabilities, pick the closest category, and click Save.
6. Click Publish Public Profile, then Submit for Publishing. The profile goes to review. Once approved it should appear in the Manufacturer Directory.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_look
17. mcp__browser__browser_press
18. mcp__browser__browser_press
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_press
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_press
27. mcp__browser__browser_click
28. mcp__browser__browser_type
29. mcp__browser__browser_click
30. mcp__browser__browser_look
31. mcp__browser__browser_goto
32. mcp__browser__browser_goto
33. mcp__browser__browser_click
34. mcp__browser__browser_type
35. mcp__browser__browser_press
36. mcp__browser__browser_look
37. mcp__browser__browser_goto
38. mcp__browser__browser_look
39. mcp__browser__browser_goto
40. mcp__browser__browser_look
41. mcp__browser__browser_click
42. mcp__browser__browser_click
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_type
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_type
47. mcp__browser__browser_press
48. mcp__browser__browser_goto
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_type
51. mcp__browser__browser_type
52. mcp__browser__browser_type
53. mcp__browser__browser_type
54. mcp__browser__browser_type
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_press
57. mcp__browser__browser_press
58. mcp__browser__browser_press
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_press
61. mcp__browser__browser_press
62. mcp__browser__browser_type
63. mcp__browser__browser_click
64. mcp__browser__browser_click_xy
65. mcp__browser__browser_press
66. mcp__browser__browser_press
67. mcp__browser__browser_click
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_press
70. mcp__browser__browser_press
71. mcp__browser__browser_click
72. mcp__browser__browser_click
73. mcp__browser__browser_goto
74. mcp__browser__browser_look
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_type
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_type
79. mcp__browser__browser_click_xy
80. mcp__browser__browser_type
81. mcp__browser__browser_type
82. mcp__browser__browser_click
83. mcp__browser__browser_look
84. mcp__browser__browser_click
85. mcp__browser__browser_click_xy
86. mcp__browser__browser_type
87. mcp__browser__browser_click_xy
88. mcp__browser__browser_type
89. mcp__browser__browser_press
90. mcp__browser__browser_look
91. mcp__browser__browser_click
92. mcp__browser__browser_click
93. mcp__browser__browser_upload
94. mcp__browser__browser_click
95. mcp__browser__browser_upload
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_type
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_type
100. mcp__browser__browser_click_xy
101. mcp__browser__browser_type
102. mcp__browser__browser_click_xy
103. mcp__browser__browser_type
104. mcp__browser__browser_click_xy
105. mcp__browser__browser_type
106. mcp__browser__browser_click
107. mcp__browser__browser_click_xy
108. mcp__browser__browser_press
109. mcp__browser__browser_click
110. mcp__browser__browser_click_xy
111. mcp__browser__browser_click
112. mcp__browser__browser_click
113. mcp__browser__browser_click
114. mcp__browser__browser_click
115. mcp__browser__browser_look
116. mcp__browser__browser_goto
117. mcp__browser__browser_click
118. mcp__browser__browser_click_xy
119. mcp__browser__browser_click_xy
120. mcp__browser__browser_click
121. mcp__browser__browser_click_xy
122. mcp__browser__browser_click
123. mcp__browser__browser_click_xy
124. mcp__browser__browser_click
125. mcp__browser__browser_click
126. mcp__browser__browser_click
127. mcp__browser__browser_click
128. mcp__browser__browser_click
129. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
