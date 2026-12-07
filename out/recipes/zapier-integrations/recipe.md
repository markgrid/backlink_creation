# Recipe: zapier-integrations

- Status: blocked_other
- Public URL: https://developer.zapier.com/app/250079/version/1.0.0
- Username: r.osha.n.187323@gmail.com
- Link added: false
- Saved: 2026-11-19T02:40:51.049Z
- Run: /root/offpage-runner/out/signup/roshan/zapier-integrations-20261119-023320

## What happened / how to repeat

The Zapier account and a private Roshan integration draft exist, but there is no public page, so the website link is not visible anywhere public.

What exists:
- Account: signed up with Google as r.osha.n.187323@gmail.com. No separate username is used. The settings profile has no website field.
- Draft: private integration "Roshan" in the Zapier Platform UI, https://developer.zapier.com/app/250079/version/1.0.0. It has the description, homepage https://www.roshan.af/ and the logo, but it is visible only to the account owner.
- Public page: https://zapier.com/apps/roshan/integrations only shows the generic "Apps by title" index, not a Roshan page.

Why it stopped:
- A public Zapier app page appears only after the integration is published. Publishing needs a working authentication setup, at least one trigger or action against a real Roshan API, validation, and review by Zapier staff.
- Roshan has no such API in the brand details, so I stopped rather than invent one. I did not publish or fake anything.

Recipe (replayable for another brand):
1. Open https://zapier.com/sign-up (without a trailing period; the script's URL returned 404), click "Sign up with Google" and choose {brand.email}.
2. Enter the Google password if asked, then click Continue on the consent screen. This lands on zapier.com/app/home with a 14-day trial banner; no upgrade is taken.
3. Open https://developer.zapier.com/ and click "Start a Zapier integration".
4. Fill the "Welcome to the Zapier Platform" dialog if it appears: select "I help market them.", Job Title "Communications Team", tick "I agree to the Zapier Platform Agreement", click "Enter Zapier Platform".
5. On https://developer.zapier.com/app/new:
   - Integration Name = {brand.name}
   - Description = {brand.short_bio} (max 160 characters)
   - App homepage URL = {brand.url} without the https:// prefix, because the field adds it
   - Upload the logo: an absolute path under /root/offpage-runner/out/... worked, while the /app/out/... path from the task did not exist.
   - Intended Audience = Public
   - Role = "I am employed by {brand.name}"
   - Category: type "Comm", then click "Communication" in the dropdown (typing alone does not select it)
   - Click Create (scroll down first).
6. This opens a private draft at developer.zapier.com/app/{id}/version/1.0.0. Going public needs the Authentication, Triggers/Actions, Validation and Publish steps.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_look
17. mcp__browser__browser_look
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_upload
22. mcp__browser__browser_type
23. mcp__browser__browser_upload
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_press
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_click
32. mcp__browser__browser_click
33. mcp__browser__browser_look
34. mcp__browser__browser_type
35. mcp__browser__browser_click
36. mcp__browser__browser_click
37. mcp__browser__browser_look
38. mcp__browser__browser_goto
39. mcp__browser__browser_look
40. mcp__browser__browser_look
41. mcp__browser__browser_click
42. mcp__browser__browser_click
43. mcp__browser__browser_click
44. mcp__browser__browser_type
45. mcp__browser__browser_click
46. mcp__browser__browser_click
47. mcp__browser__browser_goto
48. mcp__browser__browser_type
49. mcp__browser__browser_type
50. mcp__browser__browser_type
51. mcp__browser__browser_upload
52. mcp__browser__browser_click
53. mcp__browser__browser_click
54. mcp__browser__browser_click
55. mcp__browser__browser_click
56. mcp__browser__browser_type
57. mcp__browser__browser_click
58. mcp__browser__browser_click
59. mcp__browser__browser_look
60. mcp__browser__browser_goto
61. mcp__browser__browser_look
62. mcp__browser__browser_look
63. mcp__browser__browser_click
64. mcp__browser__browser_type
65. mcp__browser__browser_type
66. mcp__browser__browser_type
67. mcp__browser__browser_upload
68. mcp__browser__browser_click
69. mcp__browser__browser_click
70. mcp__browser__browser_click
71. mcp__browser__browser_click
72. mcp__browser__browser_type
73. mcp__browser__browser_click
74. mcp__browser__browser_press
75. mcp__browser__browser_click
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_click
78. mcp__browser__browser_click_xy
79. mcp__browser__browser_press
80. mcp__browser__browser_click
81. mcp__browser__browser_click_xy
82. mcp__browser__browser_click
83. mcp__browser__browser_type
84. mcp__browser__browser_press
85. mcp__browser__browser_click
86. mcp__browser__browser_click_xy
87. mcp__browser__browser_click_xy
88. mcp__browser__browser_click
89. mcp__browser__browser_goto
90. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
