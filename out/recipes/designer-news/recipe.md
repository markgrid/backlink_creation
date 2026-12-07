# Recipe: designer-news

- Status: done
- Public URL: https://designernews.co/u/roshan
- Username: roshan
- Link added: true
- Saved: 2026-11-18T13:27:43.001Z
- Run: /root/offpage-runner/out/signup/roshan/designer-news-20261118-132523

## What happened / how to repeat

Profile is live at https://designernews.co/u/roshan (username roshan). The "roshan.af" website link is visible on it, and the display name, headline, bio, location, avatar and cover are set. X, YouTube and Instagram handles were also filled in. LinkedIn was left blank because the site only accepts /in/ personal handles, and the company/roshan URL was rejected. The account is still waiting on an invite code (the site is invite-only), but profile editing works without one.

Recipe:
1. Open the site and click "Join community", then "Sign up with Google". Pick {brand.email}, type the Google password if asked, and click Continue. This lands on /welcome, which asks for an invite code. Skip it.
2. Go to https://designernews.co/settings.
3. Fill Username {brand.handle}, Display name {brand.name}, Headline {brand.tagline}, Location {brand.city}, Bio {brand.bio}, Website {brand.url}, and the X, YouTube and Instagram handles only.
4. Upload the cover banner into the first file input and click Save in the crop dialog. Upload the logo into the second file input and click Save in the crop dialog.
5. Click "Save profile". The form fields reset visually, so check the result. If the first save fails, retype the fields and save again.
6. Open /u/{username} and confirm the website link shows.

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
11. mcp__browser__browser_goto
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_type
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_upload
22. mcp__browser__browser_type
23. mcp__browser__browser_upload
24. mcp__browser__browser_upload
25. mcp__browser__browser_upload
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_type
32. mcp__browser__browser_click
33. mcp__browser__browser_goto
34. mcp__browser__browser_goto
35. mcp__browser__browser_goto
36. mcp__browser__browser_type
37. mcp__browser__browser_type
38. mcp__browser__browser_type
39. mcp__browser__browser_type
40. mcp__browser__browser_type
41. mcp__browser__browser_type
42. mcp__browser__browser_type
43. mcp__browser__browser_type
44. mcp__browser__browser_type
45. mcp__browser__browser_click
46. mcp__browser__browser_look
47. mcp__browser__browser_goto
48. mcp__browser__browser_goto
49. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
