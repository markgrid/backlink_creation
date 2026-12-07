# Recipe: gitlab-pages

- Status: blocked_phone
- Public URL: https://gitlab.com/r.osha.n.187323/roshan
- Username: r.osha.n.187323
- Link added: false
- Saved: 2026-11-17T20:01:37.094Z
- Run: /root/offpage-runner/out/signup/roshan/gitlab-pages-20261117-195819

## What happened / how to repeat

The GitLab account already existed (signed in as r.osha.n.187323, username "r.osha.n.187323"). I created a project and committed the Roshan page, but the Pages site is not live. GitLab's identity verification blocks pipelines, and Pages only deploys from a pipeline. The verification page offers only phone SMS or a credit card, with no skip. Both are off-limits, so I stopped there.

Project: https://gitlab.com/r.osha.n.187323/roshan (project visibility was not checked). The Pages URL, https://r.osha.n.187323.gitlab.io/roshan/, will only work after verification and a pipeline run. The page source is public/index.html on the master branch. It contains one link, "Roshan Afghanistan", pointing to https://www.roshan.af/. The link is not visible on any live public page yet. I did not upload the logo or cover image.

Recipe:
1. Open https://gitlab.com/users/sign_up. If already signed in, you land on the GitLab home page.
2. Open https://gitlab.com/projects/new#create_from_template, click "Use template" next to Pages/Plain HTML.
3. Project name {brand.slug}. Namespace: pick the user namespace from the dropdown (click the screenshot coordinates if the text click times out). Set visibility to Public. Click Create project.
4. Open https://gitlab.com/{user}/{project}/-/edit/master/public/index.html (the template's default branch is master, not main).
5. Click into the editor, press Ctrl+A, then Delete. Type the full HTML on one line: title {brand.name}, 2-4 paragraphs from {brand.bio}, and <a href="{brand.url}">{brand.name} Afghanistan</a>.
6. Click Commit changes, then click Commit changes again in the dialog.
7. Open /-/pipelines. GitLab asks for identity verification (phone SMS or credit card), which stops the run.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click
16. mcp__browser__browser_goto
17. mcp__browser__browser_goto
18. mcp__browser__browser_goto
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_click
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_type
27. mcp__browser__browser_click
28. mcp__browser__browser_click
29. mcp__browser__browser_look
30. mcp__browser__browser_goto
31. mcp__browser__browser_click
32. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
