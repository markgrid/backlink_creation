# Recipe: indiegogo

- Status: done
- Public URL: https://www.indiegogo.com/en/profile/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T17:31:45.259Z
- Run: /root/offpage-runner/out/signup/roshan/indiegogo-20261118-172704

## What happened / how to repeat

The account was created with Google sign-in and the public profile now shows the Roshan logo and bio. The bio contains "roshan.af (https://www.roshan.af/)". It is visible at https://www.indiegogo.com/en/profile/roshanaf. The link is plain text in the bio, not a clickable anchor; the settings page has no website field. No cover image was uploaded because the site has no slot for one. The only social fields are Instagram, Facebook, Twitter and YouTube, and they were left empty.

Deviations: the nickname "roshan" was taken, so "roshanaf" was used. The starting URL had a trailing period and returned a 404, so I used https://www.indiegogo.com/signup, which Cloudflare passed and sent to /en/users/createaccount. No category or plan step appeared, so the free plan is in effect.

Recipe:
1. Open https://www.indiegogo.com/signup. A Cloudflare check may show for a few seconds. It then redirects to /en/users/createaccount.
2. Click "Sign in with Google" and choose {brand.email}. Type the Google password if asked, then click Next and Continue on the consent screen. The popup closes.
3. On the "Create account" page (/en/users/join), fill "Your full name" with {brand.name}. Fill "Nickname" with the first available handle from {brand.handles}; "Nickname is not available" means try the next one. Tick the Terms of Service box, dismiss the cookie banner with Confirm if it shows, then click CONTINUE.
4. Open the account menu in the top right and click "User settings" (/en/users/accountsettings).
5. Click the pencil next to User Avatar and upload {brand.logo_square} (the upload goes to the dialog's file input). Click SAVE.
6. Click the pencil next to Bio. Type "{brand.short_bio} Website: {brand.domain_text} ({brand.url})", which is under 255 characters. Click the purple check mark to save.
7. Open https://www.indiegogo.com/en/profile/{username} and confirm the avatar, bio and website text show.

Upload paths must be the local /root/offpage-runner/out/... path, not /app/out/....

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_press
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_look
16. mcp__browser__browser_type
17. mcp__browser__browser_type
18. mcp__browser__browser_click
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_click
24. mcp__browser__browser_type
25. mcp__browser__browser_look
26. mcp__browser__browser_click
27. mcp__browser__browser_click
28. mcp__browser__browser_goto
29. mcp__browser__browser_goto
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_upload
35. mcp__browser__browser_upload
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_upload
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_type
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_goto
44. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
