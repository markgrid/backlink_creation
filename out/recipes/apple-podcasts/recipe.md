# Recipe: apple-podcasts

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T19:40:37.864Z
- Run: /root/offpage-runner/out/signup/roshan/apple-podcasts-20261118-193838

## What happened / how to repeat

No profile or website link was created. Apple Podcasts Connect only signs in with an Apple Account (email or phone plus an Apple password, or "Sign in with iPhone"). It has no Google sign-in. Entering r.osha.n.187323@gmail.com led to an Apple password prompt. The Google password only applies to the Google account, so I did not enter it there. A new Apple Account normally needs phone verification, and nothing in the task supplies a phone number. The site also expects a podcast RSS feed, so there is no way to publish a logo as a standalone item. I did not log in or create anything.

Steps tried:
1. Opened the idmsa.apple.com sign-in page for Podcasts Connect. It showed an "Email or Phone Number" field, Continue, and Sign in with iPhone (needs iOS 17).
2. Clicked into the field and typed {brand.email}. Only the first character "r" registered, because the field sits in an iframe and text-based typing failed. Pressing Enter submitted that and moved to a Password field.
3. Stopped at the Password prompt because there is no Apple password.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_type
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_press
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
