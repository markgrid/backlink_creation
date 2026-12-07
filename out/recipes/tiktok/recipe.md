# Recipe: tiktok

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T22:16:40.708Z
- Run: /root/offpage-runner/out/signup/roshan/tiktok-20261117-221620

## What happened / how to repeat

TikTok is not reachable from this browser's location. /signup and /login?lang=en both redirect to https://www.tiktok.com/in/about, a static India page. It says "Ensuring the privacy and security of all our users in India remains our utmost priority" and has no signup or login form. No account, profile, upload or website link was created. Link visible: no. Username: none.
Steps tried:
1. Opened the page the script left open (/in/about) and read it.
2. Went to https://www.tiktok.com/signup. It showed "Please wait..." and then landed on /in/about.
3. Went to https://www.tiktok.com/login?lang=en. It landed on /in/about again.
Recipe for another brand: this only works if TikTok signup loads from a non-India region, for example through the allowed proxy from LOCAL-HANDOFF.md. Then: 1. Open /signup. 2. Choose Continue with Google using {brand.email}. 3. Set the username to {brand.handle} and the display name to {brand.name}. 4. Upload the logo and put {brand.bio} and {brand.url} in the profile bio. 5. Check the public profile.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
