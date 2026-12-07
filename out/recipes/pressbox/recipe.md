# Recipe: pressbox

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T15:21:00.236Z
- Run: /root/offpage-runner/out/signup/roshan/pressbox-20261118-151610

## What happened / how to repeat

No Roshan page was published on Pressbox, so there is no public URL, no username and no visible website link. Pressbox has no profile or account signup. The only free path is to submit a press release at https://pressbox.com/press-releases/submit and verify the email. Its automated quality check blocks the release: score 37/100 on the first try and 43/100 on the second, with 70 required. The reason shown was "The body describes a business or its services without a concrete new announcement." The brief gives only standing company facts, and inventing a news event would break the no-invented-facts rule, so I stopped. I do not expect more retries of the same content to pass. I did not receive a verification email, since the submission never passed the check.

Steps tried:
1. Opened pressbox.com and clicked "Publish free", which goes to /press-releases/submit.
2. Filled Headline "4G coverage in all 34 provinces: how Roshan keeps Afghanistan connected", Summary (short bio) and Release text (rewritten template, with https://www.roshan.af/ in the body).
3. Chose category Telecoms by focusing the select and pressing End, ArrowUp, Enter. Clicking the option text did not work.
4. Filled Company {brand.name}, Location, Media contact {brand.author}, Verification email {brand.email} and Source URL {brand.url}.
5. Left the £29/£129 marketing opt-in unchecked and ticked the authorisation checkbox.
6. Clicked "Continue to email verification". The result was the quality-check "REVISE" panel.
7. Gmail asked me to sign in again, and I entered the supplied password. The inbox held only "Upgrade for premium features", with nothing from Pressbox.

Recipe for another brand: fill the submit form with {brand.headline}, {brand.short_bio}, {brand.article} including {brand.url}, category, {brand.name}, {brand.city}, {brand.author}, {brand.email} and {brand.url}. The release needs a genuinely new, dated announcement to pass the 70/100 check.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_click
11. mcp__browser__browser_type
12. mcp__browser__browser_type
13. mcp__browser__browser_type
14. mcp__browser__browser_type
15. mcp__browser__browser_click
16. mcp__browser__browser_press
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click
21. mcp__browser__browser_look
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click
24. mcp__browser__browser_click_xy
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_press
30. mcp__browser__browser_press
31. mcp__browser__browser_click
32. mcp__browser__browser_press
33. mcp__browser__browser_click
34. mcp__browser__browser_type
35. mcp__browser__browser_type
36. mcp__browser__browser_click
37. mcp__browser__browser_look
38. mcp__browser__browser_goto
39. mcp__browser__browser_look
40. mcp__browser__browser_click
41. mcp__browser__browser_type
42. mcp__browser__browser_press
43. mcp__browser__browser_look
44. mcp__browser__browser_goto
45. mcp__browser__browser_look
46. mcp__browser__browser_goto
47. mcp__browser__browser_look
48. mcp__browser__browser_goto
49. mcp__browser__browser_look
50. mcp__browser__browser_goto
51. mcp__browser__browser_type
52. mcp__browser__browser_type
53. mcp__browser__browser_type
54. mcp__browser__browser_type
55. mcp__browser__browser_type
56. mcp__browser__browser_type
57. mcp__browser__browser_type
58. mcp__browser__browser_type
59. mcp__browser__browser_click
60. mcp__browser__browser_press
61. mcp__browser__browser_press
62. mcp__browser__browser_press
63. mcp__browser__browser_click
64. mcp__browser__browser_click
65. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
