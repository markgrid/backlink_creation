# Recipe: truth-social

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T01:08:34.415Z
- Run: /root/offpage-runner/out/signup/roshan/truth-social-20261118-010644

## What happened / how to repeat

No account or profile was created, and no website link was added. Truth Social's web signup would not open.
1. I opened https://truthsocial.com/. It showed only a username/password sign-in form and a "Create Account" button. There was no Google sign-in option.
2. I tried to start signup by clicking "Create Account" several times (by text, by CSS selector and by coordinates). Nothing happened and the page stayed on the sign-in form.
3. I opened https://truthsocial.com/signup and /signup/ directly. Each time the page rendered blank and then redirected back to the sign-in page.
4. The earlier script's bio step failed because it was on a feed page, not a profile editor. The page I found was the logged-out home, not a signed-in session, so there was no profile to edit.
I did not use the Google password, since no Google prompt appeared.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_look
8. mcp__browser__browser_goto
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
