# Recipe: codeberg-pages

- Status: blocked_other
- Public URL: https://roshanafghanistan.codeberg.page/
- Username: roshanafghanistan
- Link added: true
- Saved: 2026-11-17T20:40:14.831Z
- Run: /root/offpage-runner/out/signup/roshan/codeberg-pages-20261117-203453

## What happened / how to repeat

The Codeberg account exists, but the public page is not serving, so I could not confirm the website link is visible there. Username: roshanafghanistan (already logged in). Repo https://codeberg.org/roshanafghanistan/pages holds index.html with an h1 and one link <a href="https://www.roshan.af/">Roshan</a>. The link is visible in the raw file: https://codeberg.org/roshanafghanistan/pages/raw/branch/main/index.html. I did not add the logo, 2-4 paragraphs or cover image, and I did not edit the profile. The editor showed richer text than the raw file did. The target public URL is https://roshanafghanistan.codeberg.page/.

What happened:
1. The signup URL redirected to the dashboard because the account was already logged in.
2. https://roshanafghanistan.codeberg.page/ returned 400: "new users/orgs are not allowed to use the old pages server… use git-pages".
3. I added a git-pages webhook (Site URL https://roshanafghanistan.codeberg.page/, deploy server codeberg.page). It shows green on the webhook list.
4. I created a `pages` branch from main and pushed two commits to it. The second was a whitespace/comment edit made to trigger a deploy.
5. The root URL still returns 400. https://roshanafghanistan.codeberg.page/index.html?x=1 loaded a blank page.

Recipe for another brand:
1. Log in at https://codeberg.org/user/sign_up.
2. Create the repo {brand.username}/pages with an index.html containing the title, paragraphs and <a href="{brand.url}">{brand.name}</a>.
3. Open Settings > Webhooks > Add webhook > git-pages. Set Site URL to https://{username}.codeberg.page/, leave the password empty, and click Add webhook.
4. Create the `pages` branch with the content, then push a new commit to it.
5. Open https://{username}.codeberg.page/.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_look
14. mcp__browser__browser_goto
15. mcp__browser__browser_goto
16. mcp__browser__browser_goto
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_type
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_press
23. mcp__browser__browser_press
24. mcp__browser__browser_click
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_click
28. mcp__browser__browser_goto
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_goto
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_press
34. mcp__browser__browser_press
35. mcp__browser__browser_click
36. mcp__browser__browser_goto
37. mcp__browser__browser_goto
38. mcp__browser__browser_goto
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_press
41. mcp__browser__browser_type
42. mcp__browser__browser_click
43. mcp__browser__browser_click
44. mcp__browser__browser_goto
45. mcp__browser__browser_goto
46. mcp__browser__browser_click
47. mcp__browser__browser_goto
48. mcp__browser__browser_goto
49. mcp__browser__browser_goto
50. mcp__browser__browser_finish
51. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
