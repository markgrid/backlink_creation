# Recipe: clippings-me

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T22:04:09.947Z
- Run: /root/offpage-runner/out/signup/roshan/clippings-me-20261117-220318

## What happened / how to repeat

Cloudflare hard-blocked the signup page. 1) Opened https://www.clippings.me/ (loaded fine). 2) Clicked SIGN UP, which went to /users/sign_up. 3) The page showed "Sorry, you have been blocked. You are unable to access clippings.me" (Cloudflare Attention Required, Ray ID a5c2075b19f11c71). 4) Reloaded /users/sign_up directly and got the same block. There is no captcha or challenge to complete, only an IP block. No account or profile was created, so there is no public URL, no username, and no website link. A different IP or proxy is needed (see LOCAL-HANDOFF.md).

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
