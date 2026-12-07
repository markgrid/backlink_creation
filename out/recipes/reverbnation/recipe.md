# Recipe: reverbnation

- Status: done
- Public URL: https://www.reverbnation.com/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T16:00:37.281Z
- Run: /root/offpage-runner/out/signup/roshan/reverbnation-20261118-155655

## What happened / how to repeat

Public profile https://www.reverbnation.com/roshanaf is live and the username is roshanaf. "roshan" was already taken by another artist. The website link is visible in two places. The bio text on the public page contains https://www.roshan.af/. The profile's External Links "Website" button also exists, and clicking it opened https://www.roshan.af/. The "Roshan" anchor text could not be set because the button is labelled "Website". The account, logo and cover were already in place before this run. I did not do the separate public-item upload from the goal, because ReverbNation has no such item type. The profile bio and cover image serve as the item. I did not check that the bio's Kabul/1001 location came from the earlier script. The free plan was used throughout.

Recipe:
1. Open https://www.reverbnation.com/signup. If already signed in, it redirects to /dashboard, so continue from there.
2. Click Public Profile, then click "Add one..." under Bio. A modal "Edit Artist Information" opens.
3. Upload {brand.logo_square} to the Profile Picture file input.
4. Type "{brand.short_bio} Website: {brand.url}" into the trix-editor.
5. The modal's Save button is below the visible area. Click inside the editor, press Tab, then press Enter to save. Reload to confirm the bio saved.
6. Click "Add one..." under Cover Image and upload {brand.cover_banner}. It saves automatically.
7. Type {brand.handle} into the Handle field and press Enter. Try the handles in order until one is accepted.
8. Open the External Links "Website" button and confirm it points to {brand.url}. If it is empty, use the pencil icon to add {brand.url}.
9. Open https://www.reverbnation.com/{handle} to confirm the bio and link are visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_upload
10. mcp__browser__browser_upload
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_press
14. mcp__browser__browser_click
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_click
19. mcp__browser__browser_upload
20. mcp__browser__browser_type
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_press
24. mcp__browser__browser_press
25. mcp__browser__browser_goto
26. mcp__browser__browser_click
27. mcp__browser__browser_upload
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_type
31. mcp__browser__browser_press
32. mcp__browser__browser_goto
33. mcp__browser__browser_click
34. mcp__browser__browser_look
35. mcp__browser__browser_type
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_goto
38. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
