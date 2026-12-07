# Recipe: waze

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:43:12.149Z
- Run: /root/offpage-runner/out/signup/roshan/waze-20261118-144224

## What happened / how to repeat

Waze has no web signup or public brand profile with a bio or website field. I couldn't create a listing, so there is no public URL, no username, and the website link is not visible. What I tried: 1. Opened waze.com. The script had stopped because the "bio" locator matched the footer "About Us" link. The page has no profile form. 2. Clicked Login, then Sign in with Google, then chose r.osha.n.187323@gmail.com and typed the password. 3. Google sign-in succeeded, but Waze returned to the sign-in page with "Your Google account isn't connected to Waze". Waze accounts are created in the mobile app, and no web account creation was offered. 4. /signup returned a 404. Business listings go through the Waze Ads or Partners programs, which are separate from a free profile. Recipe for another brand: 1. Open {site}. 2. Click Login. 3. Click "Sign in with Google". 4. Choose {brand.email}. 5. Enter the Google password. 6. If the page says the Google account isn't connected, there is no web signup, so stop.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_look
9. mcp__browser__browser_goto
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
