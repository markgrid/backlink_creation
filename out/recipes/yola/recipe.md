# Recipe: yola

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T19:34:06.194Z
- Run: /root/offpage-runner/out/signup/roshan/yola-20261117-193304

## What happened / how to repeat

Yola's signup never rendered, so no account or page was created and there is no public URL. The username was not chosen and the website link is not visible.

What I tried:
1. Opened https://www.yola.com/ and clicked "I agree" on the cookie banner.
2. Clicked "Get started". It went to https://my.yola.com/ ("Dashboard"), which showed only a blue loading spinner.
3. Reloaded my.yola.com and waited and looked several times. The spinner stayed.
4. Opened https://www.yola.com/signup, which redirected to https://login.yola.com/signup. That page was blank white, then bounced back to my.yola.com and the spinner.
5. Opened https://login.yola.com/ directly. It showed the same blank page, then the same redirect back to my.yola.com and the spinner.

Every attempt ended on the endless spinner or a blank page. No Google button, email form or onboarding step ever appeared. The pattern looks like a redirect loop between login.yola.com and my.yola.com, possibly because of a session or cookie state in this browser. A fresh browser profile or a retry later may help.

Notes for the script: the homepage has no website field. The element it tried to fill was an animation div with aria-label "A coach types a short request…". The real entry point is the "Get started" button.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_look
17. mcp__browser__browser_look
18. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
