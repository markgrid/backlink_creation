# Recipe: read-cash

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T21:55:08.417Z
- Run: /root/offpage-runner/out/signup/roshan/read-cash-20261117-215423

## What happened / how to repeat

No account was created and nothing was published. The free signup on read.cash never showed a form.
1. The script's URL had a trailing dot (https://read.cash/signup.) and returned a 404. I opened https://read.cash/signup instead, which offers "Free account" and "As a supporter ($6/mo)".
2. I clicked "Join for free" and landed on /signup/free. The page says "Pick a name and confirm your email to join" but shows no input fields. The title flips to "Free accounts need an invite".
3. Clicking the button again gave "too many requests; try again later", then no change after more tries.
4. The login page at /login only offers a passkey, "Email me a code" or a seed phrase. I tried r.osha.n.187323@gmail.com there and got "No account uses this address."
5. There is no Google sign-in. The only other path is the paid $6/month supporter plan, which I did not use.
Recipe: 1. Open {signup url}. 2. Click "Join for free". 3. Enter {brand.email} and the display name if a form appears. 4. Confirm with the emailed code from Gmail.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_click
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
