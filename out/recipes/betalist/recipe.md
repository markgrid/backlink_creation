# Recipe: betalist

- Status: blocked_paid
- Public URL: https://betalist.com/submissions/203289
- Username: roshan
- Link added: false
- Saved: 2026-11-18T13:15:25.638Z
- Run: /root/offpage-runner/out/signup/roshan/betalist-20261118-130633

## What happened / how to repeat

The account and a draft listing exist, but I could not publish it. BetaList only offers paid submission tiers: Premium $299, Standard $99, and "Lite", which opens a live Stripe checkout for about ₹3,788.85. I stopped there and entered no card. The listing is a private draft at https://betalist.com/submissions/203289, so there is no public page and the website link is not visible publicly. The draft's website field holds https://www.roshan.af/ and the description ends with the same URL.

Username: "roshan". BetaList filled it in automatically during Google sign-in. I did not need the fallback handles.

Two things to know about the draft. I did not upload the cover banner as a separate image, and my upload put it into the gallery, which now shows 5 of 5 images. Also, the starting URL the script gave (https://betalist.com/users/sign_up.) returned 404.

Reusable recipe:
1. Open https://betalist.com/ and click "Log in", then "Continue with Google". The sign_up URL was a 404.
2. Choose {brand.email} on the Google chooser, type the Google password, click Next, then Continue on the consent screen.
3. Click "Submit Startup". In the "Join BetaList" modal, leave the name as "roshan" and choose the email digest "No, thanks". Click "Save profile", then "Submit your startup".
4. On https://betalist.com/submit, type {brand.url} into WEBSITE URL and click Continue. Wait for the auto-draft, then open https://betalist.com/submissions/{id} and click Continue.
5. On the wizard review page, type {brand.name} into Product name, a short pitch into Pitch, and {brand.directory_description} into DESCRIPTION.
6. Upload {logo_square} with the upload tool. It must be the path that exists on the local filesystem, not /app/.... Click "Add topic" (a point click works) and pick "Mobile". If an upload lands in the wrong slot, re-upload the logo.
7. The "Looks good" button does not respond to a text click. Click it with the selector button:has-text("Looks good").
8. The next page offers Premium $299, Standard $99 and "Choose Lite" (Stripe checkout). All of these are paid, so the free path ends here.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_press
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_click
19. mcp__browser__browser_look
20. mcp__browser__browser_look
21. mcp__browser__browser_goto
22. mcp__browser__browser_goto
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_click
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_type
29. mcp__browser__browser_upload
30. mcp__browser__browser_click
31. mcp__browser__browser_upload
32. mcp__browser__browser_click
33. mcp__browser__browser_click_xy
34. mcp__browser__browser_type
35. mcp__browser__browser_press
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_click
38. mcp__browser__browser_upload
39. mcp__browser__browser_click
40. mcp__browser__browser_look
41. mcp__browser__browser_look
42. mcp__browser__browser_goto
43. mcp__browser__browser_click
44. mcp__browser__browser_click
45. mcp__browser__browser_upload
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_press
48. mcp__browser__browser_click
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_press
51. mcp__browser__browser_press
52. mcp__browser__browser_press
53. mcp__browser__browser_click
54. mcp__browser__browser_look
55. mcp__browser__browser_goto
56. mcp__browser__browser_click
57. mcp__browser__browser_click
58. mcp__browser__browser_click
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_click
61. mcp__browser__browser_press
62. mcp__browser__browser_press
63. mcp__browser__browser_click
64. mcp__browser__browser_click
65. mcp__browser__browser_click
66. mcp__browser__browser_look
67. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
