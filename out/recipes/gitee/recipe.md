# Recipe: gitee

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T04:18:35.708Z
- Run: /root/offpage-runner/out/signup/roshan/gitee-20261119-041528

## What happened / how to repeat

No account or profile was created, so there is no public URL, no username, and the website link is not visible. Gitee blocked both signup paths. Steps tried: 1) The starting URL "https://gitee.com/signup." (trailing period) returned a 404, so I opened https://gitee.com/signup. 2) Clicked "Continue with Google", picked r.osha.n.187323@gmail.com, typed the Google password and clicked Continue on the consent screen. Gitee's callback /auth/google_oauth2/callback returned a 500 error page. I retried once and got the same 500, and /profile still redirected to /login. 3) Used the email path: clicked "Continue with Email" and entered {brand.email}. The page then showed "No Gitee account related to this email … Send me the verification code". 4) Clicked "Send me the verification code". A "Security Verification" captcha appeared that says "Draw the curve in the image to complete verification". It first showed "Verification failed, please try again", and Refresh did not fix it. My tools only support clicks and typing, so I cannot draw a curve. Gmail showed no Gitee message. Recipe for another brand, if the Google 500 clears or a drag tool is available: 1. Open https://gitee.com/signup. 2. Click "Continue with Google" and choose {brand.email}. 3. If Gitee shows an email form instead, enter {brand.email}, click "Continue with Email", then "Send me the verification code". 4. Complete the draw-the-curve captcha. 5. Read the code from Gmail, enter it and click "Create account". 6. Set the username and profile at https://gitee.com/profile, then add {brand.url} with the anchor "{brand.name}" in the personal website or bio field.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_goto
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_goto
14. mcp__browser__browser_click
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_type
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_type
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_click
32. mcp__browser__browser_look
33. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
