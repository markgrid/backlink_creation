# Recipe: udemy

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:37:24.572Z
- Run: /root/offpage-runner/out/signup/roshan/udemy-20261119-033652

## What happened / how to repeat

Udemy is blocked by a Cloudflare "Just a moment… Performing security verification" page. No signup form was reached, so no account, profile or link was made. Link visible: no.
Tried:
1. Looked at https://www.udemy.com/join/signup/. It showed "We can't find the page you're looking for" (a 404).
2. Opened https://www.udemy.com/join/signup-popup/ three times. Each time Cloudflare showed the verification page (Ray IDs a5cc2cac79cd4734, a5cc2cc7dba44f9b, a5cc2ce3f9183d12). I waited and re-checked, and it never passed. There was no checkbox to click.
This looks like the Cloudflare/proxy problem described in LOCAL-HANDOFF.md. It needs a proxy or a different network path.
Recipe once unblocked:
1. Open the Udemy signup page and choose Continue with Google using {brand.email}, or fill in {brand.name} and {brand.email}.
2. Confirm by email if asked.
3. Open the profile settings and enter {brand.name} as the name and {brand.bio} as the bio.
4. Put {brand.url} in the Website field and upload the logo as the photo.
5. Save, then open the public profile and check the link is visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
