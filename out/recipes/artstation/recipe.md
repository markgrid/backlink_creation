# Recipe: artstation

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T21:12:41.240Z
- Run: /root/offpage-runner/out/signup/roshan/artstation-20261118-210814

## What happened / how to repeat

No account or profile was created, so there is no public URL, no username and no website link. ArtStation signup goes only through Epic Games, and Epic's Cloudflare check ("One more step / Please complete a security check", "Verifying...") never finished.

What I tried:
1. The script's URL https://www.artstation.com/users/sign_up returned a 404. I used the site home page instead.
2. On the home page, "Sign In" then "Sign In with Google" opened the Google account chooser. I picked r.osha.n.187323@gmail.com and typed the password. Google accepted it (Gmail opens signed in), but ArtStation still showed the user as signed out, and repeated Google sign-in attempts did not change that.
3. "Sign up" shows only "Sign Up with Epic Games". It goes to epicgames.com/id/login, which offers a Google button.
4. Clicking Epic's Google button led to a Cloudflare "Just a moment..." page. I tried clicking the checkbox and reloading several times. It stayed on "Verifying..." and reloaded with a new session ID each time.
5. The username "roshan" already belongs to another ArtStation user (Roshan Lohani), so I would have needed the fallback handles.

Reusable recipe, assuming the Epic check passes:
1. Go to https://www.artstation.com/ (not /users/sign_up).
2. Click "Sign up", then "Sign Up with Epic Games", then Google, and choose {brand.email}.
3. Enter the Google password if asked.
4. Choose a username ({brand.handle} and its fallbacks) and set the display name to {brand.name}.
5. Upload {brand.logo} as the avatar and {brand.cover} as the banner.
6. Add {brand.bio} and {brand.url} to the profile.
7. Create one public project with the title, with {brand.bio} and the link "roshan.af" → {brand.url} in the description.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_goto
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_goto
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_look
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_look
26. mcp__browser__browser_goto
27. mcp__browser__browser_goto
28. mcp__browser__browser_click
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_look
32. mcp__browser__browser_click
33. mcp__browser__browser_look
34. mcp__browser__browser_look
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_look
37. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
