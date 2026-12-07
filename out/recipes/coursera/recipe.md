# Recipe: coursera

- Status: blocked_other
- Public URL: (none)
- Username: Roshan
- Link added: false
- Saved: 2026-11-19T03:39:07.015Z
- Run: /root/offpage-runner/out/signup/roshan/coursera-20261119-033721

## What happened / how to repeat

The account was created, but Coursera has no public profile page where a website link can go. Coursera now shows "This page is no longer available. Profile pages have been discontinued." There is no bio or website field in account settings either, so the link is not visible anywhere. Username: none (the site has no handle field; the account name is "Roshan", the account is r.osha.n.187323@gmail.com). Public URL: none (https://www.coursera.org/user/227609909 is the account's user page and it shows the discontinued message). Website link visible: no.
Steps tried:
1. On https://www.coursera.org/, click Join for Free, then Continue with Google. Choose {brand.email}, type the Google password, click Next, then Continue on the consent screen.
2. During onboarding click Exit, then "No thanks" on the Coursera Plus 7-day trial upsell. This stays on the free plan.
3. Open /account-settings. Set Full name to {brand.name} and click Save Changes.
4. Upload {brand.logo_square} via the Profile photo file input. Click the second Save Changes. The page showed "Your changes have been saved."
5. Look for a profile page. /profile/me, /profile and /profile/edit are empty. The avatar menu has no Profile entry.
6. Open /api/adminUserPermissions.v1?q=my to read the numeric user id, then open /user/{id}. It shows the discontinued message.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_type
11. mcp__browser__browser_upload
12. mcp__browser__browser_upload
13. mcp__browser__browser_look
14. mcp__browser__browser_click
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_goto
18. mcp__browser__browser_click
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_goto
28. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
