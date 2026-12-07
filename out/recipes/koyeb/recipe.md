# Recipe: koyeb

- Status: blocked_other
- Public URL: (none)
- Username: roshan
- Link added: false
- Saved: 2026-11-17T20:35:08.540Z
- Run: /root/offpage-runner/out/signup/roshan/koyeb-20261117-203340

## What happened / how to repeat

The account was created and signed in, but no public page or website link could be made. The Koyeb console is a placeholder with no way to create a site.

What I did:
1. The script's stop URL had a trailing dot (https://app.koyeb.com/auth/signup.) and returned 404. I opened https://app.koyeb.com/auth/signup instead, which redirected to signin.koyeb.com/sign-up.
2. Clicked "Continue with Google", then chose the {brand.email} account.
3. Typed the Google password when asked and pressed Next. Koyeb accepted it and loaded https://app.koyeb.com/. The account is signed in with the username "roshan".
4. The dashboard shows only the message "Koyeb is joining Mistral! Stay tuned for a revamped Agentic experience. Deploying AI workloads at scale? Let us know…". There is no sidebar navigation, onboarding, plan choice or profile settings.
5. I tried /services/deploy and /services/new. Both loaded as blank pages with no content.

Koyeb has no public profile pages, so there is no public URL. The link to https://www.roshan.af/ is not on any page (link_added false). The user was not asked about a plan or a card, and nothing was paid.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_type
7. mcp__browser__browser_press
8. mcp__browser__browser_look
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_goto
13. mcp__browser__browser_look
14. mcp__browser__browser_goto
15. mcp__browser__browser_look
16. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
