# Recipe: webstarts

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T20:32:39.525Z
- Run: /root/offpage-runner/out/signup/roshan/webstarts-20261117-202817

## What happened / how to repeat

Blocked at signup by reCAPTCHA. No account, page or link was created. Every submit of the WebStarts signup form (and the login form) showed "Captcha verification failed. Please try again." I tried about 5 times, including a page reload and re-entering the fields. The captcha is invisible, so there was nothing on the page to solve. I did not reach the account, username, or page steps. No public URL, username "roshan" never requested, website link not placed (link_added false).

What I tried:
1. From the home page, clicked "Sign Up - It's Free". It opened /templates.
2. Clicked the "Start from scratch" template card. It opened /signup?tid=4637.
3. Clicked each field by coordinates, then typed {brand.name} as Full Name, {brand.email} as Email, and a new site password. Selector-based fills time out on this form, so click-then-type works better.
4. Clicked "Sign Up". Result: captcha verification failed. Retried several times, reloaded, and tried Enter. Same result.
5. Tried /login with the same email and password. The captcha error came back there too.

For a reusable recipe, this site needs a browser session that passes reCAPTCHA v3. After that: signup form -> pick a template -> open the editor -> add title, paragraphs, logo and a link "roshan.af" -> {brand.url} -> publish on the free subdomain.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_type
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_type
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_look
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_look
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_type
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_type
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_look
32. mcp__browser__browser_goto
33. mcp__browser__browser_look
34. mcp__browser__browser_click
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_type
38. mcp__browser__browser_press
39. mcp__browser__browser_click
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
