# Recipe: indie-hackers

- Status: done
- Public URL: https://www.indiehackers.com/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T13:11:50.238Z
- Run: /root/offpage-runner/out/signup/roshan/indie-hackers-20261118-130629

## What happened / how to repeat

Profile live at https://www.indiehackers.com/roshanaf (username roshanaf; "roshan" was taken). The public page shows a "Roshan Afghanistan" link, and clicking it opens https://www.roshan.af/. The profile has the logo as its photo, the bio, city Kabul, country Afghanistan, and Twitter handle RoshanConnects. The site has no category field, cover image slot or plan choice, so those were skipped. The long bio and the other socials were not added. The product-section description saved but does not show on the public page.

Recipe:
1. Go to https://www.indiehackers.com/sign-up (the script's URL had a trailing period and returned 404). Click "Continue with Google" and pick {brand.email}.
2. If Google asks for the password, type {google.password} and click Next, then Continue on the consent screen. If a blank firebase handler page appears, wait or reload.
3. On the "One last step" form, type the username {brand.username} (fall back through the list if you get "already taken") and click CREATE MY ACCOUNT.
4. Open /{username}/editing. Fill NAME {brand.name}, BIO {brand.short_bio}, CITY {brand.city}, COUNTRY {brand.country}, TWITTER HANDLE {brand.x_handle}, then click SAVE.
5. Upload {brand.logo} to the Photo file input, then click UPLOAD PHOTO.
6. Scroll to "Add a section", leave KIND as Products and click ADD SECTION.
7. In the Products block, set TITLE {brand.name}, DESCRIPTION {brand.description} (no URL), then click SAVE.
8. Fill PRODUCT NAME {brand.link_text} and PRODUCT LINK {brand.url}, then click ADD.
9. Open /{username} and confirm the {brand.link_text} link points to {brand.url}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_click
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_look
22. mcp__browser__browser_click
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_click
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_look
30. mcp__browser__browser_type
31. mcp__browser__browser_click
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_look
35. mcp__browser__browser_goto
36. mcp__browser__browser_click
37. mcp__browser__browser_goto
38. mcp__browser__browser_type
39. mcp__browser__browser_type
40. mcp__browser__browser_type
41. mcp__browser__browser_type
42. mcp__browser__browser_type
43. mcp__browser__browser_click
44. mcp__browser__browser_upload
45. mcp__browser__browser_upload
46. mcp__browser__browser_click
47. mcp__browser__browser_click
48. mcp__browser__browser_goto
49. mcp__browser__browser_click
50. mcp__browser__browser_press
51. mcp__browser__browser_click
52. mcp__browser__browser_look
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_click
55. mcp__browser__browser_type
56. mcp__browser__browser_click
57. mcp__browser__browser_type
58. mcp__browser__browser_press
59. mcp__browser__browser_type
60. mcp__browser__browser_type
61. mcp__browser__browser_type
62. mcp__browser__browser_press
63. mcp__browser__browser_type
64. mcp__browser__browser_click
65. mcp__browser__browser_type
66. mcp__browser__browser_type
67. mcp__browser__browser_click
68. mcp__browser__browser_goto
69. mcp__browser__browser_click
70. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
