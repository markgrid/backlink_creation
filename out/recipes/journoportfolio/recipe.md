# Recipe: journoportfolio

- Status: blocked_paid
- Public URL: https://roshan2.journoportfolio.com/
- Username: roshan2
- Link added: true
- Saved: 2026-11-17T22:03:08.723Z
- Run: /root/offpage-runner/out/signup/roshan/journoportfolio-20261117-215914

## What happened / how to repeat

The account and profile are set up on the free plan, but the site cannot be viewed publicly without a paid plan. The page shows "Your portfolio is currently unpublished. Upgrade to publish →", and the public URL https://roshan2.journoportfolio.com/ returned "404 Page not found" in my last check. The website link is in the profile bio and visible only in the logged-in editor. I did not confirm it renders as a clickable link, and it is not public. Username/subdomain: roshan2 (assigned by the site; no handle prompt appeared).

Recipe:
1. Open {site}/register/, tick "I agree to the Terms of Service and Privacy Policy" in the "Legal Stuff" popup after clicking "Signup with Google", then click Continue.
2. Choose the {brand.email} account, type the Google password if asked, then click Continue on the consent page.
3. On the theme picker, click "Use this theme" on the first theme.
4. In the "Setup your profile" wizard, fill Portfolio Title = {brand.name} and Main Heading = a short tagline. Type {brand.bio} plus "Website: roshan.af" into the Profile Bio.
5. Select the text "roshan.af" with Ctrl+End and Shift+Left, click the link icon, enter {brand.url} (text "roshan.af"), and click Insert.
6. Upload the logo file to the Profile Image input and click Save.
7. Click Next through Pages, Fonts and Colors, then click Skip on the portfolio items step.
8. Publishing needs a paid plan (Get Pro), so the site stays unpublished on free.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_press
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_look
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_type
22. mcp__browser__browser_upload
23. mcp__browser__browser_upload
24. mcp__browser__browser_click
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_look
27. mcp__browser__browser_press
28. mcp__browser__browser_press
29. mcp__browser__browser_press
30. mcp__browser__browser_press
31. mcp__browser__browser_press
32. mcp__browser__browser_press
33. mcp__browser__browser_press
34. mcp__browser__browser_press
35. mcp__browser__browser_press
36. mcp__browser__browser_press
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_type
40. mcp__browser__browser_click
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click
44. mcp__browser__browser_click
45. mcp__browser__browser_click
46. mcp__browser__browser_click
47. mcp__browser__browser_click
48. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
