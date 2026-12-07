# Recipe: castbox

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:42:03.384Z
- Run: /root/offpage-runner/out/signup/roshan/castbox-20261118-153954

## What happened / how to repeat

Not finished: no account was created and nothing was published. The "Sign in with Google" button on castbox.fm does nothing, so I never got signed in.
Steps tried:
1. Clicked Sign in, then "Sign in with Google". This opened accounts.google.com, which asked me to add the account.
2. Entered r.osha.n.187323@gmail.com and the supplied password. Google accepted them and returned me to castbox.fm, but the site still showed "Sign in" (signed out).
3. Retried the Google button several times, on the home-page modal and on https://castbox.fm/login?country=us. It never opened a popup or redirect, and the page stayed unchanged. The email and other social icons in the modal also did nothing.
4. Opened https://castbox.fm/podcasters-tools/ and clicked "Enter Creator Studio". It went to the login page, so I hit the same block.
Castbox has no profile page or logo-and-link item to fill in. Its only publishing route is Creator Studio, which is for podcasts and needs audio or an RSS feed. I have no audio for Roshan.
Public URL: none. Username: none. Website link visible: no.
Recipe, if the Google button works for another brand:
1. Open {brand.url_signup}, click Sign in, then Sign in with Google.
2. Enter {brand.email}, then the Google password, then Next.
3. Open /podcasters-tools/, click Enter Creator Studio, and create a podcast with {brand.name}, {brand.bio} and {brand.url} in the description. This needs an audio or RSS source.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_look
20. mcp__browser__browser_goto
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_look
25. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
