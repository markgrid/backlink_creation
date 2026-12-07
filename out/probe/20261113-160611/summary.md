# Probe summary (2026-11-13 16:07)

6 platforms probed in 1.5 min: visible Chrome.

- **Unattended now or by design:** 0 (API ready, Google account, Google SSO, clean form)
- **Probably unattended, unproven:** 0 (other SSO, invisible checks)
- **Runner skips today:** 0 visible captcha, 0 bot wall
- **Needs a fix to the catalog:** 6; dead sites: 0

| Route | Rows | Meaning |
|---|---:|---|
| `needs_review` | 6 | No signup form found from the homepage: fix the signup URL in catalog/platforms.yaml |

Signup forms with a phone field: 0. Text flags: none.

Caveats: a captcha is often added only on submit, so `form_clean` can still meet one later; headless can over-count bot walls; SSO is detected from button text and auth links.

## needs_review (6)
Bluesky, Discord, Glassdoor, Linktree, WordPress.com, X
