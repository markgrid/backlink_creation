# Recipe: webflow

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T19:30:04.022Z
- Run: /root/offpage-runner/out/signup/roshan/webflow-20261117-192903

## What happened / how to repeat

Webflow's signup page is blocked by a "Confirm you're not a bot – press and hold the button" check (the page title says "Access to this page has been denied"). I reloaded it twice and clicked the button by text and by coordinates. The tools can only click, not hold, so the check never cleared. Before that, the login page only offered GitHub, SSO and an email/password form, with no Google option. No account, profile or link was created. Steps tried: 1) opened https://webflow.com/login?r=%2Fsignup. 2) opened https://webflow.com/signup. 3) reloaded it. 4) clicked "Press and hold". 5) clicked at the button's coordinates.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
