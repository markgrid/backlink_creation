# Recipe: note-com

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T19:51:29.871Z
- Run: /root/offpage-runner/out/signup/roshan/note-com-20261118-194835

## What happened / how to repeat

note.com signup was rejected on every attempt, so no account, profile or article exists. Public URL: none. Username: none. Website link visible: no.

What I tried:
1. The script's start URL was https://note.com/signup. (with a trailing dot), which returned a 404. I reopened https://note.com/signup, which loaded after a delay.
2. I clicked "Googleで登録", chose {brand.email} and typed the Google password. Google showed the consent screen and I clicked Continue.
3. note redirected to /signup/form, a form with email and password fields. The email was prefilled with {brand.email}. I typed a new note password and clicked "下記に同意して登録する".
4. The page showed "しばらくたってからもう一度お試し下さい。" ("Please try again later") each time. The reCAPTCHA badge was on the page, but no challenge was shown.
5. I repeated step 3 three times in total, including after reloading /signup/form and after a fresh Google attempt from /login. The result was the same each time.
6. Logging in with Google from /login redirected to /signup/form?error=signup_required ("no linked account, please register"). That confirms the account was never created.
7. /notes/new and /settings/account both redirect to the login page, so there is no session.

Likely cause: note's bot or reCAPTCHA check is rejecting this browser session. I did not try the "メールで登録" button, Apple or X sign-in, or a different network.

Recipe to replay, if the block is lifted:
1. Open https://note.com/signup.
2. Click Googleで登録, pick {brand.email}, enter the Google password, click Continue.
3. On /signup/form, fill email {brand.email} and a new password, then click 下記に同意して登録する.
4. Pick the username {brand.handle}, set the display name {brand.name}, then upload {brand.logo} and the cover.
5. Open https://note.com/notes/new and write the title and body from {brand.article}. Put one link, {brand.url}, with the text "roshan.af".
6. Publish and confirm the link on the public note page.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_press
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_look
16. mcp__browser__browser_look
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_goto
26. mcp__browser__browser_look
27. mcp__browser__browser_goto
28. mcp__browser__browser_look
29. mcp__browser__browser_goto
30. mcp__browser__browser_look
31. mcp__browser__browser_look
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_type
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_goto
38. mcp__browser__browser_click
39. mcp__browser__browser_look
40. mcp__browser__browser_click
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_look
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_type
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_click
47. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
