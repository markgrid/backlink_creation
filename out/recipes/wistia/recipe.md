# Recipe: wistia

- Status: done
- Public URL: https://fast.wistia.net/embed/channel/itck7glmv0
- Username: roshanofficial
- Link added: true
- Saved: 2026-11-18T16:17:07.617Z
- Run: /root/offpage-runner/out/signup/roshan/wistia-20261118-161106

## What happened / how to repeat

The account, a public channel and the website link are done, but there are two caveats. The link is plain text, not a clickable "Roshan" anchor. Creating the podcast also started a 14-day Business trial that I did not choose. No card was entered and the trial ends 2026-12-02.

Public URL: https://fast.wistia.net/embed/channel/itck7glmv0. The channel's own page is https://r-osha-n-187323.wistia.com/channels/itck7glmv0. The public page shows the title and the description "Roshan is Afghanistan's leading total communications provider, with 4G coverage in all 34 provinces. Learn more at https://www.roshan.af/". I did not confirm that the show art appears on the public page.

Username: roshanofficial. Wistia assigned it at signup; the account subdomain is r-osha-n-187323.wistia.com.

Wistia's media library only takes video or audio, so I could not upload the logo or banner there. Uploads in the library went only into the Wistia Agent chat attachment. I used a podcast channel as the closest public item. I used the logo as podcast show art (the page asked for 1400px or larger and the logo is 512px, but it was accepted) and did not upload the banner. I did not set a display name or profile picture.

Recipe:
1. Open https://app.wistia.com/registration/new (no trailing dot) and click "Sign up with Google".
2. Pick {brand.email} in the account chooser and enter the Google password if asked. The account and workspace are created automatically.
3. Close the "Meet the Wistia Agent" modal with "OK, got it".
4. Open Podcasts in the left menu and click "Create" (top right).
5. If a help side panel covers the form, close it with its X.
6. Fill Title with "{brand.name}: how {brand.name} keeps {country} connected" and Description with "{brand.bio} Learn more at {brand.url}", then click Create. This opens the channel and its podcasting checklist.
7. Open "Feed details". Upload {logo_square} as show art through the file input, choose a category (I used Business > Management), and set Author name to {author.name}, Owner name to {brand.name} and Owner email to {brand.public_email}. Click Save and wait for "Feed details saved."
8. Open https://fast.wistia.net/embed/channel/{channel_id} to check that the description and link show publicly.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_upload
14. mcp__browser__browser_upload
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_upload
19. mcp__browser__browser_goto
20. mcp__browser__browser_look
21. mcp__browser__browser_look
22. mcp__browser__browser_screenshot
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_look
28. mcp__browser__browser_type
29. mcp__browser__browser_type
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_type
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_look
36. mcp__browser__browser_goto
37. mcp__browser__browser_look
38. mcp__browser__browser_look
39. mcp__browser__browser_look
40. mcp__browser__browser_goto
41. mcp__browser__browser_look
42. mcp__browser__browser_look
43. mcp__browser__browser_click
44. mcp__browser__browser_upload
45. mcp__browser__browser_type
46. mcp__browser__browser_type
47. mcp__browser__browser_type
48. mcp__browser__browser_click
49. mcp__browser__browser_click
50. mcp__browser__browser_click
51. mcp__browser__browser_click
52. mcp__browser__browser_click
53. mcp__browser__browser_click
54. mcp__browser__browser_click_xy
55. mcp__browser__browser_look
56. mcp__browser__browser_look
57. mcp__browser__browser_click
58. mcp__browser__browser_goto
59. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
