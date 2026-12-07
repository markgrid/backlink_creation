# Recipe: github-gist

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T20:55:02.190Z
- Run: /root/offpage-runner/out/signup/roshan/github-gist-20261118-205359

## What happened / how to repeat

GitHub's signup page blocked access, so no account, profile or link was created. Link visible: no. Gist has no Google sign-in, so signup needs github.com/signup. 1) The script opened https://gist.github.com/starred, where the user was signed out. 2) I clicked "Sign up", which went to https://github.com/signup?return_to=... . It showed "Access is temporarily restricted - We detected unusual activity from your device or network", citing the IP 72.60.221.59. 3) I reloaded https://github.com/signup twice. The first reload showed "Verification Required" with the same unusual-activity text and no captcha or form. The second showed the same "Access is temporarily restricted" page. No signup form ever appeared. Next step: retry from a different IP or proxy (see LOCAL-HANDOFF.md), then replay: 1. Open {brand.url_signup}=https://github.com/signup. 2. Enter {brand.email}, a password and the username roshan (fallbacks roshanaf, roshanafghanistan, roshanofficial). 3. Enter the emailed code from Gmail. 4. Choose the free plan. 5. On the profile settings page, set Name={brand.name}, Bio={brand.bio} and URL={brand.url}, and upload the logo as the avatar. 6. Create a public gist containing a [Roshan]({brand.url}) link to confirm it is visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_look
8. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
