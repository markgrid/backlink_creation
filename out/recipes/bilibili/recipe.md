# Recipe: bilibili

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:40:33.628Z
- Run: /root/offpage-runner/out/signup/roshan/bilibili-20261118-203800

## What happened / how to repeat

The account was created and signed in, but the article could not be published because Bilibili requires a phone number. No public URL or username exists and no website link is on any page. Roshan's website link was not added.

What happened:
1. https://passport.bilibili.com/register showed an error page ("出错啦"). I opened https://www.bilibili.com/ and clicked 登录.
2. In the login modal I clicked the Google icon, chose {brand.email} and typed the Google password. I clicked Continue on the consent screen. Bilibili created and signed in the account (the creator center shows "第1天").
3. I opened the article editor at https://member.bilibili.com/read/editor/#/web, clicked 前往 on the old-editor dialog, and landed on https://member.bilibili.com/york/read-editor. It said "转正答题后才能发布专栏", meaning the user must pass the member quiz before publishing articles.
4. I opened https://www.bilibili.com/v/newbie/entry (the quiz). It said "监测到你未绑定手机号，暂时无法答题" with a 去绑定 (bind phone) button. The only alternative is an invite code, which needs an LV5 user.
5. The creator center pages (member.bilibili.com/platform/...) only showed loading skeletons.

I did not bind a phone number: the rules say not to use phone numbers and no skip or email option was offered.

Recipe, which stops at the same gate for another brand:
1. Open https://www.bilibili.com/ and click 登录.
2. Click the Google icon, choose {brand.email}, type the Google password, then click Continue.
3. Open https://member.bilibili.com/read/editor/#/web and click 前往 to reach /york/read-editor.
4. The editor shows "转正答题后才能发布专栏". The quiz at /v/newbie/entry needs a bound phone number or an invite code.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_goto
15. mcp__browser__browser_look
16. mcp__browser__browser_look
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_look
20. mcp__browser__browser_goto
21. mcp__browser__browser_goto
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_goto
25. mcp__browser__browser_look
26. mcp__browser__browser_goto
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
