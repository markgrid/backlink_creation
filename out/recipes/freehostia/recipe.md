# Recipe: freehostia

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:31:10.646Z
- Run: /root/offpage-runner/out/signup/roshan/freehostia-20261117-201457

## What happened / how to repeat

No account was created, so there is no public URL, no username and no website link. The Freehostia signup form rejects the required email r.osha.n.187323@gmail.com.

What I tried:
1. https://www.freehostia.com/signup.html returned "Page was not found". I opened the homepage and clicked "SIGN UP NOW FOR FREE", which led to /cart/. That page offers the free plan at $0.00.
2. I clicked Continue and reached /cart/payment/, the "Account Details" form. It asks for Organization, First and Last name, Email, Country, Address, City, Province, Zip and Phone, and has a terms checkbox and a reCAPTCHA. It is the free cloud hosting plan, with no card and no Google sign-in.
3. I filled these fields:
   - Organization: {brand.legal_name}
   - First name: {brand.name}
   - Last name: Team
   - Address: {brand.address}
   - City: {brand.city}
   - Province: {brand.city}
   - Zip: {brand.postal}
   - Country: Afghanistan, picked by clicking the select and pressing "A" then Enter. Clicking the option list directly did not work, and the End key changed the country to Zimbabwe until I fixed it.
   - Phone: {brand.phone}. The form reformats this field and dropped a digit once, so check it.
   - Email: {brand.email}
4. All fields except the email turned green. The email field stayed red with the tooltip "Valid email address, e.g. you@my-best-domain.com". I retyped it several times, blurred the field and re-entered it key by key, and it never validated.
5. I ticked the terms checkbox and solved the reCAPTCHA image challenges (cars, then fire hydrants). I clicked Continue twice. Both times the page stayed on /cart/payment/ and the reCAPTCHA reset to "Verification expired. Check the checkbox again."

The site's client-side email validator seems to reject this address, which has several dots and digits. I did not use a different email, since the task fixes it. A reusable recipe would have to wait until the validator accepts the email, or the site changes.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_type
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_type
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_type
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_type
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_type
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_type
29. mcp__browser__browser_press
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_type
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click
34. mcp__browser__browser_press
35. mcp__browser__browser_look
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_type
39. mcp__browser__browser_press
40. mcp__browser__browser_click
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_press
48. mcp__browser__browser_press
49. mcp__browser__browser_click
50. mcp__browser__browser_type
51. mcp__browser__browser_type
52. mcp__browser__browser_click
53. mcp__browser__browser_press
54. mcp__browser__browser_press
55. mcp__browser__browser_click
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_press
58. mcp__browser__browser_press
59. mcp__browser__browser_type
60. mcp__browser__browser_click
61. mcp__browser__browser_type
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_click
64. mcp__browser__browser_press
65. mcp__browser__browser_click
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_click
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_click_xy
70. mcp__browser__browser_click_xy
71. mcp__browser__browser_click_xy
72. mcp__browser__browser_click
73. mcp__browser__browser_click_xy
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_click
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_click
79. mcp__browser__browser_click_xy
80. mcp__browser__browser_click_xy
81. mcp__browser__browser_click_xy
82. mcp__browser__browser_click_xy
83. mcp__browser__browser_click
84. mcp__browser__browser_click_xy
85. mcp__browser__browser_click_xy
86. mcp__browser__browser_click_xy
87. mcp__browser__browser_click
88. mcp__browser__browser_click_xy
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_click
91. mcp__browser__browser_click_xy
92. mcp__browser__browser_click
93. mcp__browser__browser_click_xy
94. mcp__browser__browser_click
95. mcp__browser__browser_click_xy
96. mcp__browser__browser_click_xy
97. mcp__browser__browser_click_xy
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_click
100. mcp__browser__browser_click_xy
101. mcp__browser__browser_look
102. mcp__browser__browser_click
103. mcp__browser__browser_press
104. mcp__browser__browser_click
105. mcp__browser__browser_click_xy
106. mcp__browser__browser_press
107. mcp__browser__browser_press
108. mcp__browser__browser_press
109. mcp__browser__browser_click
110. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
