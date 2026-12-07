# Recipe: dailymotion

- Status: done
- Public URL: https://www.dailymotion.com/user/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-17T23:35:48.435Z
- Run: /root/offpage-runner/out/signup/roshan/dailymotion-20261117-233444

## What happened / how to repeat

The account and video already existed when I started, so I did not repeat any steps. I did not upload a profile picture or cover image, and the profile page showed no sign of either. The video page showed the website link as plain text, not a clickable anchor. Profile https://www.dailymotion.com/user/roshanaf shows display name Roshan, handle @roshanaf, and a bio with https://www.roshan.af/. The public video https://www.dailymotion.com/video/xbxg42q is titled "Roshan — Keeping Afghanistan Connected". Its description is "Roshan is Afghanistan's leading total communications provider, with 4G coverage across all 34 provinces. Official website: https://www.roshan.af/". It is in the Tech category. Recipe: 1) Go to https://www.dailymotion.com/signup and sign in with Google as {brand.email}. 2) Pick the handle {brand.username}, with display name {brand.name}. 3) Put {brand.bio} and {brand.url} in the profile bio. 4) Upload a video titled "{brand.name} — Keeping Afghanistan Connected" with a description of {brand.bio} followed by "Official website: {brand.url}". 5) Check the video page's "Show more" to confirm the link is visible. Note: /user/signup returns 404, and /signup renders blank before redirecting to /in. Click the avatar at the bottom of the left sidebar to reach the profile.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
