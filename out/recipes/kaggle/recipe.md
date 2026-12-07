# Recipe: kaggle

- Status: blocked_other
- Public URL: https://www.kaggle.com/roshanafghanistan
- Username: roshanafghanistan
- Link added: false
- Saved: 2026-11-18T20:58:49.976Z
- Run: /root/offpage-runner/out/signup/roshan/kaggle-20261118-205506

## What happened / how to repeat

Account created (username roshanafghanistan, display name Roshan), but the website link and bio were NOT confirmed saved. Saving the Website field returned "Permission 'users.get' was denied / Unauthenticated". After that the public profile https://www.kaggle.com/roshanafghanistan returned a 404 on every retry, though /settings still showed the account as signed in. The bio was typed and I clicked Save, but I never saw it confirmed. No logo was uploaded. The link is not verified as visible.

Recipe:
1. Open https://www.kaggle.com/account/login (the script's URL had a trailing period, which gave a 404). Click "OK, Got it" on the cookie notice, then "Sign in with Google".
2. Choose {brand.email}, type the Google password, click Next, then Continue on the consent screen.
3. On "Complete registration", set Full name to {brand.name}. If the username is taken ("roshan" and "roshanaf" were), click Edit and enter the next candidate. "roshanafghanistan" worked. Click Next, then "I Agree".
4. Open https://www.kaggle.com/{username}, click "Edit your public profile", click the pencil next to Bio, click inside the editor, type {brand.bio} and click Save.
5. Click the pencil under the avatar, type {brand.url} into the Website field and click Save. This is where the permission error appeared.
6. Reload the profile to confirm the link. This is where the 404 appeared.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_type
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_click
19. mcp__browser__browser_click
20. mcp__browser__browser_goto
21. mcp__browser__browser_look
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_type
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_type
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_goto
35. mcp__browser__browser_goto
36. mcp__browser__browser_look
37. mcp__browser__browser_goto
38. mcp__browser__browser_look
39. mcp__browser__browser_goto
40. mcp__browser__browser_look
41. mcp__browser__browser_goto
42. mcp__browser__browser_look
43. mcp__browser__browser_look
44. mcp__browser__browser_goto
45. mcp__browser__browser_click
46. mcp__browser__browser_goto
47. mcp__browser__browser_look
48. mcp__browser__browser_goto
49. mcp__browser__browser_look
50. mcp__browser__browser_look
51. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
