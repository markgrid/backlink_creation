# Monthly publishing

How to add a client and run one month of articles on the Tier A platforms we can publish to from this repo. Drafts stay drafts until a person removes the `TODO` marker. This command never sets `approved`.

## Add a client

1. Copy `identity/roshan.yaml` to `identity/<client>.yaml`.
2. Replace the brand block with that client's facts, legal name, target URL and anchors. Anchors used for new articles are the brand name, the brand name plus the country, and the site host. Keyword anchors are ignored.
3. A person reviews the pack and sets `approved: true`. Leave no `TODO` in the brand fields.
4. Create `vault/clients/<client>.env` (mode 600, not committed). Put that client's own tokens there. Shared app credentials stay in `.env`: OpenRouter, the Google OAuth client file, `WPCOM_CLIENT_ID`, `WPCOM_CLIENT_SECRET`, `WPCOM_REDIRECT_URI`, and the Tumblr consumer key and secret.
5. Platform tokens in the client file do not fall back to `.env`. A client never posts through another client's account.

Check what is still missing:

```bash
./run onboard --client <client>
```

Onboarding only reports. It does not create accounts. If a site shows a captcha, a phone check or a payment wall, a person does that step.

## Keys by platform

| Platform | Client file |
|---|---|
| mataroa | `MATAROA_API_KEY` |
| netlify | `NETLIFY_TOKEN` |
| gitlab-pages | `GITLAB_TOKEN` |
| vercel | `VERCEL_TOKEN` |
| tumblr | `TUMBLR_OAUTH_TOKEN`, `TUMBLR_OAUTH_TOKEN_SECRET`, `TUMBLR_BLOG` |
| cloudflare-pages | `CF_API_TOKEN`, `CF_ACCOUNT_ID` |
| blogger | `BLOGGER_REFRESH_TOKEN`, `BLOGGER_BLOG_ID` |
| wordpress-com | `WPCOM_SITE` and `WPCOM_ACCESS_TOKEN` or `WPCOM_REFRESH_TOKEN` |
| notion | `NOTION_TOKEN`, `NOTION_PARENT_PAGE_ID` |

Blogger and WordPress.com need one approval in a browser:

```bash
./run oauth --platform blogger --client <client>
./run oauth --platform blogger --client <client> --code <code>

./run oauth --platform wordpress-com --client <client>
./run oauth --platform wordpress-com --client <client> --code <code>
```

The command prints the URL, then writes the token into `vault/clients/<client>.env`. It does not print the token. For Blogger, also set `BLOGGER_BLOG_ID`. For WordPress.com, set `WPCOM_SITE` to the site id or domain (Roshan's site is `roshan834.wordpress.com`).

## Run a month

```bash
./run monthly --client <client> --month 2026-12
./run monthly --client <client> --month 2026-12 --go
```

Without `--go`, this prints three topics (`2026-12-a`, `2026-12-b`, `2026-12-c`) and stops.

With `--go`, it writes the three articles, plus a different wording for each of Mataroa, Netlify, GitLab Pages, Vercel, Tumblr and Cloudflare Pages. The text comes from the identity pack only: one link, a brand or URL anchor, no invented figures. The articles are saved under `articles:` with `review: TODO`, so publish stays closed.

A person reads the articles, deletes the `TODO` lines they accept, and leaves `approved: true`.

Then, once a day:

```bash
./run monthly --client <client> --month 2026-12 --go --public
```

That publishes the one article whose day has arrived (the 4th, the 14th and the 24th), and only on platforms that have this client's keys. It will not publish a fourth item on a platform in the same month, and it will not publish two items on the same platform on the same day. The next day's run picks up the next article.

Links that have been public for at least a day are checked logged out. The check records `rel` and `noindex`. The report is `out/<client>-monthly-<YYYY-MM>.md`.

A dry run of one article, which sends nothing:

```bash
./run publish --client <client> --platform mataroa,netlify,gitlab-pages,vercel,tumblr,cloudflare-pages --article 2026-12-a --dry-run
```

## Own blogs

From `offpage-runner2`:

```bash
python3 -m lanes.own_sites plan --client <client> --month 2026-12
python3 -m lanes.own_sites write --client <client> --month 2026-12 --go
```

This plans three new posts on each of the five sites. Slugs are prefixed with the month. `publish --month` does not run: a paid placement on our blogs must use `rel="sponsored"`, and the live renderer only adds that rel for markgrid.ai. Do not push the llm-blog repo. The sites rebuild when the daily poster commits.

Set `paid_link: false` in a pack only when the placement is not paid. The default is paid, so the link is marked sponsored.

## Checks

```bash
./run selftest
python3 -m lanes.own_sites selftest    # from offpage-runner2
./run check-llm
./run check-publish
```

`check-keys` and `check-publish` read the shared `.env`. Publishing reads the client file.
