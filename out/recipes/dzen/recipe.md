# Recipe: dzen

- Status: blocked_phone
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T20:32:32.904Z
- Run: /root/offpage-runner/out/signup/roshan/dzen-20261118-203115

## What happened / how to repeat

Dzen has no Google or email sign-in, so no account or article was made and there is no public URL, username or website link. The login dialog offers only a phone number or Yandex ID. 1. On dzen.ru I clicked "Войти" and then "Войти через Яндекс ID". 2. The Yandex ID page offered only Email (an existing Yandex login), Phone number, QR code, or Create ID. 3. I clicked Create ID, chose "For myself", and clicked Continue. I then clicked "Not now" on the Gosuslugi verification offer. 4. The registration page that followed asked only for a phone number (+91 placeholder). Its only alternative, "Other login method", led back to the login page. No email-only or Google registration path was shown. Phone verification is required and I have no phone number to use, so I stopped. Reusable recipe: 1. Open {site}. 2. Click Войти, then Войти через Яндекс ID. 3. Click Create ID, then For myself, then Continue. 4. Click Not now. 5. The page requires a phone number, so the run is blocked for any brand ({brand.email} cannot be used).

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_click
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
