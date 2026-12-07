# Browser API sweep log

**Session:** 2026-03-19 (continued sweep)  
**Identity:** `kunaltomar597@gmail.com`  
**Tools:** Chrome DevTools MCP, `scripts/patch_env.py`, `save_clip.sh`

Credentials are stored in `backlink-runner/.env` (mode 600). No secret values are recorded in this file.

## Newly saved (continued session, same day)

| Platform | Env keys | Notes |
|----------|----------|--------|
| GitBook | `GITBOOK_API_KEY` | Developer tools → Create API token (`markgrid-backlink-runner`). |
| Mastodon | `MASTODON_*` | `markgridseoops@mastodon.social`; OAuth app id 9444240; access token issued at app creation. |

## Newly saved (earlier this session)

| Platform | Env keys | Notes |
|----------|----------|--------|
| Cloudflare Pages | `CF_API_TOKEN`, `CF_ACCOUNT_ID` | Custom token `markgrid-backlink-runner-pages` (Workers + **Cloudflare Pages: Edit**). Account ID from dashboard URL. |
| Raindrop.io | `RAINDROP_CLIENT_ID`, `RAINDROP_CLIENT_SECRET`, `RAINDROP_TEST_TOKEN`, `RAINDROP_USER_ID` | Existing integration app `markgrid-backlink-runner`; test token created. |
| Buttondown | `BUTTONDOWN_API_KEY` | Account already logged in; primary API key copied to `.env`. |
| Vimeo | `VIMEO_CLIENT_ID`, `VIMEO_CLIENT_SECRET` | Dev app `markgrid-backlink-runner` (app id 558072). Upload permission **under review**; personal access token not generated yet. |

## Per-platform status (pending lane)

| Platform | attempt_status | credential_status | Blocker / next step |
|----------|----------------|-------------------|---------------------|
| **Cloudflare Pages** | done | ready | — |
| **Raindrop.io** | done | ready | — |
| **Buttondown** | done | ready | — |
| **Vimeo** | done | partial | OAuth app + secret saved; complete “Generate access token” after upload review if needed. |
| **WordPress.com** | done | partial | OAuth app exists; still needs site + user token (unchanged). |
| **Blogger** | done | partial | Google OAuth client on disk; refresh token still needed (unchanged). |
| **Disqus** | blocked | partial | Google sign-in + TOS OK; **API app registration blocked by reCAPTCHA** (form prefilled, not submitted). |
| **Flickr** | blocked | none | No account on this email; sign-up/login hit **reCAPTCHA** / invalid password. |
| **Imgur** | pending | none | Not completed (navigate to https://api.imgur.com/oauth2/addclient after Imgur login). |
| **Mastodon** | done | ready | See table row above (continued session). |
| **Bluesky** | blocked | none | No existing account; email/password entered; **DOB spinbuttons** need manual step or host sign-up; then create app password. |
| **GitBook** | done | ready | `GITBOOK_API_KEY` saved from Developer tools (MarkGrid org). |
| **Mastodon** | done | ready | Account `markgridseoops`; OAuth app + access token in `.env` (signup DOB scripted; email confirmed). |
| **GitHub Pages** | blocked | none | PAT creation **blocked by passkey** (unchanged). |
| **Diigo** | blocked | none | Premium upsell / account settings 404; API access typically paid. |
| **Coda** | blocked | none | Redirect to Coda/Superhuman login; no API token obtained. |
| **Pastebin** | pending | none | Not attempted; API often requires **Pro**. |
| **Dailymotion** | pending | none | Not attempted this session. |
| **Eventbrite** | pending | none | Not attempted this session. |
| **Archive.org** | pending | none | Not attempted; S3 keys via IA account settings. |
| **Podbean** | pending | none | Not attempted. |
| **Spreaker** | pending | none | Not attempted. |
| **Hive Blog** | pending | none | Not attempted; WIF keys, not classic REST blog API. |
| **PeakD** | pending | none | Depends on Hive credentials. |

## Already complete (unchanged this session)

Dev.to, Hashnode, Tumblr, HackMD, Notion, Netlify, Vercel, Codeberg, GitLab Pages, Telegra.ph, Mataroa — credentials present from prior work.

## Skips / known blocks (lane policy)

- **Write.as** — paid signup (`blocked`).
- **GitHub Pages** — passkey PAT (`blocked`).
- **Pinterest, YouTube, Neocities** — `skip`.

## Follow-ups (human)

1. **Disqus / Flickr:** Complete reCAPTCHA once; finish API app registration.
2. **Mastodon / Bluesky:** Finish signup (DOB + email verify); Mastodon app registration + Bluesky app password.
3. **Vimeo:** Generate authenticated access token when upload scope approved.
4. **GitBook:** Finish org setup → developer settings → API token.
5. **Imgur, Dailymotion, Eventbrite, Archive.org, Podbean, Spreaker, Pastebin:** Continue browser signup or note paid tiers.
6. **WordPress.com / Blogger:** Complete OAuth token exchange (Google callback / WP user token).
7. **Gmail tab 26:** Possible pending account activation email — check for Mastodon/Flickr/Bluesky verifications.

## Env hygiene

- `patch_env.py` requires an **even count** of `KEY=VAL` pairs; use a harmless second pair when setting one key.
- `CF_DUMMY` placeholder was removed after setting `CF_ACCOUNT_ID`.
