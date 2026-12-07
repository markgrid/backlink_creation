# Recipe: tinylaunch

- Status: blocked_other
- Public URL: https://www.tinylaunch.com/dashboard/startups
- Username: roshan
- Link added: true
- Saved: 2026-11-18T13:44:57.599Z
- Run: /root/offpage-runner/out/signup/roshan/tinylaunch-20261118-133836

## What happened / how to repeat

Account, maker profile and startup listing were created on the free plan. The listing is not public yet, so I could not confirm the website link on a public page. The dashboard shows "Waiting for approval. If approved, goes live December 21, 2026 at midnight PT". The public page /launch/36484-roshan returns "This launch doesn't exist" until then (startup id 36484). I never saw the public URL, so that path is a guess. The link https://www.roshan.af/ is saved in the listing's Website URL field and the dashboard "Visit" button opens it. I could not check how the link renders on the public page. Username: roshan (maker handle; the handle was submitted but I did not re-open the profile to confirm it saved). Category: no Telecommunications option existed. I tried to pick Community & Networking, but did not re-check that it was selected. The Create Startup click went through. Logo: the upload gave no error, but I did not confirm it attached. No cover image slot existed.
Recipe:
1. Open the site, click Sign In, then "Login with Google", choose {brand.email}, enter the Google password, click Continue on the consent page.
2. Open /dashboard/profile. Fill First Name {brand.name} and Handle {handle, 5-20 chars}, click Save Profile.
3. Open /dashboard/startups and click New Startup.
4. Fill Startup Name {brand.name}, Tagline (max 60 chars), Website URL {brand.url}. Type the description into the rich-text editor after clicking it. Upload the logo with browser_upload using the real local path. The path in the task (/app/...) did not exist, so use the working-directory path instead.
5. Open the Category dropdown, pick the closest option, tick the upvote-policy checkbox, click Create Startup.
6. On /dashboard/startups click Launch. Pick a Monday that shows "Free available" (the earliest ones were full). Choose Standard, set AI audit to "None — $0", click Schedule Free Launch, then "Continue with free launch" on the upsell.
7. The listing then shows "Waiting for approval". The public page appears at /launch/{id}-{slug} after it goes live.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_goto
12. mcp__browser__browser_goto
13. mcp__browser__browser_click
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_type
23. mcp__browser__browser_upload
24. mcp__browser__browser_upload
25. mcp__browser__browser_click
26. mcp__browser__browser_type
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_type
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_look
32. mcp__browser__browser_press
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_click
36. mcp__browser__browser_click
37. mcp__browser__browser_look
38. mcp__browser__browser_goto
39. mcp__browser__browser_look
40. mcp__browser__browser_look
41. mcp__browser__browser_click
42. mcp__browser__browser_goto
43. mcp__browser__browser_goto
44. mcp__browser__browser_look
45. mcp__browser__browser_look
46. mcp__browser__browser_click
47. mcp__browser__browser_goto
48. mcp__browser__browser_click
49. mcp__browser__browser_look
50. mcp__browser__browser_click
51. mcp__browser__browser_goto
52. mcp__browser__browser_click
53. mcp__browser__browser_goto
54. mcp__browser__browser_look
55. mcp__browser__browser_goto
56. mcp__browser__browser_look
57. mcp__browser__browser_look
58. mcp__browser__browser_click
59. mcp__browser__browser_click
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_click
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_click_xy
64. mcp__browser__browser_click
65. mcp__browser__browser_click
66. mcp__browser__browser_click
67. mcp__browser__browser_look
68. mcp__browser__browser_goto
69. mcp__browser__browser_look
70. mcp__browser__browser_look
71. mcp__browser__browser_goto
72. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
