# Recipe: zenn

- Status: done
- Public URL: https://zenn.dev/roshan/articles/a1ecf0c317a0cc
- Username: roshan
- Link added: true
- Saved: 2026-11-18T20:14:36.460Z
- Run: /root/offpage-runner/out/signup/roshan/zenn-20261118-201008

## What happened / how to repeat

Published at https://zenn.dev/roshan/articles/a1ecf0c317a0cc (username roshan; profile https://zenn.dev/roshan). The site link "Roshan" → https://www.roshan.af/ is in the article body. The profile website field is also set to https://www.roshan.af/, plus the X handle RoshanConnects. I did not re-open the saved profile to confirm the avatar. The logo upload only succeeded with the /root/offpage-runner/... path and I didn't see a preview. I did not set a cover image because Zenn has no slot for one. The article page text I got back showed only the last line (the link line) of the body, so I didn't check all five paragraphs on the public page.

Recipe:
1. Open https://zenn.dev/enter (the /signup URL had a trailing period and gave a 404). Click "Googleでログイン", choose {brand.email}, type the Google password, click Next, then Continue on the consent screen.
2. On the Welcome form, fill ユーザー名 = {brand.username} and 表示名 = {brand.name}. Tick the terms checkbox, click 次へ進む, then click Zennをはじめる. Nothing was paid for or upsold.
3. Open https://zenn.dev/settings/profile. Fill 自己紹介 = {brand.short_bio}, X username, and あなたのウェブサイト = {brand.url}. Upload the logo as the avatar and click 更新する.
4. Open https://zenn.dev/dashboard, click 投稿する, then 記事を作成. The editor opens at /articles/{id}/edit.
5. Click the Title field first and type {title}. Then click the markdown pane and type the body with one [{brand.name}]({brand.url}) link. If you type the body before the title, it all lands in the title.
6. Click the sliders icon. Pick category Idea and add one topic (e.g. telecom), pressing Enter.
7. Toggle 公開する, then click the blue 公開する button, then 公開する in the confirm dialog. The check items in that dialog are only text links, not checkboxes, so don't click them.
8. The article is public at https://zenn.dev/{username}/articles/{id}. If the editor reloads, use 差分を確認 → 自動保存を復元する to restore the body. The title does not come back and must be retyped.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_goto
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_upload
22. mcp__browser__browser_upload
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_look
30. mcp__browser__browser_look
31. mcp__browser__browser_click
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_goto
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_look
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_type
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click
43. mcp__browser__browser_click
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_type
46. mcp__browser__browser_press
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click
49. mcp__browser__browser_click
50. mcp__browser__browser_goto
51. mcp__browser__browser_look
52. mcp__browser__browser_click
53. mcp__browser__browser_click
54. mcp__browser__browser_click_xy
55. mcp__browser__browser_type
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_click_xy
58. mcp__browser__browser_click
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_type
61. mcp__browser__browser_press
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_click
64. mcp__browser__browser_click
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
