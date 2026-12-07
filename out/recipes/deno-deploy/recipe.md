# Recipe: deno-deploy

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T20:34:52.146Z
- Run: /root/offpage-runner/out/signup/roshan/deno-deploy-20261117-203241

## What happened / how to repeat

I could not sign in, so no account, profile or page was created and there is no public URL or username. The link is not visible anywhere. The login page at https://console.deno.com/login has a Cloudflare "Verify you are human" checkbox. "Sign in with Google" stays disabled until it passes. I clicked the checkbox several times by coordinates and reloaded the page. Each time the checkbox stayed unchecked. When I clicked Sign in with Google anyway, the page returned to /login?error=captcha. The page also says Deno Deploy is shutting down in April 2027.
Steps tried:
1. Open https://console.deno.com/login (dash.deno.com redirects here).
2. Click the Cloudflare checkbox at about (551,481).
3. Click "Sign in with Google". It was disabled or returned error=captcha.
4. Reload the page and repeat steps 2 and 3 several times with the same result.
Recipe for another brand: open the login URL, pass the Cloudflare checkbox, click "Sign in with Google", pick {brand.email}, enter the password if asked, then do onboarding with username {brand.username}. I never got past the checkbox.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_goto
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click
13. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
