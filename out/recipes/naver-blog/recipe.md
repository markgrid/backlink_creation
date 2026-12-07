# Recipe: naver-blog

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:09:45.062Z
- Run: /root/offpage-runner/out/signup/roshan/naver-blog-20261118-200844

## What happened / how to repeat

Naver signup cannot be finished with email and a company name. The page needs a real personal name, a birthdate and then a mobile-phone verification. There is no Google sign-in and no email-only route. I did not make up a birthdate or a phone number, so no account, profile, article or link was created. Steps tried: 1. The URL the script left, https://nid.naver.com/user2/V2Join. (with a trailing period), gave a 404. 2. I opened https://nid.naver.com/user2/V2Join, which redirected to /account/signup/term. 3. I clicked 'agree to all' (전체 동의하기) and then Next. 4. The name step took '{brand.name}'. 5. The next step asked for an 8-digit birthdate (생년월일), and phone verification follows after that, so I stopped there. No public URL, no username. The website link is not visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
