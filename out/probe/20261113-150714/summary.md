# Probe summary (2026-11-13 15:10)

7 platforms probed in 3.2 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 2 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 1 (other SSO, invisible checks)
- **Runner skips today:** 0 visible captcha, 1 bot wall
- **Needs a fix to the catalog:** 2; dead sites: 1

| Route | Rows | Meaning |
|---|---:|---|
| `sso_google` | 2 | Sign up with Google offered: unattended via the client's logged-in Chrome profile |
| `sso_other` | 1 | Only other SSO (GitHub/Microsoft/Apple/Facebook/LinkedIn) offered |
| `blocked_botwall` | 1 | Bot wall (Cloudflare/DataDome/Akamai, or a fake 403/404) even in a visible browser: runner skips |
| `needs_review` | 2 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |
| `dead_site` | 1 | Site no longer exists (marked dead in the catalog) |

Signup forms with a phone field: 0. Text flags: none.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## sso_google (2)
Feedspot, Wix

## sso_other (1)
Owler

## blocked_botwall (1)
Medium

## needs_review (2)
Minds, Paragraph

## dead_site (1)
Angelfire
