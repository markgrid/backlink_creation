# Recipe: soundcloud

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T23:41:46.067Z
- Run: /root/offpage-runner/out/signup/roshan/soundcloud-20261117-233550

## What happened / how to repeat

Not finished. No account profile, upload or website link exists. Google sign-in with r.osha.n.187323@gmail.com worked (typed the password at the prompt), and SoundCloud then opened the "Tell us more about you" dialog on https://soundcloud.com/upload. That dialog needs a display name, a required date of birth (month, day, year) and a required gender before "Continue" enables. The dialog barely responded to my input:
- My "Roshan" display name typed without error, but the field still showed "roshan".
- Clicks on the Month, Day and Year dropdowns usually timed out.
- Keyboard input only set Day to 1.
- Month, Year and Gender stayed empty.
- I never got to the username, the profile picture, or the logo upload with description. Roshan's date of birth and gender are also not in the brief, so I would have had to invent them.

Steps tried:
1. Opened https://soundcloud.com/ and clicked "Create account". The modal offered Facebook, Google, Apple and an email field.
2. Clicked "Continue with Google", chose r.osha.n.187323@gmail.com, typed the password, pressed Enter.
3. The popup closed. https://soundcloud.com/upload showed the signed-out header but opened the onboarding dialog.
4. Tried to fill display name, month, day and year by clicking and with Tab, Shift+Tab, ArrowDown and typed text. That was only partly applied, as described above.

Recipe for another brand once the dialog responds:
1. Open the signup URL and click "Create account".
2. Click "Continue with Google", pick {brand.email}, and type the password if asked.
3. In "Tell us more about you", set the display name to {brand.name}.
4. Pick a date of birth and gender, then click Continue.
5. Pick the username {brand.username}.
6. Upload the logo as the profile picture.
7. Create the one public item with a title, {brand.bio} and {brand.url} in the description.
8. Open the public profile and check that the link is visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_press
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_goto
15. mcp__browser__browser_look
16. mcp__browser__browser_goto
17. mcp__browser__browser_click
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_type
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_type
23. mcp__browser__browser_press
24. mcp__browser__browser_click
25. mcp__browser__browser_press
26. mcp__browser__browser_press
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click
29. mcp__browser__browser_press
30. mcp__browser__browser_press
31. mcp__browser__browser_press
32. mcp__browser__browser_press
33. mcp__browser__browser_type
34. mcp__browser__browser_click
35. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
