# Recipe: 99acres

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:56:16.525Z
- Run: /root/offpage-runner/out/signup/roshan/99acres-20261119-025441

## What happened / how to repeat

No account, profile or website link was created on 99acres. The homepage loaded at first, but the site then started returning HTTP ERROR 417 for every page.

What I tried:
1. Dismissed the cookie banner on https://www.99acres.com/ and clicked the profile icon, which only showed a "My Activity" dropdown. The "LOGIN / REGISTER" text click timed out.
2. Opened https://www.99acres.com/login, which returned HTTP 417.
3. Reloaded https://www.99acres.com/ three times, by direct navigation and the Reload button. Each time the page showed "This page isn't working, HTTP ERROR 417".

99acres is a property portal. Even if it had loaded, it only offers property listings (Post Property) and has no company profile with a website field.

Recipe for another brand, untested because the site blocked me:
1. Open https://www.99acres.com/ and click LOGIN / REGISTER.
2. Sign in with {brand.email}, or Google.
3. Check for a profile or agent/builder page with a website field and add {brand.url} with the anchor {brand.name}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
