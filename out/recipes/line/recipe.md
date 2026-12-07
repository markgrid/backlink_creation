# Recipe: line

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T01:15:03.052Z
- Run: /root/offpage-runner/out/signup/roshan/line-20261118-011426

## What happened / how to repeat

No profile was created. The LINE business login page never rendered a form. 1) www.line.me/en/ is only a marketing page with no signup. 2) Opened https://entry.line.biz/start/en/, which redirected to account.line.biz/login. The page showed only the language links, the LINE Business ID heading and the footer, with no login or signup form. 3) Reloaded with ?layout=default, which showed the same page plus a "Failed to read the file. Please reload your browser" message. 4) Reached the same page again through the linebiz.com "Create a LINE Official Account for free" link, with the same result. The OAuth redirect has scope=phone, so LINE Official Accounts probably need a phone-verified LINE account, which would also be a block. I did not confirm that, because no form appeared. No username was set, and no website link was added.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
