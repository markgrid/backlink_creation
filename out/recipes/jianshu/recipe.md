# Recipe: jianshu

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:27:11.728Z
- Run: /root/offpage-runner/out/signup/roshan/jianshu-20261118-202615

## What happened / how to repeat

Jianshu signup (https://www.jianshu.com/sign_up) only offers nickname + mobile phone number + password, or WeChat/QQ social signup. There is no Google or email option and no phone skip. No account was created and no article was published, so there is no public URL, no username, and no website link on a page.

What I tried:
1. The stopped URL had a trailing dot and returned a 404. I reopened https://www.jianshu.com/sign_up, which loaded normally.
2. The form showed fields for nickname, phone number and password, plus WeChat and QQ icons. I did not fill any of them.
3. Typing the email into the form's input timed out, because the form has no email field.

Recipe for another brand: 1. Open the signup URL. 2. Check whether an email or Google option exists. 3. If only phone, WeChat or QQ is offered, stop with blocked_phone.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
