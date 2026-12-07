# Recipe: stackblitz

- Status: done
- Public URL: https://stackblitz.com/@r.osha.n.187323
- Username: r.osha.n.187323
- Link added: true
- Saved: 2026-11-18T20:53:57.869Z
- Run: /root/offpage-runner/out/signup/roshan/stackblitz-20261118-205112

## What happened / how to repeat

Profile saved at https://stackblitz.com/@r.osha.n.187323 (username r.osha.n.187323, auto-assigned; no handle field). Name "Roshan", location Kabul, and website https://www.roshan.af/ are visible on the public profile. The bio was saved but did not show in the page text. The link shows as the raw URL, because the site has no anchor-text field. There is no logo upload (the avatar comes from Gravatar), so the logo and cover were not uploaded.
Recipe:
1. On {site}, click Sign in, then Continue with Google, pick {brand.email} and enter the Google password. Click Continue on the consent screen.
2. Open https://stackblitz.com/@{username}. In the welcome modal choose "Work-related projects", then fill first name {brand.name}, last name "Team" and the work email. Gmail was rejected as a work email, so I used {brand.public_email}. Click Continue.
3. On the next step fill Company Name {brand.name}. Leave the phone blank and click Go to StackBlitz.
4. Click Edit Profile (https://stackblitz.com/settings/profile/edit). Fill NAME {brand.name}, BIO {brand.bio}, LOCATION {brand.city}, SITE {brand.url}, then press Enter to save. The Save button greys out once it is saved.
5. Open https://stackblitz.com/@{username} and check that the website link is shown.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_goto
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_type
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_look
25. mcp__browser__browser_type
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_type
29. mcp__browser__browser_press
30. mcp__browser__browser_click
31. mcp__browser__browser_goto
32. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
