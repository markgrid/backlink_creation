# Recipe: mozello

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T19:30:58.475Z
- Run: /root/offpage-runner/out/signup/roshan/mozello-20261117-193008

## What happened / how to repeat

Mozello has no Google button, so I used the email form. Steps tried: 1) Clicked Sign up, which opened /session/signup/. 2) Filled {brand.email} and a new password, then submitted, which went to /session/signup-brandname/. 3) Typed {brand.name} as the brand name and ticked the terms box. 4) Clicked Done. The page showed "Please complete the drag captcha verification first". The captcha asks you to drag a ball onto a target circle. I only have click and key tools, no drag. Clicking the ball and then the target, and arrow keys, returned "Try again - drag to the target circle". No account was created, no page was published, and there is no public URL, username or website link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_click
8. mcp__browser__browser_press
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_click
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_press
18. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
