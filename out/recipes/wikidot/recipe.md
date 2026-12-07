# Recipe: wikidot

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:21:52.850Z
- Run: /root/offpage-runner/out/signup/roshan/wikidot-20261117-201836

## What happened / how to repeat

No account or page was created. The Wikidot confirmation email never reached Gmail, so I could not finish signup.

What the page showed: signup form on https://www.wikidot.com/ (username, email, password). After I submitted it, Wikidot showed "Please check your email box. We have just sent a confirmation email to you."

What I tried:
1. Filled the form with username "roshan" and email r.osha.n.187323@gmail.com. Wikidot said the name was already taken.
2. Changed the username to "roshanaf" and submitted. Wikidot accepted it and showed the "check your email" page. The password field had been prefilled by the script with what looks like the Google password. I replaced it with a separate password (RoshanWiki#2026xq).
3. Opened Gmail. Google asked for the account password, I entered it, and Gmail loaded.
4. Searched Gmail for "wikidot" and "from:wikidot.com", and looked in All Mail, Spam and the Inbox. Nothing from Wikidot turned up.
5. Waited and rechecked, then submitted the signup a second time with "roshanaf" and checked Gmail again. Still nothing.

I did not try the Wikidot sign-in page with the new credentials, so I can't say whether the account exists unconfirmed. Without the confirmation link I could not create the wiki or the page, upload the logo, or add the website link.

Recipe for another brand:
1. Open https://www.wikidot.com/.
2. Fill the username field with {brand.handle}, trying fallbacks if it says taken.
3. Fill the email field with {brand.email}.
4. Fill the password field with a new password.
5. Click "Sign up".
6. Open the confirmation link from the email at {brand.email}.
7. Create a wiki on the free plan, then add a page with {brand.bio} and a link to {brand.url} with the anchor {brand.name}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_look
16. mcp__browser__browser_click
17. mcp__browser__browser_goto
18. mcp__browser__browser_look
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_look
22. mcp__browser__browser_goto
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_look
26. mcp__browser__browser_goto
27. mcp__browser__browser_goto
28. mcp__browser__browser_look
29. mcp__browser__browser_look
30. mcp__browser__browser_goto
31. mcp__browser__browser_look
32. mcp__browser__browser_goto
33. mcp__browser__browser_goto
34. mcp__browser__browser_look
35. mcp__browser__browser_goto
36. mcp__browser__browser_type
37. mcp__browser__browser_type
38. mcp__browser__browser_type
39. mcp__browser__browser_click
40. mcp__browser__browser_look
41. mcp__browser__browser_goto
42. mcp__browser__browser_look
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
