# Recipe: baidu-tieba

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:28:30.815Z
- Run: /root/offpage-runner/out/signup/roshan/baidu-tieba-20261118-202810

## What happened / how to repeat

Baidu signup needs a mainland-style phone number and an SMS verification code. There is no Google sign-in and no email option. 1. The script left the browser on https://passport.baidu.com/error.html, a 404 page. 2. I reopened https://passport.baidu.com/v2/?reg. It loaded the form "注册百度账号" with these fields: username, phone number, password, captcha, and a user agreement checkbox. 3. Nothing else is offered, so I could not create the account, profile or article. No public URL, no username, and the website link is not visible. Recipe for another brand: 1. Open https://passport.baidu.com/v2/?reg. 2. Look for an email or Google option. If only phone and SMS are offered, stop with blocked_phone.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
