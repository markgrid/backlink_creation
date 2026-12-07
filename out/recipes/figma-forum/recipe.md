# Recipe: figma-forum

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T17:15:33.758Z
- Run: /root/offpage-runner/out/signup/roshan/figma-forum-20261118-171403

## What happened / how to repeat

Could not sign in to Figma Forum, so no profile or website link was created. The forum has no separate signup. Its Login button goes to figma.com/login, where the only options are Google or email and password. I tried Google sign-in four times. The first time, Google asked for the password, I typed it, and the popup closed. On the later tries the account chooser went straight to figma.com/finish_google_sso. That page showed a "Captcha is loading..." and then a "Verifying browser..." spinner that never finished. Each time the page then closed and returned to /login showing "Unable to get profile information from Google". forum.figma.com still showed "Login" afterwards, so no session was created. I also accepted the cookie banner to try to get the captcha to load, with no change.

Steps tried:
1. Open {signup_url} (https://forum.figma.com/) and accept cookies.
2. Click Login, which goes to figma.com/login.
3. Click "Continue with Google" and choose {brand.email}.
4. Type the Google password if asked, then press Next.
5. The finish_google_sso page stalls on the captcha check and returns to /login with the error.

Not done: username, display name, logo, bio and website link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_goto
12. mcp__browser__browser_goto
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_look
16. mcp__browser__browser_look
17. mcp__browser__browser_click
18. mcp__browser__browser_look
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_goto
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_look
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
