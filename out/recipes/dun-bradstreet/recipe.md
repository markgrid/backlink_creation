# Recipe: dun-bradstreet

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:34:14.310Z
- Run: /root/offpage-runner/out/signup/roshan/dun-bradstreet-20261118-143317

## What happened / how to repeat

I couldn't create a Roshan listing on dnb.com, so no public URL exists and no website link was added. I did not create an account or fill in any form.

D&B has no self-serve public company profile with a website field. The only free route is a D-U-N-S Number request. That request is open only to U.S. businesses, Canadian businesses, Apple developers, FDA UFI applicants and Google developers. Roshan is based in Afghanistan, so it fits none of those. Results are also not published as a profile you control.

What I tried:
1. Opened https://www.dnb.com/en-us/ and clicked Log In. It only opened a menu of D&B products (Business Directory, myD&B and others), with no signup form.
2. Opened https://www.dnb.com/business-directory.html. A Cloudflare "Just a moment… Performing security verification" page came up and did not clear when I looked again.
3. Tried https://www.dnb.com/en-us/duns/update.html and /en-us/duns/get-a-duns-number.html. Both returned 404.
4. Clicked "D-U-N-S Number" in the top menu, which opened /en-us/smb/duns.html. The "Get Started" button there did nothing.
5. Opened https://www.dnb.com/duns-number/get-a-duns.html, which redirected to /en-us/smb/duns/get-a-duns.html ("Claim Your Free D-U-N-S Number"). That page lists the five eligibility options above.

Reusable recipe, noting that this site is not suitable for this kind of task:
1. Go to {signup_url}.
2. Look for a public profile signup that has a website field.
3. If the only route is the D-U-N-S request for U.S./Canada businesses, stop as blocked_other for any brand outside those countries.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_goto
9. mcp__browser__browser_goto
10. mcp__browser__browser_goto
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_look
14. mcp__browser__browser_goto
15. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
