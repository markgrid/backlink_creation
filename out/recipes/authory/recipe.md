# Recipe: authory

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T22:07:33.309Z
- Run: /root/offpage-runner/out/signup/roshan/authory-20261117-220411

## What happened / how to repeat

Account not created. Authory's signup page has a Cloudflare "Verify you are human" widget that I could not pass. Steps tried: 1) Opened https://authory.com/signup, which redirected to /signup/account. 2) Clicked "Continue with Google", picked r.osha.n.187323@gmail.com, typed the password and clicked Continue on the consent screen. The popup closed and the signup page showed "Please solve Cloudflare captcha". 3) Clicked the captcha checkbox twice. Each time the widget showed "Verification failed / Troubleshoot". 4) Reloaded and repeated the Google flow, with the same result. 5) Clicked "Continue with Email". The form (Email, Password, First name, Last name, Create account) appeared, but every attempt to type into the fields timed out, so the fields stayed empty and I did not submit. No profile, username or website link exists.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_look
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click
22. mcp__browser__browser_type
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
