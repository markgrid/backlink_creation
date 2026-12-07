# Recipe: lobsters

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:05:26.467Z
- Run: /root/offpage-runner/out/signup/roshan/lobsters-20261118-130452

## What happened / how to repeat

Lobsters is invite-only, so I couldn't create an account. I made no profile and added no link.

What I tried:
1. Opened https://lobste.rs/signup. It shows only the heading "Create an Account" and has no form. The earlier URL with a trailing period returned a 404.
2. Opened /invitations/request. It redirected to /login with the message "Public invitation requests are not allowed." The login form only takes an existing email or username and password, and there is no Google sign-in.

An account needs an invitation from an existing member. Once someone provides an invite link, the recipe would be:
1. Open {invite_url}.
2. Fill username {brand.username}, email {brand.email} and a password.
3. Confirm the email through Gmail.
4. Open /settings and fill in {brand.bio} and the homepage {brand.url}.
5. Save and check that the link is visible on /~{username}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
