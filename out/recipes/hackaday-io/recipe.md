# Recipe: hackaday-io

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T04:10:23.544Z
- Run: /root/offpage-runner/out/signup/roshan/hackaday-io-20261119-040929

## What happened / how to repeat

I couldn't create a Hackaday.io account, so no profile exists and no website link was added. There is no public URL or username.

Hackaday.io only offers signup through "Sign up with Github" or "Sign up with X". There is no email or Google signup. Using either would mean connecting or creating a GitHub or X account. The task forbids connecting other apps or social accounts, so I stopped.

What I tried:
1. Opened https://hackaday.io/ and clicked "Join Hackaday.io". That went to /signup, which shows only the Github and X buttons.
2. Typed the email into the form field on /signup and pressed Enter. Nothing happened.
3. Clicked "Sign up". That went to the GitHub OAuth login page (Username/Password, Continue with Google, Continue with Apple). I did not sign in there.
4. Opened /login, which returned "Page Not Found".

Recipe (for a brand that already has a GitHub or X account it may use):
1. Go to {site.url}/signup.
2. Choose "Sign up with Github" and authorise.
3. Set the username to {brand.name} and the bio to {brand.bio}.
4. Upload the logo.
5. Add {brand.url} with the anchor "{brand.name}".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_goto
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_press
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
