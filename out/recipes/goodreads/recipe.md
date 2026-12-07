# Recipe: goodreads

- Status: done
- Public URL: https://www.goodreads.com/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-17T23:10:38.262Z
- Run: /root/offpage-runner/out/signup/roshan/goodreads-20261117-230403

## What happened / how to repeat

The Goodreads profile exists and the website link https://www.roshan.af/ shows on it. The profile has the logo as its photo, but no bio. The bio and city did not save because those fields would not take input; Goodreads also disables URLs in About Me. The country is still "United States". The username is roshanaf, because "roshan" was already taken. I did not add the cover banner, as the page has no slot for one. The visible link text is the raw URL, not the anchor "Roshan", because the website field takes only a URL.

Recipe:
1. Open https://www.goodreads.com/user/sign_up (no trailing dot) and click "Sign up with email". Goodreads offers no Google sign-in.
2. On the Amazon-style register form, fill name {brand.name}, email {brand.email} and a password you choose, twice. Submit with the page's submit button via a CSS selector, because the "Create account" text click did nothing.
3. Open Gmail in a new tab and sign in with the Google password if asked. Open the "Verify your Goodreads email" message and copy the 6-digit OTP.
4. Back on the /ap/cvf/request page, enter the OTP and submit. Then click "Skip this step" on each onboarding page.
5. Go to https://www.goodreads.com/user/edit. Choose the logo with browser_upload using the local path (the /app/... path did not exist) and click "Upload Photo".
6. Fill "Profile URL" (#user_user_name) with the first free username from the list. A taken name returns "User name already taken", and the form then needs refilling.
7. Fill "My Web Site" with {brand.url}. Press End, then click "Save Profile Settings".
8. Open https://www.goodreads.com/{username} and check that the Website link shows.

Public URL: https://www.goodreads.com/roshanaf (canonical https://www.goodreads.com/user/show/206502820-roshan)

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_look
10. mcp__browser__browser_click
11. mcp__browser__browser_goto
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_press
15. mcp__browser__browser_look
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_click
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_goto
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_goto
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_type
29. mcp__browser__browser_upload
30. mcp__browser__browser_upload
31. mcp__browser__browser_click
32. mcp__browser__browser_type
33. mcp__browser__browser_type
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_look
37. mcp__browser__browser_type
38. mcp__browser__browser_click
39. mcp__browser__browser_press
40. mcp__browser__browser_press
41. mcp__browser__browser_click
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_type
44. mcp__browser__browser_type
45. mcp__browser__browser_press
46. mcp__browser__browser_click
47. mcp__browser__browser_goto
48. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
