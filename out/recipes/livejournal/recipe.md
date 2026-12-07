# Recipe: livejournal

- Status: done
- Public URL: https://roshanaf.livejournal.com/
- Username: roshanaf
- Link added: true
- Saved: 2026-11-17T21:12:51.448Z
- Run: /root/offpage-runner/out/signup/roshan/livejournal-20261117-210147

## What happened / how to repeat

Account roshanaf created and email confirmed. One ~330-word article is published on the journal at https://roshanaf.livejournal.com/. The "Roshan" link to https://www.roshan.af/ is visible in the last line. Not done: the avatar and cover were not uploaded, and the display name was not changed. Username "roshan" was rejected as taken or invalid, so I used "roshanaf". The password I set is Qv7#kT!m9Zx, not the Google one.

Recipe:
1. Open https://www.livejournal.com/create. The script had left a trailing "." on the URL, which gave a 404, so remove it.
2. Fill USERNAME with {brand.username}. If the field turns red, try the next candidate.
3. Fill EMAIL with {brand.email}.
4. Fill PASSWORD with a strong one: 8-30 characters, with upper case, lower case, a digit and a symbol, not based on the username or email.
5. Set the birthday selects with the keyboard: focus the select, press ArrowDown or PageDown, then Enter. Mouse clicks on the dropdown options do not register. Any adult date works.
6. Click CREATE ACCOUNT and solve the reCAPTCHA image grid (select the matching tiles, then VERIFY).
7. Open https://mail.google.com. Sign in with the Google password if asked. Search "livejournal", open "Welcome to LiveJournal", and click Confirm once. It opens in a new tab and the code is single-use, so a second click shows "Invalid validation code" even though the first one worked.
8. Open https://www.livejournal.com/post/. Click the Title field and type "{topic}: how {brand.name} keeps {brand.country} connected". Press Enter to move into the body.
9. Type the article body, ending with "For ... visit ". Then type the word {brand.name} by individual key presses, select it with Shift+Left, and press Ctrl+K. Type {brand.url} into the "Insert link" box and press Enter.
10. Click the tags field and type the comma-separated {brand.tags}. If a tag chip is cut short, click its x to remove it.
11. Click "Tune in and publish", then the "Publish" button. It only worked after the email was confirmed; the first attempt before confirmation did not publish.
12. Check https://{username}.livejournal.com/. The post and the link should be there.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_press
15. mcp__browser__browser_type
16. mcp__browser__browser_press
17. mcp__browser__browser_press
18. mcp__browser__browser_press
19. mcp__browser__browser_press
20. mcp__browser__browser_press
21. mcp__browser__browser_press
22. mcp__browser__browser_press
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_look
29. mcp__browser__browser_goto
30. mcp__browser__browser_click
31. mcp__browser__browser_type
32. mcp__browser__browser_press
33. mcp__browser__browser_look
34. mcp__browser__browser_look
35. mcp__browser__browser_goto
36. mcp__browser__browser_click
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_goto
41. mcp__browser__browser_goto
42. mcp__browser__browser_click
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_type
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_type
47. mcp__browser__browser_look
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_type
50. mcp__browser__browser_press
51. mcp__browser__browser_type
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_click
54. mcp__browser__browser_press
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_click
57. mcp__browser__browser_press
58. mcp__browser__browser_press
59. mcp__browser__browser_press
60. mcp__browser__browser_press
61. mcp__browser__browser_press
62. mcp__browser__browser_press
63. mcp__browser__browser_press
64. mcp__browser__browser_press
65. mcp__browser__browser_press
66. mcp__browser__browser_press
67. mcp__browser__browser_press
68. mcp__browser__browser_press
69. mcp__browser__browser_press
70. mcp__browser__browser_press
71. mcp__browser__browser_click
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_press
74. mcp__browser__browser_press
75. mcp__browser__browser_press
76. mcp__browser__browser_press
77. mcp__browser__browser_press
78. mcp__browser__browser_press
79. mcp__browser__browser_press
80. mcp__browser__browser_press
81. mcp__browser__browser_press
82. mcp__browser__browser_press
83. mcp__browser__browser_press
84. mcp__browser__browser_press
85. mcp__browser__browser_press
86. mcp__browser__browser_press
87. mcp__browser__browser_click
88. mcp__browser__browser_type
89. mcp__browser__browser_press
90. mcp__browser__browser_click
91. mcp__browser__browser_click_xy
92. mcp__browser__browser_type
93. mcp__browser__browser_click
94. mcp__browser__browser_click
95. mcp__browser__browser_goto
96. mcp__browser__browser_click
97. mcp__browser__browser_goto
98. mcp__browser__browser_goto
99. mcp__browser__browser_goto
100. mcp__browser__browser_click_xy
101. mcp__browser__browser_click_xy
102. mcp__browser__browser_goto
103. mcp__browser__browser_click
104. mcp__browser__browser_click
105. mcp__browser__browser_click
106. mcp__browser__browser_click
107. mcp__browser__browser_click
108. mcp__browser__browser_click_xy
109. mcp__browser__browser_click_xy
110. mcp__browser__browser_click
111. mcp__browser__browser_click_xy
112. mcp__browser__browser_goto
113. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
