# Recipe: over-blog

- Status: failed
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T21:30:44.508Z
- Run: /root/offpage-runner/out/signup/roshan/over-blog-20261117-211659

## What happened / how to repeat

The site did not load, so no account, article or link was created. Tries: 1) browser_look failed on the CDP connection (timeout). 2) goto https://www.over-blog.com/ timed out after 90s. 3) goto https://www.over-blog.com/ again returned chrome-error ERR_TIMED_OUT ("www.over-blog.com took too long to respond"). 4) goto https://over-blog.com/ timed out after 90s. The cause is likely network, proxy or Cloudflare. It needs a proxy or a retry later. Recipe once the site loads: 1. Open {signup_url}. 2. Sign in with Google as {brand.email}, or fill the signup form. 3. Confirm by email if asked. 4. Pick a username from {brand.username_options}, with display name {brand.name} and the free plan. 5. Upload {brand.logo}. 6. Create one article titled "{topic}: how {brand.name} keeps Afghanistan connected" with a body of 300-500 words and one link {brand.url} with anchor text {brand.name}. 7. Publish and check the link on the public page.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
