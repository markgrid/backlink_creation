# Recipe: society6

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:24:51.100Z
- Run: /root/offpage-runner/out/signup/roshan/society6-20261119-032213

## What happened / how to repeat

Not finished. No account, profile or website link exists on Society6, so there is no public URL or username. Cloudflare's "Verify you are human" check on account.society6.com kept looping.

What I tried:
1. Opened https://society6.com/login, which redirects to account.society6.com. The page offers "Continue with Shop" or an email field.
2. Typed r.osha.n.187323@gmail.com and clicked the arrow. The site sent a one-time code and showed the "Enter code" page.
3. Opened mail.google.com in the same tab and signed in with the Google password. The Society6 code 270896 was in the inbox.
4. Went back to society6.com/login to enter the code. The earlier code page was gone, and Cloudflare's "Verify you are human" checkbox appeared instead. I clicked the checkbox three times and reloaded once. Each time the page stayed on "Just a moment..." and never continued.

Recipe for another brand once the Cloudflare check passes:
1. Go to https://society6.com/login.
2. Fill the Email field with {brand.email} and click the arrow button.
3. Open Gmail, read the Society6 code email, and enter the code on the "Enter code" page.
4. Finish onboarding with username {brand.username}, display name {brand.name}, bio {brand.bio} and website {brand.url} with the anchor text.

I did not reach steps 3 and 4 on this site.

Society6 is a marketplace for artists' designs. A brand profile with a website link may not be available there at all, even after signing in.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_look
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
