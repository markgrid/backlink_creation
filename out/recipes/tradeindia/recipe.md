# Recipe: tradeindia

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:29:05.546Z
- Run: /root/offpage-runner/out/signup/roshan/tradeindia-20261118-142621

## What happened / how to repeat

TradeIndia needs an Indian mobile number and pin code, so I could not create the account. The listing and website link were not created.

What I tried:
1. The start URL https://www.tradeindia.com/free-listing/ returned a 404 page.
2. I clicked "Join Free", which opened https://www.tradeindia.com/join_now/verification.html. That form asks for Full Name, Email, a +91 mobile number, Company Name and Pin Code. There is no Google sign-in option.
3. I filled Full Name "Roshan", Email r.osha.n.187323@gmail.com, Company "Roshan" and Pin "1001", then clicked "Continue to Sign Up".
4. The form rejected it with "Please enter a valid 10 digit mobile number" and "Pin code not valid". The mobile field is mandatory and takes a +91 number, and the pin code has to be an Indian one. I have no Indian mobile number to receive the verification, and I did not use throwaway numbers.

Recipe for another brand:
1. Open https://www.tradeindia.com and click Join Free.
2. Fill Full Name {brand.name}, Email {brand.email}, Mobile {indian 10-digit phone}, Company {brand.name}, Pin Code {valid Indian pin}.
3. Click Continue to Sign Up and finish the mobile OTP.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_type
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_type
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_click
16. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
