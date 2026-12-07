# Recipe: arduino-project-hub

- Status: done
- Public URL: https://projecthub.arduino.cc/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-19T04:14:53.472Z
- Run: /root/offpage-runner/out/signup/roshan/arduino-project-hub-20261119-041026

## What happened / how to repeat

Account created and profile filled in. I could not confirm that the website link shows on the public page. https://projecthub.arduino.cc/roshanaf loads, but its text shows only the username, the follower counts and "Projects". The bio and website did not appear there. The page may show them as icons, or the Project Hub may not have synced yet. The website, X and Facebook links and the bio are saved and show in the Arduino account settings at https://id.arduino.cc/. Username: roshanaf. The name "roshan" was tried first, but Arduino returned CANT_CREATE, so the second choice "roshanaf" was used. The bio text may be cut off after "stay"; the settings page showed only that much of it. The logo upload was accepted without an error, but I did not check that it saved. Plan: free, with no upsells shown. No email confirmation was needed. Google sign-in was used.

Recipe:
1. Open https://id.arduino.cc/. On the login page, click the Google button (it is an icon with no label, so use a selector like [class*=google]). Choose {brand.email}. Type the Google password and press Enter. Click Continue on the consent page.
2. On the "Choose your username" page, click the username field and type {brand.handle}. Tick the first radio, the privacy policy and terms one, by clicking its coordinates. Clicking its text opens the terms page instead. Leave the three marketing consents unticked. Click Create account. If the page returns error=CANT_CREATE, reload https://id.arduino.cc/ and retry with the next handle.
3. Open https://id.arduino.cc/ and close the cookie banner (REJECT, or the cross at the top right). Click the first EDIT, the profile card at the top. Upload {brand.logo_square} using the file input (the path must exist on this machine). Type {brand.bio} into the bio box and click SAVE CHANGES.
4. Click the Social Accounts EDIT. Fill Personal website with {brand.url}, X with {brand.x} and Facebook with {brand.facebook}. Click SAVE CHANGES.
5. Click the Account settings EDIT. Fill Full Name with {brand.name} and click SAVE CHANGES.
6. Open https://projecthub.arduino.cc/{username} to check the public profile.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_press
12. mcp__browser__browser_goto
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_goto
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_type
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_goto
25. mcp__browser__browser_goto
26. mcp__browser__browser_look
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_upload
32. mcp__browser__browser_look
33. mcp__browser__browser_upload
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_type
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_look
38. mcp__browser__browser_click
39. mcp__browser__browser_type
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_type
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_type
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_type
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click
48. mcp__browser__browser_look
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_type
51. mcp__browser__browser_click
52. mcp__browser__browser_goto
53. mcp__browser__browser_goto
54. mcp__browser__browser_look
55. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
