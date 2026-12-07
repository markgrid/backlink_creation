# Recipe: webador

- Status: blocked_paid
- Public URL: (none)
- Username: r.osha.n.187323@gmail.com
- Link added: false
- Saved: 2026-11-17T20:28:16.052Z
- Run: /root/offpage-runner/out/signup/roshan/webador-20261117-202230

## What happened / how to repeat

The Roshan site is built and the website link is in the editor, but it is not public. Webador would not publish it without registering a paid domain, and I did not buy one.

What the page showed: clicking "Publish website" opened "Register a domain name to publish your website". The only options were registering a domain (roshan.com, .net, .org, .eu and .online were already taken) or linking a domain through a Pro or Business plan. I saw no free webador.com subdomain option. The site is visible only in the logged-in editor and preview.

Account: a Webador account for r.osha.n.187323@gmail.com already existed, so I logged in. The site is "Roshan" (site id 8850969), which the AI builder had already created with the Roshan logo and a multi-page layout. No username or handle was asked for. Public URL: none. Website link visible publicly: no. In the editor, the home page hero text now reads "Roshan Afghanistan", linked to https://www.roshan.af/. I never uploaded the cover banner file.

Recipe (reusable for another brand):
1. On https://www.webador.com/, type {brand.bio} into "Describe your business" and click "Build my website".
2. In the signup modal, pick the "Website" type, then Continue.
3. Enter {brand.name} as the website title, then Continue.
4. On the email and password step, enter {brand.email} and the password. "Sign up with Google" failed with Google error 400 redirect_uri_mismatch, so the email form is the only route. If it says the account already exists, open https://www.webador.com/login. It went straight to /v2/dashboard because the browser was already signed in.
5. On the dashboard, click Edit to open the editor, then Close checklist and OK.
6. Click the hero paragraph, press Ctrl+A and Delete, then type the text. browser_type does not work in the editor, so use browser_press one key at a time.
7. Ctrl+A to select the text, click the link icon in the toolbar, open the "Webpage" tab, enter {brand.url}, and click Save.
8. Click "Publish website". It asks for a domain registration, which is paid, so the run stops here with blocked_paid.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_goto
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click
21. mcp__browser__browser_type
22. mcp__browser__browser_type
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_goto
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_look
28. mcp__browser__browser_click
29. mcp__browser__browser_click
30. mcp__browser__browser_press
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_press
34. mcp__browser__browser_type
35. mcp__browser__browser_press
36. mcp__browser__browser_type
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_type
39. mcp__browser__browser_look
40. mcp__browser__browser_press
41. mcp__browser__browser_press
42. mcp__browser__browser_press
43. mcp__browser__browser_press
44. mcp__browser__browser_press
45. mcp__browser__browser_press
46. mcp__browser__browser_press
47. mcp__browser__browser_press
48. mcp__browser__browser_press
49. mcp__browser__browser_press
50. mcp__browser__browser_press
51. mcp__browser__browser_press
52. mcp__browser__browser_press
53. mcp__browser__browser_press
54. mcp__browser__browser_press
55. mcp__browser__browser_press
56. mcp__browser__browser_press
57. mcp__browser__browser_press
58. mcp__browser__browser_press
59. mcp__browser__browser_press
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_click
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_type
64. mcp__browser__browser_click_xy
65. mcp__browser__browser_click
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_click
68. mcp__browser__browser_goto
69. mcp__browser__browser_goto
70. mcp__browser__browser_click
71. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
