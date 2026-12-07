# Recipe: itch-io

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:58:12.389Z
- Run: /root/offpage-runner/out/signup/roshan/itch-io-20261118-205744

## What happened / how to repeat

https://itch.io/register stayed on a Cloudflare "Just a moment... Performing security verification" page. I tried: 1) the stopped URL, which had a stray trailing period and returned "We couldn't find your page"; 2) goto https://itch.io/register twice, which showed the Cloudflare check both times; 3) several looks over time, and the page never changed or showed a checkbox to click. No account, profile or link was created. Link visible: no. Public URL: none. Username: none.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_look
8. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
