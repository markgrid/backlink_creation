# Recipe: byethost

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:13:54.318Z
- Run: /root/offpage-runner/out/signup/roshan/byethost-20261117-201318

## What happened / how to repeat

The byet.host signup is broken, so no account, page or link was made. Username: none. Public URL: none. Website link visible: no. Steps tried: 1) Opened https://byet.host/signup (the script's URL had a trailing period). It returned HTTP 404 both with and without the period. 2) Opened https://byet.host/, clicked "Start for free", then "Create my free account". That led to https://byet.host/free-hosting/news (title "Sign up for Free Hosting"). The page showed only the heading, the text "byet.host/signup" and "secure connection". No form fields rendered. I clicked the page and reloaded it, and the form never appeared. It is probably an embedded form that points at the 404 /signup URL. 3) Tried https://byet.host/free-hosting/signup and https://byethost.com/signup. Both returned 404 (byethost.com/signup ended up at byet.host/signup). 4) The "Login →" link goes to https://cpanel.byethost.com/, a cPanel login that asks for a username and password. No account exists for r.osha.n.187323@gmail.com, and there is no Google sign-in option.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_goto
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_goto
12. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
