# Recipe: yelp

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:56:34.462Z
- Run: /root/offpage-runner/out/signup/roshan/yelp-20261118-135507

## What happened / how to repeat

No Yelp account or listing was created, so there is no public URL, no username, and no website link. The claim flow stops at the business phone step, which only accepts supported country codes.

What I tried:
1. The script's URL had a trailing period (https://biz.yelp.com/signup.) and returned a 404. The clean https://biz.yelp.com/signup first showed "Verifying the device...", then "You have been blocked" (bot check, ID e2f85c9d-51f7-53cf-7742-9eb32293f1f5).
2. https://biz.yelp.com/ redirected to business.yelp.com, which loaded fine. I clicked "Verify my free listing", which opened biz.yelp.com/claim.
3. I typed {brand.name} into "Your business name" and clicked "Add business with this name".
4. At "Now, let's add your business email" I typed {brand.email} and clicked Continue.
5. At "Add your business phone number" I typed the local part of {brand.phone} (799971333) and clicked Continue. The page said "Sorry, the phone number you provided is not supported." The country-code dropdown shows only about 45 codes (+54, +61, +1, +91 and so on) and I did not see +93 for Afghanistan.
6. I found no skip option on that page.

I did not use a different country's number. That would put a false phone number on the listing, and the task says not to invent facts. The new listing was also defaulting to Mumbai, MH 400017, not Kabul. A person could retry from a different network and try the claim flow with a supported business phone.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_type
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_look
14. mcp__browser__browser_type
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
