# Recipe: behance

- Status: done
- Public URL: https://www.behance.net/roshanteam
- Username: roshanteam
- Link added: true
- Saved: 2026-11-17T22:54:47.524Z
- Run: /root/offpage-runner/out/signup/roshan/behance-20261117-224545

## What happened / how to repeat

Profile https://www.behance.net/roshanteam (username roshanteam, auto-assigned by Behance; I did not try the requested handles). The website link "Afghanistan's fastest 4G network" -> https://www.roshan.af/ is visible under LINKS on the public profile. Not done: the cover banner (no slot found), social profiles, and the exact display name "Roshan" (profile shows "Roshan Team", Adobe needs a last name). Side effects: onboarding put the account in hirer mode, and my stray clicks typed "1990" into a job-creation prompt. No job was posted.
Recipe:
1. On the Behance home page, click Sign In, then Continue with Google, and pick {brand.email}. If asked, type the Google password.
2. On the Adobe "Welcome to Adobe" form, fill First name {brand.name} and Last name "Team", choose a birth month, type a birth year, and click Create account. The form has no country field by default (country defaulted to India).
3. Onboarding opens, then a hirer dashboard. Click Edit Profile.
4. Basic Information: Headline {brand.author_title}, Company {brand.name}. Change Location to {brand.country}, click Save, then type City {brand.city}. Upload the logo with the avatar Replace link, then click Crop & Save. Changes autosave.
5. About Me: type {brand.long_bio} in the Description box.
6. Links: Link Title "{brand.link_anchor}", Url {brand.url}, click Add.
7. Open https://www.behance.net/{username} and confirm the link shows under LINKS.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_type
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_press
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_press
26. mcp__browser__browser_press
27. mcp__browser__browser_click
28. mcp__browser__browser_look
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_goto
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click
33. mcp__browser__browser_look
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_type
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_goto
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click
44. mcp__browser__browser_type
45. mcp__browser__browser_type
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_type
50. mcp__browser__browser_click
51. mcp__browser__browser_goto
52. mcp__browser__browser_click
53. mcp__browser__browser_click
54. mcp__browser__browser_click
55. mcp__browser__browser_type
56. mcp__browser__browser_type
57. mcp__browser__browser_type
58. mcp__browser__browser_upload
59. mcp__browser__browser_upload
60. mcp__browser__browser_click
61. mcp__browser__browser_click
62. mcp__browser__browser_click
63. mcp__browser__browser_type
64. mcp__browser__browser_type
65. mcp__browser__browser_type
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_press
68. mcp__browser__browser_click
69. mcp__browser__browser_click_xy
70. mcp__browser__browser_click
71. mcp__browser__browser_type
72. mcp__browser__browser_type
73. mcp__browser__browser_type
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_type
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_goto
78. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
