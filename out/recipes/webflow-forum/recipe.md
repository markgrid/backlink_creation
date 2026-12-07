# Recipe: webflow-forum

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T16:20:15.203Z
- Run: /root/offpage-runner/out/signup/roshan/webflow-forum-20261118-161906

## What happened / how to repeat

Blocked by a bot check on the Webflow signup page. I did not create an account or a profile, and no website link was added.

What I tried:
1. Opened https://community.webflow.com/ and clicked "Sign up". It redirected to a Webflow login page (https://webflow.com/login?signInWithWebflow=true...). That page offered email login and SSO, with no Google button.
2. Clicked "Sign up" there. This went to https://webflow.com/signup, which showed "Access to this page has been denied / Confirm you're not a bot. Press and hold the button to confirm you're human."
3. Reloaded the page. The hold button rendered blank and grey.
4. Clicked the button area once. Nothing changed. My tools only support a click, not a press-and-hold, so I could not complete the check.

The forum login needs a Webflow account, so I could not get any further. A press-and-hold capable browser or a manual pass of the check is needed to continue.

Recipe once the check is passed:
1. Open {signup_url}.
2. Click Sign up.
3. Sign up with Google ({brand.email}) or the email form.
4. Confirm the email through Gmail.
5. Set the username, display name {brand.name} and bio {brand.bio}.
6. Upload {logo}.
7. Add {brand.url} with the text "{brand.name}".
8. Check the public profile page.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
