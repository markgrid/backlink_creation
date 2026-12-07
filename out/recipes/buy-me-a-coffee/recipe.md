# Recipe: buy-me-a-coffee

- Status: done
- Public URL: https://buymeacoffee.com/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-19T03:45:04.894Z
- Run: /root/offpage-runner/out/signup/roshan/buy-me-a-coffee-20261119-033918

## What happened / how to repeat

Profile live at https://buymeacoffee.com/roshanaf. The edit page shows the logo, name Roshan, the bio and the website link https://www.roshan.af/. I did not check the link on the public view itself, and the link text is the raw URL because the form has no anchor-text field. Payout setup was skipped. I did not upload the cover banner (the page has an "Add cover image" slot). Free plan only.
Recipe:
1. Go to https://www.buymeacoffee.com/signup (no trailing dot).
2. Click the username field, type {brand.handle}, click Sign up. If it says "already taken", retype the next candidate and click Sign up again. "roshan" was taken, so I used "roshanaf".
3. Click Continue with Google, choose {brand.email}, type the Google password, click Next, then Continue on the consent screen.
4. The site lands on /complete-your-page. Upload the logo to the profile photo input. Fill Name={brand.name}, About={fresh unique bio}, Website={brand.url}, then click Next.
5. On /setup-payout, click "Skip this step", then "Got it! I'll do this later". The page goes live at /{username}.
6. To check, click Edit on the About section, scroll down and confirm the photo, bio and website link, then Cancel.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_type
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_type
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_look
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_click
18. mcp__browser__browser_type
19. mcp__browser__browser_click
20. mcp__browser__browser_look
21. mcp__browser__browser_click
22. mcp__browser__browser_look
23. mcp__browser__browser_goto
24. mcp__browser__browser_upload
25. mcp__browser__browser_type
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_upload
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_look
31. mcp__browser__browser_click
32. mcp__browser__browser_click
33. mcp__browser__browser_click
34. mcp__browser__browser_goto
35. mcp__browser__browser_click
36. mcp__browser__browser_look
37. mcp__browser__browser_click
38. mcp__browser__browser_press
39. mcp__browser__browser_click
40. mcp__browser__browser_press
41. mcp__browser__browser_press
42. mcp__browser__browser_click
43. mcp__browser__browser_click
44. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
