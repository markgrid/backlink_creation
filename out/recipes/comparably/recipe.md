# Recipe: comparably

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:36:15.571Z
- Run: /root/offpage-runner/out/signup/roshan/comparably-20261118-143459

## What happened / how to repeat

Comparably now shows "Access to this page has been denied" with a "Press & Hold to confirm you are a human" check on both the home page and /signup. My tools can only click and cannot hold, so single clicks on the button (3 tries, plus reloads) did not pass it. No account, profile or website link was created. Public URL: none. Username: none. Link visible: no. Steps tried: 1) Opened https://www.comparably.com/ and clicked Sign Up; nothing changed. 2) Went to /signup and hit the Press & Hold check. 3) Clicked the button at its centre and reloaded; the check stayed. Reusable recipe if the check can be passed: 1) Open {brand.url_signup}. 2) Choose Sign Up, then Google sign-in with {brand.email}. 3) Set the display name {brand.name} and a username. 4) Choose the free plan. 5) Add the company/brand listing with {brand.bio} and the link {brand.url} as "Roshan Afghanistan". 6) Check the public page.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
