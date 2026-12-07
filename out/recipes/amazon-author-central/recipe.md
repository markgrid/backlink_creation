# Recipe: amazon-author-central

- Status: blocked_phone
- Public URL: (none)
- Username: none
- Link added: false
- Saved: 2026-11-19T03:32:40.543Z
- Run: /root/offpage-runner/out/signup/roshan/amazon-author-central-20261119-032637

## What happened / how to repeat

Amazon Author Central could not be finished because the account needs a mobile phone number. No profile was created and there is no public URL, username or website link.

The account was not created. After I verified the email, Amazon showed "Step 1 of 2 – Add mobile number" with only a country and mobile number field and an "Add mobile number" button. No skip option was visible. Signing in afterwards with r.osha.n.187323@gmail.com returned "We cannot find an account with that email address".

I used a password I made up for the Amazon account (not the Google one). Because the account was never created, it is not usable.

Steps I tried:
1. Opened https://author.amazon.com/ and clicked SIGN IN. It goes to the Amazon sign-in page, and there is no Google sign-in.
2. Entered {brand.email} and clicked Continue. The page said no account exists, so I clicked "Create your Amazon account".
3. Filled Your name={brand.name}, Email={brand.email}, Password and Re-enter password, then clicked the #continue button. Plain text clicks on that button timed out.
4. Amazon showed a "Solve this puzzle" check. I clicked Start Puzzle, used the arrows to find the image whose rock count matched the number shown, and clicked Submit. It passed.
5. Amazon then asked for an email OTP. I opened Gmail (password prompt was answered with the Google password), opened the "Verify your new Amazon account" mail, copied the 6-digit code, went back to the cvf/request URL and entered it.
6. The next page was the mobile number step above, with no skip. I stopped there.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click_xy
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_look
16. mcp__browser__browser_press
17. mcp__browser__browser_click
18. mcp__browser__browser_look
19. mcp__browser__browser_click
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_goto
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_click
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click_xy
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_look
33. mcp__browser__browser_click
34. mcp__browser__browser_goto
35. mcp__browser__browser_click
36. mcp__browser__browser_type
37. mcp__browser__browser_press
38. mcp__browser__browser_look
39. mcp__browser__browser_goto
40. mcp__browser__browser_look
41. mcp__browser__browser_click
42. mcp__browser__browser_click
43. mcp__browser__browser_look
44. mcp__browser__browser_click
45. mcp__browser__browser_goto
46. mcp__browser__browser_type
47. mcp__browser__browser_press
48. mcp__browser__browser_click
49. mcp__browser__browser_goto
50. mcp__browser__browser_type
51. mcp__browser__browser_press
52. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
