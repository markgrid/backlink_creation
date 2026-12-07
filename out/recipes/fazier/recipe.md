# Recipe: fazier

- Status: blocked_paid
- Public URL: (none)
- Username: roshan
- Link added: false
- Saved: 2026-11-18T13:38:34.652Z
- Run: /root/offpage-runner/out/signup/roshan/fazier-20261118-133339

## What happened / how to repeat

No Roshan listing was created and no public URL exists. The Google account is signed in on Fazier, but the free launch path can't be completed within the rules.

What I did:
1. Opened https://fazier.com/ and clicked "Sign up with Google".
2. Chose r.osha.n.187323@gmail.com. Google asked for the password, so I typed it, then clicked Continue on the consent screen. The header then showed a logged-in avatar "R".
3. Opened https://fazier.com/submit and clicked "Submit" under the free Basic plan. This went to https://fazier.com/launch.

What the page showed:
- The free launch has three required steps. Step 1 is leaving 3 helpful comments on other people's products, which the task forbids.
- Step 2 is a product link field. Step 3 is embedding a Fazier badge on the live website and ticking "Verify Badge". I can't edit roshan.af.
- The only way to skip steps 1 and 3 is the Lite plan ($29), which is paid.
- I found no profile, username, or onboarding page. https://fazier.com/dashboard, /settings and /submit-product all returned 404, and the avatar menu didn't open. I never saw the username or a profile page with a website-link field, so no username was set and no link was added.

Reusable recipe:
1. Go to {site.url} and click "Sign up with Google".
2. Pick {brand.email} and enter the Google password if asked. Click Continue on the consent screen.
3. Go to /submit and click "Submit" under Basic (Free). This lands on /launch.
4. On /launch, the free path needs 3 comments on others' products, {brand.url} in the "Product link" field, and a Fazier badge embedded on {brand.url}. Without the comments and badge, the only skip is the paid Lite plan.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_goto
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_look
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_press
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_click
32. mcp__browser__browser_goto
33. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
