# Recipe: bitchute

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T16:11:04.952Z
- Run: /root/offpage-runner/out/signup/roshan/bitchute-20261118-160852

## What happened / how to repeat

Signup on BitChute did not complete. The Cloudflare "Verify you are human" checkbox in the signup modal never ticked. I clicked it three times, by coordinates and by text, and it stayed unticked, so "I Agree - Create account" stayed disabled. No account was created, so there is no public URL, no username and no website link. The site has no Google sign-in; it only offers a form.
Steps tried:
1. Open {signup url}, then click "Sign up" in the header to open the registration modal.
2. Fill Username ({brand.username}), Email ({brand.email}), Password and Confirm password.
3. Tick "Yes, I do." for the policies.
4. Click the Cloudflare Turnstile checkbox, which did not tick.
5. "I Agree - Create account" stayed greyed out and could not be clicked.
I did not continue to the upload step because it needs an account.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
