# Try-all, article 2026-12-a (26 Nov 2026)

Same article on every platform we can reach. B and C not posted. Short notes so we can fix later.

## Live, link found

| platform | result | url |
|---|---|---|
| mataroa | dofollow, indexed | https://markgridseoops.mataroa.blog/blog/reading-an-operators-own-figures-with-roshan-as-the-example/ |
| netlify | dofollow, indexed | https://roshan-2026-12-a.netlify.app |
| vercel | dofollow, indexed | https://roshan-2026-12-a.vercel.app |
| tumblr | dofollow, indexed | https://www.tumblr.com/kunal789/834347382305095680 |
| cloudflare-pages | dofollow, indexed | https://roshan-2026-12-a.pages.dev |
| dev-to | dofollow, indexed, anchor Roshan | https://dev.to/k_t_5abbe686ef6027cb53c95/a-telecom-operators-coverage-and-subscriber-figures-are-claims-not-an-audit-35ef |
| telegra-ph | dofollow, indexed, anchor Roshan. Page has 3 links to the site (fix later) | https://telegra.ph/A-telecom-operators-coverage-and-subscriber-figures-are-claims-not-an-audit-11-26 |
| gitbook | dofollow, indexed, anchor Roshan. First try failed "site already published"; second try added the page | https://markgrid.gitbook.io/roshan/a-telecom-operators-coverage-and-subscriber...-1/ |
| mastodon | dofollow, indexed. 3 links, anchor is the raw URL not the brand (fix later) | https://mastodon.social/@markgridseoops/117682745372586251 |
| buttondown | link is there, dofollow, but page is noindex | https://buttondown.com/kunaltomar597/archive/a-telecom-operator-s-coverage-and-subscriber-figures-are-cla/ |
| hackmd | link is there, but nofollow ugc and noindex | https://hackmd.io/@markgrid-seo-ops/H1MSIsBJ7x |

## Tried, not a public link yet

| platform | what happened | who fixes it |
|---|---|---|
| gitlab-pages | pipeline failed: GitLab user is not verified. Do not retry until that is done | a person verifies the GitLab account |
| raindrop-io | API said published, public URL is 404 | check if the collection is public |
| hashnode | API needs a paid Pro plan (since 2026-05-13) | buy Pro, or use the browser later |
| notion | token works, parent page is not published to the web, so a public child is refused | in Notion: open the parent, Share > Publish, then rerun |
| blogger | no BLOGGER_REFRESH_TOKEN | `./run oauth --platform blogger --client roshan` |
| wordpress-com | no WPCOM_SITE and no access token | oauth, then set site to roshan834.wordpress.com |
| codeberg-pages | token rejected: missing scope read:user (and repo write) | new token with repo scope, then a publisher |

## Not tried (nothing to log in with, or a person has to click)

- No keys: Render, Neocities, SourceHut, GitHub Pages, LiveJournal, Hatena. Hatena also needs a captcha, so no signup from here.
- Browser only, no API: Google Sites, Strikingly, SimDif, Carrd.
- Own blogs (5 sites, drafts already written): not published. A paid client link has to be rel=sponsored, and the live renderer only does that for markgrid.ai. Do not push llm-blog until that changes.
- Fix-list platforms left alone.
