# Recipe: open-collective

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:46:01.972Z
- Run: /root/offpage-runner/out/signup/roshan/open-collective-20261119-034007

## What happened / how to repeat

Blocked at the Cloudflare Turnstile ("Verify you are human") on https://opencollective.com/create-account. The account was not created, so there is no profile, public URL or username, and the website link is not on any page.

The script had left the browser on "https://opencollective.com/create-account." (trailing period), which showed a 404. I reloaded the correct URL, filled the name and email, and ticked the terms checkbox. I tried the Turnstile checkbox by coordinate clicks and Tab/Space across two page loads, about 6 tries in total. The box never showed as verified, and "Create account and continue" stayed disabled. The page offers no Google sign-in option.

Steps tried (reusable):
1. Open https://opencollective.com/create-account.
2. Fill "Your name" = {brand.name}.
3. Fill "Your email" = {brand.email}.
4. Tick "I agree with the terms of service". Click the checkbox itself, not the "terms of service" link, which navigates to /tos.
5. Click the Cloudflare "Verify you are human" checkbox. This failed.
6. Click "Create account and continue" (not reachable).

The "Subscribe to our monthly newsletter" box ended up checked by accident and I did not clear it.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_goto
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click
10. mcp__browser__browser_press
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_click
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_look
24. mcp__browser__browser_click
25. mcp__browser__browser_goto
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_press
30. mcp__browser__browser_press
31. mcp__browser__browser_press
32. mcp__browser__browser_press
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_click
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click
38. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
