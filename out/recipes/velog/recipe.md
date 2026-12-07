# Recipe: velog

- Status: blocked_challenge
- Public URL: https://velog.io/@roshan
- Username: roshan
- Link added: false
- Saved: 2026-11-18T20:31:13.403Z
- Run: /root/offpage-runner/out/signup/roshan/velog-20261118-201438

## What happened / how to repeat

The account was created and the article is written, but it is not published. Velog's publish dialog has a Cloudflare Turnstile check that failed on every try.

Result:
- Username: roshan (profile https://velog.io/@roshan).
- Account created through Google sign-in (r.osha.n.187323@gmail.com).
- Article draft saved at https://velog.io/write?id=4b6f9c41-dd5a-4bb0-94f5-6406cc1dbe90. It is private, so no public URL exists.
- Website link visible on a public page: no. The draft body has one link, [roshan.af](https://www.roshan.af/), but it was never published.
- Article length is about 340 words, probably under the 300-500 target. The closing "Written by Roshan Team" line was not added.
- No tags were added and no thumbnail was uploaded.
- Profile picture and cover image were not uploaded.

What the page showed at the block: after clicking 출간하기 and then 출간하기 in the publish dialog, the dialog showed the Cloudflare widget as "Verification failed / Troubleshoot". The dialog's own 출간하기 button stayed greyed out.

I tried four times:
1. Clicked the widget and read the Troubleshoot popup.
2. Cancelled and reopened the dialog. It showed "Verifying…", then a red error circle.
3. Clicked the red circle.
4. Reloaded the draft URL and reopened the dialog. It showed "Verification failed" again.

Next step: the draft is saved, so someone can retry the final publish step from a network or browser where Cloudflare passes.

Recipe, reusable for another brand:
1. Open https://velog.io/ and click 로그인 (top right). In the modal, click the Google icon.
2. Choose {brand.email}. If asked, type the Google password, click Next, then Continue on the consent screen.
3. On /register?social=1, set the profile name to {brand.name}. Set the user ID to "roshan", falling back to the other handles in order. Fill 한 줄 소개 (one-line intro) with {brand.bio}. Tick the terms box and click 가입.
4. Open https://velog.io/write. Type the title {brand.title} into the title textarea.
5. The browser_type tool does not enter text into the body editor (CodeMirror). Work around it per paragraph:
   - Type the paragraph into the title textarea. Newlines get flattened, so do one paragraph at a time.
   - Click the title, then Ctrl+A and Ctrl+X.
   - Click the body, press Ctrl+End, Enter, Enter, then Ctrl+V.
   - Press Ctrl+Home so the title stays on screen.
   - Repeat for each paragraph, then retype the title. Include [{brand.anchor}]({brand.url}) once in the last paragraph.
6. Click 출간하기 (top bar), then 출간하기 in the dialog. This is where the Cloudflare Turnstile check blocks.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_goto
19. mcp__browser__browser_type
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_press
24. mcp__browser__browser_type
25. mcp__browser__browser_press
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_type
28. mcp__browser__browser_type
29. mcp__browser__browser_look
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_press
32. mcp__browser__browser_type
33. mcp__browser__browser_press
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_type
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_press
39. mcp__browser__browser_press
40. mcp__browser__browser_type
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_press
43. mcp__browser__browser_press
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_press
46. mcp__browser__browser_press
47. mcp__browser__browser_look
48. mcp__browser__browser_type
49. mcp__browser__browser_press
50. mcp__browser__browser_press
51. mcp__browser__browser_type
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_press
54. mcp__browser__browser_press
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_press
57. mcp__browser__browser_press
58. mcp__browser__browser_click
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_click
61. mcp__browser__browser_type
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_press
64. mcp__browser__browser_press
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_press
67. mcp__browser__browser_press
68. mcp__browser__browser_press
69. mcp__browser__browser_press
70. mcp__browser__browser_type
71. mcp__browser__browser_click_xy
72. mcp__browser__browser_press
73. mcp__browser__browser_press
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_press
76. mcp__browser__browser_press
77. mcp__browser__browser_press
78. mcp__browser__browser_press
79. mcp__browser__browser_type
80. mcp__browser__browser_click_xy
81. mcp__browser__browser_press
82. mcp__browser__browser_press
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_press
85. mcp__browser__browser_press
86. mcp__browser__browser_press
87. mcp__browser__browser_press
88. mcp__browser__browser_type
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_press
91. mcp__browser__browser_press
92. mcp__browser__browser_click_xy
93. mcp__browser__browser_press
94. mcp__browser__browser_press
95. mcp__browser__browser_press
96. mcp__browser__browser_press
97. mcp__browser__browser_type
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_press
100. mcp__browser__browser_press
101. mcp__browser__browser_click_xy
102. mcp__browser__browser_press
103. mcp__browser__browser_press
104. mcp__browser__browser_press
105. mcp__browser__browser_press
106. mcp__browser__browser_type
107. mcp__browser__browser_click
108. mcp__browser__browser_press
109. mcp__browser__browser_click
110. mcp__browser__browser_type
111. mcp__browser__browser_click_xy
112. mcp__browser__browser_press
113. mcp__browser__browser_press
114. mcp__browser__browser_click_xy
115. mcp__browser__browser_press
116. mcp__browser__browser_press
117. mcp__browser__browser_press
118. mcp__browser__browser_press
119. mcp__browser__browser_press
120. mcp__browser__browser_click
121. mcp__browser__browser_type
122. mcp__browser__browser_click
123. mcp__browser__browser_click
124. mcp__browser__browser_click_xy
125. mcp__browser__browser_click
126. mcp__browser__browser_click_xy
127. mcp__browser__browser_click
128. mcp__browser__browser_click
129. mcp__browser__browser_click
130. mcp__browser__browser_click
131. mcp__browser__browser_click
132. mcp__browser__browser_click_xy
133. mcp__browser__browser_click
134. mcp__browser__browser_goto
135. mcp__browser__browser_click
136. mcp__browser__browser_click
137. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
