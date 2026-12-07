# Recipe: uneed

- Status: done
- Public URL: https://www.uneed.best/profile/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T13:33:18.016Z
- Run: /root/offpage-runner/out/signup/roshan/uneed-20261118-132827

## What happened / how to repeat

The profile is live at https://www.uneed.best/profile/roshanaf with display name Roshan. The bio, avatar and banner are set. The website link shows as "roshan.af", pointing to https://www.roshan.af/. The anchor text is the domain, because the site's Website field doesn't allow custom anchor text. I did not create a separate product listing. The profile page was the only place the link could go, and I stayed on the free plan. The username "roshan" was already taken, so I used "roshanaf".

Recipe:
1. Open {site.url}, click Register, then accept cookies.
2. Click Google, pick {brand.email}, type the Google password if asked, then click Continue. The account is created with an auto-generated username.
3. Open /settings (Profile Settings).
4. Type the username "{brand.handle}". If it says "already taken", try the next candidate (here "roshanaf" was available).
5. Type {brand.name} in Display Name.
6. Upload {logo_square} to the Avatar file input (the second file input) and {cover_banner} to the Banner file input (the first). Use the absolute path /root/offpage-runner/out/signup/... because /app/out/... did not exist.
7. Type {brand.bio} in Biography. The label-based fill timed out, so click Website, press Shift+Tab, then type the bio into the focused field.
8. Type {brand.url} in Website.
9. Click Save Changes.
10. Open /profile/{username} and check that the bio and the website link are visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_upload
18. mcp__browser__browser_upload
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_upload
22. mcp__browser__browser_upload
23. mcp__browser__browser_type
24. mcp__browser__browser_press
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_type
27. mcp__browser__browser_click
28. mcp__browser__browser_goto
29. mcp__browser__browser_look
30. mcp__browser__browser_goto
31. mcp__browser__browser_click
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_type
34. mcp__browser__browser_type
35. mcp__browser__browser_press
36. mcp__browser__browser_type
37. mcp__browser__browser_click
38. mcp__browser__browser_goto
39. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
