# Recipe: draft2digital

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T03:37:19.448Z
- Run: /root/offpage-runner/out/signup/roshan/draft2digital-20261119-032910

## What happened / how to repeat

Not finished. No account was created and no profile or website link exists. The Draft2Digital sign-up form (https://draft2digital.com/register/) needs a Cloudflare "Verify you are human" checkbox, and it never ticked.

What the page showed: I clicked the checkbox about four times, at its box and its label. I also tried Space from the keyboard. Each time the widget stayed unticked and showed no error. Clicking REGISTER opened the Terms of Service modal. After I pressed ACCEPT, the form returned "This field is required." under the Cloudflare widget.

Steps tried:
1. Opened the site, clicked SIGN UP and landed on /register/.
2. Filled First name {brand.name}, Last name Team, Pen name {brand.name}, Email {brand.email}, and a password typed twice.
3. Chose "How did you hear" (the dropdown ended on "Other") and left the marketing checkbox unticked.
4. Ticked the Cloudflare Turnstile box (failed, as above).
5. Clicked REGISTER, then ACCEPT in the Terms modal. The form was still rejected.

Two other limits: the site has no Google sign-in option, and it seems to have no public author profile for a brand with no published book. I did not get far enough to confirm that.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click
18. mcp__browser__browser_press
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_press
24. mcp__browser__browser_press
25. mcp__browser__browser_click
26. mcp__browser__browser_press
27. mcp__browser__browser_click
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_press
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click
38. mcp__browser__browser_press
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_click
41. mcp__browser__browser_press
42. mcp__browser__browser_click
43. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
