# Recipe: elocal

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:59:00.123Z
- Run: /root/offpage-runner/out/signup/roshan/elocal-20261118-135831

## What happened / how to repeat

I couldn't create a listing on eLocal, so no profile or website link exists. eLocal is a paid pay-per-call lead service for US home-service businesses. It has no free public business profile, and I did not fill in any signup fields.

Steps tried:
1. Opened https://www.elocal.com/. The page offers "Get Started", "Pro Sign Up" and "Sign In". It has no Google sign-in and no profile or listing creation.
2. Clicked "Get Started", which opened /signup/step1/. That form asks for a service category and a US zip code, then goes to "Continue to Final Step" (step 2).
3. Opened the category dropdown. It only shows US home-service searches such as Appliance Repair, Dentist, Electrician, HVAC, Pest Control, Lawyer, Locksmiths, Plumbing and Roofing. There is no Telecommunications option.
4. Roshan is in Kabul, Afghanistan, so there is no valid US zip code to enter.

The signup is for buying call leads, and the site advertises setting "pricing" for the program. I judged that it would lead to a paid advertiser account, and I found no free profile path with a public page.

Recipe (not reusable here): 1. Open {brand.url}. 2. Click Get Started. 3. Pick a category. 4. Enter a US zip. This only works for US local-service brands, and only if the site offers a free tier.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
