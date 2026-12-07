# Recipe: free-press-release-com

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:30:00.944Z
- Run: /root/offpage-runner/out/signup/roshan/free-press-release-com-20261118-152219

## What happened / how to repeat

The site never loaded, so no account or profile was created and there is no public URL, username or website link. 1) The script's goto to https://www.free-press-release.com/ timed out after 90s. 2) I retried the same URL and got ERR_CONNECTION_TIMED_OUT ("This site can't be reached... took too long to respond"). 3) I tried https://free-press-release.com/ without www and it timed out after 90s too. The failure looks like a network or site-side block, not a page I could work through. Recipe for a retry once the site is reachable: 1. goto {signup_url}. 2. Sign in with Google as {brand.email}, or register with {brand.email} and the display name {brand.name}. 3. Confirm by email if asked. 4. Pick a username from the list. 5. Choose the free plan. 6. Upload the logo and the cover. 7. Fill {brand.bio} and {brand.url} with the anchor {brand.name}. 8. Save and check the public profile.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
