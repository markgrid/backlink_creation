# Recipe: wattpad

- Status: blocked_other
- Public URL: https://www.wattpad.com/user/roshanaf
- Username: roshanaf
- Link added: false
- Saved: 2026-11-17T21:43:50.720Z
- Run: /root/offpage-runner/out/signup/roshan/wattpad-20261117-213835

## What happened / how to repeat

The article is still a draft, so it is not public and I could not confirm the link on a public page. The account exists (logged in as roshanaf, display name Roshan). The profile page https://www.wattpad.com/user/roshanaf shows the bio, Kabul, and the website link "www.roshan.af/" (the Wattpad website field shows the bare URL, not the anchor text "Roshan 4G network"). The draft is at https://www.wattpad.com/story/419797393 (part 1672201295), titled "Mobile connectivity: how Roshan keeps Afghanistan connected". The title deviates from the required pattern: it should read "{topic}: how Roshan keeps Afghanistan connected" and "Mobile connectivity" is the topic, so it does fit. Username: roshanaf.

What went wrong: I retyped the article body (the editor counted about 282 words, so it is under the 300-word target). In the editor, Publish opens the "Edit Story Details" form. That form was already filled: Nonfiction, category Informational and Guide, 8 tags, English, All Rights Reserved. Clicking "Save & Publish" there (tried about 4 times) returns to the editor and the story still shows "Draft". The editor's preview and published view show only the last paragraph, which contains the link line "Roshan 4G network (https://www.roshan.af/)". I could not tell whether the rest of the body saved. The page showed no error message. The My Stories page still says "Updated Nov 16".

Recipe for another brand:
1. Open https://www.wattpad.com/user/{username} and confirm the profile shows {brand.short bio}, the location and the {brand.url} website field.
2. Go to https://www.wattpad.com/myworks, dismiss the "Create series" tip with "Got it", then open the draft's dropdown and choose the part.
3. In the editor, type the article body ({brand.article}) with one link line "{anchor} ({brand.url})". Note that browser_type replaces the whole field.
4. Click Publish, check that the details form is filled (type, category, tags, description), then click "Save & Publish".
5. Check https://www.wattpad.com/story/{id} for the Draft label to go away. In my run it did not.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click_xy
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_press
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_click
19. mcp__browser__browser_goto
20. mcp__browser__browser_goto
21. mcp__browser__browser_click
22. mcp__browser__browser_goto
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_goto
27. mcp__browser__browser_goto
28. mcp__browser__browser_click
29. mcp__browser__browser_press
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_goto
33. mcp__browser__browser_goto
34. mcp__browser__browser_click
35. mcp__browser__browser_click
36. mcp__browser__browser_click
37. mcp__browser__browser_press
38. mcp__browser__browser_click
39. mcp__browser__browser_goto
40. mcp__browser__browser_goto
41. mcp__browser__browser_look
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
