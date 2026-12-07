# Recipe: notion

- Status: failed
- Public URL: https://chipped-diadem-f76.notion.site/41ad4fd9222a80fdbb7cc9f43bb6a47d
- Username: (none)
- Link added: false
- Saved: 2026-11-17T19:46:28.477Z
- Run: /root/offpage-runner/out/signup/roshan/notion-20261117-193852

## What happened / how to repeat

Not finished. The tab crashed ("Target crashed") on every browser_goto and browser_look after several tries, including about:blank.

State of the account: it was already signed in as r.osha.n.187323@gmail.com, and a workspace, "roshan's Space", existed. There was one page, "Roshan", already published on the free subdomain at https://chipped-diadem-f76.notion.site/41ad4fd9222a80fdbb7cc9f43bb6a47d. As of my last check, the published copy showed the title "Roshan", a short line "Roshan is Afghanistan's leading total communications provider…", "Official website:", the roshan.af URL as a raw link (not the anchor text "Roshan"), and the Roshan logo. I did not confirm that the live link points to https://www.roshan.af/. No username was set. I did not upload a cover or icon.

My edits probably broke the page. I selected all blocks and deleted them to rewrite the page. The browser_type tool, used without a selector, kept writing into the page title. After a reload the editor page was empty, with no title or body. I don't know whether the published copy still has the old content or is now blank. The last edit attempt, typing into selector ".notion-page-content [contenteditable]", is what crashed the tab.

What I tried:
1. Opened https://www.notion.so/signup, which redirected into the signed-in workspace.
2. Opened the page and clicked the URL text, which navigated away to roshan.af. I went back.
3. Pressed Ctrl+A twice and Delete in the editor, then typed the four paragraphs. The text went into the title and the page broke.
4. Set the title with browser_type using selector [placeholder="New page"], which worked.
5. Pressed End and Enter at the end of a paragraph, then typed. The text went to the title again.

Reusable recipe, with a warning:
1. Open {signup url} and sign in with Google as {brand.email}.
2. Create or open the page and set its title with browser_type using selector [placeholder="New page"] and the text {brand.name}.
3. For body blocks, don't use browser_type without a selector. It writes into the title. Click the empty block, then paste the text or use a block selector.
4. Add the link as anchor text "{brand.name}": type the word, select it with Shift+Ctrl+ArrowLeft, press Ctrl+K, paste {brand.url} and press Enter.
5. Use Share > Publish (or "View site") to publish on the free notion.site domain, then check the public URL.
6. Don't press Ctrl+A twice and Delete, and don't click the URL text in the page, because that opens the external link.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_screenshot
5. mcp__browser__browser_look
6. mcp__browser__browser_click
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_press
11. mcp__browser__browser_press
12. mcp__browser__browser_press
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_type
16. mcp__browser__browser_press
17. mcp__browser__browser_type
18. mcp__browser__browser_press
19. mcp__browser__browser_type
20. mcp__browser__browser_press
21. mcp__browser__browser_press
22. mcp__browser__browser_press
23. mcp__browser__browser_click
24. mcp__browser__browser_press
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_press
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_look
30. mcp__browser__browser_look
31. mcp__browser__browser_type
32. mcp__browser__browser_click
33. mcp__browser__browser_goto
34. mcp__browser__browser_click
35. mcp__browser__browser_press
36. mcp__browser__browser_type
37. mcp__browser__browser_press
38. mcp__browser__browser_goto
39. mcp__browser__browser_click
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_type
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_type
44. mcp__browser__browser_click
45. mcp__browser__browser_type
46. mcp__browser__browser_press
47. mcp__browser__browser_click
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_type
50. mcp__browser__browser_click
51. mcp__browser__browser_type
52. mcp__browser__browser_click_xy
53. mcp__browser__browser_press
54. mcp__browser__browser_press
55. mcp__browser__browser_type
56. mcp__browser__browser_click
57. mcp__browser__browser_press
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_press
60. mcp__browser__browser_press
61. mcp__browser__browser_click
62. mcp__browser__browser_type
63. mcp__browser__browser_press
64. mcp__browser__browser_click
65. mcp__browser__browser_goto
66. mcp__browser__browser_type
67. mcp__browser__browser_type
68. mcp__browser__browser_goto
69. mcp__browser__browser_goto
70. mcp__browser__browser_goto
71. mcp__browser__browser_look
72. mcp__browser__browser_goto
73. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
