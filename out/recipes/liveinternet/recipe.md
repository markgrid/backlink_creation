# Recipe: liveinternet

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T20:35:41.640Z
- Run: /root/offpage-runner/out/signup/roshan/liveinternet-20261118-203234

## What happened / how to repeat

The LiveInternet account was not confirmed, so no diary or article was created and there is no public URL or username. The site emails a confirmation link after registration, and that email never reached the Gmail account.

What I did:
1. Opened https://www.liveinternet.ru/ and clicked "Завести дневник", which goes to /journal_register.php.
2. Filled {brand.email}, a chosen password, and the repeat password, then clicked "Отправить". Selector-based typing timed out, so I clicked each field by coordinates and typed.
3. The site replied: "Дождитесь письма на {brand.email} и пройдите по ссылке в нем. Если вы ошиблись или письмо не приходит, попробуйте использовать ящик на другом почтовом сервисе".
4. Signed in to Gmail with the provided Google password. Inbox, search "liveinternet" and "in:anywhere" returned "No messages matched your search". Rechecked several times over a few minutes.

Next step for anyone retrying: click the link in the confirmation email, choose the diary name ("roshan" first), then create a post titled "{topic}: how Roshan keeps Afghanistan connected". The post body is the article with one link, "Roshan Afghanistan" → {brand.url}.

The site itself suggests trying a different mailbox, since Gmail may be rejected or delayed.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_type
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_goto
14. mcp__browser__browser_click
15. mcp__browser__browser_type
16. mcp__browser__browser_press
17. mcp__browser__browser_look
18. mcp__browser__browser_goto
19. mcp__browser__browser_goto
20. mcp__browser__browser_look
21. mcp__browser__browser_goto
22. mcp__browser__browser_look
23. mcp__browser__browser_goto
24. mcp__browser__browser_look
25. mcp__browser__browser_goto
26. mcp__browser__browser_goto
27. mcp__browser__browser_goto
28. mcp__browser__browser_look
29. mcp__browser__browser_goto
30. mcp__browser__browser_look
31. mcp__browser__browser_goto
32. mcp__browser__browser_look
33. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
