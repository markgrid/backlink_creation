# Recipe: f6s

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:16:00.391Z
- Run: /root/offpage-runner/out/signup/roshan/f6s-20261118-131537

## What happened / how to repeat

F6S blocked access. Every page (/signup, /signup without the trailing dot, and the home page) showed "Checking your browser. We're checking to see if you're a bot..." with a support email and a request ID. I tried 3 loads plus a re-look, and the check never finished. No account, profile or link was created. Recipe: 1. Open https://www.f6s.com/signup. 2. Wait for the browser check to clear. 3. Choose Google sign-in with {brand.email}. 4. Enter the username and the {brand.name} display name. 5. Upload the logo and cover. 6. Add the {brand.bio} text and the {brand.url} website link labelled "{brand.name}". 7. Save and open the public profile to check the link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_look
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
