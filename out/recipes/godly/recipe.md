# Recipe: godly

- Status: blocked_other
- Public URL: (none)
- Username: Roshan
- Link added: false
- Saved: 2026-11-18T13:33:36.847Z
- Run: /root/offpage-runner/out/signup/roshan/godly-20261118-132745

## What happened / how to repeat

Account created and name set, but no public profile with a website link exists, and the avatar upload failed. The website link is not visible on any public page.

What happened:
- godly.website redirects to recent.design (the script's opening URL was recent.design/?ref=godly). The earlier script failure came from the home page having no bio field.
- Account: signed up with Google as r.osha.n.187323@gmail.com. Username: none. The site has no handle or username field, so I could not use roshan or its fallbacks. The account name is "Roshan". No public profile URL was found.
- Settings (avatar menu → Settings) only offers Avatar, Name, Email, Cursors and Delete. There is no bio, website, category, plan or cover field. The site has no paid-plan step.
- Avatar: the logo upload failed. The first path I tried (/app/out/...) did not exist. The /root/offpage-runner/... path then timed out because no file input was reachable.
- Website submission: "+" → Submit → Website → entered https://www.roshan.af/ → Submit. The site replied that the submission is under review and will be featured only if approved. No public page shows the link yet. The review outcome is unknown.

Recipe for another brand:
1. Open {brand.url_of_signup}; it may redirect to recent.design. Click "Sign up", then "Sign up with Google".
2. Choose {brand.email}, type the Google password, click Next, then Continue on the consent page.
3. Open the avatar (top left) → Settings → Name → Edit, type {brand.name}, press Enter.
4. Click "+" → Website, type {brand.url} in the URL field, click Submit.
5. The site shows the "under review" message. There is no profile bio or link field to fill.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_goto
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_click
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_look
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_type
22. mcp__browser__browser_press
23. mcp__browser__browser_upload
24. mcp__browser__browser_upload
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_upload
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click
33. mcp__browser__browser_type
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
