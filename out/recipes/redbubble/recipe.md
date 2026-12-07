# Recipe: redbubble

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:22:11.304Z
- Run: /root/offpage-runner/out/signup/roshan/redbubble-20261119-032132

## What happened / how to repeat

Redbubble's signup page never loaded because Cloudflare kept showing "Just a moment... Performing security verification" with no checkbox. I tried four times: /signup three times, /auth/signup once, with a click on the page and a wait between tries. The first try, with a trailing period in the URL, returned a 404 page instead. No account or profile was created, so there is no public URL, username or website link. Steps tried: 1) goto https://www.redbubble.com/signup; 2) look and wait; 3) goto /auth/signup; 4) reload /signup. Intended recipe once the page loads: 1) Open signup and choose Google sign-in with {brand.email}, or fill the email form. 2) Confirm via Gmail if asked. 3) Pick username {brand.handle}. 4) Set display name {brand.name}. 5) Upload logo and cover. 6) Put {brand.bio} and the {brand.url} link (text "roshan.af") in the profile. 7) Open the public profile and check the link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_look
11. mcp__browser__browser_goto
12. mcp__browser__browser_look
13. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
