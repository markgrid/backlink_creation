# Recipe: awardspace

- Status: blocked_challenge
- Public URL: (none)
- Username: roshan
- Link added: false
- Saved: 2026-11-17T20:19:01.810Z
- Run: /root/offpage-runner/out/signup/roshan/awardspace-20261117-200943

## What happened / how to repeat

No account or page was created, and nothing is published. The AwardSpace form accepts my input but never submits, so I stopped after several tries.

What I found and tried:
1. The script's /signup/ URL is the paid hosting-order form. It only offers Basic and Max Pack Plus plans, and Basic is 2.99 USD. I did not buy anything. The free signup is at /free-web-hosting-registration/, reached from the home page via "Get Started".
2. On that page I clicked "Google". It opened a Google sign-in that asked for the email and password, so I entered r.osha.n.187323@gmail.com and the supplied password. It returned to the AwardSpace registration page with no session, and a later Google click did nothing visible.
3. I filled the email form with name {brand.name}, email {brand.email} and a password, then clicked "Register Now!". The page stayed on the same URL with the typed values still in the fields. There was no error, no redirect and no confirmation text.
4. Gmail (search "awardspace") showed no confirmation or welcome mail.
5. On /user-login/ the page text shows the form but nothing responds. The Google button does nothing. Typing into the ClientID/Email and Password fields timed out, and screenshots showed the fields still empty. I could not log in.
6. The /dashboard/ and /login/ paths returned 403.

The page looks stuck or script-blocked, possibly by an invisible bot check. No challenge was visible.

Reusable recipe (for the next attempt):
1. Open https://www.awardspace.com/ and click "Get Started" to reach /free-web-hosting-registration/. Do not use /signup/, which is the paid order form.
2. Use Google sign-in if it works. Otherwise fill name {brand.name}, email {brand.email} and a password, then click "Register Now!".
3. Confirm by email or log in at /user-login/. Then create the free hosting with a free subdomain, and upload an index page containing the title, short paragraphs from {brand.bio}, the logo, and one link to {brand.url} with the text "{brand.name}".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_press
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_look
10. mcp__browser__browser_press
11. mcp__browser__browser_press
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_goto
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_click
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_type
24. mcp__browser__browser_click
25. mcp__browser__browser_look
26. mcp__browser__browser_goto
27. mcp__browser__browser_goto
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click
30. mcp__browser__browser_type
31. mcp__browser__browser_type
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click
37. mcp__browser__browser_goto
38. mcp__browser__browser_goto
39. mcp__browser__browser_goto
40. mcp__browser__browser_click
41. mcp__browser__browser_click
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click
44. mcp__browser__browser_type
45. mcp__browser__browser_type
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_look
48. mcp__browser__browser_goto
49. mcp__browser__browser_look
50. mcp__browser__browser_goto
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_type
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_type
55. mcp__browser__browser_press
56. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
