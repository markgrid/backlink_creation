# Recipe: newsbreak

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T21:59:12.087Z
- Run: /root/offpage-runner/out/signup/roshan/newsbreak-20261117-215804

## What happened / how to repeat

No article was published. NewsBreak has no way to publish without a contributor account, and new contributor sign-ups are closed. The script's bio-field failure came from the regular newsbreak.com home page, which has no profile or article form.
Steps tried:
1. Opened https://www.newsbreak.com/. The only account was an auto-created "Guest" profile (/u/guest-0S4ghacV) with a Sign out link and no way to post. The Sign out click timed out.
2. Opened https://creators.newsbreak.com/. This is the Contributor program page, with "Log In" and "Apply Now".
3. Clicked Log In (/creator-login). It showed an email/password login and a "No account? Register your writing account" link. There was no Google sign-in. I did not log in because no Roshan contributor account exists.
4. Clicked "Register your writing account". It opened a HubSpot form (share.hsforms.com) that said: "Thank you for your interest. We have temporarily paused accepting new contributor applications".
Result: no account, profile, article or website link was created, and there is no public URL or username. Recipe for another brand: 1. Go to creators.newsbreak.com. 2. Click Log In, then "Register your writing account". 3. If the form is open, fill {brand.email} and {brand.name}. 4. Create the article with {brand.url} as the single link. Step 3 is untested because registration is closed.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_goto
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_click
8. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
