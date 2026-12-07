# Recipe: figshare

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:46:26.745Z
- Run: /root/offpage-runner/out/signup/roshan/figshare-20261119-034605

## What happened / how to repeat

figshare.com returned a bare "403 Forbidden" page for every request. I tried https://figshare.com/account/register twice and the homepage https://figshare.com/ once, and all three gave the same result. The signup form never loaded, so no account, profile or website link was created. No username was obtained and the link is not visible. Recipe attempted: 1. Open {signup_url}. 2. Look for the Google sign-in or the form. 3. Fill the name, email and bio. Only step 1 was reached, and it was blocked by the 403, which looks like an IP or WAF block. It probably needs a different network or proxy, as described in LOCAL-HANDOFF.md.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
