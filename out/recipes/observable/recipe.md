# Recipe: observable

- Status: done
- Public URL: https://observablehq.com/@roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T20:57:25.787Z
- Run: /root/offpage-runner/out/signup/roshan/observable-20261118-205506

## What happened / how to repeat

The account and profile are set up, but I could not confirm the bio link on the public profile page. Observable has no website field and no cover slot. The link sits in the bio as plain text, so the "Roshan Afghanistan" anchor text can't be a clickable link. I only confirmed the bio and avatar saved on the settings page. The profile page I loaded after that showed the signed-in dashboard (notebooks list), not the public bio. Roshan has no notebooks. Username is roshanaf, because "roshan" was taken.

Recipe:
1. On https://observablehq.com/ click "Get started", then "Continue with Google" and pick {brand.email}.
2. Enter the Google password if asked, then click Continue on the consent screen.
3. On the "Welcome to Observable" form, set Name to {brand.name}.
4. Set Username to {username1}. If it says "not available", try {username2}, then the next one in the list, then click "Create account".
5. Open https://observablehq.com/settings (redirects to /@{username}/-/settings).
6. Upload {logo_square} with the Avatar file input.
7. Type a short bio containing "{brand.anchor} ({brand.url})" into the Bio field, then click the tick.
8. Reload the settings page to confirm the avatar and bio are saved.
Public URL: https://observablehq.com/@roshanaf

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_click
16. mcp__browser__browser_goto
17. mcp__browser__browser_look
18. mcp__browser__browser_type
19. mcp__browser__browser_upload
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_upload
22. mcp__browser__browser_goto
23. mcp__browser__browser_goto
24. mcp__browser__browser_upload
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_click
28. mcp__browser__browser_goto
29. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
