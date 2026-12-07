# Recipe: houzz

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:25:54.008Z
- Run: /root/offpage-runner/out/signup/roshan/houzz-20261118-141554

## What happened / how to repeat

Houzz does not support Afghanistan, so no public profile or website link could be created. I did not pick another country, because that would misstate Roshan's location. Result: no public URL, username "roshan" (Google account) only, website link not visible.

What I tried:
1. https://www.houzz.com/pro returned "Page Not Found". The header "Join as a Pro" button led to pro.houzz.com, then Sign Up (https://www.houzz.com/signup/...).
2. Clicked Continue with Google and chose r.osha.n.187323@gmail.com. Google asked for the password, which I typed. Clicked Continue on the consent screen. The Houzz account was created and signed in.
3. Houzz's "Finish Your Profile" banner led to an email verification page (houzz-pro/verification). It sends a new 6-digit code every time the page loads. I got a code from Gmail but could not enter a valid one, because reloading the page to enter it invalidated each earlier code. The code boxes take one digit each. Verification stayed unfinished.
4. Opened https://pro.houzz.com/, which started the onboarding wizard without verification. Chose Design firm, with category "Media & Bloggers" (Houzz has no telecom category) and Client project(s). On "What brings you to Houzz Pro?" chose Free Business Profile. Chose Prefer not to say for revenue, 201+ for team size, Unsure / No plan, Nothing / I'm new to business, and Search engines. This reached /pro-basic-info ("Time to build your profile"). Filled Business Name "Roshan", phone code +93 and number 799971333 (the public number +93 79 997 1333).
5. Set Country to Afghanistan. Houzz showed a modal: "Unavailable in your country. Seems like you want to use Houzz Pro in Afghanistan. We currently don't operate there." Next became disabled, so the Business Website step could not be reached.

Reusable recipe for another brand:
1. Open the Houzz header "Join as a Pro", then Sign Up, then Continue with Google with {brand.email}, typing the Google password if asked.
2. Open https://pro.houzz.com/ and complete the wizard: role, category, "Free Business Profile", skip optional answers.
3. On /pro-basic-info fill Business Name {brand.name}. Select the phone code and country with a click, then press the first letter of the country and Enter. Fill the phone number and then Business Website {brand.url}.
4. This works only if the country is supported by Houzz. Afghanistan is not, so the flow ends there.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_click
22. mcp__browser__browser_goto
23. mcp__browser__browser_look
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_goto
28. mcp__browser__browser_click
29. mcp__browser__browser_type
30. mcp__browser__browser_look
31. mcp__browser__browser_press
32. mcp__browser__browser_type
33. mcp__browser__browser_goto
34. mcp__browser__browser_goto
35. mcp__browser__browser_press
36. mcp__browser__browser_press
37. mcp__browser__browser_press
38. mcp__browser__browser_press
39. mcp__browser__browser_press
40. mcp__browser__browser_press
41. mcp__browser__browser_press
42. mcp__browser__browser_goto
43. mcp__browser__browser_click
44. mcp__browser__browser_goto
45. mcp__browser__browser_press
46. mcp__browser__browser_type
47. mcp__browser__browser_click
48. mcp__browser__browser_goto
49. mcp__browser__browser_goto
50. mcp__browser__browser_click
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_type
53. mcp__browser__browser_click
54. mcp__browser__browser_press
55. mcp__browser__browser_press
56. mcp__browser__browser_press
57. mcp__browser__browser_press
58. mcp__browser__browser_press
59. mcp__browser__browser_look
60. mcp__browser__browser_goto
61. mcp__browser__browser_click
62. mcp__browser__browser_goto
63. mcp__browser__browser_click
64. mcp__browser__browser_goto
65. mcp__browser__browser_click_xy
66. mcp__browser__browser_press
67. mcp__browser__browser_goto
68. mcp__browser__browser_click
69. mcp__browser__browser_click
70. mcp__browser__browser_click
71. mcp__browser__browser_click
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_type
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_click
76. mcp__browser__browser_click
77. mcp__browser__browser_click
78. mcp__browser__browser_click_xy
79. mcp__browser__browser_type
80. mcp__browser__browser_click
81. mcp__browser__browser_click
82. mcp__browser__browser_click
83. mcp__browser__browser_click
84. mcp__browser__browser_click
85. mcp__browser__browser_click
86. mcp__browser__browser_click_xy
87. mcp__browser__browser_click
88. mcp__browser__browser_click
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_click
91. mcp__browser__browser_click
92. mcp__browser__browser_click_xy
93. mcp__browser__browser_click
94. mcp__browser__browser_click_xy
95. mcp__browser__browser_click
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_look
98. mcp__browser__browser_type
99. mcp__browser__browser_click_xy
100. mcp__browser__browser_type
101. mcp__browser__browser_click_xy
102. mcp__browser__browser_click
103. mcp__browser__browser_type
104. mcp__browser__browser_press
105. mcp__browser__browser_press
106. mcp__browser__browser_click_xy
107. mcp__browser__browser_type
108. mcp__browser__browser_click_xy
109. mcp__browser__browser_press
110. mcp__browser__browser_press
111. mcp__browser__browser_click
112. mcp__browser__browser_click_xy
113. mcp__browser__browser_press
114. mcp__browser__browser_press
115. mcp__browser__browser_click
116. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
