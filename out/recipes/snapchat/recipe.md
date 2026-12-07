# Recipe: snapchat

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T00:37:55.869Z
- Run: /root/offpage-runner/out/signup/roshan/snapchat-20261118-002836

## What happened / how to repeat

Snapchat refused to create the account, so there is no profile and no website link. Each attempt ended with "We couldn't create your account. If you're using a VPN or proxy, turn it off and try again." Snapchat appears to block this network or browser. No public URL and no username were obtained. Login with the same Google account also fails ("accountNotFound"), so nothing was created. Nothing was done in a way that would change the Google account.

Steps tried:
1. Opened https://accounts.snapchat.com/v2/signup. The script's URL had a trailing period and gave a 404, so I dropped the period.
2. Clicked the "Sign in as {brand.name}" Google button, picked {brand.email}, and was returned to Step 1 of 2 with the email locked.
3. Filled First name={brand.name}, Month=January (click the field, press ArrowDown, press Enter), Day=15 (a text input), Year=1990 (a text input), Username={username candidate}, and a password.
4. Clicked "Agree and Continue". A "Find all your friends" dialog appeared, and I clicked "Skip".
5. Tried usernames "roshan", "roshanaf" and "roshanofficial". Each time the form showed the VPN/proxy error. For "roshan" the first run showed no error text, but a later login showed no account existed.
6. The public page snapchat.com/@roshan belongs to a different user, "Roshan_singh_6565". It is not Roshan's.

This needs a different network or IP, or a manual signup. Details for the retry: the Day and Year fields are plain inputs, the Month dropdown only responds to keyboard input, and the signup page loads blank for several seconds.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_look
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_press
16. mcp__browser__browser_press
17. mcp__browser__browser_look
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_press
22. mcp__browser__browser_press
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_press
27. mcp__browser__browser_press
28. mcp__browser__browser_press
29. mcp__browser__browser_click
30. mcp__browser__browser_type
31. mcp__browser__browser_type
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_click
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_click
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_look
40. mcp__browser__browser_click
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_look
43. mcp__browser__browser_goto
44. mcp__browser__browser_goto
45. mcp__browser__browser_look
46. mcp__browser__browser_click
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_look
49. mcp__browser__browser_click
50. mcp__browser__browser_look
51. mcp__browser__browser_look
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_look
54. mcp__browser__browser_look
55. mcp__browser__browser_goto
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_click
58. mcp__browser__browser_look
59. mcp__browser__browser_type
60. mcp__browser__browser_type
61. mcp__browser__browser_type
62. mcp__browser__browser_type
63. mcp__browser__browser_type
64. mcp__browser__browser_click_xy
65. mcp__browser__browser_press
66. mcp__browser__browser_press
67. mcp__browser__browser_click
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_click
70. mcp__browser__browser_click_xy
71. mcp__browser__browser_click
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_type
74. mcp__browser__browser_click
75. mcp__browser__browser_click
76. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
