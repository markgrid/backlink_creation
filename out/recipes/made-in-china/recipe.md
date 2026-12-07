# Recipe: made-in-china

- Status: blocked_other
- Public URL: https://purchase.made-in-china.com/account/view?operateViewNumber=2
- Username: roshan
- Link added: true
- Saved: 2026-11-19T03:06:58.623Z
- Run: /root/offpage-runner/out/signup/roshan/made-in-china-20261119-025642

## What happened / how to repeat

The account was created and the company info with the website link is saved, but there is no public page to confirm the link on. Made-in-China only has a private buyer account area for a new free account. A public showroom needs supplier registration and approval, and the member centre said the company profile is "waiting for approval".

What is saved in Company Info (account r.osha.n.187323@gmail.com, display name "roshan", no custom username on this site):
- Company name: Roshan (Telecom Development Company Afghanistan LLC).
- Website: https://www.roshan.af/. It shows in the private Company Info view, not on a public page.
- Address: Across Shahr-e-Naw Park, PD10, Kabul 1001, Afghanistan.
- Business type: Service Provider.
- Sourcing products: Telecommunications.
- Selling platform: Offline.
- Business email: media.relations@roshan.af (typed in, but not shown in the saved view).

Problems:
- The "About Us" text (605 characters, written fresh for this site) did not appear in the saved view, so it may not have saved.
- Year of Established saved as 2026-11-19 instead of 2002. The year picker would not let me change it.
- The logo upload was rejected because the field only takes jpg, jpeg or gif and the logo is a PNG. No logo was uploaded.
- Time zone is still the default (GMT+05:00) Bombay, New Delhi.

Recipe:
1. Open https://login.made-in-china.com/join/ and click "Continue with Google".
2. Choose {brand.email}. If asked, enter the Google password and click Next, then click Continue on the consent screen. The site may bounce back to the join page, but the session is logged in.
3. Open https://purchase.made-in-china.com/ and click "My Account", then "Company Info", then "Edit".
4. Fill the English Company Name with {brand.name} and the legal name, and About Us with {brand.bio} (100 to 4,000 characters, plain text).
5. Fill Website with {brand.url}, then the address fields (country dropdown, province, city, street, zip).
6. Under Business Type choose "Service Provider". Fill Business Email with {brand.email}, Sourcing Products with "Telecommunications", and tick "Offline" under Platforms for Selling.
7. Scroll down and click Save. Check that the Company Info view shows the website. The logo needs a jpg or gif file.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_press
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_goto
9. mcp__browser__browser_goto
10. mcp__browser__browser_goto
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_type
15. mcp__browser__browser_upload
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_upload
21. mcp__browser__browser_press
22. mcp__browser__browser_click
23. mcp__browser__browser_type
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_type
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_type
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_type
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_type
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_type
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_type
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_type
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_type
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_press
46. mcp__browser__browser_click
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_press
49. mcp__browser__browser_click
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_goto
54. mcp__browser__browser_goto
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_press
57. mcp__browser__browser_type
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_type
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_type
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_click
64. mcp__browser__browser_click
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_click
67. mcp__browser__browser_click_xy
68. mcp__browser__browser_type
69. mcp__browser__browser_click_xy
70. mcp__browser__browser_press
71. mcp__browser__browser_click
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_type
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_type
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_type
78. mcp__browser__browser_click_xy
79. mcp__browser__browser_type
80. mcp__browser__browser_click_xy
81. mcp__browser__browser_type
82. mcp__browser__browser_click_xy
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_press
85. mcp__browser__browser_click
86. mcp__browser__browser_click_xy
87. mcp__browser__browser_type
88. mcp__browser__browser_click_xy
89. mcp__browser__browser_click
90. mcp__browser__browser_click_xy
91. mcp__browser__browser_click
92. mcp__browser__browser_click_xy
93. mcp__browser__browser_click
94. mcp__browser__browser_click_xy
95. mcp__browser__browser_press
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
