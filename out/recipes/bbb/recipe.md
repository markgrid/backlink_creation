# Recipe: bbb

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:00:20.955Z
- Run: /root/offpage-runner/out/signup/roshan/bbb-20261118-135903

## What happened / how to repeat

No Roshan profile or website link was created on BBB. BBB.org lists only US and Canadian businesses (the country selector offers just US and CA), and Roshan is in Kabul, Afghanistan, so it can't be added. The "Get Your Business Listed" page (https://www.bbb.org/get-listed) first asks for a search of existing profiles. I searched "Roshan" (country US) and got only unrelated US businesses, such as House Of Roshan, Roshan Solutions LLC and Roshan Motors. The page offered no add-business path for an Afghan address. I did not reach a signup or Google sign-in step, so no account, username or logo upload was done.
Steps tried:
1. Opened https://www.bbb.org/ and accepted cookies. The "Get Your Business Listed" click timed out, so I went to the get-listed URL directly.
2. Opened https://www.bbb.org/get-listed.
3. Typed {brand.name} into the "Find" field and pressed Enter.
4. Reviewed the results, then clicked Search, which went to the general directory search.
5. Tried https://www.bbb.org/get-listed/add-business, which returned "Page not found".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_goto
5. mcp__browser__browser_type
6. mcp__browser__browser_goto
7. mcp__browser__browser_goto
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_click
11. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
