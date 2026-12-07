# Recipe: hugging-face

- Status: blocked_challenge
- Public URL: (none)
- Username: roshanaf
- Link added: false
- Saved: 2026-11-18T21:00:54.241Z
- Run: /root/offpage-runner/out/signup/roshan/hugging-face-20261118-205727

## What happened / how to repeat

No account was created. The Hugging Face signup stops at an interactive drag-and-drop captcha, and I have no drag tool. Username "roshan" is already taken by another user, so I used "roshanaf" as the next choice. No Google sign-in was offered on the page. Steps tried: 1) Opened https://huggingface.co/join. The script's URL had a trailing dot and returned a 404, so I used the URL without it. 2) Typed {brand.email} and a new site password, then clicked Next. 3) On the second step I filled username ({brand.username_candidate}) and full name ({brand.name}) and ticked the Terms checkbox. 4) Clicked Create Account. A captcha appeared: "drag the icon to the place where it fits", then "move the correct vial into the empty slot matching its shape". Clicking Skip only brought up another drag captcha. Clicking the vial and the slot did nothing. After these attempts the account was still not created and /settings/profile redirected to login. No profile, no logo upload and no website link were done. Public URL: none. Link visible: no.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_goto
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_click
21. mcp__browser__browser_click
22. mcp__browser__browser_look
23. mcp__browser__browser_goto
24. mcp__browser__browser_goto
25. mcp__browser__browser_type
26. mcp__browser__browser_type
27. mcp__browser__browser_click
28. mcp__browser__browser_type
29. mcp__browser__browser_type
30. mcp__browser__browser_look
31. mcp__browser__browser_click
32. mcp__browser__browser_click
33. mcp__browser__browser_goto
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_type
38. mcp__browser__browser_type
39. mcp__browser__browser_click
40. mcp__browser__browser_click
41. mcp__browser__browser_click
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_click
44. mcp__browser__browser_click_xy
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_click
47. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
