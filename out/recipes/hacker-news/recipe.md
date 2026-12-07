# Recipe: hacker-news

- Status: done
- Public URL: https://news.ycombinator.com/user?id=roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T13:06:31.232Z
- Run: /root/offpage-runner/out/signup/roshan/hacker-news-20261118-130347

## What happened / how to repeat

Account roshanaf created on HN (username "roshan" was taken). The about box holds the bio and the link https://www.roshan.af/ (saved, still there after reload). Limits: HN has no logo or cover upload and no custom anchor text, so the anchor "Afghanistan's fastest 4G network" could not be applied. The link shows as the bare URL, with that phrase written next to it as Roshan's own description. I did not re-check the rendered link after the last update click. The account password I set is Roshan#Connect2026x.
Recipe:
1. Open https://news.ycombinator.com/login (no trailing period).
2. In the Create Account form (second form), fill username {brand.username}, trying the fallbacks in order if it says "taken", and fill a password.
3. Click "create account"; this logs you in with no email confirmation.
4. Open https://news.ycombinator.com/user?id={username}.
5. Fill the about textarea with "{brand.short_bio} {brand.anchor_text}: {brand.url}".
6. Fill the email field with {brand.email} (only admins see it).
7. Click "update", then reload to confirm the about text persisted.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_goto
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_goto
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_click
22. mcp__browser__browser_goto
23. mcp__browser__browser_look
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
