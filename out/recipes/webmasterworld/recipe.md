# Recipe: webmasterworld

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:59:21.372Z
- Run: /root/offpage-runner/out/signup/roshan/webmasterworld-20261118-145507

## What happened / how to repeat

The account was registered, but the activation email never reached Gmail, so I could not activate it, set up the profile or add the link. No public profile URL exists and the website link is not visible.

The username "roshan" was accepted. The site said "registration accepted... activation email with a link you MUST CLICK is on its way". I checked Gmail's inbox, spam, and searches for "webmasterworld", "from:webmasterworld.com" and "activation" over several minutes. Nothing from WebmasterWorld turned up. I set the account password to Rosh2026ok. WebmasterWorld says you cannot post until you activate. I did not get as far as the profile page, so I did not check whether it has a website field.

The script's starting URL /register.php returned 404. The working path is login.htm, then "need to register?".

Recipe:
1. Open https://www.webmasterworld.com/login.htm and click "need to register?" (goes to reg-v6.cgi).
2. Click the Submit button (input[type=submit]) to accept the Terms of Service (goes to register.htm).
3. Fill the form. The label-based typing timed out, so click each field by coordinates and then type.
   - Member Name: {brand.username}
   - Real Name: {brand.name}
   - Password: a 6–12 character password
   - Email Address: {brand.email}
   - Tick "Agree to Terms of Service?"
   - Answer the spam sum (for example 3+1 = 4)
4. Click Submit. The page says to click the activation link in the email.
5. In Gmail, sign in with the Google password if asked, then open the WebmasterWorld activation email and click its link. If it is not in the inbox, check spam and wait.
6. Log in, open My Profile / Control Panel, and add the bio, {brand.url} and the logo.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_type
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_type
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_type
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_type
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_type
29. mcp__browser__browser_press
30. mcp__browser__browser_look
31. mcp__browser__browser_click
32. mcp__browser__browser_goto
33. mcp__browser__browser_look
34. mcp__browser__browser_goto
35. mcp__browser__browser_look
36. mcp__browser__browser_goto
37. mcp__browser__browser_goto
38. mcp__browser__browser_look
39. mcp__browser__browser_goto
40. mcp__browser__browser_look
41. mcp__browser__browser_goto
42. mcp__browser__browser_goto
43. mcp__browser__browser_look
44. mcp__browser__browser_goto
45. mcp__browser__browser_look
46. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
