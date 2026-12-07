# Recipe: clickpress

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:14:23.167Z
- Run: /root/offpage-runner/out/signup/roshan/clickpress-20261118-151319

## What happened / how to repeat

I couldn't create the account, so there is no profile, no public URL and no website link. Registration is stuck on a security check that I can't see or answer.

1. https://www.clickpress.com/ only shows "New site is coming soon". Its "here" link goes to the archive at https://archive.clickpress.com/releases/.
2. From the archive I clicked Register (https://archive.clickpress.com/register). The form has only Email and Username fields and a newsletter checkbox.
3. I filled Email with r.osha.n.187323@gmail.com and Username with "roshan", then clicked "Register »". I did this on two separate loads of the page.
4. Each time the page returned "Please complete the security question". No question or captcha widget appears in the page text, and the tool gave me no screenshot, so I could not see or answer it. Pressing Enter and clicking Register again changed nothing.
5. I did not try the other usernames, because the username was never the problem.
6. I toggled the newsletter checkbox off once by mistake while looking for the security field. It was not turned back on.

The archive has no Google sign-in. I never reached email confirmation, onboarding or any profile fields, so the logo and the "Roshan 4G network" link were never added.

Reusable recipe, for a site like this:
1. Open {brand.url_signup}. If it only shows a coming-soon page, follow the "archive" link.
2. Click Register.
3. Fill Email with {brand.email} and Username with {brand.username}.
4. Click "Register »".
5. Answer the security question if one is shown. This is the step that blocked me.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_goto
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_click
16. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
