# Recipe: podia

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:40:01.257Z
- Run: /root/offpage-runner/out/signup/roshan/podia-20261119-033752

## What happened / how to repeat

Blocked at Podia's signup verification. No account or profile was created, so there is no public URL, no username, and no website link.

What I tried:
1. Opened https://www.podia.com/ and clicked Confirm on the cookie banner.
2. Clicked "Start free trial". This went to https://app.podia.com/signup, which has Name, Email and Password fields and no Google sign-in.
3. Filled Name=Roshan, Email=r.osha.n.187323@gmail.com and a password, then clicked "Create account". The page returned "Verification failed. Please refresh the page and try again."
4. Reloaded the signup page and repeated step 3, then clicked "Create account" a third time. It failed the same way each time.
5. Tried https://app.podia.com/login with the same email and clicked Continue. It showed the same "Verification failed" message.

Podia also has no free plan. The signup page offers a 14-day free trial with no credit card required, then paid plans. A permanent free profile might not be possible even if the verification passed.

Recipe, for another brand if verification passes:
1. Open https://app.podia.com/signup.
2. Fill Name={brand.name}, Email={brand.email} and a password.
3. Click "Create account".
4. Complete onboarding on the trial with no card.
5. Set the profile name, bio, logo and website link {brand.url} with the text "roshan.af".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_look
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_click
12. mcp__browser__browser_goto
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_click
18. mcp__browser__browser_look
19. mcp__browser__browser_goto
20. mcp__browser__browser_type
21. mcp__browser__browser_click
22. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
