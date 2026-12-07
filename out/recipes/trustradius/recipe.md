# Recipe: trustradius

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:23:54.599Z
- Run: /root/offpage-runner/out/signup/roshan/trustradius-20261119-022249

## What happened / how to repeat

Blocked by a Cloudflare "Just a moment... Performing security verification" page on www.trustradius.com. It did not clear after about 5 loads and waits, on / and /vendors. The Google sign-in itself worked, but TrustRadius's callback landed on the Cloudflare page, so I could not confirm the account exists or reach any profile. No username was created, no public URL exists and no website link was added.

Steps tried:
1. Opened https://www.trustradius.com/ and clicked Sign up, which went to auth.trustradius.com.
2. Clicked Continue with Google and chose {brand.email}.
3. Typed the Google password and pressed Enter.
4. Clicked Continue on the Google consent screen.
5. The redirect back to trustradius.com showed the Cloudflare check.
6. Reloaded / and /vendors; both stayed on the check.

Note: the script's earlier error was a bio fill that hit a "Learn More" vendor link on the home page. TrustRadius is a software review site with no personal page where a bio can be filled in.

Recipe for replay, once the Cloudflare check clears (for example with the local proxy phase):
1. Open https://www.trustradius.com/ and click Sign up.
2. Click Continue with Google, choose {brand.email} and enter the Google password.
3. Click Continue on the consent screen.
4. Finish any onboarding, using {brand.name} as the display name and the free plan.
5. Look for a vendor or profile page where {brand.url} can be added with the anchor text "roshan.af".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_look
11. mcp__browser__browser_goto
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_look
15. mcp__browser__browser_look
16. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
