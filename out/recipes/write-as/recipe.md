# Recipe: write-as

- Status: done
- Public URL: https://write.as/roshanaf/network-coverage-how-roshan-keeps-afghanistan-connected
- Username: roshanaf
- Link added: true
- Saved: 2026-11-17T21:02:13.259Z
- Run: /root/offpage-runner/out/signup/roshan/write-as-20261117-210054

## What happened / how to repeat

The article is published and the "Roshan" link to https://www.roshan.af/ shows in the post text. I checked that on the live post page. I did not check the blog home page, the profile picture or the cover image. The account and blog "Roshan" already existed under username roshanaf, signed in by the script. The pricing page says the free plan is "Closed for now", but this account already had a free blog, so I stayed on it and bought nothing.

Public URL: https://write.as/roshanaf/network-coverage-how-roshan-keeps-afghanistan-connected
Username: roshanaf
Post length: 322 words by the editor's count.

The tags line sits in the post body as plain text rather than as site tags.

Recipe:
1. Open https://write.as/me/c/ and confirm the blog {brand.name} exists. If it does not, the account and blog have to be created first.
2. Click "New Post" next to the blog.
3. Click into the editor and type the whole post in Markdown. Start with "# {topic}: how {brand.name} keeps {country} connected", then the body written from the facts, with one link "[{brand.name}]({brand.url})". Add a tags line at the end.
4. Click Publish at the top right. The public post URL then loads.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_goto
7. mcp__browser__browser_goto
8. mcp__browser__browser_click
9. mcp__browser__browser_click_xy
10. mcp__browser__browser_type
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
