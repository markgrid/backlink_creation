# Recipe: contra

- Status: done
- Public URL: https://contra.com/roshan_3wkw89hp
- Username: roshan_3wkw89hp
- Link added: true
- Saved: 2026-11-18T07:46:23.854Z
- Run: /root/offpage-runner/out/signup/roshan/contra-20261118-074009

## What happened / how to repeat

Account created via Google sign-in. Profile https://contra.com/roshan_3wkw89hp has the name "Roshan Telecom", the one-liner "Afghanistan's leading total communications provider" and the Roshan logo. The website link https://www.roshan.af/ is saved under Portfolio in the profile's social links and shows as a globe icon on the public profile. I did not confirm it by reading the page text, because the page text came back empty after reload.

Known gaps:
- The username could not be chosen. Contra assigned roshan_3wkw89hp, and /roshan returns 404.
- The link text "Roshan 4G network" could not be set, because Contra only shows the bare URL.
- The long bio did not persist. It was typed into the About box and I clicked away, but the box looked empty after reload.
- No cover image slot was used.
- The "Roshan" company claim (roshan.af) was submitted for review, which is not the profile itself.
- The free plan was kept and no upsell was accepted.

Recipe:
1. Open {signup_url}. Click "Continue with Google", choose {brand.email}, type the Google password if asked, then click Continue.
2. Onboarding step 1: upload {logo_square} (use a path that exists on the local machine), set the first name to {brand.name}, last name to a short word, one-liner to {brand.short_bio} (60 characters max), then Continue.
3. Step 2: click "Get hired and get paid", then Continue. Step 3: click "As a company or studio", then Continue. The text click timed out, so I used coordinate clicks.
4. Step 4: in the company search type {brand.name}, pick the result whose domain matches {brand.url}, then click "Add company". This submits a claim for review.
5. In the workspace, dismiss the wallet prompt with "I'll do this later" and click "Profile" in the sidebar.
6. Click "Add social links", then "Portfolio". Click into the URL field (use coordinates), type {brand.url}, and click "Add link".
7. Reload https://contra.com/{profile_slug}/about to check the public page.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_look
11. mcp__browser__browser_upload
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_upload
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_click
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_click
26. mcp__browser__browser_look
27. mcp__browser__browser_click
28. mcp__browser__browser_type
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_look
32. mcp__browser__browser_click
33. mcp__browser__browser_look
34. mcp__browser__browser_goto
35. mcp__browser__browser_goto
36. mcp__browser__browser_look
37. mcp__browser__browser_click
38. mcp__browser__browser_click
39. mcp__browser__browser_click
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_look
42. mcp__browser__browser_click
43. mcp__browser__browser_type
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_type
46. mcp__browser__browser_click
47. mcp__browser__browser_click
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_click
50. mcp__browser__browser_type
51. mcp__browser__browser_click
52. mcp__browser__browser_goto
53. mcp__browser__browser_look
54. mcp__browser__browser_look
55. mcp__browser__browser_goto
56. mcp__browser__browser_look
57. mcp__browser__browser_click_xy
58. mcp__browser__browser_look
59. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
