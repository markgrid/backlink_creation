# Recipe: preprints-org

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T04:08:43.491Z
- Run: /root/offpage-runner/out/signup/roshan/preprints-org-20261119-035842

## What happened / how to repeat

Stopped at registration. No account or profile was created, so there is no public URL, no username and no website link. The Cloudflare "Verify you are human" widget on the form would not pass. I clicked it about four times. Each time it showed "Verifying… Stuck? Troubleshoot" and then reset to the unchecked box. The Register button stayed disabled.

What I did:
1. Opened https://www.preprints.org/, clicked Log In, then "Register now" (https://www.preprints.org/register).
2. Clicked Deny on the cookie banner. It covers the form and makes the label-based typing time out.
3. Clicked into each field by position and typed: first name Roshan, last name Team, email r.osha.n.187323@gmail.com, password and confirm password.
4. The site rejected the supplied password because it needs an uppercase letter. I used "Nopassword143" instead (the same password with a capital N). Anyone who later logs in to this site needs that version.
5. Ticked "I accept the Terms of Use and MDPI Privacy Policy".
6. Clicked the Cloudflare checkbox repeatedly, as above.

Replayable recipe:
1. Go to https://www.preprints.org/register (Log In, then "Register now").
2. Click Deny on the cookie banner.
3. Click each field and type {brand.first_name}, {brand.last_name}, {brand.email}, then a password with an uppercase letter, a lowercase letter and a number, entered twice.
4. Tick the terms box and pass the Cloudflare check.
5. Click Register, then confirm the email from Gmail.
6. After that, create the profile and add {brand.url} with the anchor text "{brand.domain}". I did not reach this step, so I can't confirm where the profile or link fields are.

The remaining blocker is the Cloudflare widget.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_type
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_type
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_type
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_type
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_look
33. mcp__browser__browser_press
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_press
37. mcp__browser__browser_click
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_press
40. mcp__browser__browser_click
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click
43. mcp__browser__browser_click
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click
46. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
