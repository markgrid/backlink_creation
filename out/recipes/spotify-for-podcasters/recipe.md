# Recipe: spotify-for-podcasters

- Status: blocked_other
- Public URL: https://creators.spotify.com/home/show/1tCJM6X8l8BvlkY1rmtWQy
- Username: roshan
- Link added: false
- Saved: 2026-11-17T23:54:11.854Z
- Run: /root/offpage-runner/out/signup/roshan/spotify-for-podcasters-20261117-234626

## What happened / how to repeat

Partly done. The show "Roshan" exists on Spotify for Creators, but it has no public page and no episode, so the website link is not visible anywhere public.

Account and show:
- The Google account was already signed in.
- Show ID: 1tCJM6X8l8BvlkY1rmtWQy.
- Dashboard: https://creators.spotify.com/home/show/1tCJM6X8l8BvlkY1rmtWQy
- Show name: Roshan. Creator name: Roshan.
- Description: the short bio plus "Learn more: https://www.roshan.af/". It is a plain URL, not the anchor text "Roshan 4G network", because the field is plain text.
- Category: Tech News. There is no Telecommunications category.
- Language: English.
- Show art: the square logo, uploaded.
- Free plan only. No payment details were entered.

The username "roshan" does not apply. This site has no username or handle step.

Why it stopped:
- Setup shows "Setup complete" (1/3). The two remaining items are "Verify your email address" and "Publish an episode".
- A public page needs a published audio or video episode. I had no audio or video file to upload, only images, PDF, DOCX and PPTX.
- The public URL https://open.spotify.com/show/1tCJM6X8l8BvlkY1rmtWQy only loaded the generic web player shell. It did not show the show.
- I did not do the email verification.
- The cover banner was not uploaded, because there is no slot for it.
- An empty "Untitled Show" (2nNhGQieCodZ7hJkjwz4A8) was created by mistake, on a first click of "Create a new show". It is unused.

Recipe:
1. Go to creators.spotify.com and click Get started, which opens /addpodcast.
2. Accept the terms dialog by clicking Accept Terms.
3. Click "Create a new show" using coordinates, because text clicks time out.
4. Click "Set up your show" on the home checklist. This opens /pod/show/{id}/podcast/new.
5. Fill Show name = {brand.name}.
6. Fill Description = {brand.bio} plus {brand.url}.
7. Fill Creator name = {brand.name}.
8. Category is a native select. Click it, press a letter key to jump to a match, then Enter. I used Tech News.
9. Set Language the same way, using E then Enter for English. Click Next.
10. Upload the logo with the upload tool to the file input. Use the path under /root/offpage-runner/out/..., because the /app/out path did not exist. Click Next at the Crop step.
11. The dashboard opens. To get a public page, you still need to publish an episode with an audio or video file and a description containing {brand.url}, and verify the email.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_look
9. mcp__browser__browser_look
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_look
13. mcp__browser__browser_look
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_look
17. mcp__browser__browser_look
18. mcp__browser__browser_click
19. mcp__browser__browser_look
20. mcp__browser__browser_click
21. mcp__browser__browser_click
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_goto
24. mcp__browser__browser_look
25. mcp__browser__browser_look
26. mcp__browser__browser_look
27. mcp__browser__browser_goto
28. mcp__browser__browser_look
29. mcp__browser__browser_click
30. mcp__browser__browser_click_xy
31. mcp__browser__browser_look
32. mcp__browser__browser_type
33. mcp__browser__browser_type
34. mcp__browser__browser_type
35. mcp__browser__browser_click
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_press
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click
40. mcp__browser__browser_type
41. mcp__browser__browser_press
42. mcp__browser__browser_press
43. mcp__browser__browser_look
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click
46. mcp__browser__browser_click
47. mcp__browser__browser_click
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_press
50. mcp__browser__browser_press
51. mcp__browser__browser_click
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_upload
54. mcp__browser__browser_upload
55. mcp__browser__browser_click_xy
56. mcp__browser__browser_look
57. mcp__browser__browser_look
58. mcp__browser__browser_click
59. mcp__browser__browser_goto
60. mcp__browser__browser_look
61. mcp__browser__browser_look
62. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
