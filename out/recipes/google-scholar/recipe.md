# Recipe: google-scholar

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T04:01:38.150Z
- Run: /root/offpage-runner/out/signup/roshan/google-scholar-20261119-035828

## What happened / how to repeat

No Google Scholar profile was created, so there is no public URL, no username and no visible website link. Scholar's profile wizard can't be completed for a company with no published papers, and I stopped there.

What I tried:
1. On scholar.google.com I clicked SIGN IN, chose r.osha.n.187323@gmail.com and typed the account password. This worked.
2. I opened the profile setup at /citations?view_op=new_profile. I filled Name "Roshan", Affiliation "Telecom Development Company Afghanistan LLC (Roshan)", verification email media.relations@roshan.af, Areas of interest "Afghanistan telecom, 4G Afghanistan, mobile network Afghanistan", and Homepage https://www.roshan.af/. I clicked NEXT and it went to step 2.
3. Step 2 is "Add articles you wrote." It showed only articles by other people named Roshan (Roshan Cools, Roshan Bastani, Roshan Joshi and others). The next arrow stays disabled while "Selected: 0", and there is no skip option. Opening the settings step directly sent me back to step 1.
4. I did not select any articles. They would be other people's work and would misrepresent Roshan.

Recipe for another brand, which will likely stop at the same step:
1. Sign in to Google Scholar with {brand.email}.
2. Open /citations?view_op=new_profile.
3. Fill Name {brand.name}, Affiliation {brand.legal_name}, Email {brand.public_email}, Interests {brand.tags}, Homepage {brand.url}.
4. Click NEXT.
5. On the Articles step you must select at least one article you authored before you can continue. A brand with no publications is blocked here.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_look
18. mcp__browser__browser_look
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_goto
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
