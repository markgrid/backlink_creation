# Recipe: yandex-business

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:40:36.109Z
- Run: /root/offpage-runner/out/signup/roshan/yandex-business-20261118-143755

## What happened / how to repeat

Not completed. No account or listing was created, and there is no public URL or username. The site's own pages are dead. business.yandex.com and yandex.com/business/ return 404. The working entry is yandex.com/sprav/, which redirects to business.yandex.ru/sprav/index. Steps tried: 1) Opened yandex.com/sprav/ and clicked "Добавить", which led to the Yandex ID login page. 2) Clicked the Google icon on that page (the email field only takes a Yandex username, not Gmail). 3) Chose r.osha.n.187323@gmail.com in Google's account chooser, typed the password and clicked Continue. 4) Yandex then showed "register-lite" (creating an account from Google data) with First name and Last name fields. 5) Filled {brand.name} and "Team" and clicked OK. Each time the page showed "An error occurred. Please try again later." and later OK clicks did nothing. I did this twice, once through passport.yandex.com and once through passport.yandex.ru. Going back to yandex.ru/sprav/add still showed the login page, so I was never signed in. Recipe for another brand: 1) Go to https://yandex.com/sprav/ and click Добавить. 2) On the login page click the Google icon. 3) Pick {brand.email}, enter the password, click Continue. 4) Fill first and last name from {brand.name} and click OK. 5) Then fill the company form with {brand.name}, {brand.url}, {brand.bio}. Step 4 is where it failed.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_look
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_goto
13. mcp__browser__browser_goto
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click
16. mcp__browser__browser_type
17. mcp__browser__browser_press
18. mcp__browser__browser_look
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_goto
24. mcp__browser__browser_goto
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_look
29. mcp__browser__browser_type
30. mcp__browser__browser_type
31. mcp__browser__browser_click
32. mcp__browser__browser_click
33. mcp__browser__browser_click
34. mcp__browser__browser_goto
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_look
37. mcp__browser__browser_type
38. mcp__browser__browser_type
39. mcp__browser__browser_click
40. mcp__browser__browser_click
41. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
