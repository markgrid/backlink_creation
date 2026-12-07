# Recipe: upcity

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:48:40.626Z
- Run: /root/offpage-runner/out/signup/roshan/upcity-20261118-144314

## What happened / how to repeat

upcity.com did not load, so I created no account or profile and there is no public URL, username or website link. 1. The script's goto to https://upcity.com/claim timed out after 90s. 2. I retried https://upcity.com/claim, which timed out again. 3. https://upcity.com/ failed with ERR_CONNECTION_TIMED_OUT ("took too long to respond"). 4. https://www.upcity.com/claim failed with DNS_PROBE_FINISHED_NXDOMAIN. Retry later or through a working proxy, following LOCAL-HANDOFF.md. Recipe once the site loads: 1. Open {signup_url}. 2. Choose Google sign-in with {brand.email}, or fill the form. 3. Enter {brand.name}, {brand.url} and {brand.bio} in the listing. 4. Pick the free plan. 5. Upload the logo. 6. Check that the public listing shows the {brand.url} link.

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
