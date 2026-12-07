# Recipe: das-oertliche

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:41:02.295Z
- Run: /root/offpage-runner/out/signup/roshan/das-oertliche-20261118-143638

## What happened / how to repeat

I did not create a listing on das-oertliche. The free "Grundeintrag" form only accepts German addresses, so Roshan's Kabul address can't be entered. I did not enter a made-up German postcode, because that would put false data on a public listing. No account was created and no website link was placed.

What I tried:
1. On https://www.dasoertliche.de/ I clicked "Kostenfreier Eintragsservice". That opened services.dasoertliche.de/services/schnupperpaket/sp/, which offers a free Grundeintrag (0 €), a paid Starteintrag and a Premium listing.
2. I clicked "Los geht's" on the free Grundeintrag. This opened "Schritt 1 von 4 Unternehmensdaten".
3. A cookie consent banner was blocking the form. I clicked "Ablehnen" to decline it.
4. I filled Firmenname "Roshan", street "Across Shahr-e-Naw Park" with house number "PD10", and postcode/city "1001" / "Kabul".
5. The postcode field turned red, so 1001 was rejected (German postcodes have 5 digits). The phone fields, website, email, social URL fields, Branche and the "weiter" button all stayed greyed out and disabled.

There is no Google sign-in on this flow, and the page showed no account or profile step before the 4-step form. Only the first form step was reachable.

Recipe for another brand:
1. Open {site.url} and click "Kostenfreier Eintragsservice".
2. Click "Los geht's" under the free Grundeintrag.
3. Click "Ablehnen" on the cookie banner.
4. Fill Firmenname {brand.name}, street and house number from {brand.address}, and postcode and city. A valid 5-digit German postcode is needed or the later fields stay disabled.
5. Then fill the phone, Website {brand.url}, E-Mail {brand.email} and Branche fields, and click "weiter".

Steps 4 and 5 only work for brands with a German address.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_type
7. mcp__browser__browser_type
8. mcp__browser__browser_type
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_type
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_type
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_look
22. mcp__browser__browser_type
23. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
