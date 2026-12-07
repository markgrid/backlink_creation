# Recipe: softr

- Status: done
- Public URL: https://roshan.softr.app/
- Username: roshan
- Link added: true
- Saved: 2026-11-17T20:43:13.167Z
- Run: /root/offpage-runner/out/signup/roshan/softr-20261117-203510

## What happened / how to repeat

The public page is live at https://roshan.softr.app/ with the "Roshan" link to https://www.roshan.af/ visible. I did not upload the logo or cover image, and the page still shows Softr's sample blocks and sidebar ("Projects", "Form") below the Roshan text.

The studio was already signed in as r.osha.n.187323@gmail.com. The account's workspace name is "roshan". It is on a 6-day Business trial; I did not start or pay for anything. The softr.app subdomain is free.

Username/handle: roshan (workspace name; the subdomain is roshan.softr.app).

Recipe:
1. Open https://studio.softr.io/ (log in if needed). The Dashboard shows.
2. Click "Application", then "Create classic app", then "Start blank".
3. Pick "Softr Databases" and click Continue. The builder opens with a template Home page.
4. In the right panel's block search, type the page prompt: title "{topic}: how {brand.name} keeps {country} connected", 2-4 short paragraphs from {brand.bio} and the facts, and exactly one link with text "{brand.name}" to {brand.url}.
5. The panel shows "No pre-built blocks match". Click "Build your own". The AI generates a text block with the title, paragraphs and link.
6. Click Publish. Click the pencil beside the Softr domain, type {brand.slug}, click the tick, then click Publish again.
7. Click the gear next to the page name "Home" in the top bar to open Page settings. Under Visibility, set "Who can see this Page" to Everyone (the default is Logged-in users, which sends visitors to a login page). Click Publish and Publish again.
8. Open https://{brand.slug}.softr.app/ logged out and confirm the link shows.

The browser tool often returned "page unchanged" after clicks. Calling click on a nonexistent selector forced a screenshot, which let me use click_xy.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_goto
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_look
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_press
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_look
31. mcp__browser__browser_press
32. mcp__browser__browser_press
33. mcp__browser__browser_type
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_goto
40. mcp__browser__browser_goto
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_click
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_look
47. mcp__browser__browser_click
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_click
50. mcp__browser__browser_click
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_goto
54. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
