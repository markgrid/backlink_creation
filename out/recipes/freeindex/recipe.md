# Recipe: freeindex

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:23:15.421Z
- Run: /root/offpage-runner/out/signup/roshan/freeindex-20261118-142247

## What happened / how to repeat

FreeIndex blocks registration from outside the UK. I opened https://www.freeindex.co.uk/register.htm, which redirected to /signup.htm. The page said: "It appears as though you are not currently located in the UK. You are therefore not allowed to register on the site." It showed no form, and no Google sign-in. No account or listing was created, so there is no public URL, username or website link. Steps tried: 1. Opened the signup URL (the script's version had a trailing period and gave a 404; I removed it). 2. Read the redirected signup page. Retrying won't help because the block is based on location.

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
