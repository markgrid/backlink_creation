# Recipe: prfree

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:16:08.914Z
- Run: /root/offpage-runner/out/signup/roshan/prfree-20261118-151425

## What happened / how to repeat

Account was not created, so there is no profile, no public URL and no website link. The Cloudflare "Verify you are human" widget on the final signup step fails every time.

What I tried:
1. Opened https://prfree.org/ and clicked SIGN IN, then "Sign in with Google".
2. Chose r.osha.n.187323@gmail.com and entered the Google password. This worked, and prfree redirected to /auth/register with "Connected with Google as r.osha.n.187323@gmail.com".
3. Filled Display name = Roshan, Username = roshan, and a password plus confirmation. The page has no category, plan or image fields at this step.
4. Clicked "Create account". The page returned "Security verification failed. Please complete the CAPTCHA and try again." and cleared the password fields.
5. Scrolled to the Cloudflare Turnstile checkbox below Confirm password and clicked it. It showed "Verification failed / Troubleshoot". The Troubleshoot dialog gave Error Code 600010.
6. Reloaded /auth/register, refilled the form and repeated step 5. It failed the same way. I did this about 3 times in total.

Recipe if the captcha passes for another brand:
1. Open the site and click SIGN IN, then "Sign in with Google".
2. Pick {brand.email} and enter the Google password.
3. On /auth/register fill Display name = {brand.name}, Username = {brand.handle}, and the password and confirmation.
4. Scroll down, tick the Cloudflare "Verify you are human" box, then click "Create account".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_press
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_type
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_press
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_goto
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_press
30. mcp__browser__browser_click
31. mcp__browser__browser_type
32. mcp__browser__browser_type
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_press
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
