# Recipe: github

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:40:57.411Z
- Run: /root/offpage-runner/out/signup/roshan/github-20261118-204036

## What happened / how to repeat

GitHub blocked the signup. https://github.com/signup returned "Access is temporarily restricted – We detected unusual activity from your device or network (IP 72.60.221.59)" on 2 tries. No account, profile or website link was created. Steps tried: 1) The script's earlier URL had a trailing dot ("signup.") and gave a 404. 2) I loaded https://github.com/signup twice and got the restriction page both times. Retry from a different network or proxy (see LOCAL-HANDOFF.md). Intended recipe: 1. Open /signup. 2. Fill email {brand.email}, a password and the username "roshan" (fallbacks: roshanaf, roshanafghanistan, roshanofficial). 3. Verify the email code via Gmail. 4. Set the profile name {brand.name}, bio {brand.bio} and the website field {brand.url}. 5. Upload the logo as the avatar. 6. Confirm the link on github.com/{username}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
