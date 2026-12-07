# Recipe: x10hosting

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:14:56.378Z
- Run: /root/offpage-runner/out/signup/roshan/x10hosting-20261117-201355

## What happened / how to repeat

x10hosting blocks the signup by region. The link is not placed and no account or page was created. The signup page loads at https://www.x10hosting.com/signup (the script's URL had a trailing dot, which gave a 404). Steps tried, twice with the same result: 1. Opened /signup. 2. Typed {brand.email} in Email address, "roshan" in Username, and a strong password in Password. All password rules showed "Met". 3. Pressed Enter, because no Continue button was reachable. 4. The site went to /error, titled "Request Could Not Be Processed", with the text "Service unavailable in this location. x10Hosting cannot accept this request from the detected country or region." The error ID was E13A5FC5746BE7F35. This looks like a geo/IP block. A different exit IP or proxy, as in LOCAL-HANDOFF.md, might get past it. I did not try one.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_press
8. mcp__browser__browser_goto
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_press
13. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
