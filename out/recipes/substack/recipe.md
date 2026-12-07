# Recipe: substack

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:47:10.565Z
- Run: /root/offpage-runner/out/signup/roshan/substack-20261117-204436

## What happened / how to repeat

No account or article was created, so there is no public URL, no username, and no website link. Substack returned "Something went wrong." every time I tried to sign in or sign up with r.osha.n.187323@gmail.com. The page never reached the code or link step, and nothing could be published.

What I tried:
1. Opened https://substack.com/sign-in. It shows only an email field and Continue, with no Google button.
2. Typed {brand.email} and clicked Continue. Result: "Something went wrong." I repeated this on a fresh page load with the same result.
3. Clicked "Create an account". This led to onboarding (interests, 3 topics, "Subscribe to a few Substacks"), then a "Sign up to subscribe" form. I entered {brand.email}, ticked the terms box and clicked "Sign up and Subscribe". Result: "Something went wrong." I retried once with the same result.
4. Opened https://substack.com/sign-in?email={brand.email}. It showed "Check your email". I logged into Gmail with the provided password and searched for mail from Substack, both before and after a second request. No Substack email ever arrived.

An untested path is "Sign in with password". It may need an existing account, and none was ever created.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_goto
21. mcp__browser__browser_goto
22. mcp__browser__browser_look
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_type
26. mcp__browser__browser_press
27. mcp__browser__browser_look
28. mcp__browser__browser_click
29. mcp__browser__browser_goto
30. mcp__browser__browser_look
31. mcp__browser__browser_goto
32. mcp__browser__browser_goto
33. mcp__browser__browser_look
34. mcp__browser__browser_goto
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
