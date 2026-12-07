# Recipe: tilda

- Status: blocked_phone
- Public URL: (none)
- Username: Roshan
- Link added: false
- Saved: 2026-11-17T19:36:55.139Z
- Run: /root/offpage-runner/out/signup/roshan/tilda-20261117-193411

## What happened / how to repeat

Tilda won't publish the page without phone verification. The page is built but not public, so there is no public URL and the website link is not live. Username: none on this site (the account name is "Roshan"). Draft editor: https://tilda.cc/page/?pageid=392455103. Project: https://tilda.cc/projects/?projectid=58968103.

I did not cross-check the draft against the brand text. It has a cover, the title "Roshan: how Roshan keeps Afghanistan connected", the logo and the line "For data plans, voice bundles and 4G coverage, visit Roshan Afghanistan." I never saw the 2-4 paragraphs. The editor text I read showed no body text.

What I tried:
1. On https://tilda.cc/registration/ I filled the name, email {brand.email} and a password, then clicked Sign up. The site said the email already exists, so the account had been created earlier by the script.
2. I opened https://tilda.cc/login/. It went straight to the dashboard, already logged in. The project "Roshan" already existed, with a Blank page that already had cover content.
3. I clicked Publish in the page editor. Tilda said "Please set the site URL address", with a .tilda.ws subdomain field.
4. In Site Settings > General I tried to change the subdomain to "roshan" and clicked Save changes. The subdomain stayed as twenty-directed-pheasant.tilda.ws, so the site already had a free subdomain.
5. I reopened the page editor and clicked Publish again. The popup said "Something went wrong. Please verify your phone number to publish the page."
6. Site Settings > Domain offers a custom domain only on paid plans (a trial is offered), which I declined.

Recipe for another brand:
1. Open the signup URL and fill name {brand.name}, email {brand.email} and a password, then click Sign up. If the email is already registered, open /login/.
2. On the dashboard, open the project and click the Blank page.
3. Fill the page blocks with the title, the {brand.bio} paragraphs, the logo and one link "{brand.url}" with the text "Roshan Afghanistan".
4. In Site Settings > General, set the custom subdomain to {brand.handle}.
5. Click Publish. It needs a verified phone number, so this stops with blocked_phone.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_type
3. mcp__browser__browser_type
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_type
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click_xy
14. mcp__browser__browser_look
15. mcp__browser__browser_click
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_look
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_click
22. mcp__browser__browser_click
23. mcp__browser__browser_click_xy
24. mcp__browser__browser_type
25. mcp__browser__browser_click
26. mcp__browser__browser_goto
27. mcp__browser__browser_look
28. mcp__browser__browser_goto
29. mcp__browser__browser_click
30. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
