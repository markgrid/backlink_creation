# Recipe: steemit

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T21:16:58.651Z
- Run: /root/offpage-runner/out/signup/roshan/steemit-20261117-211253

## What happened / how to repeat

No account was created and nothing was published, so there is no public URL and no website link. I stopped at the Steemit signup form. The "Verify you are human" Cloudflare checkbox never ticked, and "Send code" and "Continue" stayed disabled.

Tried:
1. On https://signup.steemit.com/ I clicked "Sign up for free". The form showed Username, Email, a confirmation code field with "Send code", a Cloudflare checkbox and "Continue". There was no Google sign-in option.
2. I typed username "roshan" and email r.osha.n.187323@gmail.com. I tried browser_type by label and by selector, and also clicked the fields at coordinates first. The text shows in the fields, but the page kept saying "Please input your username" and "Please input your email address". The form does not appear to accept the input.
3. I clicked the Cloudflare checkbox at (83,608) about four times. It stayed unticked each time.
4. Clicking "Send code" and "Continue" timed out because both are disabled. I retried after retyping the fields and pressing Tab, with the same result.

Because no code could be sent, I never opened Gmail and never got to onboarding, the logo upload or the article.

Reusable recipe, for a brand where the check does pass:
1. Open {signup_url} and click "Sign up for free".
2. Fill Username with {brand.username} and Email with {brand.email}.
3. Tick the Cloudflare "Verify you are human" box.
4. Click "Send code", open Gmail, copy the code into the confirmation field, then click "Continue".
5. Finish onboarding, then publish an article with the title "{topic}: how {brand.name} keeps Afghanistan connected" and a single link [{anchor}]({brand.url}).

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_type
4. mcp__browser__browser_look
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_type
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_type
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_look
16. mcp__browser__browser_click
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_click
19. mcp__browser__browser_click_xy
20. mcp__browser__browser_press
21. mcp__browser__browser_press
22. mcp__browser__browser_press
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_press
25. mcp__browser__browser_press
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_type
29. mcp__browser__browser_click_xy
30. mcp__browser__browser_type
31. mcp__browser__browser_press
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click
34. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
