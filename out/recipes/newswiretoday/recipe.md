# Recipe: newswiretoday

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:39:52.274Z
- Run: /root/offpage-runner/out/signup/roshan/newswiretoday-20261118-153847

## What happened / how to repeat

I did not create an account, so there is no public profile URL, no username, and no website link. The signup form at https://www.newswiretoday.com/editor.php?action=new makes you confirm "You have a CORPORATE email and a business related website (no free email service or blog site)". It also says contact details must match the email, website and postal address. The only mailbox I can read is the client's Gmail (r.osha.n.187323@gmail.com), which is a free email service. Ticking that box, which the script had already done, would be a false statement to the site. The site also says commercial-looking articles and SEO registrations are deleted unless they use company contact info that matches the email. I can't receive mail at the @roshan.af address, so the validation email couldn't be completed either.

Steps tried:
1. Opened the home page.
2. Clicked "Sign Up Free!", which opened the registration form.
3. Found that the form needs a corporate email and an organization address, plus an emailed authorization key.
4. Stopped before submitting anything.

To continue, someone needs to provide access to a Roshan corporate mailbox, such as media.relations@roshan.af. The registration could then be completed with the brand name, description, category, address and website.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
