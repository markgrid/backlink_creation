# Recipe: digg

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T13:02:24.948Z
- Run: /root/offpage-runner/out/signup/roshan/digg-20261118-130022

## What happened / how to repeat

Signup did not complete, so there is no profile, no board and no public URL. Username: none. Website link visible: no.

What I tried:
1. On https://digg.com/ I clicked Sign up, then Continue with Google.
2. I picked r.osha.n.187323@gmail.com, typed the Google password and pressed Enter. On Google's "You're signing back in to digg.com" page I clicked Continue.
3. Digg then went to /sign-up/sso-callback, then /sign-up/protect-check. That page shows "Verifying your request. Please wait while we verify your request." and never finishes. No captcha or button appeared.
4. I repeated the Google sign-in three times and reloaded the page several times. The result was the same each time.
5. Opening /login afterwards showed "The External Account was not found." The account was never created.

Digg's signup page also says "Accounts that exist to promote a business or post links are removed." That would conflict with this task even if signup worked.

Reusable recipe, which stalls at step 4 on this site:
1. Open {site.url} and click Sign up.
2. Click Continue with Google and choose {brand.email}.
3. Type the Google password, press Enter, then click Continue on the consent page.
4. Wait on /sign-up/protect-check. This is where it stalls.
5. Then complete onboarding: username, display name {brand.name}, bio {brand.bio}, and a board or bookmark linking to {brand.url} with the anchor text {brand.name}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_look
10. mcp__browser__browser_goto
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_look
15. mcp__browser__browser_look
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_click
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_look
22. mcp__browser__browser_goto
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_look
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_look
30. mcp__browser__browser_press
31. mcp__browser__browser_look
32. mcp__browser__browser_goto
33. mcp__browser__browser_look
34. mcp__browser__browser_look
35. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
