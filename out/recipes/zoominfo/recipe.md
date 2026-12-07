# Recipe: zoominfo

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:35:27.721Z
- Run: /root/offpage-runner/out/signup/roshan/zoominfo-20261118-143359

## What happened / how to repeat

No public profile was created on ZoomInfo. ZoomInfo has no self-serve free listing. The homepage only offers "Free trial" and "Contact sales", which is a gated paid-product trial and not a free plan.
What I tried:
1. Opened https://www.zoominfo.com/. It only shows trial and sales calls to action.
2. Clicked Log In, which opened login.zoominfo.com. The page offers username/password, SSO, Google and Office 365.
3. Clicked Google and chose r.osha.n.187323@gmail.com. Entered the Google password and pressed Enter.
4. The popup closed and ZoomInfo returned to the login page with "Authentication failed. Please try again." So Google sign-in does not create or open an account for this email.
I did not start the free trial, because it is a paid-product trial that a sales rep qualifies, and the task says to decline trials and upsells.
Public URL: none. Username: none. Website link visible: no (link_added=false).
Recipe for another brand:
1. Open the site home page.
2. Click Log In, then Google, then choose {brand.email}.
3. Type the Google password and continue.
4. The result was "Authentication failed", with no free signup path.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
