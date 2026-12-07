# Recipe: smashwords

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T03:29:08.799Z
- Run: /root/offpage-runner/out/signup/roshan/smashwords-20261119-032647

## What happened / how to repeat

Signup blocked by Cloudflare Turnstile on smashwords.com/signup/. The URL the script gave (/register) returns 404; the real form is /signup/ (reached via the "Sign Up" nav link). I filled the form and ticked both terms checkboxes. The "Verify you are human" widget then went to "Verification failed" with error code 600010 (Troubleshoot dialog). It happened on two separate page loads, and the page text kept saying "Just a moment: we're still checking your browser." I did not submit and no account was created. No profile exists and no link was added.
Recipe tried:
1. Open https://www.smashwords.com/ and click "Sign Up" (/signup/).
2. Fill email {brand.email}, password, confirm password, username {brand.username} (roshan).
3. Tick both Terms of Service and Privacy Policy checkboxes.
4. Scroll down and click the Cloudflare "Verify you are human" checkbox, then click "Sign me up!". This is where it failed.
Notes: fill fields one at a time; parallel typing mixed up the password fields. After signup, the profile would be edited from the account settings, which I did not reach.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_press
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_goto
17. mcp__browser__browser_press
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_type
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
