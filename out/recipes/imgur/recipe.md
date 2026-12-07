# Recipe: imgur

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T22:45:43.298Z
- Run: /root/offpage-runner/out/signup/roshan/imgur-20261117-224315

## What happened / how to repeat

Imgur login did not complete, so no account, profile or upload was made. Link not visible, no public URL, no username.

What I tried (3 times, same result each time):
1. Opened https://imgur.com/register and clicked "Continue with Google".
2. In the Google popup I chose r.osha.n.187323@gmail.com. The first time it asked for a password and I typed it. The later two times it went straight to the consent screen.
3. On the "Sign in to imgur.com" screen I clicked Continue (tried by text, by CSS selector and by coordinates).
4. Each time the popup closed, the parent page stayed on the register or sign-in screen, and imgur.com/upload and imgur.com/user still showed "Sign in / Sign up" (not logged in).

Imgur has no email signup form. It offers only Google and Apple, so there was no other route. I did not try Apple, since it would mean connecting another account.

Likely cause: the Google popup does not hand the sign-in result back to imgur.com in this browser setup. That is my guess, not something the page said.

If you retry, the intended recipe is:
1. Go to {signup_url} and click "Continue with Google".
2. Pick {brand.email} and type the Google password if asked.
3. Click Continue on the consent screen and give the popup handoff time to finish.
4. Pick the username {brand.username}, with the fallbacks in order.
5. Open https://imgur.com/upload, choose the logo file, and set the title to {brand.name} and the description to "{brand.bio} {brand.url}".
6. Post it publicly and check that the link shows.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_goto
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_goto
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_goto
20. mcp__browser__browser_look
21. mcp__browser__browser_goto
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_look
26. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
