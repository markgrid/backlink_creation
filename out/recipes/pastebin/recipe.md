# Recipe: pastebin

- Status: blocked_challenge
- Public URL: https://pastebin.com/u/roshanaf
- Username: roshanaf
- Link added: false
- Saved: 2026-11-18T12:47:01.978Z
- Run: /root/offpage-runner/out/signup/roshan/pastebin-20261118-124542

## What happened / how to repeat

The account exists and I'm logged in as roshanaf, but I couldn't publish the paste. Cloudflare "Just a moment… Performing security verification" appeared every time I submitted the new-paste form. I tried 3 times and waited on the page between tries. It never cleared and showed no checkbox. https://pastebin.com/u/roshanaf shows 0 pastes, so no public page with the Roshan link exists. The website link is not visible.

Recipe:
1. Open https://pastebin.com/signup. If the account already exists, the header shows the username (roshanaf here).
2. Go to https://pastebin.com/.
3. Type the title into #postform-name: "{brand.name}: how {brand.name} keeps Afghanistan connected".
4. Type 3-4 short paragraphs from the brand facts into #postform-text. End with "visit {brand.name}: {brand.url}".
5. Click the Create New Paste button (button.btn.-big). Don't use the search button, which is also a submit button.
6. If Cloudflare appears, wait and retry. This failed here.
7. Check https://pastebin.com/u/{username} for the paste.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_look
8. mcp__browser__browser_goto
9. mcp__browser__browser_goto
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_goto
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_look
25. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
