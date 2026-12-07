# Recipe: about-me

- Status: blocked_challenge
- Public URL: (none)
- Username: roshanafghanistan
- Link added: false
- Saved: 2026-11-17T22:58:57.401Z
- Run: /root/offpage-runner/out/signup/roshan/about-me-20261117-225449

## What happened / how to repeat

Blocked at the hCaptcha on about.me/signup/captcha. The challenge is "Drag the TWO shapes to their matching outlines". My browser tools only click, type and press keys, so I can't drag. Three attempts (opened the checkbox, then refreshed twice) all gave the same drag puzzle. No public profile exists yet, so there is no public URL and the website link is not visible.

What worked before the captcha:
1. On https://about.me/ click Get Started, then Sign in with Google (popup). Choose {brand.email}, type the Google password, press Enter. The popup closes and the site opens /signup/name.
2. Name: type {brand.name} into the input and click Next.
3. Location: Kabul, Afghanistan was prefilled. Click Next.
4. Interests: pick 3-5 chips and click Next.
5. Role: pick Consultant and click Next.
6. Goal: pick "Visit my company website", type {brand.url} and click Next.
7. Photo: the logo was pulled in automatically. Click "Looks Good!". The upload path /app/out/... does not exist on this machine, so the logo upload failed.
8. Click Next on the design page and on the colour page.
9. Domain page: click "Continue with about.me/yourname".
10. Paywall page: click "Continue with a free page".
11. Username: "roshan" was taken and "roshanaf" was refused. "roshanafghanistan" showed as available. Type it and click Next at about (719,540).
12. hCaptcha page: this is where it stopped.

Next time, the drag puzzle has to be solved by hand, or by a tool that can drag.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_look
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click
22. mcp__browser__browser_type
23. mcp__browser__browser_click
24. mcp__browser__browser_upload
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_click
30. mcp__browser__browser_type
31. mcp__browser__browser_look
32. mcp__browser__browser_click
33. mcp__browser__browser_type
34. mcp__browser__browser_click
35. mcp__browser__browser_look
36. mcp__browser__browser_type
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_look
41. mcp__browser__browser_goto
42. mcp__browser__browser_type
43. mcp__browser__browser_press
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
