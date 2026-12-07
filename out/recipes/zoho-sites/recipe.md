# Recipe: zoho-sites

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:33:38.281Z
- Run: /root/offpage-runner/out/signup/roshan/zoho-sites-20261117-203112

## What happened / how to repeat

Zoho Sites needs a mobile number to create the account, so I stopped before building the page. No account, profile or public page was created, and there is no username or public URL.

What I tried:
1. Opened https://www.zoho.com/sites/ and clicked "SIGN UP FOR FREE". That led to /sites/signup.html, which has Email, Password, a required Phone Number field and a terms checkbox.
2. Clicked "Google" and chose r.osha.n.187323@gmail.com. Google did not ask for a password. It redirected to accounts.zoho.in/accounts/oauthcallback with the page "Welcome roshan! A new Zoho account will be created…". That page has First Name, Last Name, Mobile Number, a terms checkbox and a Create Account button.
3. Filled the names and clicked Create Account with the mobile field empty. It showed "Please enter a valid mobile number". The page has no skip option and no email-only alternative.
4. I did not enter Roshan's public phone number or any other number. Zoho would probably send an SMS code to it, and I have no number I am authorised to receive that on.

Reusable recipe, up to the block:
1. Go to {site signup URL}, click "SIGN UP FOR FREE", then "Google".
2. Pick {brand.email} in the Google account chooser.
3. On the Zoho welcome page, fill First Name = {brand.name}, Last Name = {author}, tick the terms checkbox, then click "Create Account".
4. A valid Mobile Number is required here, which blocks the run.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_look
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
