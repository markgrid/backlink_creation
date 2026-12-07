# Recipe: gelbe-seiten

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T14:41:23.926Z
- Run: /root/offpage-runner/out/signup/roshan/gelbe-seiten-20261118-143636

## What happened / how to repeat

I did not create the listing. Gelbe Seiten only accepts German business addresses, and Roshan's Kabul postal code (1001) is rejected. I did not enter a made-up German postcode, because that would misstate where the company is.

What I tried:
1. Opened https://www.gelbeseiten.de/ and clicked "Firmeneintrag erstellen", which leads to /starteintrag.
2. Declined the cookie banner. The free "Grundeintrag" option has an "Eintragen" button, which I clicked to reach /starteintrag/form?step=1.
3. Ticked "Ich möchte mein eigenes Unternehmen eintragen" and clicked Weiter to reach step 2/12.
4. Typed "Roshan" as the company name (the field showed a green tick) and 1001 as the postal code.
5. The Weiter button stayed greyed out and could not be clicked. The form needs a 5-digit German PLZ.

No account or login was needed to get this far. No listing, profile or website link exists, and there is no public URL or username.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_click
11. mcp__browser__browser_click
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_click
14. mcp__browser__browser_click
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_click
18. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
