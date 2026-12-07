# Recipe: orcid

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-19T03:56:53.887Z
- Run: /root/offpage-runner/out/signup/roshan/orcid-20261119-035632

## What happened / how to repeat

I stopped before creating an account. The script's last page was https://orcid.org/404, so I opened https://orcid.org/register. It loaded the "Create your ORCID iD" form (Step 1 of 5: given names, family names, primary email). The form says: "Per ORCID's terms of use, you may only register for an ORCID iD for yourself." ORCID iDs are for individual researchers. Roshan is a company, so registering it would break the site's terms. No account, profile or website link was created, and I filled in nothing. Steps tried: 1. Opened {signup_url}. 2. Read the form and its terms notice. 3. Stopped. If you want a presence on ORCID, a named individual at {brand.name} would have to register under their own name.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_look
3. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
