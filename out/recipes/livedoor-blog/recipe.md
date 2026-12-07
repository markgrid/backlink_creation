# Recipe: livedoor-blog

- Status: blocked_other
- Public URL: (none)
- Username: roshanaf
- Link added: false
- Saved: 2026-11-18T19:58:57.936Z
- Run: /root/offpage-runner/out/signup/roshan/livedoor-blog-20261118-195202

## What happened / how to repeat

The livedoor ID roshanaf is registered and its email is verified, but I could not create the blog, so no article was published and there is no public URL or website link. On the blog create form, the page showed "このIPアドレスからは一時的にブログを作成できません" ("Blogs can't be created from this IP address for now"). I submitted the form three times with the title "Roshan" and got the same result each time. This looks like an IP block on the site, not something I can fix from the page.

What I did:
1. Opened https://member.livedoor.com/register/input and filled {livedoor_id}=roshanaf, a password and {brand.email}. "roshan" was already taken, so I used the next name in the list, roshanaf, which was available.
2. Clicked 「ユーザー情報を登録」. A hiragana image captcha appeared in a popup. I read it, typed it, and clicked 完了. This took 3 tries, using the refresh link under the image to get a new image each time.
3. The site said it had sent a confirmation email. I opened Gmail (searched from:livedoor, signed in with the Google password) and opened the mail "livedoor メールアドレスの認証". I then opened its /email_auth/commit/... link, and the page said the email was verified.
4. Opened https://livedoor.blogcms.jp/member/blog/create, set the title to {brand.name}, and clicked 「ブログを作成する」. This returned the IP error above.

Next steps for a retry from a different IP: create the blog, then post an article with one link, {brand.name} → {brand.url}.

The password for roshanaf is Rsh-Blog_2026$x.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_type
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_look
8. mcp__browser__browser_type
9. mcp__browser__browser_look
10. mcp__browser__browser_press
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_click
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_type
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_goto
33. mcp__browser__browser_click
34. mcp__browser__browser_type
35. mcp__browser__browser_press
36. mcp__browser__browser_look
37. mcp__browser__browser_goto
38. mcp__browser__browser_look
39. mcp__browser__browser_look
40. mcp__browser__browser_goto
41. mcp__browser__browser_click
42. mcp__browser__browser_click
43. mcp__browser__browser_look
44. mcp__browser__browser_click
45. mcp__browser__browser_look
46. mcp__browser__browser_click
47. mcp__browser__browser_goto
48. mcp__browser__browser_click
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_goto
51. mcp__browser__browser_goto
52. mcp__browser__browser_goto
53. mcp__browser__browser_type
54. mcp__browser__browser_click_xy
55. mcp__browser__browser_press
56. mcp__browser__browser_type
57. mcp__browser__browser_click_xy
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_click
60. mcp__browser__browser_look
61. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
