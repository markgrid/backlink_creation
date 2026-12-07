# Recipe: 2gis

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T19:34:30.943Z
- Run: /root/offpage-runner/out/signup/roshan/2gis-20261118-193326

## What happened / how to repeat

No 2GIS listing was created. The signup is not open to Roshan. account.2gis.com has only an email/phone + password login and a "СберБизнес ID" option, with no Google sign-in. Registration starts with "Укажите населенный пункт" (specify your city). I typed "Kabul" and "Кабул" and the page said "Такого города пока нет в 2ГИС" (this city isn't in 2GIS yet), so registration can't continue. I didn't pick an unrelated city because that would put false listing data on the site.
Steps tried:
1. Open https://account.2gis.com/.
2. Click "Зарегистрироваться" (Register).
3. In the city field, type {brand.city}, in both Latin and Cyrillic.
4. The page returned the "city not in 2GIS" error.
Public URL: none. Username: none. Website link visible: no.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_type
8. mcp__browser__browser_look
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
