# Recipe: inkitt

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:36:03.658Z
- Run: /root/offpage-runner/out/signup/roshan/inkitt-20261119-033409

## What happened / how to repeat

Inkitt's Cloudflare "Verify you are human" check never cleared, so no account or profile was made and no website link was added. 1) Opened inkitt.com and clicked SIGN UP. The modal had email, username, password, date of birth, a Cloudflare checkbox and a Google option further down. 2) A misclick landed on the Privacy link and sent me to a Cloudflare "Just a moment" page. 3) Reloading inkitt.com showed the same page. I ticked the checkbox three times, and each time the page stayed on "Performing security verification" or "Verifying you are human". Recipe if the check clears: 1. Open {site}. 2. Click SIGN UP. 3. Sign up with Google or fill {brand.email}, username "roshan", a password and a date of birth, then tick the Cloudflare box. 4. Set the profile bio to {brand.bio}, the logo, and the website link {brand.url}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_look
9. mcp__browser__browser_look
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_look
16. mcp__browser__browser_look
17. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
