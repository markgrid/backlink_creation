# Recipe: niconico

- Status: blocked_challenge
- Public URL: https://www.nicovideo.jp/user/145923283
- Username: roshan
- Link added: false
- Saved: 2026-11-18T07:48:34.032Z
- Run: /root/offpage-runner/out/signup/roshan/niconico-20261118-074036

## What happened / how to repeat

The niconico account exists, but I could not add the website link or upload any item. Link visible: no.

Account: username "roshan" (the nickname field was pre-filled; the user ID is 145923283). Profile page: https://www.nicovideo.jp/user/145923283. That page has no bio, no website link and no avatar.

What blocked me:
- The profile editor (my page ⋮ menu > プロフィール設定) redirects to account.nicovideo.jp/my/profile/register. That page shows a Cloudflare Turnstile widget that reads "Verification failed", error code 600010. It stayed failed after two reloads and a click on Troubleshoot. The "Add" button stays disabled, so the profile form can't be submitted.
- The image upload page https://seiga.nicovideo.jp/illust/upload redirects to /region_restriction ("not available from your current country/region").
- Video upload needs a video file, and only images and documents were provided.
- Not tried: the "Add" button was never clicked, and I didn't test the video upload page directly.

Recipe (reusable):
1. Open https://account.nicovideo.jp/register. Use the exact URL with no trailing period, which gives a 404.
2. Click "Googleで登録". The Google account is already signed in, so it goes straight to the profile form with the email pre-filled.
3. Nickname: {brand.name}. Set a birth year, month and day with the keyboard (focus the select and press digit keys, Tab between selects). Choose gender "回答しない" (rather not say).
4. Scroll down, tick the 規約/プライバシーポリシー agreement checkbox, then click "登録する".
5. This lands on the premium upsell page (premium.nicovideo.jp/...). Skip it by going to https://www.nicovideo.jp/my.
6. The public page is https://www.nicovideo.jp/user/{id}.
7. Profile edit: my page ⋮ > プロフィール設定 leads to account.nicovideo.jp/my/profile/register, which is gated by Cloudflare Turnstile. It failed here (error 600010), so a retry from a different network or proxy may get through.
8. Put {brand.bio} and {brand.url} with the anchor text "{brand.name}" in the bio. Upload {files.logo_square} as the avatar.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_press
11. mcp__browser__browser_press
12. mcp__browser__browser_press
13. mcp__browser__browser_press
14. mcp__browser__browser_press
15. mcp__browser__browser_press
16. mcp__browser__browser_press
17. mcp__browser__browser_press
18. mcp__browser__browser_press
19. mcp__browser__browser_press
20. mcp__browser__browser_look
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_press
23. mcp__browser__browser_click
24. mcp__browser__browser_press
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_goto
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_goto
31. mcp__browser__browser_goto
32. mcp__browser__browser_goto
33. mcp__browser__browser_goto
34. mcp__browser__browser_click
35. mcp__browser__browser_click
36. mcp__browser__browser_goto
37. mcp__browser__browser_goto
38. mcp__browser__browser_goto
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_goto
41. mcp__browser__browser_click
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click
44. mcp__browser__browser_click
45. mcp__browser__browser_goto
46. mcp__browser__browser_click
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click
49. mcp__browser__browser_goto
50. mcp__browser__browser_click
51. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
