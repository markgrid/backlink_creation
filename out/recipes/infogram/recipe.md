# Recipe: infogram

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:00:09.363Z
- Run: /root/offpage-runner/out/signup/roshan/infogram-20261118-125349

## What happened / how to repeat

I could not create the Infogram account, so there is no profile, no document and no public URL. The website link is not visible anywhere. No username was set.

What I tried:
1. Opened https://infogram.com/signup. Clicking "Sign up with Google" (by text and by coordinates) did nothing. No popup or redirect appeared and the page stayed unchanged.
2. Filled the email form: First name "Roshan", email r.osha.n.187323@gmail.com, password nopassword143. I clicked each field and then typed, and a screenshot confirmed all three fields were filled. Clicking "Sign up" returned the inline error "E-mail not correct" under the email field. I got the same error on 3 attempts.
3. Tried https://infogram.com/login with the same email and password. It returned "Please check your email and password", so no account exists yet. "Log in with Google" on that page also did nothing.

The site rejects this email address on the signup form, and its Google sign-in button does not open anything in this browser. I did not try other sign-in routes (Facebook, LinkedIn) because the rules say not to connect other accounts.

Reusable recipe, with the blocker marked:
1. Go to {signup_url}.
2. Click "Sign up with Google". It did not open on infogram.
3. Otherwise click each field and type: First name = {brand.name}, Email = {brand.email}, Password = {password}.
4. Click "Sign up". It returned "E-mail not correct" for {brand.email}.
5. Not reached: onboarding, free plan, profile picture, upload of the overview file, public sharing.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_look
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_type
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_type
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_type
15. mcp__browser__browser_click_xy
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_look
20. mcp__browser__browser_goto
21. mcp__browser__browser_click
22. mcp__browser__browser_look
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_goto
29. mcp__browser__browser_type
30. mcp__browser__browser_type
31. mcp__browser__browser_type
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_type
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_type
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_goto
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_goto
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_press
45. mcp__browser__browser_click_xy
46. mcp__browser__browser_type
47. mcp__browser__browser_click
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_type
50. mcp__browser__browser_click_xy
51. mcp__browser__browser_type
52. mcp__browser__browser_click
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_click
55. mcp__browser__browser_click
56. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
