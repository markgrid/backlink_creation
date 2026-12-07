# Recipe: saashub

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T13:16:04.237Z
- Run: /root/offpage-runner/out/signup/roshan/saashub-20261118-131201

## What happened / how to repeat

No account was created, so there is no profile, no public URL and no username. The link is not visible anywhere. SaaSHub's register form is blocked by an hCaptcha drag puzzle that I can't complete with the tools I have.

What I tried:
1. The script's URL https://www.saashub.com/users/sign_up returns a 404. The real signup page is https://www.saashub.com/register, reached from the home page by clicking "Register".
2. The form has Email, Username, Password, Confirmation, a weekly-report checkbox and an hCaptcha box. There is no Google sign-in. I filled in r.osha.n.187323@gmail.com, username "roshan" and a password I made up. The typed text showed up as masked characters in the Confirmation field. I did not check "Send me the weekly report".
3. I clicked the "I am human" box. hCaptcha then showed "Please drag the segments on the right to complete the line". It needs drag-and-drop, and I only have click tools.
4. I clicked the refresh and Skip buttons twice. Each time I got a new drag puzzle of the same type.
5. Clicking the Register submit button timed out because the captcha overlay covers it.

Recipe for another brand once the captcha can be passed:
1. Open https://www.saashub.com/ and click "Register" (the URL is /register).
2. Fill Email={brand.email}, Username={brand.username}, Password and Confirmation with a strong password.
3. Solve the hCaptcha, then click the green Register button.
4. Confirm the email from Gmail if SaaSHub sends a message.
5. Click "Submit Product" and fill in name {brand.name}, website {brand.url}, description {brand.bio}, a Telecommunications category, and the logo.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_type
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
16. mcp__browser__browser_type
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_look
19. mcp__browser__browser_press
20. mcp__browser__browser_click
21. mcp__browser__browser_click_xy
22. mcp__browser__browser_look
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_click
25. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
