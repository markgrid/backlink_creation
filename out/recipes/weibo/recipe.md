# Recipe: weibo

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T20:36:21.021Z
- Run: /root/offpage-runner/out/signup/roshan/weibo-20261118-203554

## What happened / how to repeat

Weibo sign-in/sign-up requires a phone number (+86 SMS code), a QR scan with the Weibo mobile app, or WeChat login. There is no Google or email signup option. Steps tried: 1) Opened https://weibo.com/newlogin?url=.../signup. 2) Clicked 登录/注册, which went to passport.weibo.com/sso/signin. 3) The page showed only QR login, SMS code login (+86 phone), account login and WeChat login. No article was published and no link was added. Recipe: open {signup url}, click login/register, and the site demands a phone number, so it is blocked.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
