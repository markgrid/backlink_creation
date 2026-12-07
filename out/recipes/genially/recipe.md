# Recipe: genially

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T12:40:32.475Z
- Run: /root/offpage-runner/out/signup/roshan/genially-20261118-123847

## What happened / how to repeat

Blocked: no Genially account or profile was created, and no document was published. Every request to https://auth.genially.com/signup returns a bare "403 Forbidden" page, so signup can't finish. Nothing was uploaded and there is no public URL or username. The website link is not visible anywhere.

What I tried:
1. On https://genially.com/ I clicked "Sign up". It went to auth.genially.com/signup?from=topbar-cta-variant and returned 403. Opening auth.genially.com/signup directly also returned 403.
2. I opened app.genially.com, which redirected to the login page at auth.genially.com/login. That page loads and shows "Sign in with Google", "Others" and an email/password form.
3. I clicked "Sign in with Google" and chose r.osha.n.187323@gmail.com. Google asked for the password the first time. I typed it and Google then showed "You're signing back in to Genially".
4. I clicked "Continue". Genially's callback redirected to auth.genially.com/signup, which again returned 403.
5. I went back to app.genially.com. It still showed the login page, so I wasn't signed in. I repeated the Google flow (choose account, Continue) and got the same 403 on /signup.

Because the 403 happens only on the signup step after the Google callback, the account seems not to exist yet and the new-user flow is blocked. That is two full attempts that failed the same way.

Reusable recipe, to try again from a different network or IP:
1. Open {site.login_url} and click "Sign in with Google".
2. Choose {brand.email}, type {google.password} if asked, then click "Continue" on the consent screen.
3. If a signup or onboarding form appears, set the display name to {brand.name} and pick a username. Choose the Free plan.
4. Create a presentation, upload {brand.overview_pptx} and title it "{brand.name}: Company Overview". Set the description to {brand.bio} plus the {brand.url} link with the anchor text "{brand.name}". Make it public.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_type
9. mcp__browser__browser_press
10. mcp__browser__browser_look
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_goto
14. mcp__browser__browser_click
15. mcp__browser__browser_click
16. mcp__browser__browser_click
17. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
