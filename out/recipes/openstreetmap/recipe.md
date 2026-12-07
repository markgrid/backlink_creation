# Recipe: openstreetmap

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:22:37.264Z
- Run: /root/offpage-runner/out/signup/roshan/openstreetmap-20261118-141703

## What happened / how to repeat

No account was created, so there is no profile or link. The Cloudflare Turnstile checkbox ("Verify you are human") on the OpenStreetMap signup page never registered a click, so the form could not be submitted.

The starting URL had a trailing dot (user/new.) and returned a 404, so I reopened the correct URL.

Steps tried:
1. Opened https://www.openstreetmap.org/user/new and clicked the Google sign-in link.
2. Picked r.osha.n.187323@gmail.com in the Google account chooser, typed the password and continued.
3. OpenStreetMap returned to /user/new?auth_provider=google... with "Your ID is not associated with a OpenStreetMap account yet." The page showed a Display Name field and the Turnstile widget.
4. Typed "roshan" into Display Name.
5. Clicked the Turnstile checkbox about six times, by coordinates and by label text, and also tried Tab then Space. I reloaded the page once and tried again. Every screenshot showed the box still unchecked.
6. I did not try the other usernames (roshanaf and so on), upload the logo, or edit the profile, because the signup never went through.

Recipe for another brand (it stalls at the Turnstile step):
1. Open https://www.openstreetmap.org/user/new.
2. Click the Google sign-in link and choose {brand.email}.
3. Type the Google password and press Next.
4. On the "Welcome to OpenStreetMap" form, fill Display Name with {brand.username}.
5. Tick the Cloudflare "Verify you are human" box. This is where it failed.
6. Submit the form, confirm the email if asked, then edit the profile at /account/edit with {brand.bio}, {brand.url} and the logo.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_type
17. mcp__browser__browser_press
18. mcp__browser__browser_press
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_press
27. mcp__browser__browser_click
28. mcp__browser__browser_click_xy
29. mcp__browser__browser_click
30. mcp__browser__browser_goto
31. mcp__browser__browser_type
32. mcp__browser__browser_click
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click
35. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
