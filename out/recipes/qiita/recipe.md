# Recipe: qiita

- Status: done
- Public URL: https://qiita.com/roshanaf/items/864a0ac3bde722456fec
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T20:22:24.411Z
- Run: /root/offpage-runner/out/signup/roshan/qiita-20261118-200946

## What happened / how to repeat

Account roshanaf is created and email-verified. The article is published at https://qiita.com/roshanaf/items/864a0ac3bde722456fec (about 350 words, one link: [roshan.af](https://www.roshan.af/)). The public profile https://qiita.com/roshanaf also shows https://www.roshan.af/ in the 'サイト・ブログ' field, so the link is visible on both pages. I did not upload a logo or cover image; Qiita's account page only offers an icon via GitHub link, and I did not connect other accounts. "roshan" was already taken, so I used "roshanaf".

Recipe:
1. The stored signup URL had a trailing dot and returned 404. Open https://qiita.com/signup without the dot.
2. Click 'Sign up with Google', pick {brand.email}, type the Google password if asked, click Continue.
3. On /registration/new, type the username (try {brand.handle}, then the fallbacks). Tick both Terms and Privacy checkboxes. Click the reCAPTCHA 'I'm not a robot' box and solve the image grid (select the matching tiles, click Verify). Click Register. If the username is taken, change it and redo the checkboxes and reCAPTCHA, which reset. Then Register again.
4. Click '次へ進む' three times through the onboarding pages (tags, users, organizations) without following anything.
5. Open Gmail and search 'qiita newer_than:1d'. Open the 'メールアドレスのご確認' mail. Visit the newest settings/email_confirmation?token=... link. If no mail arrives, resend it from https://qiita.com/settings/notifications via the 'こちらをクリック' link.
6. Open https://qiita.com/settings/profile. Fill the first-name field with {brand.name}, サイト・ブログ with {brand.url}, 所属 with {brand.name}, 居住地 with {brand.city}, {brand.country}, and 自己紹介 with {brand.short_bio}. Submit the form.
7. Open https://qiita.com/drafts/new. Type the title ({brand.title}). Click the body editor (.cm-content) and type the markdown article, ending with [{brand.anchor}]({brand.url}). Click the tag field and type up to 5 space-separated tags.
8. Click '公開設定へ'. Tick the 利用規約 and プライバシーポリシー checkboxes using input[type=checkbox] selectors, because clicking the label text opens the policy page. Click '記事を投稿する'.
9. Check https://qiita.com/{username}/items/{id} and https://qiita.com/{username} for the link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_type
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_click
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_type
40. mcp__browser__browser_click
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_click
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_click
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_look
52. mcp__browser__browser_click
53. mcp__browser__browser_click
54. mcp__browser__browser_click
55. mcp__browser__browser_goto
56. mcp__browser__browser_look
57. mcp__browser__browser_goto
58. mcp__browser__browser_look
59. mcp__browser__browser_goto
60. mcp__browser__browser_goto
61. mcp__browser__browser_click
62. mcp__browser__browser_click
63. mcp__browser__browser_goto
64. mcp__browser__browser_look
65. mcp__browser__browser_goto
66. mcp__browser__browser_look
67. mcp__browser__browser_goto
68. mcp__browser__browser_click
69. mcp__browser__browser_click_xy
70. mcp__browser__browser_goto
71. mcp__browser__browser_goto
72. mcp__browser__browser_type
73. mcp__browser__browser_type
74. mcp__browser__browser_type
75. mcp__browser__browser_type
76. mcp__browser__browser_click
77. mcp__browser__browser_type
78. mcp__browser__browser_click
79. mcp__browser__browser_click
80. mcp__browser__browser_goto
81. mcp__browser__browser_goto
82. mcp__browser__browser_look
83. mcp__browser__browser_type
84. mcp__browser__browser_type
85. mcp__browser__browser_click_xy
86. mcp__browser__browser_type
87. mcp__browser__browser_click
88. mcp__browser__browser_click_xy
89. mcp__browser__browser_type
90. mcp__browser__browser_click
91. mcp__browser__browser_click
92. mcp__browser__browser_click
93. mcp__browser__browser_goto
94. mcp__browser__browser_click
95. mcp__browser__browser_click
96. mcp__browser__browser_click
97. mcp__browser__browser_click
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
