# Recipe: sourcehut

- Status: blocked_other
- Public URL: (none)
- Username: roshanaf
- Link added: false
- Saved: 2026-11-19T04:20:25.964Z
- Run: /root/offpage-runner/out/signup/roshan/sourcehut-20261119-041512

## What happened / how to repeat

Account suspended by sourcehut as spam, so no profile or link could be added. The account was ~roshanaf on r.osha.n.187323@gmail.com. "roshan" was already taken. Public URL: none. Website link visible: no.

What I tried:
1. Opened https://meta.sr.ht/register and clicked "Sign up for free" (contributor), which goes to /register/step2.
2. Filled Username, Email address ({brand.email}) and Password, then clicked Register. The first attempts used the Google password, which the form rejects as too weak. The page text gave no error, only a screenshot showed it.
3. Tried usernames in order. "roshan" and "roshanaf" showed "already in use", and "roshanafghanistan" showed "email already in use". So the account must have been created earlier under roshanaf.
4. Used /forgot with {brand.email}. Gmail "All Mail" had a "Reset your sourcehut password" mail addressed to ~roshanaf, so the account is tied to this email.
5. Opened the reset link and set a new password. After submit, https://meta.sr.ht/profile only showed: "Your account has been suspended for the following reason: Spam. Contact support."

I did not contact support. Another run would need sourcehut support to lift the suspension.

Tips for reuse:
- Passwords must be long. Use a passphrase.
- Validation errors only show in a screenshot (e.g. a forced failing click).
- Gmail's inbox view can lag, so check #all for new mail.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_goto
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_press
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_click
20. mcp__browser__browser_type
21. mcp__browser__browser_press
22. mcp__browser__browser_look
23. mcp__browser__browser_goto
24. mcp__browser__browser_look
25. mcp__browser__browser_goto
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_goto
30. mcp__browser__browser_type
31. mcp__browser__browser_type
32. mcp__browser__browser_type
33. mcp__browser__browser_press
34. mcp__browser__browser_click
35. mcp__browser__browser_goto
36. mcp__browser__browser_look
37. mcp__browser__browser_goto
38. mcp__browser__browser_click
39. mcp__browser__browser_type
40. mcp__browser__browser_type
41. mcp__browser__browser_type
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click
44. mcp__browser__browser_type
45. mcp__browser__browser_type
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_type
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_click
50. mcp__browser__browser_type
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_goto
53. mcp__browser__browser_type
54. mcp__browser__browser_press
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_type
57. mcp__browser__browser_click_xy
58. mcp__browser__browser_goto
59. mcp__browser__browser_goto
60. mcp__browser__browser_look
61. mcp__browser__browser_goto
62. mcp__browser__browser_look
63. mcp__browser__browser_goto
64. mcp__browser__browser_goto
65. mcp__browser__browser_click
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_goto
68. mcp__browser__browser_type
69. mcp__browser__browser_press
70. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
