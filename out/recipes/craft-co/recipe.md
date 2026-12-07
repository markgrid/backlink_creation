# Recipe: craft-co

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:34:49.830Z
- Run: /root/offpage-runner/out/signup/roshan/craft-co-20261118-143416

## What happened / how to repeat

No self-serve signup on craft.co. It now redirects to global.craft.co, an enterprise supplier-intelligence marketing site. The only account options are "Request a Demo" and "Login". Login (auth.craft.co/login/...) has Email/Password fields and "Log in with single sign-on (SSO)". There is no Google button, no "Sign up" link and no public company-listing creation. Steps tried: 1) opened https://craft.co/ (redirected to global.craft.co); 2) clicked Login; 3) re-opened craft.co with the same result. No account was created, no profile exists, and no website link was added.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
