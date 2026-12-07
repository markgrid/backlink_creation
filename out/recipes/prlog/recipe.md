# Recipe: prlog

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T15:08:02.424Z
- Run: /root/offpage-runner/out/signup/roshan/prlog-20261118-150651

## What happened / how to repeat

I did not create the PRLog account or profile, so there is no public URL, no username, and no website link on any page. The signup form needs an image captcha that I couldn't read. Its text isn't in the page text, and I couldn't get a screenshot because the tools only return one on errors. Guessing would not have been a real attempt. The form also asks for a verifiable work phone, which I didn't enter, and a time zone, which I didn't pick. I didn't submit it.

Steps tried:
1. Opened https://www.prlog.org/ and clicked "Submit Free Press Release".
2. Clicked "Create Free Press Release Account", which opens /pub/account2.html. PRLog has no Google sign-in, only this form.
3. Filled these fields by label: Email Address = r.osha.n.187323@gmail.com, Business Name = Roshan, Business Type = Telecommunications, Website = https://www.roshan.af/, First Name = Roshan, Last Name = Team, Title or Role = Communications Team. The page's character counters confirmed the text went in.
4. The remaining fields are Work Phone (country code, area code, number), the time zone, the captcha text box and "Create Account".
5. One attempt at the phone field went wrong. My selector typed into the site search box instead and ran a search. I reloaded the form, so it was empty and I refilled it. Clicking "Create Account" with the captcha and phone blank returned no visible error.

Recipe for another brand (the form is the same):
1. Go to https://www.prlog.org/pub/account2.html.
2. Fill Email = {brand.email}, Business Name = {brand.name}, Business Type = {brand.category}, Website = {brand.url}, First Name, Last Name and Title = {brand.author}.
3. Select the country code and enter the phone number, using the phone field inside the form.
4. Pick a time zone.
5. Read the captcha image and type it in. This needs a screenshot.
6. Click Create Account, then confirm any email link from Gmail.
7. Afterwards, add the logo and the website link in the company profile or press room.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_type
10. mcp__browser__browser_type
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_goto
17. mcp__browser__browser_type
18. mcp__browser__browser_type
19. mcp__browser__browser_type
20. mcp__browser__browser_type
21. mcp__browser__browser_type
22. mcp__browser__browser_type
23. mcp__browser__browser_type
24. mcp__browser__browser_click
25. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
