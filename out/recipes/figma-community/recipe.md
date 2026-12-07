# Recipe: figma-community

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T12:39:57.611Z
- Run: /root/offpage-runner/out/signup/roshan/figma-community-20261118-123807

## What happened / how to repeat

No Figma account or profile was created, and there is no public URL, username or website link. Figma's captcha never finished loading after Google sign-in, so I never got into an account. Tries:
1. The starting URL had a trailing period, which returned "Not Found". I opened https://www.figma.com/signup, which loaded.
2. Clicked "Continue with Google" and picked r.osha.n.187323@gmail.com. Typed the password at Google's prompt, then clicked Continue on the consent screen.
3. Figma redirected to /finish_google_sso. The page then showed "Captcha is loading..." and later "Verifying browser..." with a spinner, and it never completed.
4. Opened /community: it still showed Log in / Sign up, so I was not signed in.
5. Repeated the Google sign-in twice from /login, choosing the account at Google's chooser. Both times the page stopped at /finish_google_sso, and /files redirected back to /login.
The email form was not tried. Recipe if retried:
1. Open {signup_url}.
2. Click Continue with Google and choose {brand.email}.
3. Enter the Google password if asked, then click Continue.
4. Wait for Figma's captcha check to finish.
5. Finish onboarding on the free plan, using username {brand.username}.
6. Set the profile picture, bio and website link {brand.url} with the anchor text {brand.domain}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_look
20. mcp__browser__browser_look
21. mcp__browser__browser_goto
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_goto
25. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
