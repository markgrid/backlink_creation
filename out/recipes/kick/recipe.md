# Recipe: kick

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T01:13:32.356Z
- Run: /root/offpage-runner/out/signup/roshan/kick-20261118-011149

## What happened / how to repeat

Blocked by a Cloudflare "Just a moment... Performing security verification" page on kick.com. It reappeared on every load and never completed, and there was no checkbox to click. No account setup, upload or website link was done, so there is no public URL, username or visible link.

What I tried:
1. Opened https://kick.com/ and clicked Sign Up. The modal showed email, birthday, username and password fields plus Google and Apple buttons.
2. Clicked the Google icon, chose r.osha.n.187323@gmail.com, typed the Google password, clicked Next, then Continue on the consent page.
3. Google redirected to https://kick.com/auth/username, which showed the Cloudflare challenge.
4. Reloaded /auth/username and the home page about 4 times, and re-checked the page between loads. The challenge showed each time.

Likely state: the Google sign-in may have created the Kick account, but the username step was never reached.

Recipe for another brand, once Cloudflare allows it (needs a proxy or local phase):
1. Open {signup_url} and click Sign Up, then the Google icon.
2. Choose {brand.email} and type the Google password if asked, then click Continue.
3. On /auth/username, enter the username (try {brand.handle} first, then the fallbacks).
4. Open settings and upload {logo} and {cover_banner}.
5. Put {brand.bio} and {brand.url} (anchor "roshan.af") in the profile bio.
6. Open the public channel page and confirm the link is visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_look
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_look
15. mcp__browser__browser_look
16. mcp__browser__browser_goto
17. mcp__browser__browser_look
18. mcp__browser__browser_look
19. mcp__browser__browser_goto
20. mcp__browser__browser_look
21. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
