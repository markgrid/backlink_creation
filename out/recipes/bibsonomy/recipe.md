# Recipe: bibsonomy

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:25:41.491Z
- Run: /root/offpage-runner/out/signup/roshan/bibsonomy-20261118-132408

## What happened / how to repeat

No account was created on BibSonomy, so there is no public URL, no username and no website link. The Cloudflare Turnstile captcha on the register form failed twice. It showed "Verify you are human", then "Verification failed" (Error Code 600010). The Troubleshoot dialog gave no way past it. The sign-in page has no Google option; only local and OpenID logins. Steps tried: 1. Open https://www.bibsonomy.org/register. 2. Fill username {brand.handle}, password, retype password, email {brand.email}, homepage {brand.url} and realname {brand.name}. 3. Click the Cloudflare checkbox. 4. Tick the privacy/terms box. 5. Click register (never reached). Reloaded and repeated once with the same failure. If retried, the captcha needs a trusted browser or proxy session; the rest of the form fills fine.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_goto
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_type
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
