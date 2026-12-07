# Recipe: zhihu

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:27:34.848Z
- Run: /root/offpage-runner/out/signup/roshan/zhihu-20261118-202713

## What happened / how to repeat

Zhihu cannot be signed up for with email or Google. 1. I opened https://www.zhihu.com/signup (the script's URL had a trailing period and gave a 404). It redirected to /signin. 2. The page offers only SMS-code login (mobile number), password login (which needs an existing account), a QR scan with the Zhihu app, and "其他方式登录" (WeChat, QQ and Weibo style logins). 3. There is no Google or email signup. Registration needs a phone number. I did not try the other-login options because they would connect other social accounts, which the rules forbid. No account, profile, article or link was created. Username: none. Link visible: no.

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
