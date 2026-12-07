# Recipe: jetbrains-marketplace

- Status: done
- Public URL: https://plugins.jetbrains.com/vendor/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-19T03:01:25.202Z
- Run: /root/offpage-runner/out/signup/roshan/jetbrains-marketplace-20261119-023730

## What happened / how to repeat

The vendor page is live at https://plugins.jetbrains.com/vendor/roshanaf. It shows the website link www.roshan.af, which points to https://www.roshan.af/. The link text is the site's own rendering of the URL. The vendor form has no anchor-text field, so "Roshan 4G network" is not the visible text. I did not upload a logo or cover image, because the vendor form has no image slot. The vendor ID is roshanaf because "roshan" was already taken. The account display name is "roshan". I have not confirmed the description text on the public page. It sits under "More...", which I did not open.

Recipe:
1. Open https://plugins.jetbrains.com/ and accept the cookie banner. Click Sign In, then the Google icon. Pick {brand.email}, type the Google password if asked, and click Continue. This creates the Marketplace account.
2. Open /author/me. Tick "I've read and agree" and click Accept on the Marketplace Agreement.
3. Go to Vendors > Create new Vendor (https://plugins.jetbrains.com/vendor/new). Accept the Developer Agreement the same way.
4. Click "Add more details to your vendor profile" first, then select the Trader radio, because expanding or switching later clears typed values.
5. Fill Public Vendor Name = {brand.name} and Vendor ID = {brand.handle}. If the ID is taken, try the next handle.
6. Fill Phone = {brand.phone}, Address = {brand.address}, ZIP = {brand.postal}, City = {brand.city}, Email = {brand.email}, Website = {brand.url} and Description = {brand.bio}. State is disabled.
7. For Country, click the dropdown, type the first letters of {brand.country}, and press Enter. Repeat once, because the first Enter does not stick.
8. Click Create Vendor. The result is /vendor/{brand.handle} with the website link visible.

Tool quirk: tools that time out may still have typed the text. Confirm by submitting and reading the validation messages.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_goto
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_look
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_click
22. mcp__browser__browser_look
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_type
30. mcp__browser__browser_type
31. mcp__browser__browser_click
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_type
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_type
42. mcp__browser__browser_press
43. mcp__browser__browser_click
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_type
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_type
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_type
50. mcp__browser__browser_type
51. mcp__browser__browser_type
52. mcp__browser__browser_type
53. mcp__browser__browser_type
54. mcp__browser__browser_click
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_type
57. mcp__browser__browser_press
58. mcp__browser__browser_click
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_press
61. mcp__browser__browser_press
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_type
64. mcp__browser__browser_press
65. mcp__browser__browser_click
66. mcp__browser__browser_type
67. mcp__browser__browser_click
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_look
70. mcp__browser__browser_goto
71. mcp__browser__browser_goto
72. mcp__browser__browser_type
73. mcp__browser__browser_type
74. mcp__browser__browser_click
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_type
77. mcp__browser__browser_type
78. mcp__browser__browser_type
79. mcp__browser__browser_type
80. mcp__browser__browser_type
81. mcp__browser__browser_goto
82. mcp__browser__browser_click_xy
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_click_xy
85. mcp__browser__browser_type
86. mcp__browser__browser_click_xy
87. mcp__browser__browser_type
88. mcp__browser__browser_type
89. mcp__browser__browser_type
90. mcp__browser__browser_type
91. mcp__browser__browser_type
92. mcp__browser__browser_type
93. mcp__browser__browser_click_xy
94. mcp__browser__browser_type
95. mcp__browser__browser_press
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_type
98. mcp__browser__browser_press
99. mcp__browser__browser_type
100. mcp__browser__browser_click
101. mcp__browser__browser_type
102. mcp__browser__browser_type
103. mcp__browser__browser_click
104. mcp__browser__browser_type
105. mcp__browser__browser_click
106. mcp__browser__browser_type
107. mcp__browser__browser_type
108. mcp__browser__browser_click_xy
109. mcp__browser__browser_goto
110. mcp__browser__browser_goto
111. mcp__browser__browser_look
112. mcp__browser__browser_goto
113. mcp__browser__browser_look
114. mcp__browser__browser_click
115. mcp__browser__browser_click_xy
116. mcp__browser__browser_click
117. mcp__browser__browser_type
118. mcp__browser__browser_type
119. mcp__browser__browser_type
120. mcp__browser__browser_type
121. mcp__browser__browser_type
122. mcp__browser__browser_type
123. mcp__browser__browser_type
124. mcp__browser__browser_type
125. mcp__browser__browser_type
126. mcp__browser__browser_click_xy
127. mcp__browser__browser_type
128. mcp__browser__browser_press
129. mcp__browser__browser_click_xy
130. mcp__browser__browser_type
131. mcp__browser__browser_press
132. mcp__browser__browser_click
133. mcp__browser__browser_press
134. mcp__browser__browser_click_xy
135. mcp__browser__browser_type
136. mcp__browser__browser_click_xy
137. mcp__browser__browser_type
138. mcp__browser__browser_click
139. mcp__browser__browser_press
140. mcp__browser__browser_click
141. mcp__browser__browser_type
142. mcp__browser__browser_type
143. mcp__browser__browser_type
144. mcp__browser__browser_click
145. mcp__browser__browser_look
146. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
