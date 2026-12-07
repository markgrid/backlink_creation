# Recipe: bit-ai

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T12:53:47.444Z
- Run: /root/offpage-runner/out/signup/roshan/bit-ai-20261118-124717

## What happened / how to repeat

Not finished: I could not get past the emailed 6-digit code on bit.ai signup, so there is no account, page or public URL. No username was set and no website link was added.

What happened:
- The script's earlier fill failed because the page was still the bit.ai marketing homepage. No account had been created.
- I started signup with r.osha.n.187323@gmail.com. Bit.ai sent one code, 948059, at 12:47 PM. Gmail asked for the password, I entered it, and the code email appeared.
- The browser tools give me only one tab. Opening Gmail meant leaving the code page, and going back to signup and re-entering the email each time.
- Every code I entered afterwards returned "Invalid Code". Those were 948059 (several times, typed into all six boxes) and 442650, an older code from the inbox.
- Re-requesting the code in this session sent no new email. Gmail showed only the 12:47 mail for from:bit.ai in the last day.
- The code is probably tied to the original request or has expired, and I couldn't read it without losing that page.
- Log in on bit.ai only offers an organization-subdomain form. There was no Google sign-in option.

Recipe for the next try (needs two tabs, or a way to read the mail without leaving the page):
1. Open https://app.bit.ai/organization/create.
2. Type {brand.email} into the Email Address field and press Enter.
3. Read the 6-digit code from the "Bit.ai Confirmation Code" email in Gmail, without leaving the bit.ai tab.
4. Click the first of the six code boxes and press the digits one at a time. Typing the whole code into the field only fills box 1.
5. Continue onboarding: workspace name {brand.name}, free plan, decline upgrades.
6. Create a doc titled {brand.name} with 2-4 paragraphs from {brand.bio}, plus one link to {brand.url} with the text "{brand.name}".
7. Share the doc publicly and confirm the link shows.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_goto
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_press
13. mcp__browser__browser_look
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_type
18. mcp__browser__browser_press
19. mcp__browser__browser_type
20. mcp__browser__browser_press
21. mcp__browser__browser_look
22. mcp__browser__browser_goto
23. mcp__browser__browser_look
24. mcp__browser__browser_look
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_type
30. mcp__browser__browser_press
31. mcp__browser__browser_look
32. mcp__browser__browser_type
33. mcp__browser__browser_press
34. mcp__browser__browser_type
35. mcp__browser__browser_look
36. mcp__browser__browser_click
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_press
39. mcp__browser__browser_press
40. mcp__browser__browser_press
41. mcp__browser__browser_press
42. mcp__browser__browser_press
43. mcp__browser__browser_press
44. mcp__browser__browser_press
45. mcp__browser__browser_look
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_press
48. mcp__browser__browser_press
49. mcp__browser__browser_press
50. mcp__browser__browser_press
51. mcp__browser__browser_press
52. mcp__browser__browser_press
53. mcp__browser__browser_look
54. mcp__browser__browser_goto
55. mcp__browser__browser_goto
56. mcp__browser__browser_type
57. mcp__browser__browser_press
58. mcp__browser__browser_press
59. mcp__browser__browser_goto
60. mcp__browser__browser_goto
61. mcp__browser__browser_look
62. mcp__browser__browser_look
63. mcp__browser__browser_click
64. mcp__browser__browser_goto
65. mcp__browser__browser_type
66. mcp__browser__browser_press
67. mcp__browser__browser_click_xy
68. mcp__browser__browser_press
69. mcp__browser__browser_press
70. mcp__browser__browser_press
71. mcp__browser__browser_press
72. mcp__browser__browser_press
73. mcp__browser__browser_press
74. mcp__browser__browser_goto
75. mcp__browser__browser_click
76. mcp__browser__browser_goto
77. mcp__browser__browser_goto
78. mcp__browser__browser_type
79. mcp__browser__browser_press
80. mcp__browser__browser_click_xy
81. mcp__browser__browser_press
82. mcp__browser__browser_press
83. mcp__browser__browser_press
84. mcp__browser__browser_press
85. mcp__browser__browser_press
86. mcp__browser__browser_click
87. mcp__browser__browser_press
88. mcp__browser__browser_goto
89. mcp__browser__browser_look
90. mcp__browser__browser_look
91. mcp__browser__browser_click
92. mcp__browser__browser_goto
93. mcp__browser__browser_click
94. mcp__browser__browser_goto
95. mcp__browser__browser_type
96. mcp__browser__browser_press
97. mcp__browser__browser_goto
98. mcp__browser__browser_click
99. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
