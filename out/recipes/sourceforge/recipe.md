# Recipe: sourceforge

- Status: done
- Public URL: https://sourceforge.net/u/roshanaf/profile/
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T13:20:05.686Z
- Run: /root/offpage-runner/out/signup/roshan/sourceforge-20261118-131532

## What happened / how to repeat

The account roshanaf exists and its public profile https://sourceforge.net/u/roshanaf/profile/ shows the website https://www.roshan.af/ under "Web Site". The anchor text is the raw URL, because SourceForge gives no field for custom link text. I did not add a bio, logo, cover image or socials, since the profile has no slots for them. The profile page offers no category or plan choice, so there was no plan to pick. The task's signup URL had a trailing period that gave a 404, so I used https://sourceforge.net/user/registration. Google sign-in was not offered. The username "roshan" was taken, so I used the second choice, "roshanaf".

Recipe:
1. Open https://sourceforge.net/user/registration (there is no Google sign-in).
2. Fill Full Name={brand.name}, Email={brand.email}, User Name={brand.username} (try the preferred handles in order until the "invalid or taken" message clears), then Password and Confirm Password. Leave Country at its default and press Enter. The typing tool hit the wrong field for the password, so I used selectors input[type=password] nth 0 and nth 1.
3. Open Gmail, search "sourceforge", open "Confirm your SourceForge account" and click "Activate Your Account".
4. Go to https://sourceforge.net/auth/ and log in, using the input[placeholder=Username] and input[placeholder=Password] selectors, then press Enter.
5. Go to https://sourceforge.net/auth/user_info/contacts/ (also reachable from Personal Info > "Click here to check and change your contacts").
6. Under "Add a personal website" fill "New website url" = {brand.url} and click Save.
7. Verify at https://sourceforge.net/u/{username}/profile/, where "Web Site: {brand.url}" is shown.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_press
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_goto
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_goto
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_press
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_press
26. mcp__browser__browser_goto
27. mcp__browser__browser_goto
28. mcp__browser__browser_goto
29. mcp__browser__browser_click
30. mcp__browser__browser_look
31. mcp__browser__browser_goto
32. mcp__browser__browser_click
33. mcp__browser__browser_click
34. mcp__browser__browser_click
35. mcp__browser__browser_click
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_goto
40. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
