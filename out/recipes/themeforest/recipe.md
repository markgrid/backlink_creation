# Recipe: themeforest

- Status: blocked_challenge
- Public URL: (none)
- Username: roshan
- Link added: false
- Saved: 2026-11-19T03:26:35.168Z
- Run: /root/offpage-runner/out/signup/roshan/themeforest-20261119-032509

## What happened / how to repeat

The Envato account is created, but the ThemeForest profile has no name, bio, logo or website link. Every themeforest.net page I tried (/, /user/roshan) stayed on a Cloudflare "Just a moment... Performing security verification" page. No checkbox appeared, and about 5 loads and re-checks never cleared it. The only profile editor I reached, account.envato.com/account/edit, has first name, last name, email and username only, with no bio, logo or website field.

Account status: signed up with Google as r.osha.n.187323@gmail.com. The dashboard shows "Free account", and the username is "roshan". The Google password was needed and used. The public URL would be https://themeforest.net/user/roshan, but I could not load it. The website link is not added and not visible.

Steps tried (recipe):
1. Open https://account.envato.com/sign_up. The script left the URL with a trailing dot, which returned a 404, so I removed the dot.
2. Click "Continue with Google", then click the {brand.email} account.
3. Type the Google password {google.password} and click Next.
4. On the consent screen, click Continue. This lands on the account.envato.com dashboard as a Free account.
5. Click "Edit profile". It shows first name, last name, email and username only, and the username is already "roshan".
6. Go to https://themeforest.net/user/{username} to edit the public profile. Cloudflare blocked it.

To finish by hand: from an unblocked browser or proxy, open themeforest.net, go to Profile settings, upload {brand.logo}, enter {brand.bio} and add {brand.url} with the anchor text "{brand.name} Afghanistan".

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_goto
11. mcp__browser__browser_look
12. mcp__browser__browser_look
13. mcp__browser__browser_goto
14. mcp__browser__browser_look
15. mcp__browser__browser_goto
16. mcp__browser__browser_look
17. mcp__browser__browser_goto
18. mcp__browser__browser_look
19. mcp__browser__browser_look
20. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
