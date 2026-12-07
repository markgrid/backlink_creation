# Recipe: ssrn

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T03:52:12.708Z
- Run: /root/offpage-runner/out/signup/roshan/ssrn-20261119-034628

## What happened / how to repeat

The SSRN account was not created. The Cloudflare "Verify you are human" checkbox on the signup form never completed, so I could not submit the form. No profile or website link exists.

What I tried:
1. On https://www.ssrn.com/ssrn/ I accepted only the necessary cookies and clicked Create Account. That opened https://hq.ssrn.com/login/pubsigninjoin.cfm.
2. I typed {brand.email} into the "Create an Account" Email Address field (not the Sign in field) and clicked Join SSRN. That opened newMembership.cfm.
3. I filled Given Name "Roshan", Family Name "Team" and a new password twice. I left the marketing opt-out unticked.
4. I clicked the Cloudflare "Verify you are human" checkbox three times at different spots. Each time the page showed it still unchecked, with no spinner and no success state.
5. I did not submit the form, because there is no submit button until the challenge passes.

Two more things the page showed:
- Signup shows a notice that a Gmail address does not meet SSRN's submission requirements. Submitting a paper needs an ORCID or an institutional email.
- SSRN has no public brand profile page with a website field, so even a created account may not give a public page with the link.

Recipe, if the challenge passes:
1. Open {site.url}, click Create Account, then type {brand.email} into the Join email field and click Join SSRN.
2. Fill the given name, family name and password, then tick Cloudflare verify and submit.
3. Confirm the email if SSRN sends a message.
4. Look for a profile or affiliation page to add {brand.name}, {brand.bio} and {brand.url}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_press
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_look
16. mcp__browser__browser_click
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_type
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_type
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_type
29. mcp__browser__browser_press
30. mcp__browser__browser_click
31. mcp__browser__browser_click
32. mcp__browser__browser_press
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_type
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_type
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_type
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_type
45. mcp__browser__browser_press
46. mcp__browser__browser_press
47. mcp__browser__browser_press
48. mcp__browser__browser_press
49. mcp__browser__browser_click
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_click
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_click
54. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
