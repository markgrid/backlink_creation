# Recipe: sketchfab

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T21:17:03.884Z
- Run: /root/offpage-runner/out/signup/roshan/sketchfab-20261118-211458

## What happened / how to repeat

No Sketchfab account or profile was created, so there is no public URL, no username and no website link. Sketchfab only allows new accounts through Epic Games, and Epic's Cloudflare check never completed.

What I tried:
1. The script left the browser on "https://sketchfab.com/signup." (with a trailing dot), which gave a 404. I reopened https://sketchfab.com/signup, which loads normally.
2. I clicked Google. Google asked for the password, I entered it, and I approved the consent screen. Sketchfab then redirected to /login?error_code=1 with the message "Account creation is only available through Epic Games."
3. I clicked Epic Games, which opened epicgames.com/id/login. On that page I clicked its "Google" option. Cloudflare then showed "One more step – Please complete a security check" and sat on "Verifying..." with no checkbox.
4. I clicked the verifying widget and re-checked the page several times. I also opened epicgames.com/id/register/epic directly, which showed the same check and the same endless "Verifying...".

Recipe for another brand (it needs the Epic step to clear):
1. Open https://sketchfab.com/signup and click Epic Games. Sketchfab will not create an account through Google, Facebook or the other options.
2. On Epic, sign in with {brand.email} through "Google" or "Create an account", and pass the Cloudflare check.
3. Return to Sketchfab, choose the username {brand.username}, and set the display name to {brand.name}.
4. Open the profile settings and add {brand.bio}, the logo upload, and the website link {brand.url} with the anchor text {brand.name}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_look
13. mcp__browser__browser_look
14. mcp__browser__browser_click
15. mcp__browser__browser_look
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_goto
18. mcp__browser__browser_look
19. mcp__browser__browser_look
20. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
