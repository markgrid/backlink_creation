# Recipe: ask-fm

- Status: failed
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T19:41:43.046Z
- Run: /root/offpage-runner/out/signup/roshan/ask-fm-20261118-194129

## What happened / how to repeat

ask.fm does not load. I tried https://ask.fm/ and https://www.ask.fm/ in the browser, and both returned Chrome's "This site can't be reached" page with DNS_PROBE_FINISHED_NXDOMAIN. This is the same DNS failure the script hit. No account, profile or website link was created, so there is no public URL or username. Recipe if the site becomes reachable: 1. Open {signup_url}. 2. Choose Google sign-in with {brand.email}, or fill the signup form. 3. Set the username to {brand.handle} and the display name to {brand.name}. 4. Upload {logo} and add {brand.bio}. 5. Put {brand.url} with the anchor text roshan.af in the website field. 6. Open the public profile and confirm the link shows.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_goto
3. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
