# Recipe: wechat-official-accounts

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T20:38:36.487Z
- Run: /root/offpage-runner/out/signup/roshan/wechat-official-accounts-20261118-203623

## What happened / how to repeat

No account or article was created on WeChat Official Accounts, so there is no public URL, no username and no website link. Login on mp.weixin.qq.com only works by scanning a QR code with the WeChat mobile app. There is no Google sign-in. Registration for an enterprise Official Account requires an email plus mainland-China phone/SMS verification and a Chinese business licence and admin identity check through WeChat. I did not get as far as the signup form to confirm each of these requirements on screen; they are based on what I know of the site. The email, brand logo and brand text could not be used for any of them.

What I tried:
1. Opened https://mp.weixin.qq.com/. The page showed only the QR login and a 立即注册 (register) link.
2. Clicked 立即注册. The account-type page appeared (公众号 / 服务号 / 小程序).
3. Clicked 公众号. A 选择主体类型 dialog appeared with 政府 / 媒体 / 企业 / 其他组织 / 个人.
4. Selected 企业. The page then said to choose the type exactly as on the business licence.
5. Clicked 确定 several times, by text and by coordinates. The dialog did not move on to a signup form. I also reloaded the register URL directly and got the account-type page again.

Recipe, if this is retried by someone with a WeChat account and a Chinese phone: 1. Open https://mp.weixin.qq.com/ and click 立即注册. 2. Choose 公众号, then a subject type, then 确定. 3. Enter {brand.email} and a password. 4. Verify the email and the mainland phone number. 5. Complete the business licence and WeChat admin identity check. 6. Set the display name to {brand.name}. 7. Create an article that links {brand.url} with the anchor {brand.name}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_look
11. mcp__browser__browser_goto
12. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
