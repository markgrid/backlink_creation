# Recipe: archive-of-our-own

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T03:36:50.365Z
- Run: /root/offpage-runner/out/signup/roshan/archive-of-our-own-20261119-033250

## What happened / how to repeat

Not finished. AO3 has no open signup and no Google sign-in. A new account needs an emailed invitation from a waiting list, which the site said had 173,046 people on it, with 4,000 invitations sent every 8 hours. A profile and website link cannot be created until that invitation arrives. I could not confirm that my own queue request went through. The final submit hit a Cloudflare "Just a moment… Shields are up" check, and the invite status page then loaded blank. No account, username or public URL exists, and the website link is not visible anywhere.

Steps tried:
1. The script's login URL had a trailing period and returned a 404. I opened https://archiveofourown.org/users/login instead. It showed only a login form with the text "Don't have an account? Request an invitation to join."
2. I clicked "Request an invitation to join", which opens /invite_requests. A Terms of Service page came first. I ticked both checkboxes (by coordinates, because text clicks timed out) and clicked "I agree/consent to these Terms".
3. On the Invitation Requests page I typed r.osha.n.187323@gmail.com into the Email field and clicked "Add me to the list". The page then showed the Cloudflare check.
4. I reloaded /invite_requests and clicked "check your position on the waiting list". /invite_requests/status loaded blank, twice.

Recipe for another brand once an invitation exists:
1. Go to https://archiveofourown.org/invite_requests, accept the terms, enter {brand.email} and click "Add me to the list".
2. Wait for the invitation email in Gmail, open the link, and register with the username {brand.username} (try "roshan" first), the email {brand.email} and a password.
3. Confirm the account from the activation email.
4. Open the profile editor at /users/{username}/profile/edit. Put {brand.bio} in "About Me" and add the link as <a href="{brand.url}">{brand.name}</a>. Save.
5. Check the public profile at /users/{username}/profile for the link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_type
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_look
15. mcp__browser__browser_look
16. mcp__browser__browser_goto
17. mcp__browser__browser_click
18. mcp__browser__browser_look
19. mcp__browser__browser_goto
20. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
