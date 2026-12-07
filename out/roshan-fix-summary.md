# Roshan backlink fix summary

Every ref in the 19 Nov 2026 fix list has a final status. Each link was checked logged out. A row is verified only when the public page is HTTP 200 and has an anchor whose href points at roshan.af.

## Counts

| Status | Count |
|---|---:|
| fixed | 3 |
| already_ok | 17 |
| rebuilt | 0 |
| noindex_remains | 21 |
| no_link_possible | 27 |
| needs_human | 21 |
| gone | 13 |
| skipped | 0 |
| **Total** | **102** |

## Needs a person

| Ref | Platform | Blocker | Page |
|---|---|---|---|
| N20 | DeviantArt | Both headless Chrome and the normal signed-in Chrome get CloudFront 403 Request blocked. Did not bypass it. | https://www.deviantart.com/roshanaf/art/Roshan-at-a-glance-services-people-actually-use-1411626436 |
| N27 | GoFundMe | Logged-out profile is HTTP 200, noindex, and the URL is plain text in What they care about. Sign-in page did not render a form; it loaded a reCAPTCHA. Did not solve it. | https://www.gofundme.com/u/2bb55503-801e-4a58-a5fe-e8370de185a8 |
| N33 | Indiegogo | Logged-out fetch stops on a Cloudflare security check (Just a moment / verify you are not a bot). Not bypassed. The saved recipe says the bio is plain text and there is no website field. | https://www.indiegogo.com/en/profile/roshanaf |
| N37 | Last.fm | Logged-out fetch is a client challenge that asks for the characters in an image. Not solved. The saved recipe says the Website field is not shown on the public profile and a URL in the bio is stripped. | https://www.last.fm/user/roshanofficial |
| N45 | OSF | Logged-out fetch is HTTP 403. Not bypassed. The saved profile used a globe icon for the website, which could not be checked. | https://osf.io/ur5fj/ |
| N51 | Salesforce Trailblazer | Logged-out fetch is Akamai Access Denied. Not bypassed. The saved recipe says My Website was set to https://www.roshan.af/ but the public page could not be opened from this network. | https://www.salesforce.com/trailblazer/roshanaf |
| P30 | Minds | Logged-out fetch is HTTP 401. The profile shell is visible and has no anchor. Not bypassed. | https://www.minds.com/roshanofficial/ |
| P41 | Podchaser | Logged-out fetch is a CloudFront 403, request blocked. Not bypassed. | https://www.podchaser.com/users/r.osha.n.187323 |
| N13 | Bravenet | Logged-out fetch is HTTP 403. Not bypassed. | https://roshanaf.bravesites.com/entries/general/about-roshan-how-roshan-keeps-afghanistan-connected |
| N53 | SourceForge | Logged-out fetch is a Cloudflare attention page, HTTP 403. Not bypassed. | https://sourceforge.net/u/roshanaf/profile/ |
| N54 | Spiceworks | Logged-out fetch is HTTP 403. Not bypassed. The saved bio held the URL as plain text. | https://community.spiceworks.com/u/roshanafghanistan/summary |
| P50 | SitePoint Forums | Logged-out fetch is HTTP 403. Not bypassed. | https://www.sitepoint.com/community/u/roshan187323 |
| N25 | Freelancer.com | Logged-out profile is HTTP 200 and no longer redirects to signup. Summary still shows the URL as plain text and there is no website field. Community article with anchor Roshan to https://www.roshan.af/ (nofollow ugc) was submitted and is waiting on Freelancer staff review, so it is not a public page yet. Account email is verified. Paid trial was skipped. | https://www.freelancer.com/u/roshana465 |
| N42 | MFG.com | Logged in. Company description contains the URL as plain text, not an anchor. View Public Profile is disabled. Dashboard says publish is pending approval and asks to verify email. The verification link in Gmail is a tracking URL that Chrome blocks (ERR_BLOCKED_BY_CLIENT). No public directory URL yet. | https://app.mfg.com/#/supplier/profile |
| P20 | Google Business Profile | Public Maps listing is live and logged-out HTTP 200, but it shows Add website and has no anchor to roshan.af. Manager lists Roshan (store code 16089937569898397889) as verification required. Opening the profile editor redirects to Google sorry page with I'm not a robot and a network-abuse block. Did not solve it. | https://www.google.com/maps/place/Telecom+Development+Company+Afghanistan+Corp/@34.5326375,69.1701471,17z/data=!3m1!4b1!4m6!3m5!1s0x38d16eb066108f09:0x587aea681d1bcf58 |
| N10 | Behance | Logged-out Chrome on this network gets HTTP 403 (net::ERR_HTTP_RESPONSE_CODE_FAILURE). A headless response body included the profile and an anchor, but the status is not 200. Not bypassed. | https://www.behance.net/roshanteam |
| N39 | Liberapay | Public profile returns HTTP 200 and says the profile is marked as spam or fraud. Treated as a suspension. Not appealed from here. | https://liberapay.com/roshan/ |
| P35 | Owler | Logged-out Chrome cannot open the page: net::ERR_HTTP2_PROTOCOL_ERROR, and a plain HTTP request also failed. Not bypassed. | https://www.owler.com/company/roshan |
| P43 | Reddit | Logged-out fetch is HTTP 403. Not bypassed. | https://www.reddit.com/user/Due_Artist8258/ |
| P27 | Listen Notes | Logged-out page says Login to continue because of heavy load from bots. Not bypassed. | https://www.listennotes.com/@roshan28/ |
| P5 | Bubble | The version-test page is HTTP 200 with a follow anchor to https://www.roshan.af/. Publishing the live app at roshan187323.bubbleapps.io requires the paid Starter plan. No card was entered. | https://roshan187323.bubbleapps.io/version-test |

## Verified links

These pages returned HTTP 200 logged out and had an anchor to https://www.roshan.af/.

| Ref | Platform | Public URL | rel | noindex | Status |
|---|---|---|---|---|---|
| N11 | Bitbucket | https://bitbucket.org/roshanaf/roshan-afghanistan/src/main/ | nofollow | false | fixed |
| P24 | Issuu | https://issuu.com/roshanaf | nofollow | false | already_ok |
| P42 | Prezi | https://prezi.com/page/6YWGnX7hpPHSjtuKM7mJWM/roshan-company-overview | follow | true | already_ok |
| N15 | Coda | https://docs.superhuman.com/d/Roshan-Afghanistans-leading-total-communications-provider_dqLqkcQX7cu/Roshan-Afghanistans-leading-total-communications-provider_suum0aam#_lu1JAP30 | follow | true | already_ok |
| N61 | Unity Asset Store | https://assetstore.unity.com/publishers/167156 | follow | true | already_ok |
| P13 | Dropbox Paper | https://www.dropbox.com/scl/fi/3ym52qd7qbmgwpojlxf6w/Roshan-how-Roshan-keeps-Afghanistan-connected.paper?dl=0&rlkey=xop3mtiwaj7j7uggs174fv1el | nofollow | true | already_ok |
| P15 | Evernote public note | https://share.evernote.com/note/298c923c-ef65-6cb9-2e32-5faac2439f3e | follow | false | already_ok |
| N46 | Qiita | https://qiita.com/roshanaf | nofollow | true | noindex_remains |
| P8 | Cloudflare Pages | https://roshan-2026-12-a.pages.dev | follow | false | already_ok |
| P23 | HackMD | https://hackmd.io/@markgrid-seo-ops/H1MSIsBJ7x | nofollow ugc | true | noindex_remains |
| P51 | Slides.com | https://slides.com/roshanaf/roshan-how-roshan-keeps-afghanistan-connected | follow | false | already_ok |
| N41 | MeWe | https://mewe.com/roshan_media | nofollow | false | fixed |
| N9 | Bark | https://www.bark.com/en/gb/company/roshan/X2L291/ | nofollow | true | noindex_remains |
| N28 | Goodreads | https://www.goodreads.com/user/show/206502820-roshan | nofollow | true | noindex_remains |
| N29 | Gumroad | https://roshanaf.gumroad.com/ | follow | true | noindex_remains |
| N32 | Indie Hackers | https://www.indiehackers.com/roshanaf | nofollow | true | noindex_remains |
| N40 | LiveJournal | https://roshanaf.livejournal.com/ | nofollow | true | noindex_remains |
| N59 | Ucraft | https://roshan.ucraft.site/ | follow | true | noindex_remains |
| N60 | Uneed | https://www.uneed.best/profile/roshanaf | nofollow | true | noindex_remains |
| N64 | WebWave | https://z39vmd.webwave.dev/ | follow | true | noindex_remains |
| N69 | Zazzle | https://www.zazzle.com/mbr/238641453597146726 | follow | true | noindex_remains |
| N71 | Zenodo | https://zenodo.org/records/24358368 | follow | true | noindex_remains |
| P4 | Archive.org | https://archive.org/details/roshan-overview | nofollow ugc | true | noindex_remains |
| P9 | Dev.to | https://dev.to/roshanaf/mobile-connectivity-in-afghanistan-how-roshan-keeps-afghanistan-connected-3k6n | follow | true | noindex_remains |
| P14 | Eventbrite | https://www.eventbrite.com/o/roshan-121990387737 | nofollow ugc | true | noindex_remains |
| P18 | Giphy | https://giphy.com/channel/roshanaf | follow | true | noindex_remains |
| P25 | Jimdo | https://roshan-1.jimdosite.com/ | follow | true | noindex_remains |
| P26 | Linktree | https://linktr.ee/roshanaf | follow | true | noindex_remains |
| P44 | Rentry | https://rentry.co/9w2n2vmb | follow | true | noindex_remains |
| P49 | SiteInspire | https://www.siteinspire.com/profile/29982-roshan | follow | true | noindex_remains |
| P6 | Buttondown | https://buttondown.com/kunaltomar597/archive/a-telecom-operator-s-coverage-and-subscriber-figures-are-cla/ | follow | true | noindex_remains |
| P16 | Firebase Hosting | https://roshan-c40cd.web.app/ | follow | false | already_ok |
| P19 | GitBook | https://markgrid.gitbook.io/roshan/ | follow | false | already_ok |
| P28 | Mastodon | https://mastodon.social/@markgridseoops/117682745372586251 | follow | false | already_ok |
| P54 | Surge.sh | https://roshanaf.surge.sh/ | follow | false | already_ok |
| P56 | Telegra.ph | https://telegra.ph/A-telecom-operators-coverage-and-subscriber-figures-are-claims-not-an-audit-11-26 | follow | false | already_ok |
| P57 | Tumblr | https://www.tumblr.com/kunal789/834347382305095680 | follow | false | already_ok |
| P58 | Vercel | https://roshan-2026-12-a.vercel.app | follow | false | already_ok |
| N31 | Hotfrog | https://www.hotfrog.com/company/AaHnQJAMcMm0tzeRQ7FYCw/roshan/kabul/communications-services-equipment | nofollow | false | fixed |
| N8 | Audiomack | https://audiomack.com/roshan187323 | follow | false | already_ok |
| P39 | Pinterest | https://www.pinterest.com/roshanafghanistan/ | follow | false | already_ok |

41 verified links.

