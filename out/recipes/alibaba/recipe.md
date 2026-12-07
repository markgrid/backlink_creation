# Recipe: alibaba

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T19:38:36.935Z
- Run: /root/offpage-runner/out/signup/roshan/alibaba-20261118-193333

## What happened / how to repeat

No account, profile or website link was created. Alibaba's signup stopped at a "Please slide to verify" slider after I clicked "Create an account". My tools can only click, not drag, so I could not pass it. Clicking the slider handle and the end of the track did nothing.

What I tried:
1. The script's URL (login.alibaba.com/reg/union_reg.htm) showed "Sorry, page not found", and reloading it gave "Something went wrong". I clicked Sign in, which opened https://login.alibaba.com/newlogin/icbuLogin.htm.
2. "Continue with Google" worked when clicked by coordinates (it timed out when clicked by text). It opened the "Set up your account" form with the email r.osha.n.187323@gmail.com filled in. No Google password was requested.
3. On that form I set Country to Afghanistan (it defaults to United States). Google had already filled First name with "roshan". I typed "Team" into Last name.
4. I clicked "Create an account". The slider appeared and the account was not created.
5. I confirmed this by loading i.alibaba.com, which redirected to the sign-in page, so the session is not signed in.

Recipe for another brand:
1. Open https://login.alibaba.com/newlogin/icbuLogin.htm and click "Continue with Google" by coordinates (about x=1081, y=208).
2. On "Set up your account", pick the country {brand.country} from the dropdown.
3. Fill First name {brand.name} and Last name {brand.author_last}.
4. Click "Create an account", then drag the "Please slide to verify" slider to the right. A tool that can drag is needed here.
5. After that, complete onboarding, add the profile and put {brand.url} on the public company page with the anchor {brand.name}. I did not reach these steps.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_look
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_goto
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_type
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_click
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_look
34. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
