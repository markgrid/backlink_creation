# Recipe: dreamwidth

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-17T21:45:16.750Z
- Run: /root/offpage-runner/out/signup/roshan/dreamwidth-20261117-214450

## What happened / how to repeat

The Dreamwidth signup page returned a plain "403 Forbidden" every time, so no account, profile or article was made and there is no public URL or username. The homepage https://www.dreamwidth.org/ loads normally. Steps tried: 1) Reloaded https://www.dreamwidth.org/create and got 403. 2) Opened the homepage and clicked "Create Free Account", which went to /create and got 403. 3) Tried /create?code= and got 403. The block looks like it is applied to the /create path (possibly by IP or bot filtering). It is not a phone or paid-plan requirement. The website link is not visible anywhere because nothing was published.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_click
5. mcp__browser__browser_goto
6. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
