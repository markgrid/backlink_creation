# Recipe: game-jolt

- Status: done
- Public URL: https://gamejolt.com/@roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-19T02:48:54.457Z
- Run: /root/offpage-runner/out/signup/roshan/game-jolt-20261119-024519

## What happened / how to repeat

Account and profile are done, and the Website link shows on the public profile. The bio did not save: the profile page shows no bio text, so the rich-text bio box did not accept my typing. Display name is Roshan, and the avatar is the Roshan logo. I did not upload the cover header image or write a separate post.

Public URL: https://gamejolt.com/@roshanaf. Username: roshanaf, because "roshan" was already taken. Link visible: yes, as a "Website" link to https://www.roshan.af/. The link text is the site's generic "Website", not "Roshan", because the site has no anchor field.

Recipe:
1. Open https://gamejolt.com/join and click "Sign up with Google".
2. Choose {brand.email}, type the Google password if asked, then click Continue on both consent screens.
3. On /welcome, click the avatar "Change" and upload {brand.logo_square}. Use a path that exists on the local machine. Click Save, then Close.
4. Type the username {brand.username} in the username box. If the page says "already in use", try the next candidate. Click Skip on the bio field and skip the interests page.
5. Go to https://gamejolt.com/dashboard/profile/edit.
6. Fill Display Name with {brand.name} and Website with {brand.url}. Click Save Profile.
7. Open https://gamejolt.com/@{username} and confirm the Website link shows.
8. The Profile Bio box is a rich-text editor and plain typing did not save. Try clicking inside it and typing {brand.bio}, then check it after saving.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_look
13. mcp__browser__browser_look
14. mcp__browser__browser_click
15. mcp__browser__browser_upload
16. mcp__browser__browser_upload
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_type
29. mcp__browser__browser_type
30. mcp__browser__browser_type
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_type
33. mcp__browser__browser_click
34. mcp__browser__browser_goto
35. mcp__browser__browser_look
36. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
