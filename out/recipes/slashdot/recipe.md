# Recipe: slashdot

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T13:03:44.992Z
- Run: /root/offpage-runner/out/signup/roshan/slashdot-20261118-130227

## What happened / how to repeat

Slashdot signup is closed. https://slashdot.org/my/newuser shows only: "New user registration is now approved by Slashdot administrators. Please contact feedback@slashdot.org and let us know why you are interested in registering, and what you can add to the discussion." There is no form, no Google sign-in and no other signup path. No account, profile or website link was created. Steps tried: 1) Opened /my/newuser, which showed a blank page in the text view. 2) Reloaded it and clicked "Sign up" from the homepage, with the same result. 3) Opened /my/login, which showed no form. 4) Tried to fill the nickname field, which failed, and the screenshot showed the admin-approval message. Roshan could email feedback@slashdot.org to ask for approval, but that needs the client's decision.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_goto
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_type
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
