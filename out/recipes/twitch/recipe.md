# Recipe: twitch

- Status: done
- Public URL: https://www.twitch.tv/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-17T23:31:21.675Z
- Run: /root/offpage-runner/out/signup/roshan/twitch-20261117-232714

## What happened / how to repeat

The account and profile are set up, but I could not confirm the website link on the public page. The profile picture was uploaded and the bio with the link was saved ("Success"). The banner was not uploaded, and the page text on https://www.twitch.tv/roshanaf/about did not show the bio, so I did not see the link there.

The "roshan" username was taken. I got "roshanaf". Twitch only lets the display name differ from the username in capitalization, so the display name is "Roshanaf", not "Roshan".

Recipe:
1. Open https://www.twitch.tv/signup (no trailing dot).
2. Click "Sign up with Google", pick {brand.email}, type the Google password if asked, then click Continue on the consent screen.
3. On the Twitch form, type the username {brand.handle}. Click the Month select and press its first letter. Tab to Day and press 1. Tab to Year and type 2000. Click the Sign Up button (the first click may do nothing, so use the selector button:has-text("Sign Up")). If it says "username is unavailable", type the next handle and click Sign Up again.
4. Go to https://www.twitch.tv/settings/profile. Upload {brand.logo} with the first input[type=file], then click Save in the crop dialog (click by coordinates if the text click times out).
5. Fill "Display Name" with the username in any capitalization, e.g. {brand.name}+suffix. Fill "Bio" with "{brand.short_bio} {brand.url}". Click "Save Changes" and wait for "Success".
6. Banner upload failed. The file input kept targeting the profile-picture dialog, so the banner was skipped.
7. Public page: https://www.twitch.tv/{username}/about.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_type
12. mcp__browser__browser_look
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_press
16. mcp__browser__browser_press
17. mcp__browser__browser_press
18. mcp__browser__browser_press
19. mcp__browser__browser_press
20. mcp__browser__browser_press
21. mcp__browser__browser_press
22. mcp__browser__browser_click
23. mcp__browser__browser_look
24. mcp__browser__browser_click
25. mcp__browser__browser_type
26. mcp__browser__browser_click
27. mcp__browser__browser_goto
28. mcp__browser__browser_upload
29. mcp__browser__browser_upload
30. mcp__browser__browser_type
31. mcp__browser__browser_type
32. mcp__browser__browser_click
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_look
35. mcp__browser__browser_type
36. mcp__browser__browser_type
37. mcp__browser__browser_click
38. mcp__browser__browser_type
39. mcp__browser__browser_click
40. mcp__browser__browser_click
41. mcp__browser__browser_upload
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_upload
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_upload
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click_xy
48. mcp__browser__browser_upload
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_goto
51. mcp__browser__browser_look
52. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
