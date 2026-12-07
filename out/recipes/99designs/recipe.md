# Recipe: 99designs

- Status: done
- Public URL: https://99designs.com/profiles/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-19T03:18:51.269Z
- Run: /root/offpage-runner/out/signup/roshan/99designs-20261119-031645

## What happened / how to repeat

The profile is live at https://99designs.com/profiles/roshanaf with display name "Roshan AF". The bio on the public page contains the text "roshan.af (https://www.roshan.af/)", but it is plain text, not a clickable link. The site has no website field. The plain "roshan" display name and URL were already taken, so I used the "roshanaf" fallback. The avatar upload was saved. I did not confirm it on the public page, which showed no avatar in its text.
Recipe:
1. Open https://99designs.com/signup (the trailing "." in the script's URL gave a 404). It redirects to account.vista.com.
2. Click "Sign up with Google", pick {brand.email}, type the Google password if asked, then click Continue on the consent screen.
3. On the role selection page choose "I need something designed" and click Continue.
4. Open the avatar menu, then Profile, then Edit profile (https://99designs.com/account/profile).
5. Click the "Edit" button next to About. Fill Display name ({brand.name}, or a variant if it is taken), Biography ({brand.bio} plus "{brand.anchor} ({brand.url})") and Custom URL ({brand.handle}, then fallbacks). Click Save.
6. Click "Edit avatar", upload {brand.logo_square} (use the real local path under /root/offpage-runner/out/...) and click Save.
7. Check the public page at https://99designs.com/profiles/{handle}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_click
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_upload
28. mcp__browser__browser_upload
29. mcp__browser__browser_click
30. mcp__browser__browser_goto
31. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
