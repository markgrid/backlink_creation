# Recipe: trustpilot

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:07:17.307Z
- Run: /root/offpage-runner/out/signup/roshan/trustpilot-20261118-140023

## What happened / how to repeat

Blocked at the last signup step. The account was not created, so there is no profile, no public URL, no username and no website link. Trustpilot's "Send link" button (activation email) fails every time. The page shows "Sorry, we couldn't complete your request. Try submitting your information again." and the button spinner never finishes. The page says it is protected by reCAPTCHA, and no challenge was shown. I submitted it four times in two full runs of the form. Gmail (signed in with the supplied password) had no Trustpilot email after either run, so there was no link to open.

Steps tried:
1. Opened https://business.trustpilot.com/ and clicked "Create free account", which opens signup.business.trustpilot.com/create-account. It is an email-link signup only, with no Google button.
2. Business details: set Business location to {brand.country} using the select (click it, ArrowDown, Enter). Typed {brand.name} as Business name and {brand.url_domain} (roshan.af) as Business website. Clicked Next.
3. Additional details: typed a job title ("Communications Team"). Annual revenue and Number of employees are required, so I picked the first option in each (not real company figures). Clicked Next.
4. Personal details: First name {brand.name}, Last name "Team". Phone country code +93, and the number 799971333 from the brand's public phone (+93 79 997 1333). Clicked Next. The first time, a "Try Plus for 14 days" upsell appeared and I clicked "No, thanks".
5. Activate account: typed {brand.email} (r.osha.n.187323@gmail.com) and clicked "Send link". This is where it fails.
6. Opened https://mail.google.com and signed in with the supplied password. Searched "trustpilot". The only result was an older "Upgrade for premium features" message, with no activation link.
7. Reloaded the signup page and repeated steps 2 to 5. The result was the same error and still no email.

Next step: retry later, or from a different network or browser session. If the reCAPTCHA is what rejects the request, it may pass then. After the activation link arrives, the remaining steps are to open it, decline the paid plan, and fill in the profile.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_press
11. mcp__browser__browser_press
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_press
17. mcp__browser__browser_press
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_press
20. mcp__browser__browser_press
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_press
28. mcp__browser__browser_press
29. mcp__browser__browser_type
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_type
32. mcp__browser__browser_click
33. mcp__browser__browser_type
34. mcp__browser__browser_click
35. mcp__browser__browser_look
36. mcp__browser__browser_click
37. mcp__browser__browser_look
38. mcp__browser__browser_goto
39. mcp__browser__browser_look
40. mcp__browser__browser_click
41. mcp__browser__browser_click
42. mcp__browser__browser_type
43. mcp__browser__browser_press
44. mcp__browser__browser_look
45. mcp__browser__browser_goto
46. mcp__browser__browser_look
47. mcp__browser__browser_look
48. mcp__browser__browser_goto
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_press
51. mcp__browser__browser_press
52. mcp__browser__browser_type
53. mcp__browser__browser_type
54. mcp__browser__browser_click
55. mcp__browser__browser_press
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_click_xy
58. mcp__browser__browser_type
59. mcp__browser__browser_click
60. mcp__browser__browser_type
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_press
63. mcp__browser__browser_press
64. mcp__browser__browser_click_xy
65. mcp__browser__browser_press
66. mcp__browser__browser_press
67. mcp__browser__browser_click
68. mcp__browser__browser_click
69. mcp__browser__browser_type
70. mcp__browser__browser_click_xy
71. mcp__browser__browser_type
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_press
74. mcp__browser__browser_press
75. mcp__browser__browser_click_xy
76. mcp__browser__browser_type
77. mcp__browser__browser_click
78. mcp__browser__browser_type
79. mcp__browser__browser_click
80. mcp__browser__browser_look
81. mcp__browser__browser_click
82. mcp__browser__browser_goto
83. mcp__browser__browser_look
84. mcp__browser__browser_look
85. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
