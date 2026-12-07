# Recipe: weebly

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T19:29:00.949Z
- Run: /root/offpage-runner/out/signup/roshan/weebly-20261117-192734

## What happened / how to repeat

Weebly signup could not be completed, so no account, page or link exists. The URL the script left (https://www.weebly.com/signup.) had a trailing dot and returned 404. https://www.weebly.com/signup redirects to the Square signup form (app.squareup.com/signup?app=weebly...), which has no Google sign-in option. Steps tried: 1. Filled First name {Roshan}, Last name {Team}, email {brand.email}, a new password, and left Locale at India. 2. Ticked the Terms checkbox. 3. Clicked CONTINUE four times, including after closing the dialog each time. Every attempt showed the modal 'Sorry, something went wrong. If this message persists, visit https://squareup.com/help.' The form says it is protected by reCAPTCHA Enterprise, which is the likely cause. I did not try the 'Sign in' path or a different locale, and I did not check Gmail for a confirmation.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
