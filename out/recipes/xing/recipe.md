# Recipe: xing

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T01:06:20.356Z
- Run: /root/offpage-runner/out/signup/roshan/xing-20261118-010506

## What happened / how to repeat

No XING account or profile was created, and no website link was added. The FriendlyCaptcha "Anti-Robot Verification" on the signup form never finished.

What I tried:
1. The Google password page was waiting. I typed the Google password and clicked Next. XING then showed https://www.xing.com/start/signup (the "Register on XING" form) instead of finishing the Google sign-in.
2. I clicked "Continue with Google" on that form. It did nothing, twice, including after reloading the page.
3. I filled the form: First name Roshan, Last name Afghanistan, E-mail r.osha.n.187323@gmail.com. For the password I used a separate one, not the Google password. I clicked Next.
4. The FriendlyCaptcha widget appeared with "Click to start verification". I clicked it and it changed to "Verifying you are human...". The progress bar stayed near the start through repeated checks and never completed.
5. I reloaded the page and repeated steps 3 and 4 once. The result was the same, so I stopped.

Recipe for another brand, if the captcha completes:
1. Open https://www.xing.com/start/signup.
2. Fill First name {brand.name}, Last name {brand.lastname}, E-mail {brand.email} and a unique password.
3. Click Next, then click the FriendlyCaptcha "Click to start verification" button and wait for it to finish.
4. Confirm the email if XING asks, then finish onboarding and add {brand.url} with the anchor text {brand.name}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_type
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_look
15. mcp__browser__browser_look
16. mcp__browser__browser_look
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_click
20. mcp__browser__browser_look
21. mcp__browser__browser_type
22. mcp__browser__browser_type
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_click
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_look
28. mcp__browser__browser_look
29. mcp__browser__browser_look
30. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
