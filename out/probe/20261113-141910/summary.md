# Probe summary (2026-11-13 14:23)

8 platforms probed in 3.9 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 3 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 0 (other SSO, invisible checks)
- **Runner skips today:** 0 visible captcha, 2 bot wall
- **Needs a fix to the catalog:** 3

| Route | Rows | Meaning |
|---|---:|---|
| `api_ready` | 1 | API credentials already in backlink-runner/.env |
| `google_account` | 1 | The product is a Google account itself (Sites, Docs, Drive...): the client's Google profile is the account |
| `form_clean` | 1 | Plain signup form, no captcha seen: unattended form fill + catch-all inbox |
| `blocked_botwall` | 2 | Bot wall before any page loads (in headless): re-probe with --headed |
| `needs_review` | 1 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |
| `unreachable` | 2 | Page failed to load |

Signup forms with a phone field: 0. Text flags: none.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## api_ready (1)
Dev.to

## google_account (1)
Google Sites

## form_clean (1)
PRLog

## blocked_botwall (2)
GitHub Pages, Medium

## needs_review (1)
Bear Blog

## unreachable (2)
Eventbrite, Wix
