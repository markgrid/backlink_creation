# Recipe: futurepedia

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T13:56:49.639Z
- Run: /root/offpage-runner/out/signup/roshan/futurepedia-20261118-135016

## What happened / how to repeat

No Futurepedia profile or listing was created, so there is no public URL and the website link is not visible. The site never let me into an account. Futurepedia also has no public company-profile page to add a link to; the only user features are an AI-tool-stack personalisation flow. No username was set.

What I tried:
1. On https://www.futurepedia.io/register I declined cookies. I filled First Name {brand.name}, Last Name Team, Email {brand.email}, a password, Website {brand.url}, and Number of employees (a native select; I set it with the arrow keys).
2. The Phone field was required and the country defaulted to US. I clicked the flag, pressed Home and Enter to switch it to Afghanistan (+93), and typed the company's public phone {brand.phone}. I clicked "Create free account" several times. The page gave no confirmation or error afterwards, and no email arrived in Gmail.
3. On /login I tried "Sign In with Google" twice: I chose the account, typed the Google password, and clicked Continue on the consent screen. The Google popup closed, but the Futurepedia page showed "Something went wrong" and "Couldn't sign you in, please try again later". The homepage still showed "Sign In" afterwards.
4. Email and password sign-in on /login returned the same "Couldn't sign you in, please try again later." A search of Gmail for "futurepedia" found nothing, so there was no confirmation mail to open.
5. /submit-tool returns a 404.

Both sign-in methods fail with the same site error. I can't tell whether the registration in step 2 created an account.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_type
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_look
20. mcp__browser__browser_press
21. mcp__browser__browser_press
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_click
26. mcp__browser__browser_type
27. mcp__browser__browser_press
28. mcp__browser__browser_type
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_look
31. mcp__browser__browser_click
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_type
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_press
36. mcp__browser__browser_press
37. mcp__browser__browser_click
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_type
40. mcp__browser__browser_click
41. mcp__browser__browser_look
42. mcp__browser__browser_click
43. mcp__browser__browser_goto
44. mcp__browser__browser_goto
45. mcp__browser__browser_click
46. mcp__browser__browser_look
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_look
49. mcp__browser__browser_click
50. mcp__browser__browser_type
51. mcp__browser__browser_press
52. mcp__browser__browser_click
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_goto
55. mcp__browser__browser_goto
56. mcp__browser__browser_goto
57. mcp__browser__browser_look
58. mcp__browser__browser_type
59. mcp__browser__browser_type
60. mcp__browser__browser_click
61. mcp__browser__browser_look
62. mcp__browser__browser_click
63. mcp__browser__browser_click
64. mcp__browser__browser_click
65. mcp__browser__browser_look
66. mcp__browser__browser_goto
67. mcp__browser__browser_look
68. mcp__browser__browser_goto
69. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
