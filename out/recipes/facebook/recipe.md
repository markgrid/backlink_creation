# Recipe: facebook

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T22:12:19.738Z
- Run: /root/offpage-runner/out/signup/roshan/facebook-20261117-221156

## What happened / how to repeat

No profile or link was created. Facebook has no Google sign-in. The login page said "The login information you entered is incorrect" after the Google password was tried, and no Facebook account exists for r.osha.n.187323@gmail.com. The signup page (https://www.facebook.com/r.php, "Get started on Facebook with a Meta account") asks for a personal first and last name, a date of birth, a gender, an email or mobile number and a password. A brand Page can only be made from a personal account. I would have had to invent a person's identity and birth date, which the brief doesn't supply, so I stopped. Steps tried: 1. Opened the login page (the script had already done this) and saw the incorrect-login error. 2. Opened {signup_url} and found the personal-identity form. Public URL: none. Username: none. Website link visible: no. To continue, someone would need to supply real personal details for a Facebook account, or Facebook credentials for an existing one. After that the recipe would be: log in, create a Page named {brand.name} in the {brand.category} category, add {brand.bio}, upload the logo and cover, and add {brand.url} as the website.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
