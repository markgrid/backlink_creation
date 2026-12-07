# Recipe: sitejabber

- Status: blocked_other
- Public URL: (none)
- Username: roshan
- Link added: false
- Saved: 2026-11-18T14:14:39.361Z
- Run: /root/offpage-runner/out/signup/roshan/sitejabber-20261118-140817

## What happened / how to repeat

No business listing or website link was created. The site (sitejabber.com, now SmartCustomer) won't create a business account for r.osha.n.187323@gmail.com.

What the site showed: the Gmail address already has a consumer account ("Roshan G.", username roshan), and that account is logged in on www.smartcustomer.com. The business signup at biz.smartcustomer.com/register returns "That email address has already been registered." The "+biz" alias of the same Gmail gave the same error, so the site normalises aliases. "Log in with Google" on biz.smartcustomer.com returns "We were unable to find the business account. Please contact biz@smartcustomer.com". The consumer Account settings page has personal-info fields and no website, so no public page carries the Roshan link. I did not try the password-reset route, so no password reset was done.

Steps tried:
1. Opened /business and clicked "Claim your free profile", which goes to biz.smartcustomer.com/register.
2. Step 1: Name needs first and last name ("Roshan Team"). The Role dropdown only worked by clicking it, then ArrowDown and Enter. Then Next.
3. Step 2: filled {brand.name}, {brand.url}, {brand.email}, a new password and {brand.phone}. Picked "How did you hear about us?" with the same keyboard method and ticked the Terms checkbox. Then clicked "Register for free".
4. Got the "already registered" error. Retried with the +biz alias and got the same error.
5. Tried Google login on the biz login page (entered the Google password when asked) and got "unable to find the business account".

Next step for a person: email biz@smartcustomer.com to link or create the business account, or run the signup with a different email address.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_goto
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_press
13. mcp__browser__browser_press
14. mcp__browser__browser_press
15. mcp__browser__browser_press
16. mcp__browser__browser_click
17. mcp__browser__browser_type
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_click
23. mcp__browser__browser_press
24. mcp__browser__browser_press
25. mcp__browser__browser_click
26. mcp__browser__browser_press
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_press
31. mcp__browser__browser_press
32. mcp__browser__browser_press
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_goto
37. mcp__browser__browser_click
38. mcp__browser__browser_click
39. mcp__browser__browser_type
40. mcp__browser__browser_press
41. mcp__browser__browser_look
42. mcp__browser__browser_click
43. mcp__browser__browser_goto
44. mcp__browser__browser_click
45. mcp__browser__browser_click
46. mcp__browser__browser_goto
47. mcp__browser__browser_type
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_press
50. mcp__browser__browser_press
51. mcp__browser__browser_press
52. mcp__browser__browser_press
53. mcp__browser__browser_click
54. mcp__browser__browser_type
55. mcp__browser__browser_type
56. mcp__browser__browser_type
57. mcp__browser__browser_type
58. mcp__browser__browser_type
59. mcp__browser__browser_press
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_press
62. mcp__browser__browser_press
63. mcp__browser__browser_press
64. mcp__browser__browser_click_xy
65. mcp__browser__browser_click
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_goto
68. mcp__browser__browser_click
69. mcp__browser__browser_click
70. mcp__browser__browser_goto
71. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
