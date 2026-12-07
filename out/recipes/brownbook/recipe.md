# Recipe: brownbook

- Status: blocked_challenge
- Public URL: (none)
- Username: none
- Link added: true
- Saved: 2026-11-18T14:00:29.956Z
- Run: /root/offpage-runner/out/signup/roshan/brownbook-20261118-135653

## What happened / how to repeat

The listing was created and the claim confirmed, but I could not open its public page to confirm the website link is visible, so I have no public URL. The account was already signed in as "Ros…". The search page I tried to find the listing on (/search/afghanistan/kabul/?q=Roshan) sat on a Cloudflare "Just a moment… Performing security verification" check across three tries. The user menu showed no readable text, and /my-businesses returned 404. The site only offered a free listing and claim, with no username step, so I have no username. I did not upload the logo or cover or add social links, because I never reached an edit page. I never saw a claim-success message: after I clicked Confirm the page was unchanged and showed nothing new.

Recipe:
1. Go to https://www.brownbook.net/ (already signed in) and click "Add a New Business".
2. Type {brand.name} in Business name.
3. Click the Business category dropdown, then click the search box inside it (not the closed field). Type "Telecom" (typing "Telecommunications" returned no results), then click "Wireless Telecommunications Carriers (except Satellite)".
4. Click the Country dropdown, type {brand.country}, press Enter.
5. Fill Address {brand.address}, City {brand.city}, Zip Code {brand.postal}, Phone {brand.phone}, Email {brand.email}, Website {brand.url}.
6. Click Next. The page showed "Business added".
7. Click "Claim it FREE", then "Confirm".
8. Look for the public page through the site's search (blocked by Cloudflare for me).

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_click
12. mcp__browser__browser_goto
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_type
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_type
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_type
22. mcp__browser__browser_press
23. mcp__browser__browser_type
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_type
27. mcp__browser__browser_type
28. mcp__browser__browser_type
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_click
32. mcp__browser__browser_look
33. mcp__browser__browser_goto
34. mcp__browser__browser_look
35. mcp__browser__browser_goto
36. mcp__browser__browser_goto
37. mcp__browser__browser_click
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click_xy
40. mcp__browser__browser_type
41. mcp__browser__browser_press
42. mcp__browser__browser_click_xy
43. mcp__browser__browser_goto
44. mcp__browser__browser_look
45. mcp__browser__browser_look
46. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
