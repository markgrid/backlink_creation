# Recipe: hashnode

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T20:48:22.849Z
- Run: /root/offpage-runner/out/signup/roshan/hashnode-20261117-204712

## What happened / how to repeat

Blocked at the Hashnode login. No account, profile, article or link was made. Steps tried: 1) Opened https://hashnode.com/onboard. It showed the Step 1 form (photo, Name, Email, Username, Location, Tagline), but the session was not signed in. The Email field was empty and locked, and a username check returned "Authentication required". 2) Typed Name "Roshan", Location and Tagline. The username "roshan" was reported unavailable. The photo upload failed at first because the /app/... path does not exist. The file does exist at /root/offpage-runner/out/signup/roshan/hashnode-20261117-204712/. 3) Opened https://hashnode.com/login, and also clicked the sidebar sign-in icon. Each time the page showed the "Vercel Security Checkpoint" with "We're verifying your browser", then "Failed to verify your browser, Code 11". I tried this about 5 times, and the check never passed, so I could not reach Continue with Google. Needs a different network or proxy (see LOCAL-HANDOFF.md) or a browser that passes the Vercel check. Recipe once the login page loads: 1) Go to {signup_url} and click Continue with Google using {brand.email}. 2) On /onboard fill Name {brand.name}, Username (try the handles in order), Location, Tagline {brand.short_bio}, and upload the logo. 3) Click Next and finish step 2. 4) Create a new post with the title "{topic}: how {brand.name} keeps Afghanistan connected". Write the article body with one link [{brand.name}]({brand.url}), then publish. 5) Open the public post and confirm the link is visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_upload
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_upload
10. mcp__browser__browser_look
11. mcp__browser__browser_type
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_goto
15. mcp__browser__browser_goto
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_goto
18. mcp__browser__browser_look
19. mcp__browser__browser_look
20. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
