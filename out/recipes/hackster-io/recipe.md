# Recipe: hackster-io

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T04:03:36.992Z
- Run: /root/offpage-runner/out/signup/roshan/hackster-io-20261119-040310

## What happened / how to repeat

Hackster.io is blocking this IP at the Cloudflare level, so I could not create the account or profile. No public URL, no username, and the website link is not set (link_added false).

What I tried:
1. Opened https://www.hackster.io/users/sign_up. The script's earlier page had a trailing period in the URL and showed a "Bummer, we couldn't find that page" 404 (the script's fill error came from that page).
2. Reloaded the corrected URL twice. Both times Cloudflare showed "Attention Required! Sorry, you have been blocked. You are unable to access hackster.io" (Ray ID a5cc53305c3acc07, then a5cc533a88b5cc07).
3. Opened https://www.hackster.io/. It showed the same Cloudflare block (Ray ID a5cc53460847cc07).
There was no captcha or challenge to complete, only a hard block page. This needs a different IP or proxy (see LOCAL-HANDOFF.md).

Recipe to replay once access works:
1. Go to the signup URL, https://www.hackster.io/users/sign_up, with no trailing period.
2. Choose Google sign-in, or fill email {brand.email} and the display name {brand.name}.
3. Confirm by email if the site asks.
4. Set username {brand.username}, trying the fallbacks in order.
5. Choose the free plan.
6. Upload {brand.logo} as the avatar.
7. Fill the profile bio with {brand.bio}.
8. Put {brand.url} in the website field, with the text {brand.name}.
9. Save, then open the public profile and check the link is visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
