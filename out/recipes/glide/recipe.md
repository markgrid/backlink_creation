# Recipe: glide

- Status: blocked_other
- Public URL: (none)
- Username: roshan
- Link added: false
- Saved: 2026-11-17T20:39:02.471Z
- Run: /root/offpage-runner/out/signup/roshan/glide-20261117-203605

## What happened / how to repeat

The page exists but cannot be made public, so there is no public URL and the link is not publicly visible. Glide is now an AI "GlideOS" workspace, not a page host. The account (r.osha.n.187323@gmail.com, org "Roshan", username shown as "roshan") already existed and was signed in. An earlier chat had built roshan.html with the title "Roshan", three paragraphs and one link "Roshan" → https://www.roshan.af/. I confirmed the link shows in the logged-in preview. The logo image shows as broken in the preview. I did not retry or fix the logo, because the page cannot be published anyway.

Steps tried:
1. Clicked "Get started" on glideapps.com. It went to id.glideapps.dev and landed straight in the dashboard (os.glideapps.dev), already logged in.
2. Opened the chat "Roshan communications website", then the roshan.html artifact tab.
3. Clicked Share, then the "Access settings" dropdown. It offers "Only members of Roshan" (selected) and "Anyone can open – Public file link", which is greyed out and marked "Coming soon". The only other option is the upgrade plan, which I declined.
4. The artifact's link-copy icon only copies a private in-workspace link.

Reusable recipe: (1) Open {site}, click Get started and sign in with Google as {brand.email}. (2) Chat prompt: "Build a single-page public website about {brand.name} with logo, 3 paragraphs from {brand.bio}, one link {brand.url} with text {brand.name}". (3) Open the roshan.html artifact, click Share, open Access settings and look for a public option. It is currently unavailable.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_look
6. mcp__browser__browser_click
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_click
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
