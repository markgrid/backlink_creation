# Recipe: slack-app-directory

- Status: blocked_other
- Public URL: https://app.slack.com/app-settings/T0CK1NT1UCW/A0CJNB3PCLF/general
- Username: Roshan (app A0CJNB3PCLF)
- Link added: false
- Saved: 2026-11-19T02:35:18.346Z
- Run: /root/offpage-runner/out/signup/roshan/slack-app-directory-20261119-023027

## What happened / how to repeat

Partly done; no public page exists, so the website link is NOT publicly visible. I signed in with Google (r.osha.n.187323@gmail.com), created a free Slack workspace (it shows as "New Workspace"), and created the app "Roshan" (App ID A0CJNB3PCLF). I saved the short description, the long description (it includes "roshan.af (https://www.roshan.af/)") and the logo icon; the page showed "Changes saved". The cover banner has no slot, and no username or category field was offered.

Why I stopped: the app's settings page at https://app.slack.com/app-settings/T0CK1NT1UCW/A0CJNB3PCLF/general is visible only to the account owner. A public listing in the Slack Marketplace needs the app to be distributed and submitted for Slack's review, which I did not attempt. The app has 0 installs. I did not start the review submission.

Recipe:
1. Open https://api.slack.com/apps. Do not add a trailing period to the URL, because that gives a 404.
2. Click Sign in, then Google, then the {brand.email} account. Type the Google password if it is asked for, then click Continue.
3. If Slack says "new to Slack", go to https://slack.com/get-started#/createnew, click Google, pick the account and click Continue. This creates a free workspace automatically.
4. Open api.slack.com/apps, click Create an App, choose "Pick features" (the From scratch option), and click Continue.
5. Type {brand.name} as the app name and choose the workspace. Click Continue through Steps 2 to 4, then Create, then Create Anyway.
6. On Basic Information, under Display Information, fill Short description with {brand.short_bio} plus "roshan.af". Fill Long description with {brand.long_bio} plus "{brand.url}".
7. Upload {files.logo_square} to the App icon file input, using the local path under /root/offpage-runner/out/signup/..., because the /app/... path does not exist.
8. Click Save Changes.
9. For a public listing, the app would still need Manage Distribution and Marketplace review.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_look
14. mcp__browser__browser_goto
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_look
19. mcp__browser__browser_goto
20. mcp__browser__browser_click
21. mcp__browser__browser_look
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_type
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_click
32. mcp__browser__browser_look
33. mcp__browser__browser_click
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_goto
40. mcp__browser__browser_look
41. mcp__browser__browser_goto
42. mcp__browser__browser_look
43. mcp__browser__browser_look
44. mcp__browser__browser_look
45. mcp__browser__browser_type
46. mcp__browser__browser_type
47. mcp__browser__browser_upload
48. mcp__browser__browser_upload
49. mcp__browser__browser_click
50. mcp__browser__browser_click
51. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
