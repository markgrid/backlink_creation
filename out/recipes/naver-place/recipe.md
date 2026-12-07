# Recipe: naver-place

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:42:38.637Z
- Run: /root/offpage-runner/out/signup/roshan/naver-place-20261118-144125

## What happened / how to repeat

Naver Smartplace has no Google sign-in. It only accepts a Naver account. I did not create the listing or add the website link, so there is no public URL or username.

Steps tried:
1. Opened https://smartplace.naver.com/ and clicked 로그인 (Log in). This went to the nid.naver.com sign-in form, which takes only a Naver ID or phone number plus a password.
2. Clicked "Sign up", ticked "Agree with all terms and conditions", then clicked Confirm.
3. Entered the name "Roshan" and clicked Next. The next step asked for a date of birth as an 8-digit number.
4. I stopped there. Naver's signup uses personal identity verification (name, date of birth, mobile phone number). A company has no real date of birth, and I did not want to make one up. I did not reach the phone step, so I did not see whether it can be skipped. Naver's own terms list a mobile phone number among the items it collects at registration.

Reusable recipe, if a phone-verified Naver account becomes available:
1. Go to the signup URL and click 로그인, then Sign up.
2. Tick "Agree with all terms and conditions" and click the Confirm button.
3. Fill the name {brand.name}, the date of birth and the phone verification.
4. Log in, open Smartplace and register the business listing with the details from {brand.name}, {brand.url}, {brand.email} and {brand.bio}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
