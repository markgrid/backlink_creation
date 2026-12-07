# Recipe: douban

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T20:28:08.100Z
- Run: /root/offpage-runner/out/signup/roshan/douban-20261118-202737

## What happened / how to repeat

Douban cannot be signed up with email or Google. No account or article was created, so there is no public URL, no username, and the website link is not visible.
What I tried:
1. The register URL left by the script ended in a stray ".", which gave a 404. I reopened https://accounts.douban.com/passport/register without it.
2. The page was blank at first. On reload it showed only "set password" and "set nickname" fields. I filled them and clicked 确定. It returned "注册流程异常，请重新开始" (the registration flow is invalid, start again). This form comes after a phone SMS step.
3. I opened https://accounts.douban.com/passport/login. It offers only SMS-code login/registration with a +86 phone number, or third-party login through WeChat or Weibo. There is no email or Google option.
The brief says not to connect other social accounts or use throwaway SMS numbers, so I stopped. Reuse note: for douban, check the signup page first for an email option. If it shows only a phone or SMS code, stop with blocked_phone.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_goto
8. mcp__browser__browser_goto
9. mcp__browser__browser_look
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
