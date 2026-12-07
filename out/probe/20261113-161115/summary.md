# Probe summary (2026-11-13 16:18)

13 platforms probed in 7.7 min: headless Chrome, bot-walled and failed rows re-checked in visible Chrome.

- **Unattended now or by design:** 3 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 0 (other SSO, invisible checks)
- **Runner skips today:** 0 visible captcha, 1 bot wall
- **Needs a fix to the catalog:** 9; dead sites: 0

| Route | Rows | Meaning |
|---|---:|---|
| `sso_google` | 3 | Sign up with Google offered: unattended via the client's logged-in Chrome profile |
| `blocked_botwall` | 1 | Bot wall (Cloudflare/DataDome/Akamai, or a fake 403/404) even in a visible browser: runner skips |
| `needs_review` | 9 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |

Signup forms with a phone field: 0. Text flags: none.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## sso_google (3)
Academia.edu, Eventbrite, Reddit

## blocked_botwall (1)
SlideShare

## needs_review (9)
Bluesky, Discord, Glassdoor, Linktree, Mixcloud, Wistia, WordPress.com, X, Yola
