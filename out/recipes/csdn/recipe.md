# Recipe: csdn

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T20:26:13.208Z
- Run: /root/offpage-runner/out/signup/roshan/csdn-20261118-202324

## What happened / how to repeat

No article was published and no profile exists, so there is no public URL, no username and no website link. A slider puzzle on csdn.net blocked me, and my tools can only click, not drag.

What I tried:
1. On https://passport.csdn.net/login?code=applets I clicked the Google icon under "其他登录方式".
2. I picked r.osha.n.187323@gmail.com, typed the Google password and clicked Continue on the "Sign in to csdn.net" consent screen. CSDN then showed "登录成功，正在转接中" (login successful, redirecting).
3. I opened https://editor.csdn.net/md/ to write the article. It came up blank and then went back to the login page, so the session did not carry over.
4. I opened https://www.csdn.net/. It showed a security verification page, "请进行安全验证", with a slider puzzle ("Please complete puzzle") that needs a drag.
5. I clicked the puzzle piece location once, which did nothing, and I reloaded the editor twice. Each time it sent me back to the login page.

Recipe for a replay with a browser that can drag the slider:
1. Open the CSDN login page, click the Google icon under other login methods, and choose {brand.email}.
2. Enter the Google password if asked, then click Continue.
3. Solve the slider puzzle on csdn.net if it appears.
4. Open https://editor.csdn.net/md/. Enter the title "{topic}: how {brand.name} keeps Afghanistan connected" and a 300-500 word body that has one link, [{brand.name}]({brand.url}).
5. Publish the post, then open the public post URL and check the link shows.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_goto
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_look
18. mcp__browser__browser_click
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_goto
22. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
