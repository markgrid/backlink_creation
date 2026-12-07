# Recipe: appy-pie

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:43:48.204Z
- Run: /root/offpage-runner/out/signup/roshan/appy-pie-20261117-204257

## What happened / how to repeat

No public profile or page was created on Appy Pie, so there is no public URL, no username and no website link. Appy Pie is an AI mobile-app builder (agent.appypie.com). It has no public profile, page or free-subdomain site feature. Its own pages say publishing needs a paid plan: Basic for Google Play, Platinum for the App Store. The script's earlier bio-field error came from matching an unrelated blog link on the homepage.

What I did:
1. Opened https://www.appypie.com/ and clicked "Get Started for Free". That went to accounts.appypie.com/login, which offers "Sign in with Google" and "Continue with Apple".
2. Clicked "Sign in with Google", then picked r.osha.n.187323@gmail.com. Google asked for the password, so I typed it and clicked Next.
3. Landed signed in on https://agent.appypie.com/ ("What should we build today?"). The account menu shows only "Upgrade your plan", Help and app lists, with no profile, username or bio fields.

Reusable recipe, which will end at the same dead end for another brand:
1. Open https://www.appypie.com/ and click "Get Started for Free".
2. Click "Sign in with Google", choose {brand.email}, type the Google password if asked, and click Next.
3. The signed-in page is the AI app builder. There is no public profile page to put {brand.url} on without a paid plan.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
