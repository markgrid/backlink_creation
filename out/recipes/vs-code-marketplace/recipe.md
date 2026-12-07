# Recipe: vs-code-marketplace

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T02:37:28.332Z
- Run: /root/offpage-runner/out/signup/roshan/vs-code-marketplace-20261119-023521

## What happened / how to repeat

Not finished: no account, profile or website link was created. The VS Marketplace sign-in needs a Microsoft account, and Microsoft stopped sending verification codes for r.osha.n.187323@gmail.com ("You've requested too many codes today. Please try again tomorrow.").

What I tried:
1. The script's stop URL ended in a period (https://marketplace.visualstudio.com/manage.) and returned 404. I opened https://marketplace.visualstudio.com/manage instead, which redirects to the Microsoft sign-in page. That page offers only a Microsoft login or GitHub, with no Google option.
2. I typed {brand.email} on the sign-in page. It said no Microsoft account exists for that address.
3. I clicked "Create one!" and then Next. Microsoft showed "Verify your email" and asked for a code.
4. I opened https://mail.google.com and signed in with the provided Google password when asked. The inbox had several Microsoft "Verify your email address" mails (codes 507386, 387072, 952985, 821419, 987799). These came from earlier attempts, including the script's, and the newest was 987799.
5. My navigation away from the signup page lost the code-entry step. When I restarted the flow, Microsoft refused with the too-many-codes message above. I did not get to enter any code.

Even with an account, a Marketplace publisher page shows a website link only after a publisher is created and an extension is published, which needs a VSIX package. The task supplied none, so I could not have finished the profile.

Recipe for another brand:
1. Open https://marketplace.visualstudio.com/manage.
2. Type {brand.email} on the Microsoft sign-in page and press Enter.
3. If no account is found, click "Create one!" and then Next.
4. Get the 6-digit code from the Gmail message "Microsoft account team — Verify your email address" in the already signed-in Gmail tab. Type the Google password if Gmail asks.
5. Keep the signup tab open and enter the code there. Do not navigate away, and do not request more than a few codes.
6. Complete the Microsoft account details, then create a publisher with {brand.name}, then publish an extension whose description links {brand.url}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_type
5. mcp__browser__browser_press
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_goto
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_press
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_type
24. mcp__browser__browser_press
25. mcp__browser__browser_look
26. mcp__browser__browser_click
27. mcp__browser__browser_click
28. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
