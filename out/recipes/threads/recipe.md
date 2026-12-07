# Recipe: threads

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T22:28:04.180Z
- Run: /root/offpage-runner/out/signup/roshan/threads-20261117-222703

## What happened / how to repeat

Threads has no Google sign-in and no email signup. 1) Opened https://www.threads.com/, which showed "Log in or sign up for Threads" with only "Continue with Instagram" and "Log in with username instead". 2) Clicked Continue with Instagram, which gave HTTP 429 on instagram.com. 3) Retried instagram.com/accounts/login, which gave 429 again. 4) Opened instagram.com/accounts/emailsignup. It loaded a form asking for email, password, birthday, name and username. I stopped there. Threads needs an Instagram account, and making one means creating a separate Instagram signup with a new password and a made-up birthday. That is outside this task, and the rules say not to connect other social accounts. No Threads account, profile or website link was created. Public URL: none. Username: none. Link visible: no.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
