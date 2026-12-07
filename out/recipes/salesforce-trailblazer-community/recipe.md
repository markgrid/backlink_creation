# Recipe: salesforce-trailblazer-community

- Status: done
- Public URL: https://www.salesforce.com/trailblazer/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-18T17:10:17.284Z
- Run: /root/offpage-runner/out/signup/roshan/salesforce-trailblazer-community-20261118-170604

## What happened / how to repeat

Profile https://www.salesforce.com/trailblazer/roshanaf (handle "roshanaf"; "roshan" was already taken by another user) is set up and public. Name shows as "Roshan Team", with the title and short bio filled in. The website link https://www.roshan.af/ is saved in the "My Website" field. It shows as a link-icon button next to the Facebook icon, not as text reading "Roshan", so the anchor text could not be set. I did not click the icon or the publicly viewable page to confirm the saved URL. The profile picture upload was saved and showed a loading state afterward, but I did not confirm the new picture appeared. No cover image slot was used and no Telecommunications category field exists. Skipped: X and LinkedIn socials (LinkedIn field takes /in/ personal URLs only) and Company Website (to keep one website link). Location is still the default India/Maharashtra. Free account, no card.
Recipe:
1. Already signed in via Google; go to https://www.salesforce.com/trailblazer/profile/ and click the pencil (Edit profile).
2. Fill First Name={brand.name}, Last Name=Team, My Title={brand.author_title}, Short Bio={brand.short_bio}.
3. Set the URL slug to {handle}. If the save silently fails, the slug is taken, so try the next candidate. Check by reloading the profile.
4. Scroll down, fill My Website={brand.url} and Facebook={brand.facebook handle}, then click Save.
5. Go to https://www.salesforce.com/trailblazer/settings and select Public under Profile Privacy.
6. Back on the profile, click the camera icon, upload the logo with the file input (input[type=file]), then click Save.
7. Open https://www.salesforce.com/trailblazer/{handle} to view the public profile.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_upload
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_press
17. mcp__browser__browser_type
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_look
22. mcp__browser__browser_goto
23. mcp__browser__browser_goto
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_type
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_type
29. mcp__browser__browser_type
30. mcp__browser__browser_type
31. mcp__browser__browser_type
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_goto
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_goto
37. mcp__browser__browser_goto
38. mcp__browser__browser_upload
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_upload
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
