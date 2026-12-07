# Recipe: ameba-blog

- Status: done
- Public URL: https://ameblo.jp/roshanaf/entry-12984927456.html
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T20:21:18.056Z
- Run: /root/offpage-runner/out/signup/roshan/ameba-blog-20261118-200507

## What happened / how to repeat

The account roshanaf was created and one public article was published at https://ameblo.jp/roshanaf/entry-12984927456.html. The title is "Coverage: how Roshan keeps Afghanistan connected". The article has one link, "Roshan Afghanistan" → https://www.roshan.af/. I clicked the link on the public page and it opened roshan.af. The public page's text read-out showed only the title and the final "Official website: Roshan Afghanistan" line, not the other five paragraphs. The editor, reopened on the saved entry, held all six paragraphs, so I assume they are on the live page too, but I did not see them there. Not done: the profile picture, cover image, display name and bio were not set, and the blog's description still shows the default placeholder. The "roshan" username was taken, so I used "roshanaf".

Recipe:
1. Open https://www.ameba.jp/register and click 新規登録 (the /register URL itself shows a "page not found" notice).
2. Click "Googleで続ける" and choose {brand.email}. Enter the Google password if asked, then click Continue on the consent screen.
3. On the email confirmation page, click 次へ.
4. Enter an Ameba ID in the field. Click into the field first, then type. If the page says "使用されているアメーバIDです。", try the next name ({brand.handle} candidates in order: roshan, roshanaf, ...). Click 次へ.
5. Set a site password with letters, digits and a symbol, for example Xxxxx-Xxxxx#2026x. A password of letters and digits only is rejected. Click 次へ.
6. On the birthday and gender page, click あとで設定する. The signup is then complete.
7. Open https://blog.ameba.jp/ucs/blog/bloginfoinput.do#editorSet. Select タグ編集エディタ and click 保存 at the bottom. The default editor is an iframe and the typing tool could not write into it.
8. Open https://blog.ameba.jp/ucs/entry/srventryinsertinput.do. If asked about restoring a draft, click 復元しない.
9. Type the title into input[name=entry_title]. It is a single-line field and cut off a 56-character title around 47 characters, so keep it short, for example "Coverage: how {brand.name} keeps {country} connected".
10. Type the article HTML into the textarea. Use <p> paragraphs from {brand.article}, ending with <p>Official website: <a href="{brand.url}">{brand.anchor}</a></p>.
11. Scroll down. Under 公開範囲, untick アメンバー限定 so the post is public. Click 投稿する, then カバーなしで投稿する.
12. Click 公開した記事を確認する to open the public URL https://ameblo.jp/{username}/entry-{id}.html.
13. Do not click プランに申し込む. The paid plan is not needed.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_press
20. mcp__browser__browser_type
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_look
23. mcp__browser__browser_press
24. mcp__browser__browser_click
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_type
27. mcp__browser__browser_click
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_type
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_type
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click
40. mcp__browser__browser_goto
41. mcp__browser__browser_type
42. mcp__browser__browser_click
43. mcp__browser__browser_type
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_type
48. mcp__browser__browser_press
49. mcp__browser__browser_click
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_type
52. mcp__browser__browser_type
53. mcp__browser__browser_click
54. mcp__browser__browser_press
55. mcp__browser__browser_click
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_type
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_type
60. mcp__browser__browser_click
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_click
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_click
65. mcp__browser__browser_click
66. mcp__browser__browser_press
67. mcp__browser__browser_click
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_goto
70. mcp__browser__browser_click
71. mcp__browser__browser_type
72. mcp__browser__browser_type
73. mcp__browser__browser_click
74. mcp__browser__browser_press
75. mcp__browser__browser_click
76. mcp__browser__browser_click
77. mcp__browser__browser_click
78. mcp__browser__browser_click_xy
79. mcp__browser__browser_click
80. mcp__browser__browser_click_xy
81. mcp__browser__browser_click
82. mcp__browser__browser_click
83. mcp__browser__browser_click
84. mcp__browser__browser_goto
85. mcp__browser__browser_goto
86. mcp__browser__browser_click
87. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
