# Recipe: unity-asset-store

- Status: done
- Public URL: https://assetstore.unity.com/publishers/167156
- Username: roshanaf
- Link added: true
- Saved: 2026-11-19T02:52:18.908Z
- Run: /root/offpage-runner/out/signup/roshan/unity-asset-store-20261119-024133

## What happened / how to repeat

Publisher profile "roshanaf" is created on the Unity Asset Store (free). The website link https://www.roshan.af/ is saved in the Website field. I did not confirm it on the public page. The preview page's text came back as only navigation and footer, so the link is confirmed only from the publisher portal profile. The public page is probably not live until publishing requirements are met. The "Roshan" publisher name was already taken, so "roshanaf" was used. The profile picture upload saved, but the circular crop captured only a fragment of the logo. The cover banner was not uploaded.

Recipe:
1. Open https://login.unity.com/en/sign-in and click Continue with Google. Pick {brand.email}, enter the Google password if asked, then click Continue on the consent screen. Do not reload the sso-tos page, because that gives "Something went wrong".
2. Open https://publisher.unity.com/ and click Create profile.
3. Type the publisher name ({brand.name}, then fallbacks such as {brand.handle}), tick the Provider Agreement checkbox, and click Create profile. If the page shows "Publisher name already exists", change the name and retry. Click the checkbox only once, because it toggles. Click the input by coordinates before typing.
4. On /account/profile, click the pencil next to Website, type {brand.url}, and click Save.
5. Click the pencil next to Introduction. Type the headline (60 characters max, e.g. {brand.name}: {brand.tagline}) and the paragraph (300 characters max, {brand.bio} short). Click Save.
6. Click the pencil next to Profile picture, upload the logo file with the file input, click Save in the crop dialog, then click Save on the row.
7. Click "View on Asset Store" to reach https://assetstore.unity.com/publishers/167156 (add ?preview=1 until the profile is live).

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_type
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_goto
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_goto
15. mcp__browser__browser_look
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_click
19. mcp__browser__browser_goto
20. mcp__browser__browser_click
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_look
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_type
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_goto
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click
40. mcp__browser__browser_goto
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_type
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_press
46. mcp__browser__browser_click
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click
49. mcp__browser__browser_type
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_type
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_click
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_type
58. mcp__browser__browser_click
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_type
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_click
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_click
65. mcp__browser__browser_type
66. mcp__browser__browser_press
67. mcp__browser__browser_type
68. mcp__browser__browser_click
69. mcp__browser__browser_click_xy
70. mcp__browser__browser_upload
71. mcp__browser__browser_upload
72. mcp__browser__browser_press
73. mcp__browser__browser_click_xy
74. mcp__browser__browser_upload
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_click
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_click
79. mcp__browser__browser_click_xy
80. mcp__browser__browser_click
81. mcp__browser__browser_look
82. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
