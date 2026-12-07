# Recipe: hex-pm

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T04:21:22.560Z
- Run: /root/offpage-runner/out/signup/roshan/hex-pm-20261119-042028

## What happened / how to repeat

No account created, so there is no profile, public URL or website link. Hex has no Google sign-in; the only options are GitHub login or the email form. The form needs an hCaptcha, and the hCaptcha is a drag puzzle ("Place the correct item to finish the pattern") that my click-only tools can't solve.

Steps tried:
1. Opened https://hex.pm/signup.
2. Filled Full name={brand.name}, Username=roshan, Email and Confirm email={brand.email}, and a password in both password fields.
3. Clicked Sign Up. The page said "Please complete the captcha to sign up".
4. Ticked the "I am human" hCaptcha box. It showed the drag puzzle, which needs dragging a piece into the grid.
5. Tried click-to-select on the pear piece, then click on the target cell. The puzzle did not accept it, and the page stayed on /signup.

A reusable recipe would be: open /signup, fill the 6 fields, solve the hCaptcha (needs a drag-capable tool), click Sign Up, confirm via the Gmail link, then add the profile details. I never reached the profile step, and I did not confirm that Hex profiles have a website-link field.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_press
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_look
15. mcp__browser__browser_press
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
