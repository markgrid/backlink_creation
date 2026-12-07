# Recipe: paragraph

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T21:53:03.885Z
- Run: /root/offpage-runner/out/signup/roshan/paragraph-20261117-214904

## What happened / how to repeat

I could not sign in to Paragraph, so no account, profile or article was created and there is no public URL or username. The website link is not visible anywhere.

What I tried:
1. Opened https://paragraph.com/ and clicked "Start for free". That went to https://app.paragraph.com/, which showed only a skeleton page. Clicking anything in it redirected to /login, so no session existed.
2. On /login I clicked "Continue with Google" five times. The button changed to "Signing you in…" and stayed there. No Google popup or redirect ever appeared.
3. I signed in to Gmail with the account password. That worked, but retrying Google sign-in on Paragraph afterwards behaved the same way.
4. I tried the email path three times: typed r.osha.n.187323@gmail.com into the email field, and once via "Other login methods" (a Privy modal), whose Google button could not be clicked. These attempts showed:
   - "Checking that you are a human…", then "Something went wrong. You did not pass CAPTCHA. Please try again.", and a Retry that gave the same check again.
   - "We couldn't send a code to that email."
5. A Gmail search for "paragraph" found no mail from the site, so no code was ever sent.

Reusable recipe, for another brand:
1. Open https://app.paragraph.com/login.
2. Click "Continue with Google" and pick {brand.email}, or type {brand.email} in the email field and submit, then enter the emailed code from Gmail.
3. Onboard with username {brand.handle}, display name {brand.name}, and the free plan.
4. Upload the logo.
5. Create a new post titled "{topic}: how {brand.name} keeps Afghanistan connected". Write 300-500 words from {brand.bio} and the facts, with one link {brand.url} whose anchor text is {brand.name}, then publish.
6. Open the public post URL and confirm the link is visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_type
15. mcp__browser__browser_press
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_click
19. mcp__browser__browser_type
20. mcp__browser__browser_press
21. mcp__browser__browser_look
22. mcp__browser__browser_click
23. mcp__browser__browser_goto
24. mcp__browser__browser_click
25. mcp__browser__browser_look
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_type
31. mcp__browser__browser_press
32. mcp__browser__browser_look
33. mcp__browser__browser_click
34. mcp__browser__browser_look
35. mcp__browser__browser_look
36. mcp__browser__browser_goto
37. mcp__browser__browser_look
38. mcp__browser__browser_look
39. mcp__browser__browser_goto
40. mcp__browser__browser_type
41. mcp__browser__browser_press
42. mcp__browser__browser_click
43. mcp__browser__browser_click
44. mcp__browser__browser_look
45. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
