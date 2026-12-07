# Recipe: adobe-community

- Status: done
- Public URL: https://community.adobe.com/members/graceful-coconut15b1-4535463
- Username: graceful_Coconut15b1
- Link added: true
- Saved: 2026-11-18T17:14:00.488Z
- Run: /root/offpage-runner/out/signup/roshan/adobe-community-20261118-171110

## What happened / how to repeat

Profile saved. The website URL shows as plain text in the bio field, not as a clickable link, and the anchor text "Roshan 4G network" sits beside it. I did not confirm it renders as a hyperlink. The username could not be changed: the site assigned graceful_Coconut15b1 and has no username or display-name field. I did not set a cover image because there is no slot for one. Public URL: https://community.adobe.com/members/graceful-coconut15b1-4535463

Recipe:
1. On https://www.adobe.com/community click Sign in, then Continue with Google.
2. Pick {brand.email} and type the Google password if asked. You land back on community.adobe.com logged in.
3. Click the avatar at top right (use coordinates, not text), then My profile, then Edit profile (https://community.adobe.com/settings/profile).
4. Fill Company={brand.name}, Job Title, "A bit about yourself"={brand.bio} plus "Roshan 4G network: {brand.url}", City, and Country.
5. Upload the logo with browser_upload using the absolute path of the logo file in the working directory. The /app/... path did not exist here. Click Apply in the crop dialog.
6. Click Save changes. The page shows "Your settings are saved".
7. Open the member URL and check that the bio shows the link text.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_look
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_click
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_upload
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_type
23. mcp__browser__browser_type
24. mcp__browser__browser_upload
25. mcp__browser__browser_look
26. mcp__browser__browser_click
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_click
30. mcp__browser__browser_goto
31. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
