# Recipe: audioboom

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:49:40.140Z
- Run: /root/offpage-runner/out/signup/roshan/audioboom-20261118-154722

## What happened / how to repeat

Blocked by the Cloudflare "Verify you are human" check on the audioboom signup form. No account was created and nothing was published, so there is no public URL, no username and no website link.

What I tried:
1. Opened https://audioboom.com/ and clicked Sign up, which goes to /signup. The only option is an email form ("We'll email you a link to confirm"). There is no Google sign-in.
2. Typed r.osha.n.187323@gmail.com and clicked Continue. Nothing visibly happened.
3. Signed into Gmail with the provided password and searched for "audioboom". There were no results, so no confirmation mail had been sent.
4. Reloaded /signup, re-entered the email and saw the Cloudflare Turnstile checkbox. Clicking it three times each time gave "Your request was rejected". The Continue button stayed disabled (light blue) and timed out when clicked.

Recipe, if the check can be passed:
1. Go to https://audioboom.com/signup.
2. Fill the email field with {brand.email}.
3. Tick the Cloudflare checkbox.
4. Click Continue.
5. Open the confirmation link from mail.google.com.
6. Finish onboarding, then add the logo and the {brand.name} title, {brand.bio} and {brand.url} as the item description.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_look
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_type
17. mcp__browser__browser_press
18. mcp__browser__browser_click
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_look
22. mcp__browser__browser_goto
23. mcp__browser__browser_type
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_click
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
