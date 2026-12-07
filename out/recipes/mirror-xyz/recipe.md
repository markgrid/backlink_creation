# Recipe: mirror-xyz

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T21:49:02.582Z
- Run: /root/offpage-runner/out/signup/roshan/mirror-xyz-20261117-214518

## What happened / how to repeat

Not finished: no Paragraph account was created and no article was published. The script stopped on paragraph.com, not mirror.xyz, so I worked from there. Nothing was posted and no link exists. Public URL: none. Username: none. Website link visible: no.

What happened:
1. Clicked "Start for free" on paragraph.com. It went to app.paragraph.com, which showed only a sidebar shell, and every click on it redirected to /login.
2. On /login I clicked "Continue with Google" four times, with fresh page loads between tries. Each time the button changed to "Signing you in…" and stayed there. No Google popup or account chooser appeared.
3. I typed r.osha.n.187323@gmail.com into the email field and pressed Enter, then clicked the arrow button. The page did not respond and no code request was sent.
4. I signed in to Gmail with the supplied password. The inbox loads, but a search for "paragraph" found no mail from Paragraph, so there was no code or link to confirm.

Recipe for another brand once the login page responds:
1. Open the signup URL and click "Start for free".
2. On /login click "Continue with Google", or type {brand.email} in the email field and submit.
3. If a code or link is emailed, open mail.google.com, open that message and finish the confirmation. Type the Google password if asked.
4. Set the name to {brand.name} and the handle to {brand.handle}, choose the free plan, and upload the logo and cover.
5. Create a new post titled "{topic}: how {brand.name} keeps Afghanistan connected". Write 300-500 words from {brand.bio}, with one link to {brand.url} using the text "roshan.af".
6. Publish it and check that the link shows on the public page.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_press
19. mcp__browser__browser_look
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_click
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_type
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_goto
29. mcp__browser__browser_look
30. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
