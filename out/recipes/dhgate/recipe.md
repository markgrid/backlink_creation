# Recipe: dhgate

- Status: done
- Public URL: https://dg.dhgate.com/myaccount/account/myprofile_info.do?pagetype=company
- Username: 17950572852178669
- Link added: true
- Saved: 2026-11-19T03:03:39.333Z
- Run: /root/offpage-runner/out/signup/roshan/dhgate-20261119-025843

## What happened / how to repeat

The website link is saved in the account's Company / Store Information, but DHgate has no public profile page, so the link is only visible when logged in. DHgate is a buyer marketplace. I found no public profile or directory listing for buyers. I did not set a username, upload images or choose a category, because the profile has no fields for them. The account display name is the auto-generated "17950572852178669", not "roshan". I didn't write a bio or article, since the form has no field for one. Anchor text "roshan.af" doesn't apply either, because the field stores the plain URL https://www.roshan.af/.

Public URL: none. The saved details are only on the logged-in page https://dg.dhgate.com/myaccount/account/myprofile_info.do?pagetype=company. After saving, that page showed the name "Roshan (Telecom Development Company Afghanistan LLC)", the Kabul address and the website https://www.roshan.af/.

Recipe:
1. Open https://www.dhgate.com/signin and close any coupon pop-ups.
2. Click the Google icon in the "Or Join with" row. In the popup choose {brand.email}, type the Google password if asked, and click Continue. The popup then closes by itself.
3. Reload https://dg.dhgate.com/mydhgate/index.html. The account is now logged in, with an auto-generated name.
4. Click Account Settings in the left sidebar, then the "Company / Store Information" tab, then Edit.
5. Fill Company / Store Name with {brand.name} and its legal name, Physical Store Address with {brand.address}, and Website Address with {brand.url}.
6. Click Submit. The tab now shows the saved values.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click
12. mcp__browser__browser_type
13. mcp__browser__browser_press
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_goto
18. mcp__browser__browser_goto
19. mcp__browser__browser_look
20. mcp__browser__browser_click
21. mcp__browser__browser_click
22. mcp__browser__browser_look
23. mcp__browser__browser_type
24. mcp__browser__browser_click
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_look
27. mcp__browser__browser_goto
28. mcp__browser__browser_goto
29. mcp__browser__browser_look
30. mcp__browser__browser_look
31. mcp__browser__browser_click
32. mcp__browser__browser_click
33. mcp__browser__browser_click
34. mcp__browser__browser_look
35. mcp__browser__browser_type
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_type
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_type
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_look
44. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
