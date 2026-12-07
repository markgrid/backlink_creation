# Recipe: audiomack

- Status: done
- Public URL: https://audiomack.com/roshan187323
- Username: roshan187323
- Link added: true
- Saved: 2026-11-18T15:56:44.413Z
- Run: /root/offpage-runner/out/signup/roshan/audiomack-20261118-154952

## What happened / how to repeat

The account and profile are done, but the username is not "roshan" and I could not confirm the link on the page. Audiomack is a music site with no image or listing item type, so the bio and website field on the profile act as the public item.

Public URL: https://audiomack.com/roshan187323. The username is roshan187323, which the site assigned at signup through Google.

I tried to change the username through Update Artist URL, first to "roshan" and then to "roshanaf". Both submissions showed no error, but the profile still shows @roshan187323. /roshan is also an existing account that belongs to someone else. The change may be paid-only.

The public page shows the display name Roshan, the logo, and the bio text ("Roshan is Afghanistan's leading total communications provider, with 4G coverage in all 34 provinces...."). The Website URL field (https://www.roshan.af/) and the bio ("... Roshan 4G network: https://www.roshan.af/") were saved. The bio is cut off with a "MORE" control, and my clicks on it did not show the expanded text. So I did not see the https://www.roshan.af/ link rendered. It is likely visible but unconfirmed, and it is not clickable text with the anchor "Roshan 4G network". The banner upload showed in the editor but the page text did not confirm it.

Recipe:
1. Open https://audiomack.com/signup, click the header "Sign Up", then "Continue with Google".
2. Pick {brand.email}, type the Google password, click Next, then Continue on the consent screen. Reload the site; the header then shows a profile icon.
3. Click the profile icon, then Profile (https://audiomack.com/{handle}), then the gear icon. This opens https://creators.audiomack.com/edit/profile.
4. Fill Name with {brand.name}, Website URL with {brand.url}, and Short Biography with {brand.bio} plus "{anchor}: {brand.url}".
5. Upload the files with the upload tool. The first file input is the banner, so upload {cover_banner} there and click Save in the crop dialog. The last file input is the avatar, so upload {logo_square} there. Click UPDATE PROFILE.
6. Optionally open Update Artist URL, type the desired handle, and click UPDATE ARTIST URL. This did not change the handle here.
7. Open View Profile to verify.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_look
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_goto
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_click
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_type
31. mcp__browser__browser_upload
32. mcp__browser__browser_upload
33. mcp__browser__browser_type
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_upload
37. mcp__browser__browser_click
38. mcp__browser__browser_goto
39. mcp__browser__browser_click
40. mcp__browser__browser_type
41. mcp__browser__browser_click
42. mcp__browser__browser_goto
43. mcp__browser__browser_goto
44. mcp__browser__browser_upload
45. mcp__browser__browser_click
46. mcp__browser__browser_click
47. mcp__browser__browser_upload
48. mcp__browser__browser_click
49. mcp__browser__browser_upload
50. mcp__browser__browser_click
51. mcp__browser__browser_click
52. mcp__browser__browser_goto
53. mcp__browser__browser_click
54. mcp__browser__browser_goto
55. mcp__browser__browser_type
56. mcp__browser__browser_click
57. mcp__browser__browser_click
58. mcp__browser__browser_click
59. mcp__browser__browser_click
60. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
