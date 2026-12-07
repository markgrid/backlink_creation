# Recipe: airtable-community

- Status: done
- Public URL: https://community.airtable.com/members/roshanaf-111125
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T17:20:41.992Z
- Run: /root/offpage-runner/out/signup/roshan/airtable-community-20261118-171535

## What happened / how to repeat

The profile exists and the website URL shows on it as plain text in the Signature field. It is not a clickable "Roshan" anchor, because the site has no website field. The public page lists Company Roshan, Job Title Communications Team, City Kabul, Country Afghanistan, and Signature "Roshan - https://www.roshan.af/". The short bio was typed into "A bit about yourself", but the About section does not display it. The logo was uploaded and applied. I did not confirm that it shows on the profile page. No cover image slot exists. "roshan" was already taken, so the username is roshanaf.

Recipe:
1. Open the community home page, click Create topic, then click the Login button in the header.
2. In the popup click "Log in with Airtable SSO". The Airtable login page opens. Click Agree on the cookie banner, then "Continue with Google".
3. Choose {brand.email} and type the Google password if asked, then click Next.
4. On the "Set username" form, type {brand.username} (try the fallbacks in order if it says the name exists), tick "I accept the terms of use", and click Save. Use coordinate clicks if text clicks time out.
5. Open the avatar menu, then Settings. Click Edit under Profile picture, upload the logo file from the local working directory (the /app/... path did not exist), and click Apply.
6. Fill Company with {brand.name}, Job Title with the author title, "A bit about yourself" with {brand.bio}, City, Country, and Forum signature with "{brand.name} - {brand.url}". Click "Save changes".
7. Open My profile at /members/{username}-{id} and check that the Signature shows the link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_type
21. mcp__browser__browser_press
22. mcp__browser__browser_look
23. mcp__browser__browser_click
24. mcp__browser__browser_type
25. mcp__browser__browser_click
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_type
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_type
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click
37. mcp__browser__browser_upload
38. mcp__browser__browser_type
39. mcp__browser__browser_type
40. mcp__browser__browser_type
41. mcp__browser__browser_type
42. mcp__browser__browser_type
43. mcp__browser__browser_click
44. mcp__browser__browser_upload
45. mcp__browser__browser_type
46. mcp__browser__browser_look
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_click
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_click
51. mcp__browser__browser_click
52. mcp__browser__browser_click
53. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
