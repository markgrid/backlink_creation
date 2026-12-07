# Recipe: gumroad

- Status: done
- Public URL: https://roshanaf.gumroad.com/
- Username: roshanaf
- Link added: true
- Saved: 2026-11-17T23:57:17.889Z
- Run: /root/offpage-runner/out/signup/roshan/gumroad-20261117-235421

## What happened / how to repeat

Profile is live at https://roshanaf.gumroad.com/. The name is Roshan and the bio contains the website link, shown as the "roshan.af" anchor. The logo (avatar) was NOT set. Uploads to the avatar input timed out twice, and the first path I tried, /app/out/..., did not exist. The cover banner was not set because there is no cover slot on the About tab. The username "roshan" was already taken, so I got "roshanaf", which is the second choice on the list.
Recipe:
1. Open https://gumroad.com/signup and click the Google button.
2. Pick {brand.email}. Type the Google password if asked, then click Next and Continue. This goes straight to the dashboard on the free plan, with no onboarding questions.
3. Open https://gumroad.com/profile (About tab). Type {brand.name} in Name. Type "{brand.bio} Website: {brand.url}" in Bio. Gumroad turns the URL into a link that shows as the bare domain (roshan.af). Click Update profile.
4. Open https://gumroad.com/settings. Type the first free handle from {username candidates} in Username, then click Update settings. If it says "Username has already been taken", try the next candidate.
5. Open https://{username}.gumroad.com/ and confirm the link is visible.
Avatar: the upload on the profile About tab failed with the file input, so try a different file path or method.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_upload
15. mcp__browser__browser_upload
16. mcp__browser__browser_click
17. mcp__browser__browser_upload
18. mcp__browser__browser_goto
19. mcp__browser__browser_goto
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_goto
24. mcp__browser__browser_press
25. mcp__browser__browser_goto
26. mcp__browser__browser_type
27. mcp__browser__browser_click
28. mcp__browser__browser_type
29. mcp__browser__browser_click
30. mcp__browser__browser_goto
31. mcp__browser__browser_look
32. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
