# Probe summary (2026-11-13 14:26)

5 platforms probed in 2.5 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 2 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 0 (other SSO, invisible checks)
- **Runner skips today:** 0 visible captcha, 2 bot wall
- **Needs a fix to the catalog:** 1

| Route | Rows | Meaning |
|---|---:|---|
| `sso_google` | 2 | Sign up with Google offered: unattended via the client's logged-in Chrome profile |
| `blocked_botwall` | 2 | Bot wall before any page loads (in headless): re-probe with --headed |
| `needs_review` | 1 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |

Signup forms with a phone field: 0. Text flags: none.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## sso_google (2)
Eventbrite, Wix

## blocked_botwall (2)
GitHub Pages, Medium

## needs_review (1)
Bear Blog
