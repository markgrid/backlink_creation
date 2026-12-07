# Recipe: nuget

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T04:19:26.283Z
- Run: /root/offpage-runner/out/signup/roshan/nuget-20261119-041838

## What happened / how to repeat

No NuGet account or profile was created, so there is no public URL and no website link. NuGet only offers "Sign in with Microsoft", with no Google sign-in and no email form. Microsoft would not create an account for r.osha.n.187323@gmail.com because it had already sent too many verification codes that day.

What I tried:
1. The first load of https://www.nuget.org/users/account/LogOn returned "Not Found". A reload showed the "NuGet Gallery | Sign In" page.
2. I clicked "Sign in with Microsoft" and entered r.osha.n.187323@gmail.com. Microsoft said "We couldn't find an account with that username."
3. I clicked "Create one!" on the Microsoft sign-in page. That opened signup.live.com with the gmail address pre-filled, and I clicked Next.
4. Microsoft showed "You've requested too many codes today. Please try again tomorrow." I did not retry, because the limit is time-based.

Recipe for another brand once Microsoft allows new codes:
1. Open the NuGet sign-in URL and click "Sign in with Microsoft".
2. Enter {brand.email}. If no account exists, click "Create one!" and then Next.
3. Take the emailed verification code from Gmail and set up the Microsoft account.
4. Back on NuGet, choose the username {brand.username}.
5. Open the profile, add the bio {brand.bio}, and add the link "{brand.name}" → {brand.url}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
