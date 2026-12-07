# Recipe: wellfound

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T23:03:52.978Z
- Run: /root/offpage-runner/out/signup/roshan/wellfound-20261117-230003

## What happened / how to repeat

I did not create a public Wellfound profile, so there is no public URL, no username and no visible website link. Wellfound's company setup needs a work email on the company's own domain (roshan.af), and I only have r.osha.n.187323@gmail.com. I did not try the Gmail address in the form, so I haven't confirmed Wellfound would reject it.

What I tried:
1. The page the script left open, https://wellfound.com/join., had a trailing dot and returned a 404. I opened https://wellfound.com/join instead, which went to /onboarding/recruit (the recruiter/company flow). It already had a signed-in session.
2. I dismissed the "Let's get started" modal, typed https://www.roshan.af/ into Website and clicked Continue.
3. Wellfound said "Roshan Telecommunication is already on Wellfound". To join it, I would have to verify media.relations@roshan.af, which I can't access, so I clicked "Create a new one" instead.
4. On the company details form I filled the following:
   - Company Name: Roshan.
   - Logo: uploaded from /root/offpage-runner/out/signup/roshan/wellfound-20261117-230003/roshan-logo-square-512.png. The /app/... path did not exist.
   - One-line pitch: "Afghanistan's leading total communications provider".
   - Location: Kabul, Afghanistan.
   - Markets: typed "Telecommunications".
5. The form is still incomplete: Number of employees, Work Email, Name, Role and the terms checkbox are empty. The dropdown and email fields timed out on clicks, and I never got past them.
6. The Work Email field says "Work email should match company domain". Nothing was submitted, and no company page, profile or website link exists.

Recipe for another brand (it would still need a work email on {brand.url}'s domain):
1. Open https://wellfound.com/join.
2. Type {brand.url} into Website and click Continue.
3. If the company already exists, click "Create a new one".
4. Fill Company Name with {brand.name} and upload the logo.
5. Fill the one-line pitch with {brand.bio}, then set Location and Markets.
6. Set Number of employees, then enter a work email on the brand's own domain (not {brand.email} if that is a Gmail address).
7. Fill your name and role, tick the terms box, and click Next.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_upload
12. mcp__browser__browser_type
13. mcp__browser__browser_upload
14. mcp__browser__browser_type
15. mcp__browser__browser_look
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_look
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_type
24. mcp__browser__browser_look
25. mcp__browser__browser_type
26. mcp__browser__browser_look
27. mcp__browser__browser_press
28. mcp__browser__browser_press
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_look
31. mcp__browser__browser_click
32. mcp__browser__browser_click
33. mcp__browser__browser_press
34. mcp__browser__browser_look
35. mcp__browser__browser_press
36. mcp__browser__browser_type
37. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
