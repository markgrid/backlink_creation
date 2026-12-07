# Recipe: opentable

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:44:23.405Z
- Run: /root/offpage-runner/out/signup/roshan/opentable-20261118-144256

## What happened / how to repeat

No public profile or website link was created. The given signup URL (https://www.opentable.com/restaurant-solutions) leads to "Get started" at /restaurant-solutions/get-started/. That page is only a sales/demo contact form. Its fields are name, email, phone, job title, restaurant name, number of locations and reason for contacting. The reason options are all restaurant-related. It creates no account, no public listing, and has no website, bio or logo fields. Roshan is a telecom company, so submitting it would mean entering false restaurant details. I did not submit it. Google sign-in isn't offered on this path, and a real OpenTable listing is only created after a restaurant is onboarded by sales. Steps tried: 1) Opened the URL (the first attempt had a trailing period and returned a 404; the correct URL loaded). 2) Clicked "Get started". 3) Read the lead form and stopped. Username: none. Link visible: no.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
