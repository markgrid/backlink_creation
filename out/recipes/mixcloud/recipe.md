# Recipe: mixcloud

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T23:46:16.999Z
- Run: /root/offpage-runner/out/signup/roshan/mixcloud-20261117-234147

## What happened / how to repeat

I could not create the Mixcloud account because the Cloudflare "Verify you are human" check failed every time. No profile, upload or website link was made. There is no public URL, and no username was chosen.

What I tried:
1. On mixcloud.com I clicked Sign up (a coordinate click at about 1246,30 worked; the text click timed out). I entered r.osha.n.187323@gmail.com and clicked Continue. Mixcloud accepted the email and sent a 6-digit code (260887).
2. I opened mail.google.com and signed in with the given password. The Mixcloud code email was in the inbox.
3. I went back to Mixcloud and repeated the signup, then repeated it through Log in. I typed the code, clicked the Cloudflare checkbox by coordinates, and used Resend code. This was about 4 attempts in total.
4. Each time, the page showed "Verifying you're not a bot…", then "We couldn't verify you're not a bot. Check your connection or pause any ad blocker, then go back and try again." The code was never accepted.
5. The only login and signup route is an email code. There is no Google sign-in button.

Reusable recipe, so the next run can skip the steps that failed:
1. Open {site.url} and click Sign up. Use a coordinate click if the text click times out.
2. Type {brand.email} into Email and click Continue.
3. Read the 6-digit code from the Gmail inbox (sign in with the Google password if prompted).
4. Return to the site, type the code, and tick the Cloudflare "Verify you are human" checkbox.
5. This is where it fails in this environment. If it passes, set the username {brand.username}, the display name {brand.name}, a profile picture, and a free plan.
6. Upload one public item with a title, {brand.bio} and {brand.url} in the description.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_goto
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_look
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_look
19. mcp__browser__browser_look
20. mcp__browser__browser_look
21. mcp__browser__browser_click
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_look
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_type
26. mcp__browser__browser_click
27. mcp__browser__browser_type
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_look
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_look
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_goto
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_look
38. mcp__browser__browser_type
39. mcp__browser__browser_click
40. mcp__browser__browser_type
41. mcp__browser__browser_click
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_look
44. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
