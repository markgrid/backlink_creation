# Recipe: openpr

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T15:09:06.437Z
- Run: /root/offpage-runner/out/signup/roshan/openpr-20261118-150804

## What happened / how to repeat

openPR has no signup, login, Google sign-in or profile page. I did not submit a press release. 1) Opened https://www.openpr.com/ and clicked "Reject all" on the cookie banner. 2) Clicked "Submit Press Release", which opens https://www.openpr.com/news/submit.html. That page is a one-time press release form with fields for name, email, agency, phone, company name, category and so on. It states "We do not accept Gmail addresses or addresses from other convenient free e-mail provider. Press releases submitted by such addresses will be deleted." The only email available is r.osha.n.187323@gmail.com, so the form can't be used. The form also has no logo or bio field, and a profile would only exist after a release is published. No public profile URL exists and no website link is visible. Username: none. Recipe for another brand: 1. Open the site and click Reject all on the cookie banner. 2. Click Submit Press Release. 3. The form needs a non-free-provider email such as {brand.email} on the brand's own domain. 4. Then fill name {brand.name}, company {brand.name}, a category, and the title, body and link {brand.url}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
