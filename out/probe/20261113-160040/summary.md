# Probe summary (2026-11-13 16:05)

10 platforms probed in 5.3 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 2 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 1 (other SSO, invisible checks)
- **Runner skips today:** 0 visible captcha, 0 bot wall
- **Needs a fix to the catalog:** 7; dead sites: 0

| Route | Rows | Meaning |
|---|---:|---|
| `sso_google` | 2 | Sign up with Google offered: unattended via the client's logged-in Chrome profile |
| `form_invisible_check` | 1 | Form with an invisible/background check script (reCAPTCHA v3, Turnstile managed...): try unattended, outcome unproven |
| `needs_review` | 7 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |

Signup forms with a phone field: 0. Text flags: none.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## sso_google (2)
Academia.edu, Eventbrite

## form_invisible_check (1)
SlideShare

## needs_review (7)
Bluesky, Discord, Glassdoor, Linktree, Reddit, WordPress.com, X
