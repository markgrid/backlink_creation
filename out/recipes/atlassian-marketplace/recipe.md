# Recipe: atlassian-marketplace

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T02:32:32.471Z
- Run: /root/offpage-runner/out/signup/roshan/atlassian-marketplace-20261119-022847

## What happened / how to repeat

The Atlassian account exists and is signed in, but I could not create a Marketplace listing or put the website link on any public page. Marketplace listings are only for approved vendors who publish an app. Access has to be requested through a support ticket, so there is no free self-serve brand or company profile. No public URL exists and no link was added. Username: none, since Atlassian accounts have no handle (the account display name is "roshan").

What I tried:
1. On https://id.atlassian.com/login I clicked Google, chose r.osha.n.187323@gmail.com and typed the Google password. This landed on home.atlassian.com, logged in.
2. I opened https://marketplace.atlassian.com/. There is no brand or company signup, only app browsing.
3. I tried the vendor URLs /vendors/create, /manage/vendors/create and /manage. /manage/vendors/create redirected to an email verification step. I read the 8-digit code in Gmail and entered it at the "Verify your identity" step. The redirect that followed was a "We couldn't find the page" error. /manage showed the same error, and /manage/vendors went back to the home page.
4. The Marketplace "Partner connect" link went to the Atlassian partner portal login.
5. The page at https://developer.atlassian.com/platform/marketplace/become-a-partner/ says: "Eligibility: To request access, submit a ticket to our Developer and Marketplace support team." The Marketplace guide describes the listing as something you create to link a Forge app.

Recipe for another brand:
1. Open https://id.atlassian.com/login, click Google, pick {brand.email} and enter the Google password.
2. Open https://marketplace.atlassian.com/manage/vendors/create. Enter the emailed 8-digit code from Gmail at the "Verify your identity" step.
3. If a vendor creation form appears, fill in {brand.name}, {brand.url}, {brand.bio} and the logo. In my run no form appeared, because vendor access is approval-only.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_press
6. mcp__browser__browser_click
7. mcp__browser__browser_goto
8. mcp__browser__browser_goto
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_click
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_look
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_goto
24. mcp__browser__browser_look
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_goto
29. mcp__browser__browser_goto
30. mcp__browser__browser_click
31. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
