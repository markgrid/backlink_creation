# Recipe: lemmy

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T01:11:28.892Z
- Run: /root/offpage-runner/out/signup/roshan/lemmy-20261118-010900

## What happened / how to repeat

No account or profile was created, so there is no public URL and no website link. Two things blocked it: an unreadable captcha and a manual admin-approval gate.

join-lemmy.org is only a directory of Lemmy servers, with no signup of its own. I tried two servers:
- thelemmy.club/signup is application-only. It wants a written answer, an email link, and admin approval within about 48 hours. I did not submit that form.
- lemmy.world/signup also needs an application and admin approval, plus an image captcha.

On lemmy.world I filled username "roshan", the Gmail address, a password, and an answer starting "I agree to the TOS". My first read of the captcha ("2TYk") returned captcha_incorrect. The refreshed captcha was a noisy, distorted image I could not read reliably. I did not try again. Even a correct captcha would only submit an application that waits for admin approval.

Recipe for another brand:
1. Open {signup_url} (join-lemmy.org) and click a "Join <server>" link, or go to https://lemmy.world/signup.
2. Fill Username {brand.handle}, Email {brand.email}, Password and Verify Password.
3. In the Answer box write "I agree to the TOS. I manage the official {brand.name} profile."
4. Read the captcha image, type it into the Enter Code field, and click Sign Up.
5. After admin approval, log in and open the user settings. Set the display name to {brand.name}, the bio to {brand.bio} with a [{brand.name}]({brand.url}) link, and upload the avatar and banner.
Steps 1-4 were tried. Step 4 failed on the captcha, and step 5 was never reached.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_press
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_click
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click
19. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
