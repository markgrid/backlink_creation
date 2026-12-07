# Recipe: pratilipi

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:37:30.959Z
- Run: /root/offpage-runner/out/signup/roshan/pratilipi-20261118-203426

## What happened / how to repeat

No account or article was created. Pratilipi's main page (pratilipi.com) is a corporate landing page, so I went through Pratilipi Literature > Hindi to hindi.pratilipi.com/login. The login page offers Facebook, Google and an email field. Steps tried: 1) Clicked Google, picked r.osha.n.187323@gmail.com, and typed the Google password on the password screen. The page then returned to hindi.pratilipi.com/login still signed out. A second Google click did nothing visible. 2) The email field would not take text; the click timed out on the page (the typing call said "Element is not an <input>", then the click timed out). Enter did nothing. Every click on the login page timed out after 30s, and a fresh load of hindi.pratilipi.com still showed "साइन इन" (signed out). Pratilipi also appears to be a story/novel site with no blog or article posting that I could reach. Recipe if it works for another brand: 1) Open pratilipi.com, click Pratilipi Literature, pick a language. 2) Click साइन इन, then Google. 3) Choose {brand.email} and enter the password. 4) Go to लिखिए (Write) and publish the article with {brand.url} as the single link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_goto
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_look
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_type
19. mcp__browser__browser_press
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_type
22. mcp__browser__browser_press
23. mcp__browser__browser_type
24. mcp__browser__browser_press
25. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
