# Task: fix Roshan's existing backlinks (fix pass)

You are working in the `offpage-runner` project (sibling folder `offpage-cursor/` holds the Cursor signup driver and browser MCP). Your job is to **repair links on accounts and pages that already exist** for the client Roshan, so each one becomes a real, clickable, public backlink to **https://www.roshan.af/**. You are not creating a new backlink campaign.

## 1. Read these first

1. `CLAUDE.md` and `LOCAL-HANDOFF.md`: project rules, the Roshan Google account, and where Chrome profiles live.
2. `out/roshan-fix-list.md`: **the work list.** 102 rows in 7 groups, from Yash's audit of 19 Nov 2026. Each row has a ref (N1, P20 ...), platform, problem and the URL on record.
3. `out/Roshan-backlinks-share.md`: the original list of 147 Roshan links (same N/P refs).
4. `identity/roshan.yaml`: approved brand name, description, facts, logo and assets. **Use only these texts and facts.**
5. `out/recipes/<platform>/recipe.md`: how each account was created (username, profile URL, notes), where one exists.

## 2. Rules (must follow)

- **Never print, log, paste or commit any secret.** Passwords and keys stay in `vault/` and `.env`. Read them only to log in.
- **Use only the existing Roshan accounts.** Do not create new accounts, except to rebuild a deleted page on a platform where the old account is gone. Note that in the results.
- **Link:** the full URL `https://www.roshan.af/`. Put it in the profile's **Website** field when there is one, otherwise as a real hyperlink in the bio or post. A bare `roshan.af` in text is **not** a link.
- **Anchor text:** brand or URL only: `Roshan`, `Roshan Afghanistan`, `roshan.af` or the URL. No keyword anchors.
- **Content:** real, complete and from `identity/roshan.yaml`. No thin or spammy pages, no invented facts or numbers. Several Roshan pages were deleted by platforms for looking thin. SourceHut suspended the account as spam.
- **Stop and hand to a person** if any page shows a captcha, Cloudflare or "verify you are human" check, a phone/SMS check, a payment wall, or an account suspension. Do **not** use captcha-solving services, fingerprint spoofing, throwaway phone numbers or proxies to get past these. Mark the row `needs_human` with the reason and move on.
- **Pace:** work through items one at a time. No bulk re-posting.
- **Do not change** any other repo files except the two output files below.

## 3. Order of work

Do the groups in this order. The quickest wins come first.

1. **Group 4: wrong URL (5).** Log in, find the **public** profile URL, and confirm the link is on it. For Google Business Profile, get the public Maps/Search listing URL, not the dashboard.
2. **Group 1: plain text (14).** Edit the profile or page and replace the text with a clickable link.
3. **Group 7: small fixes (4).**
   - Hotfrog: change the location to Kabul.
   - Bubble: publish the live app and record the live URL.
   - Audiomack: make the website link visible, not folded.
   - Pinterest: check only.
4. **Group 3: broken (16).** Log in and look for the real public URL first. If the page or item was deleted, rebuild it once with full content, then record the new URL.
5. **Group 2: no link (28).** Add the website link. If the platform has **no public website field and no way to put a link in content**, mark the row `no_link_possible` and do not retry. Vimeo, Flipboard, Mix and Symbaloo showed no field before.
6. **Group 6: not verified (13).** Log in, find the page URL and record it. Then do the normal check.
7. **Group 5: noindex (22).** Complete the profile: photo, full bio, website and at least one real item. Then re-check. If noindex stays, mark `noindex_remains`. That is acceptable.

## 4. How to verify every row (required)

After each fix, check the **public page while logged out**, in a fresh incognito window or by a plain HTTP fetch plus a headless check. A row is `fixed` only if all of these are true:

- The page returns **HTTP 200**, not a login page or redirect to signup.
- There is an `<a>` tag whose `href` points to `roshan.af`.
- Record the link's `rel` value: `follow` if empty, otherwise `nofollow` / `ugc` / `sponsored`.
- Record **noindex** if the page has `<meta name="robots" content="...noindex...">` or an `X-Robots-Tag: noindex` header.

The existing check scripts are a good model: `out/mycheck.json` was produced by a logged-out fetch and a Chrome check of the same four things.

## 5. Output

Write results to **`out/roshan-fix-results.csv`**, one row per ref. Update it as you go, so the work can resume.

```
ref,platform,group,old_url,new_public_url,status,link_found,rel,noindex,anchor_text,notes,checked_at
```

`status` is one of these:

| Status | Meaning |
|---|---|
| `fixed` | Link verified logged out |
| `already_ok` | Link was fine when re-checked |
| `rebuilt` | Deleted page made again and verified |
| `noindex_remains` | Link fixed, but the page is still noindex |
| `no_link_possible` | The platform has no place for a public link |
| `needs_human` | Captcha, bot check, phone, payment or suspension; say which in notes |
| `gone` | The site or account no longer exists |
| `skipped` | Give the reason in notes |

When finished, also write **`out/roshan-fix-summary.md`** with:
- counts per status;
- the list of `needs_human` rows with the exact blocker and the page URL, so a person can finish them;
- the final list of verified links: ref, platform, public URL, rel and noindex.

## 6. Done when

Every one of the 102 refs in `out/roshan-fix-list.md` has a row in `out/roshan-fix-results.csv` with a final status, and the summary file exists. Do not mark anything `fixed` without the logged-out check in section 4.
