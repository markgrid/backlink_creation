# Roshan — fix 42 no-clickable backlinks

Source: Roshan Backlink Audit Status Report (19 Nov 2026), section 6.
Use with Cursor Automation / browser agent.

## Goal
Make each existing Roshan profile/page show a **clickable** hyperlink to `https://www.roshan.af/`.

## Pass / fail
- **Pass:** logged-out visitor can click a link that goes to `https://www.roshan.af/`.
- **Fail:** plain text only, mailto only, missing, or private/editor URL.

## Priority
- **P1 (14 plain text + Site123 email):** easiest — edit Website/bio.
- **P2 (missing website field):** add Website if the platform allows.
- **P3:** Coda (maybe dead), Firefox Add-ons / Unity if no website field → `cannot_fix`.

## Files
- Queue: `roshan-fix-42-no-link.csv`
- Merged into master list: `ayautomate-backlink-sites.csv` / `.md`
- Review annotations: `backlink-sites-review.csv`

## Brand pack
Use `identity/roshan.yaml`. Never invent facts. Stay on free plan.

## Roshan audit — fix no-clickable links (42)

From *Roshan Backlink Audit — Status Report* (19 Nov 2026), section 6. These pages load but have **no clickable hyperlink** to `https://www.roshan.af/` (plain text, email-only, or missing).

**Automation rules for Cursor agent:**
1. Action = `FIX_EXISTING` (use existing Roshan account; do not create a new one unless the profile is gone).
2. Target URL must be exactly `https://www.roshan.af/` (not bare `roshan.af`, not mailto).
3. After save, open the public URL **logged out** and confirm a real clickable link.
4. If the platform has no Website field → mark `cannot_fix` and move on.
5. Many rows are also noindex — still fix the hyperlink; indexation is a later step.

|Ref|Site|Issue|Also noindex?|Existing live URL|What the agent must do|
|---|---|---|---|---|---|
|N1|99designs|plain_text|yes|https://99designs.com/profiles/roshanaf|FIX_EXISTING: Log into existing 99designs account. Edit profile Website/bio so full https://www.roshan.af/ is a clickable hyperlink (not plain text). Save. Open profile logged out and confirm <a href> to roshan.af. Do not create a new account.|
|N2|Adobe Community|plain_text|yes|https://community.adobe.com/members/graceful-coconut15b1-4535463|FIX_EXISTING: Edit Adobe Community member profile → Website/bio → set https://www.roshan.af/ as real hyperlink. Verify logged out. No new account.|
|N3|Airtable Community|plain_text|yes|https://community.airtable.com/members/roshanaf-111125|FIX_EXISTING: Edit Airtable Community profile Website/bio → https://www.roshan.af/ hyperlink. Verify logged out. No new account.|
|N4|Airtable Universe|plain_text|yes|https://airtable.com/appyX7Z5bdxnng0OA/shrT7KLa9Fg1HA1GY|FIX_EXISTING: Open shared Universe base. Put https://www.roshan.af/ in a linked URL field or description hyperlink; keep share public. Verify logged out.|
|N11|Bitbucket|plain_text|no|https://bitbucket.org/roshanaf/roshan-afghanistan|FIX_EXISTING: Edit repo README — change plain roshan.af text to markdown [Roshan](https://www.roshan.af/). Commit. Verify logged out.|
|N20|DeviantArt|plain_text|yes|https://www.deviantart.com/roshanaf/art/Roshan-at-a-glance%3A-services-people-actually-use-1411626436|FIX_EXISTING: Edit artwork description and/or profile Website so https://www.roshan.af/ is clickable. Verify logged out.|
|N27|GoFundMe|plain_text|yes|https://www.gofundme.com/u/2bb55503-801e-4a58-a5fe-e8370de185a8|FIX_EXISTING: Edit GoFundMe profile website/bio → full https://www.roshan.af/ hyperlink. Verify logged out.|
|N30|Hacker News|plain_text|no|https://news.ycombinator.com/user?id=roshanaf|FIX_EXISTING: Edit HN about field to include full https://www.roshan.af/ (HN auto-links http URLs). Verify logged out.|
|N38|Launchpad|plain_text|yes|https://launchpad.net/~roshanaf|FIX_EXISTING: Edit Launchpad profile homepage/website → https://www.roshan.af/. Verify logged out.|
|N65|Wistia|plain_text|yes|https://fast.wistia.net/embed/channel/itck7glmv0|FIX_EXISTING: Edit Wistia channel settings description/website → clickable https://www.roshan.af/. Verify public channel logged out.|
|N68|Zapier Community|plain_text|yes|https://community.zapier.com/members/roshanaf-72744|FIX_EXISTING: Edit Zapier Community member Website → https://www.roshan.af/. Verify logged out.|
|P3|Answers.com|plain_text|yes|https://www.answers.com/u/roshanaf|FIX_EXISTING: Edit Answers.com profile website/bio → clickable https://www.roshan.af/. Verify logged out.|
|P24|Issuu|plain_text|no|https://issuu.com/roshanaf/docs/roshan_company_overview|FIX_EXISTING: Do not leave URL only inside PDF text. Set Issuu profile/publication Website field OR insert a real hyperlink to https://www.roshan.af/. Verify logged out.|
|P42|Prezi|plain_text|yes|https://prezi.com/page/6YWGnX7hpPHSjtuKM7mJWM/roshan-company-overview|FIX_EXISTING: Edit Prezi/profile website so https://www.roshan.af/ is a real hyperlink; keep public. Verify logged out.|
|N6|Arduino Project Hub|missing_link|yes|https://projecthub.arduino.cc/roshanaf|FIX_EXISTING: Edit Arduino Project Hub profile/project description → add https://www.roshan.af/ hyperlink. Verify logged out.|
|N7|Atlassian Community|missing_link|yes|https://community.atlassian.com/user/profile/42cd1b77-bbab-4c25-bd0a-27ba3fbeef6f|FIX_EXISTING: Edit Atlassian Community profile Website/About → https://www.roshan.af/. Verify logged out.|
|N14|Buy Me a Coffee|missing_link|yes|https://buymeacoffee.com/roshanaf|FIX_EXISTING: Edit Buy Me a Coffee page Website/social links → https://www.roshan.af/. Verify logged out.|
|N15|Coda|missing_link|yes|https://coda.io/d/_dqLqkcQX7cu|FIX_EXISTING or DROP: Old Coda URL may redirect to Superhuman. If doc still editable, add https://www.roshan.af/ hyperlink and publish public; else mark cannot_fix and skip.|
|N16|Contra|missing_link|yes|https://contra.com/roshan_3wkw89hp|FIX_EXISTING: Edit Contra portfolio Website → https://www.roshan.af/. Verify logged out.|
|N24|Firefox Add-ons|missing_link|no|https://addons.mozilla.org/en-US/firefox/user/20341161/|FIX_EXISTING: If AMO user/extension allows homepage, set https://www.roshan.af/. If no Website field without publishing an add-on, mark cannot_fix.|
|N33|Indiegogo|missing_link|no|https://www.indiegogo.com/en/profile/roshanaf|FIX_EXISTING: Edit Indiegogo profile Website → https://www.roshan.af/. Verify logged out. Prefer human if bot wall.|
|N37|Last.fm|missing_link|no|https://www.last.fm/user/roshanofficial|FIX_EXISTING: Edit Last.fm profile website/bio → https://www.roshan.af/. Verify logged out.|
|N45|OSF|missing_link|no|https://osf.io/ur5fj/|FIX_EXISTING: On public OSF project/profile add external website link https://www.roshan.af/. Verify logged out.|
|N51|Salesforce Trailblazer|missing_link|yes|https://www.salesforce.com/trailblazer/roshanaf|FIX_EXISTING: Edit Trailblazer profile Website → https://www.roshan.af/. Verify logged out.|
|N52|Softr|missing_link|yes|https://roshan.softr.app/|FIX_EXISTING: Publish Softr app with a visible button/text link to https://www.roshan.af/. Verify public URL logged out.|
|N57|Symbaloo|missing_link|yes|https://www.symbaloo.com/shared/AAAABe7RzlQAA41_0ykNZw==|FIX_EXISTING: Add a public tile/bookmark to https://www.roshan.af/; keep share link public. Verify logged out.|
|N61|Unity Asset Store|missing_link|yes|https://assetstore.unity.com/publishers/167156|FIX_EXISTING: Edit publisher profile website if available → https://www.roshan.af/. If platform requires a real asset and no website field, mark cannot_fix.|
|N62|Venngage|missing_link|yes|https://infograph.venngage.com/ps/ab4Jb9tx9E|FIX_EXISTING: Publish a public infographic (not editor-only) with clickable https://www.roshan.af/; use public share URL. Verify logged out.|
|N63|Vimeo|missing_link|no|https://vimeo.com/roshanaf|FIX_EXISTING: Edit Vimeo profile Website → https://www.roshan.af/. Verify logged out.|
|N66|WordPress.org|missing_link|yes|https://profiles.wordpress.org/roshanaf/|FIX_EXISTING: Edit wordpress.org profile Website → https://www.roshan.af/ (profile page, not only theme/plugin directory). Verify logged out.|
|P11|Disqus|missing_link|no|https://disqus.com/by/roshanaf/|FIX_EXISTING: Edit Disqus profile Website → https://www.roshan.af/. Verify logged out.|
|P13|Dropbox Paper|missing_link|yes|https://www.dropbox.com/scl/fi/3ym52qd7qbmgwpojlxf6w/Roshan-how-Roshan-keeps-Afghanistan-connected.paper?rlkey=xop3mtiwaj7j7uggs174fv1el&dl=0|FIX_EXISTING: Make Paper doc public; insert hyperlink to https://www.roshan.af/; replace any private-only URL in the ledger.|
|P15|Evernote public note|missing_link|no|https://share.evernote.com/note/298c923c-ef65-6cb9-2e32-5faac2439f3e|FIX_EXISTING: Edit public Evernote note to include clickable https://www.roshan.af/. Verify share link logged out.|
|P17|Flipboard|missing_link|no|https://flipboard.com/@roshanaf|FIX_EXISTING: Edit Flipboard profile Website → https://www.roshan.af/. Verify logged out (may need human if captcha).|
|P30|Minds|missing_link|yes|https://www.minds.com/roshanofficial/|FIX_EXISTING: Edit Minds profile Website → https://www.roshan.af/. Verify logged out.|
|P31|Miro|missing_link|yes|https://miro.com/app/board/uXjVEN-exbM=/|FIX_EXISTING: Make board public; add text/shape with link https://www.roshan.af/ OR set profile website. Verify logged out.|
|P32|Mix|missing_link|no|https://mix.com/roshanaf/collection/roshan|FIX_EXISTING: Add https://www.roshan.af/ to Mix collection/profile as a real link. Verify logged out.|
|P34|Odysee|missing_link|no|https://odysee.com/@roshan/Network-coverage--how-Roshan-keeps-Afghanistan-connected|FIX_EXISTING: Edit Odysee channel Website/about → https://www.roshan.af/. Verify logged out.|
|P38|PeerTube|missing_link|no|https://phijkchu.com/c/roshanofficial/videos|FIX_EXISTING: Edit PeerTube channel description with https://www.roshan.af/ hyperlink. Verify logged out.|
|P40|Pitch|missing_link|yes|https://pitch.com/v/roshan-company-overview-szq2r8|FIX_EXISTING: Publish public deck; add clickable https://www.roshan.af/. Verify logged out.|
|P41|Podchaser|missing_link|no|https://www.podchaser.com/users/r.osha.n.187323|FIX_EXISTING: Edit profile Website so https://www.roshan.af/ is visible and clickable logged out (not only buried in page code).|
|P48|Site123|email_only|no|https://6afb6dc6b1eff.site123.me/|FIX_EXISTING: Replace mailto:care@roshan.af with a Website button/link to https://www.roshan.af/ (not email). Publish. Verify logged out.|

Full machine-readable queue: [roshan-fix-42-no-link.csv](roshan-fix-42-no-link.csv).
