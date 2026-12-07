# Recipe: i-newswire

- Status: blocked_paid
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:22:18.031Z
- Run: /root/offpage-runner/out/signup/roshan/i-newswire-20261118-152102

## What happened / how to repeat

No profile or link was created. https://www.i-newswire.com/ and its /register path both redirect to https://www.newswire.com/ (an ACCESS Newswire brand). That is a paid press-release distribution service, with packages from $399 per release. I found no free signup and no public brand-profile feature. Steps tried: 1) Opened i-newswire.com, which redirected to newswire.com. 2) Opened /register, which redirected to /our_prices, a pricing page. 3) Clicked "Get Started", which stayed on the pricing page. 4) Clicked "Log In", which went to app.accessnewswire.com/login/newswire. That page has only an email field and Continue, with no Google button and no signup option. I stopped there because the only route to a public page is a paid release, and the rules say to stay on the free plan.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_look
8. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
