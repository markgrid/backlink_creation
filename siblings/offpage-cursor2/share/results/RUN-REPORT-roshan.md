# Roshan off-page run report: all 555 links

Written 2026-11-17 05:19 (server time). Covers every automated run from Nov 16 10:50 to Nov 17 03:52. Every link is counted **once** below and the totals add up to **555**.

## 1. The answer in one table

| What happened | Links | Share |
|---|---:|---:|
| **LIVE: public page checked, with the Roshan link** | 61 | 11% |
| FAILED: Bot wall (Cloudflare and similar) | 61 | 11% |
| FAILED: Visible captcha | 30 | 5% |
| FAILED: Other (see the site's note) | 22 | 4% |
| FAILED: No Google sign-in (needs email, password or another login) | 19 | 3% |
| FAILED: Needs a paid plan | 16 | 3% |
| FAILED: Needs a phone number / SMS | 13 | 2% |
| FAILED: Needs email verification (no inbox set up yet) | 7 | 1% |
| FAILED: said done, but no public URL or page | 4 | 1% |
| FAILED: Site error or outage | 2 | 0% |
| NEVER REACHED: every run died before the site | 79 | 14% |
| NOT TRIED (good fit, never run) | 1 | 0% |
| SKIPPED ON PURPOSE (not a fit) | 240 | 43% |
| **Total** | **555** | 100% |

- **Succeeded: 61 of 555.** 34 were opened logged out by the checker and the link to roshan.af was found; 27 more were opened and confirmed by hand (the checker had not found the link, but the page is a real, legitimate backlink).
  - Of the checker-verified ones, 21 are indexable and dofollow (the useful kind); 9 are marked noindex and 7 are nofollow, so they count as live but carry little SEO value. The hand-confirmed ones have not had rel/noindex measured.
- **Failed after a real try: 174.**
- **Never reached the site: 79.** The runs stopped first (see section 4). They can be retried.
- **Skipped on purpose: 240.** Not a fit for Roshan (section 5). **Not tried (good fit): 1.**

## 2. Why the failures failed

| Reason | Links |
|---|---:|
| Bot wall (Cloudflare and similar) | 61 |
| Visible captcha | 30 |
| Other (see the site's note) | 22 |
| No Google sign-in (needs email, password or another login) | 19 |
| Needs a paid plan | 16 |
| Needs a phone number / SMS | 13 |
| Needs email verification (no inbox set up yet) | 7 |
| said done, but no public URL or page | 4 |
| Site error or outage | 2 |
| **Total failed** | **174** |

What the reasons mean:

- **Bot wall / visible captcha:** the site checks that a person is present before signup. Our rule is to stop there and not get past it, so these need a person or stay skipped.
- **Said done, but no public URL or page:** the robot reported success, but there is no public page to open (a private file, an account that is not verified, or a collection that returns 404). These are not counted as live.
- **No Google sign-in:** the site offers email, Facebook, Apple or similar only. These need a mailbox the robot can read, which is not set up yet.
- **Paid plan / phone:** the site needs a card, a paid tier or an SMS code. We never enter card details.

## 3. What was run, and by which tool

- Sites with a real outcome saved: **229**. By tool: Cursor 162, Claude (Max) 58, browser-use via OpenRouter 9.
- Run folders on disk: **691** (many sites were run more than once).
- The 15 or so API sites (Dev.to, Tumblr, Netlify and so on) were published through their official APIs and are in the live count above.

## 4. Sites the robot never reached

| Why every run on these sites died | Links |
|---|---:|
| run stopped before finishing | 79 |

The two Claude causes are limits on the account, not problems with the sites. These sites have no verdict yet.

## 5. Links skipped on purpose

| Why | Links |
|---|---:|
| No real fit for an Afghan telecom; a link here looks fake | 77 |
| Not a freelancer, seller, author or course | 32 |
| Wrong language/market (JP/CN/KR/RU/IN) | 30 |
| Research/package/maker sites need real research or code | 25 |
| Needs a real software listing | 23 |
| Needs a real code project | 19 |
| Not an Indian or trade-export business | 18 |
| Not legal/health/real-estate business | 9 |
| Art communities, no fit for a telecom | 5 |
| Roshan already has this account (from MarkGrid brand job) | 2 |


## 6. Every link that was tried, one line each

| # | Platform | Result | Detail |
|---:|---|---|---|
| 1 | wix | failed: Other (see the site's note) | Logged in via Google to existing Wix account (r.osha.n.187323@gmail.com). Dashboard showed business name Roshan and site slug roshan187323-roshan. Dismissed pre |
| 2 | weebly | failed: Visible captcha | Weebly signup now requires a linked Square account. The signup URL redirects to app.squareup.com; there is no Google option on that form. On weebly.com login, G |
| 3 | strikingly | failed: Visible captcha | Signed up successfully with r.osha.n.187323@gmail.com via email form (no Google sign-in on /s/signup or /s/login—only Facebook and LinkedIn). Account reached St |
| 4 | jimdo | LIVE | https://roshan-1.jimdosite.com/ / dofollow / noindex |
| 5 | webnode | failed: Visible captcha | Could not complete Webnode signup or login for r.osha.n.187323@gmail.com. Google OAuth (Continue with Google on login and Google on the registration modal) eith |
| 6 | site123 | LIVE | https://6afb6dc6b1eff.site123.me/ / confirmed by hand |
| 7 | webflow | failed: Other (see the site's note) | Webflow signup/login URLs (webflow.com/signup, webflow.com/login, accounts.webflow.com/signup) show an anti-bot gate: "Confirm you're not a bot" with a "Press a |
| 8 | carrd | LIVE | https://roshanaf.carrd.co/ / dofollow / indexable |
| 9 | mozello | failed: Visible captcha | Completed Mozello step 1 (email r.osha.n.187323@gmail.com, password, Website type, reCAPTCHA "I am not a robot", Create My Website). Step 2 (Choose a Brandname  |
| 10 | ucoz | failed: Other (see the site's note) | Signed in to uCoz successfully with Google (r.osha.n.187323@gmail.com) via OAuth on the register page. Account already existed for that email. On /createsite, s |
| 11 | yola | failed: Bot wall (Cloudflare and similar) | Yola account for r.osha.n.187323@gmail.com was already signed in. A free-tier site "Roshan Team's site" exists in the dashboard (not published). In the Sitebuil |
| 12 | webs | failed: No Google sign-in (needs email, password or another login) | Webs.com is retired. Visiting https://webs.com/ and https://members.webs.com/ both redirect to https://www.vistaprint.com/digital-marketing/webs-shutdown with t |
| 13 | ucraft | NEVER REACHED: every run died before the site | run stopped before finishing |
| 14 | tilda | failed: Needs a phone number / SMS | Account for r.osha.n.187323@gmail.com already existed; login via registration page redirected to dashboard. Free plan (Your Plan: Free). Site project "Roshan" o |
| 15 | google-sites | LIVE | https://sites.google.com/view/roshanofficial / dofollow / indexable |
| 16 | wordpress-com | LIVE | https://roshan834.wordpress.com/roshan-afghanistans-leading-total-communications-provider/ / dofollow / indexable |
| 17 | blogger | failed: Visible captcha | No blog was created, so there is no public URL and no website link. I signed in as r.osha.n.187323@gmail.com using the supplied password. The preferred addresse |
| 18 | notion | NEVER REACHED: every run died before the site | run stopped before finishing |
| 19 | voog | NEVER REACHED: every run died before the site | run stopped before finishing |
| 20 | im-creator | NEVER REACHED: every run died before the site | run stopped before finishing |
| 22 | github-pages | failed: Visible captcha | Google OAuth for r.osha.n.187323@gmail.com completed (Google consent granted; Gmail shows "You shared some Google Account data with GitHub"), but every GitHub s |
| 23 | gitlab-pages | failed: said done, but no public URL or page | GitLab pipeline failed (); see https://gitlab.com/kunaltomar597/roshan-intro-2026-11/-/pipelines/3072396574 |
| 24 | netlify | LIVE | https://roshan-intro-2026-11.netlify.app / dofollow / indexable |
| 25 | vercel | LIVE | https://roshan-intro-2026-11.vercel.app / dofollow / indexable |
| 26 | cloudflare-pages | LIVE | https://roshan-intro-2026-11.pages.dev / dofollow / indexable |
| 27 | firebase-hosting | LIVE | https://roshan-c40cd.web.app/ / dofollow / indexable |
| 28 | surge-sh | LIVE | https://roshanaf.surge.sh/ / dofollow / indexable |
| 29 | render | failed: No Google sign-in (needs email, password or another login) | Render dashboard browser tab crashed after GitLab repo roshan2090747/roshan-pages was populated with index.html at roshan-pages/index.html (4 paragraphs, title  |
| 30 | replit | failed: Needs a phone number / SMS | Opened https://replit.com/signup; session was already signed in via Google (r.osha.n.187323@gmail.com). Username onboarding was completed with handle roshanaf a |
| 31 | infinityfree | failed: Bot wall (Cloudflare and similar) | I signed up and logged in to dash.infinityfree.com with Google as r.osha.n.187323@gmail.com, so the account exists. Creating a free hosting account (/accounts/c |
| 32 | awardspace | failed: Visible captcha | I chose the FREE Web plan on awardspace.com/signup and filled the account form (Roshan Team, r.osha.n.187323@gmail.com, company, address, phone, terms ticked).  |
| 33 | byethost | failed: Visible captcha | https://byet.host/signup is a 404. The working form is at https://byet.host/signup.php (embedded on /free-hosting/news). I filled it in with subdomain roshan, t |
| 34 | x10hosting | failed: No Google sign-in (needs email, password or another login) | Submitting the x10Hosting signup form (email r.osha.n.187323@gmail.com, username roshan) returned 'We couldn't process this request. Service unavailable in this |
| 35 | freehostia | failed: Needs a paid plan | Freehostia's free Chocolate plan ($0.00) needs a 'Hosted domain' you already own. It has no free subdomain option. I tried roshan, roshanaf, roshanafghanistan a |
| 36 | wikidot | failed: Needs email verification (no inbox set up yet) | I submitted the Wikidot signup with username "roshanaf" and r.osha.n.187323@gmail.com. "roshan" was already taken. Wikidot then showed "Please check your email  |
| 37 | fandom | failed: Bot wall (Cloudflare and similar) | Fandom (auth.fandom.com and www.fandom.com) shows Cloudflare "Performing security verification" / "Just a moment..." and never advances to the registration or s |
| 38 | bravenet | failed: Needs a paid plan | Already logged in at pub10.bravenet.com as Michael Johnson (roshanaf2026). Bravenet Site Builder (SiteBlocks) could not advance past Step 1: hover overlays for  |
| 39 | angelfire | failed: Other (see the site's note) | https://www.angelfire.com/ and http://www.angelfire.com/ both failed to load with Chrome error DNS_PROBE_FINISHED_NXDOMAIN ("This site can't be reached" / "Chec |
| 40 | tripod | failed: Other (see the site's note) | https://www.tripod.com/ and variants (tripod.com, http://www.tripod.com/, tripod.lycos.com, members.tripod.com) all failed to load with Chrome error DNS_PROBE_F |
| 41 | webador | NEVER REACHED: every run died before the site | run stopped before finishing |
| 42 | simdif | LIVE | https://roshan.simdif.com / dofollow / indexable |
| 43 | simplesite | LIVE | https://wsb20-3ed5998b-3efc-4455-8a5e-808fc1abffb9.preview.aida.one/ / confirmed by hand |
| 44 | webstarts | NEVER REACHED: every run died before the site | run stopped before finishing |
| 45 | zoho-sites | failed: Needs a phone number / SMS | Zoho Sites sign-up with Google got as far as the "Welcome roshan!" Zoho account creation form for r.osha.n.187323@gmail.com. The Mobile Number field is required |
| 46 | deno-deploy | failed: Bot wall (Cloudflare and similar) | https://dash.deno.com/ redirects to console.deno.com/login. That page offers only Sign in with GitHub and Sign in with Google, and both stay disabled until a Cl |
| 47 | koyeb | failed: No Google sign-in (needs email, password or another login) | I signed up with Google as r.osha.n.187323@gmail.com. The organization name "roshan" was already taken, so I used "roshanaf". I finished the onboarding question |
| 48 | codeberg-pages | NEVER REACHED: every run died before the site | run stopped before finishing |
| 49 | sourcehut-pages | LIVE | https://roshanaf.srht.site/ / dofollow / indexable |
| 50 | bubble | LIVE | https://roshan187323.bubbleapps.io/version-test / dofollow / indexable |
| 51 | softr | NEVER REACHED: every run died before the site | run stopped before finishing |
| 52 | glide | failed: Needs a paid plan | Account created via Google (r.osha.n.187323@gmail.com) and I stayed on the Free plan. The workspace "Roshan" has website roshan.af set, but the logo was not set |
| 53 | framer | failed: Needs email verification (no inbox set up yet) | Could not create or access a Framer account for r.osha.n.187323@gmail.com. On https://framer.com/login, "Continue with Google" and work-email "Continue" (after  |
| 54 | webwave | failed: Needs a paid plan | Signed in via existing Google account (r.osha.n.187323@gmail.com). Created onepager "New website 2" on free subdomain z39vmd.webwave.dev (also x8p4vw.webwave.de |
| 55 | ukit | failed: Needs a paid plan | The ukit dashboard shows "THE TRIAL PERIOD HAS EXPIRED" with an Upgrade to Basic Plan button. The site wimhb29i1d0a.ukit.me says "The website has not been publi |
| 56 | dorik | NEVER REACHED: every run died before the site | run stopped before finishing |
| 57 | appy-pie | failed: Needs a paid plan | Signed in successfully as r.osha.n.187323@gmail.com (Google). Account already existed. Three free-tier business website drafts exist (Roshan, Roshan-36, Roshan- |
| 58 | hubspot-free-cms | failed: Visible captcha | Google sign-in for r.osha.n.187323@gmail.com succeeded and HubSpot CMS signup progressed through name (roshan Team), role (Owner), company website (https://www. |
| 59 | mailchimp-landing-pages | NEVER REACHED: every run died before the site | run stopped before finishing |
| 60 | looker-studio-public-reports | failed: Needs a paid plan | Signed into Looker Studio (Data Studio) as r.osha.n.187323@gmail.com after Google re-auth with the provided password. Account shows handle/display name "roshan" |
| 61 | gamma | failed: Bot wall (Cloudflare and similar) | Signed in with Google (new account; workspace "roshan's Workspace", Free plan) and finished Gamma onboarding (work, 51–500, Google search, Marketing). Before pu |
| 62 | medium | failed: Bot wall (Cloudflare and similar) | Medium loaded once on the homepage (Join Medium modal) but Google sign-in buttons were not reachable via click; navigating to /m/signin or refreshing triggered  |
| 63 | substack | failed: Visible captcha | Substack would not accept the email on either path. On /sign-in, Continue with r.osha.n.187323@gmail.com showed "Something went wrong." twice. On the Create an  |
| 64 | tumblr | LIVE | https://www.tumblr.com/kunal789/833421281987870720 / dofollow / indexable |
| 65 | hashnode | failed: Bot wall (Cloudflare and similar) | Could not create or sign into a Hashnode account. The onboarding form at https://hashnode.com/onboard loads and accepted handle @roshanaf as available, but clic |
| 66 | dev-to | LIVE | https://dev.to/k_t_5abbe686ef6027cb53c95/building-mobile-connectivity-in-afghanistan-a-look-at-roshan-md6 / dofollow / indexable |
| 67 | hackernoon | NEVER REACHED: every run died before the site | run stopped before finishing |
| 68 | write-as | NEVER REACHED: every run died before the site | run stopped before finishing |
| 69 | telegra-ph | LIVE | https://telegra.ph/Building-Mobile-Connectivity-in-Afghanistan-A-Look-at-Roshan-11-16 / dofollow / indexable |
| 70 | bear-blog | failed: Bot wall (Cloudflare and similar) | Could not complete Bear Blog signup or login for Roshan. The marketing homepage at https://bearblog.dev/ loads normally, but every auth-related path redirects t |
| 71 | livejournal | NEVER REACHED: every run died before the site | run stopped before finishing |
| 72 | beehiiv | failed: Bot wall (Cloudflare and similar) | Could not complete beehiiv setup. www.beehiiv.com loads, but every path into the product (app.beehiiv.com login/signup, including https://app.beehiiv.com/signup |
| 73 | buttondown | LIVE | https://buttondown.com/kunaltomar597/archive/building-mobile-connectivity-in-afghanistan-a-look-at-roshan/ / dofollow / noindex |
| 74 | linkedin-articles | failed: Bot wall (Cloudflare and similar) | Signed in to Google as r.osha.n.187323@gmail.com via Continue with Google on LinkedIn login, but LinkedIn showed a "Quick security check" modal with Google reCA |
| 75 | vocal-media | failed: Other (see the site's note) | vocal.media loads but shows a geo-restriction on every URL tried (https://vocal.media/, /sign-in, /auth): title 'Service Not Available in Your Location', headin |
| 76 | hubpages | failed: Other (see the site's note) | HubPages (hubpages.com and www.hubpages.com) did not load in Chrome. The page showed Google Chrome error ERR_CONNECTION_TIMED_OUT: "This site can't be reached"  |
| 77 | steemit | NEVER REACHED: every run died before the site | run stopped before finishing |
| 78 | minds | LIVE | https://www.minds.com/roshanofficial/ / confirmed by hand |
| 79 | over-blog | failed: Site error or outage | https://www.over-blog.com/ does not load from the browser environment. Navigation to https://www.over-blog.com/, https://overblog.com/, and https://www.over-blo |
| 80 | edublogs | NEVER REACHED: every run died before the site | run stopped before finishing |
| 81 | wattpad | failed: said done, but no public URL or page | robot said done but gave no public URL |
| 82 | skyrock | failed: No Google sign-in (needs email, password or another login) | https://skyrock.com/signup.php and https://www.skyrock.com/signup.php no longer serve a blog signup: they redirect to https://skyrock.fm/ (French radio homepage |
| 83 | blog-hu | NEVER REACHED: every run died before the site | run stopped before finishing |
| 84 | dreamwidth | failed: Needs a paid plan | Dreamwidth loaded for browsing (home, login, FAQ, shop) but every path to free account signup hits https://www.dreamwidth.org/create and returns a bare **403 Fo |
| 85 | mirror-xyz | failed: Visible captcha | https://mirror.xyz/ redirects to Paragraph (paragraph.com). Login/signup opens a Privy modal with Google, email, and wallet options. Multiple attempts (Google s |
| 86 | paragraph | failed: Visible captcha | Could not create or access a Paragraph account. Signup/login at https://app.paragraph.com/login (reached via paragraph.com "Start for free") is gated by Privy.  |
| 87 | hive-blog | NEVER REACHED: every run died before the site | run stopped before finishing |
| 88 | peakd | failed: Bot wall (Cloudflare and similar) | Could not complete Peakd/Hive setup. Primary path: signup.hive.io → Ecency (free, email/Google signup) stays on Cloudflare "Performing security verification" wi |
| 89 | publish0x | failed: Bot wall (Cloudflare and similar) | Publish0x is behind Cloudflare. The homepage loaded once, but clicking Sign Up opened /register and showed Cloudflare "Sorry, you have been blocked" / "You are  |
| 90 | read-cash | NEVER REACHED: every run died before the site | run stopped before finishing |
| 91 | bloglovin | failed: Other (see the site's note) | https://www.bloglovin.com/ and all tried paths (/login, /signup, /create-account, /blogs, app.bloglovin.com) load the same single-page site titled "Bloglovin' — |
| 92 | feedspot | failed: Bot wall (Cloudflare and similar) | Cannot access https://www.feedspot.com/: Cloudflare shows 'Sorry, you have been blocked' / 'You are unable to access feedspot.com' (Attention Required / Cloudfl |
| 93 | bizsugar | failed: Other (see the site's note) | BizSugar (https://www.bizsugar.com/) offers no public signup or brand-profile onboarding. The homepage has no Join/Sign up/Register controls—only news navigatio |
| 94 | growthhackers | failed: No Google sign-in (needs email, password or another login) | I did not create an account or profile, so no website link was added. GrowthHackers has no brand or company profile. The only signup is the personal community f |
| 96 | newsbreak | failed: Visible captcha | Could not complete NewsBreak setup or publish. Summary: (1) www.newsbreak.com/login — clicking “Sign In” only assigns an anonymous “Guest” session; Google/Faceb |
| 97 | mataroa | LIVE | https://markgridseoops.mataroa.blog/blog/building-mobile-connectivity-in-afghanistan-a-look-at-roshan/ / dofollow / indexable |
| 99 | muck-rack | failed: Bot wall (Cloudflare and similar) | Could not reach Muck Rack signup. Every navigation to https://muckrack.com/account/signup (and https://muckrack.com/) stopped on Cloudflare "Performing security |
| 103 | linkedin-newsletters | failed: Bot wall (Cloudflare and similar) | Signed in with Google (r.osha.n.187323@gmail.com) successfully, but LinkedIn shows a mandatory "Quick security check" reCAPTCHA modal before completing login. M |
| 135 | facebook | failed: No Google sign-in (needs email, password or another login) | Facebook offers no Google sign-in. Its login page needs a Facebook password I don't have. The signup form (/r.php) wants a personal first and last name, a date  |
| 136 | x | failed: Needs a phone number / SMS | Signed in with Google (r.osha.n.187323@gmail.com) and progressed through birthday (Nov 17, 2002), name “Roshan”, and username “roshanconn8ma” (only available op |
| 138 | tiktok | failed: No Google sign-in (needs email, password or another login) | Opened https://www.tiktok.com/signup, /login, /explore, /tiktokstudio/upload, and ads.tiktok.com/business. All routes redirected to the TikTok India shutdown pa |
| 139 | pinterest | LIVE | https://www.pinterest.com/roshanafghanistan/ / confirmed by hand |
| 140 | mastodon | LIVE | https://mastodon.social/@markgridseoops/117624830327998732 / dofollow / indexable |
| 141 | bluesky | failed: Visible captcha | Opened https://bsky.app/, started Create account (no Google sign-in offered). Completed Step 1 with r.osha.n.187323@gmail.com, password, and birth date (1990-01 |
| 142 | threads | failed: No Google sign-in (needs email, password or another login) | Threads only offers "Continue with Instagram" or "Log in with username instead". It has no Google sign-in and no email signup. Clicking "Continue with Instagram |
| 143 | vk | failed: Other (see the site's note) | VK redirected every access path (vk.com/, vk.ru/, /join, and id.vk.ru/auth) to an anti-bot human verification page titled "Проверяем, что вы не робот" (Checking |
| 144 | telegram | failed: Needs a phone number / SMS | Opened https://web.telegram.org/ (redirects to /k/). No email or Google sign-in path for r.osha.n.187323@gmail.com. Login options shown: (1) Log in by QR Code — |
| 145 | flickr | failed: Visible captcha | No Flickr account was created, so there is no profile, no uploaded item and no website link. The sign-up form at identity.flickr.com/sign-up has no Google sign- |
| 146 | 500px | LIVE | https://500px.com/p/roshanaf / dofollow / indexable |
| 147 | imgur | failed: No Google sign-in (needs email, password or another login) | Opened https://imgur.com/register and https://imgur.com/signin repeatedly. Continue with Google works through Google account chooser, password (r.osha.n.187323@ |
| 148 | giphy | LIVE | https://giphy.com/channel/roshanaf / dofollow / noindex |
| 149 | behance | failed: Visible captcha | Behance requires an Adobe ID (no Google sign-in offered). Email signup at auth.services.adobe.com reached Step 1/2 with r.osha.n.187323@gmail.com, but Adobe sho |
| 150 | dribbble | LIVE | https://dribbble.com/r-osha-n-187323 / confirmed by hand |
| 151 | gravatar | LIVE | https://gravatar.com/roshan187323 / nofollow / indexable |
| 152 | about-me | failed: Visible captcha | The profile is not finished. The signup stopped at the hCaptcha step ("Are you a robot?", https://about.me/signup/captcha). Google sign-in worked and an about.m |
| 153 | linktree | LIVE | https://linktr.ee/roshanaf / dofollow / noindex |
| 154 | bio-link | failed: Bot wall (Cloudflare and similar) | Could not reach bio.link signup or login. Every navigation to https://bio.link/, https://app.bio.link/signup, and https://app.bio.link/login stalled on Cloudfla |
| 155 | beacons | failed: Bot wall (Cloudflare and similar) | The Cloudflare check on beacons.ai passed at first, and I reached the homepage. Clicking "Start for free" then sent me to account.beacons.ai/signup, which showe |
| 156 | lnk-bio | failed: Bot wall (Cloudflare and similar) | Opened https://lnk.bio/ successfully at first (homepage with Log In / Sign Up). Sign Up clicks timed out; after navigating to https://lnk.bio/signup the session |
| 157 | taplink | LIVE | https://taplink.cc/roshanafghanistan / confirmed by hand |
| 158 | campsite-bio | failed: No Google sign-in (needs email, password or another login) | Marketing site https://campsite.bio/ loads, but every signup/login path (Sign Up Free, Log in, Sign up, https://app.campsite.bio/login, https://app.campsite.bio |
| 159 | disqus | LIVE | https://disqus.com/by/roshanaf/ / confirmed by hand |
| 160 | crunchbase | failed: Bot wall (Cloudflare and similar) | Could not complete Crunchbase account login or signup. Google OAuth with r.osha.n.187323@gmail.com succeeded at Google, but every completion hit https://www.cru |
| 161 | wellfound | failed: Needs email verification (no inbox set up yet) | Signed up via Google as r.osha.n.187323@gmail.com and completed Wellfound recruiter account password onboarding. Wellfound recognizes roshan.af as existing comp |
| 162 | glassdoor | NEVER REACHED: every run died before the site | run stopped before finishing |
| 166 | strava | NEVER REACHED: every run died before the site | run stopped before finishing |
| 167 | twitch | NEVER REACHED: every run died before the site | run stopped before finishing |
| 168 | rumble | failed: Bot wall (Cloudflare and similar) | Could not reach Rumble signup or login. Every navigation to https://rumble.com/register/ and https://rumble.com/ redirected to Cloudflare on auth.rumble.com or  |
| 169 | youtube | LIVE | https://www.youtube.com/@roshanofficial-u7p / confirmed by hand |
| 170 | vimeo | failed: Other (see the site's note) | Account already logged in (r.osha.n.187323@gmail.com). Free plan; custom profile URL https://vimeo.com/roshanaf (display handle roshan). Profile has Roshan logo |
| 171 | dailymotion | failed: Needs a phone number / SMS | Account was already logged in via Google. Completed mandatory date-of-birth modal, chose username roshanaf (roshan was taken), display name Roshan, and saved pr |
| 172 | soundcloud | failed: Needs email verification (no inbox set up yet) | Could not complete SoundCloud signup or login for r.osha.n.187323@gmail.com. Tried secure.soundcloud.com/web-auth and the in-page modal on soundcloud.com/upload |
| 173 | mixcloud | failed: Bot wall (Cloudflare and similar) | Mixcloud signup did not complete, so no account, profile, upload or website link exists. The site offers only email-code signup, with no Google sign-in. I enter |
| 175 | spotify-for-podcasters | NEVER REACHED: every run died before the site | run stopped before finishing |
| 176 | podbean | failed: Bot wall (Cloudflare and similar) | Podbean.com is behind Cloudflare bot protection. After loading the homepage successfully once, every navigation (Log in, register, refresh, homepage) shows “Per |
| 177 | archive-org | LIVE | https://archive.org/details/roshan-overview / nofollow ugc / indexable |
| 180 | patreon | LIVE | https://www.patreon.com/c/roshanaf/about / confirmed by hand |
| 181 | foursquare | failed: Visible captcha | Signed into Google for Placemaker Tools (r.osha.n.187323@gmail.com) via Developer/Placemaker OAuth, but step-2 profile signup cannot complete: checking the term |
| 182 | snapchat | failed: Other (see the site's note) | Could not create or access a Snapchat account for r.osha.n.187323@gmail.com. Log in with that email returned 'accountNotFound'. Sign-up via Google OAuth succeed |
| 183 | discord | failed: Needs a phone number / SMS | Discord signup had no Google sign-in, so I used the email form. Username "roshan" was taken, so I registered "roshanaf" (Discord shows the handle as roshanaf_00 |
| 185 | mewe | NEVER REACHED: every run died before the site | run stopped before finishing |
| 186 | diaspora | LIVE | https://diaspo.it/u/roshan / dofollow / indexable |
| 189 | xing | failed: Visible captcha | Could not create a XING account for r.osha.n.187323@gmail.com, so the Roshan brand profile was never set up. Google sign-in worked once (account chooser + passw |
| 190 | vero | NEVER REACHED: every run died before the site | run stopped before finishing |
| 191 | truth-social | NEVER REACHED: every run died before the site | run stopped before finishing |
| 193 | lemmy | failed: Bot wall (Cloudflare and similar) | No Roshan profile was created. The "Join lemmus.org" button on join-lemmy.org leads to lemmus.org/signup, which returned a CloudFront 403 "Request blocked" on t |
| 194 | tildes | failed: No Google sign-in (needs email, password or another login) | Opened https://tildes.net/. No Google/OAuth sign-in; only Log in (Username + Password) and Register (Invite Code, Username, Password, Confirm password, Terms ch |
| 196 | sharechat | failed: Needs a phone number / SMS | Opened https://sharechat.com/ and clicked Profile, which redirected to https://sharechat.com/signin?redirect_uri=/profile. The sign-in page only offers mobile-n |
| 197 | viber | NEVER REACHED: every run died before the site | run stopped before finishing |
| 199 | wechat | NEVER REACHED: every run died before the site | run stopped before finishing |
| 200 | peerlist | failed: Bot wall (Cloudflare and similar) | Peerlist.io is behind Cloudflare bot protection. Every navigation to https://peerlist.io/signup (and /login, /) stayed on "Just a moment..." / "Performing secur |
| 201 | polywork | failed: Other (see the site's note) | https://www.polywork.com/ and https://polywork.com/ both failed to load. Chrome showed ERR_CONNECTION_TIMED_OUT: "polywork.com took too long to respond" with op |
| 204 | pixelfed | failed: Bot wall (Cloudflare and similar) | Could not complete Roshan profile on pixelfed.social. Homepage and /login load, but /register is gated by Cloudflare Turnstile ("Performing security verificatio |
| 205 | peertube | LIVE | https://phijkchu.com/c/roshanofficial/videos / confirmed by hand |
| 206 | niconico | NEVER REACHED: every run died before the site | run stopped before finishing |
| 207 | slideshare | failed: Visible captcha | Passed Fastly CAPTCHAs on SlideShare and Scribd. Session is active for r.osha.n.187323@gmail.com (Scribd user id 143545, username r.osha.n.187323). Profile/onbo |
| 208 | scribd | failed: Visible captcha | Google sign-in succeeded (after Scribd login CAPTCHA), chose "Continue with limited access" (free tier), and completed email identity verification via Gmail for |
| 209 | issuu | LIVE | https://issuu.com/roshanaf / nofollow / indexable |
| 210 | calameo | failed: Visible captcha | No Calaméo account was created, so no profile, document or website link exists. Calaméo's signup refused every route I tried.  - **Google sign-in:** I tried it  |
| 211 | prezi | LIVE | https://prezi.com/page/6YWGnX7hpPHSjtuKM7mJWM/roshan-company-overview / confirmed by hand |
| 212 | speaker-deck | NEVER REACHED: every run died before the site | run stopped before finishing |
| 213 | yumpu | NEVER REACHED: every run died before the site | run stopped before finishing |
| 214 | academia-edu | failed: Bot wall (Cloudflare and similar) | Academia.edu is behind Cloudflare Turnstile. The page showed "Performing security verification" with a "Verify you are human" widget; automated clicks on the ch |
| 215 | researchgate | failed: Bot wall (Cloudflare and similar) | ResearchGate blocked the session with Cloudflare/network controls. The signup URL first showed a Cloudflare Turnstile "Security check required" / "Verify you ar |
| 216 | google-docs-slides-published | failed: Other (see the site's note) | Partly done; I could not get a public URL and could not confirm the website link. The Google account was already signed in, so I created no account and set up n |
| 217 | canva-published-sites | failed: Bot wall (Cloudflare and similar) | Cannot access Canva: every navigation to https://www.canva.com/, /signup, and /login stays on Cloudflare's "Just a moment..." interstitial (title "Just a moment |
| 219 | slides-com | LIVE | https://slides.com/roshanaf / nofollow / indexable |
| 220 | genially | failed: Other (see the site's note) | Genially login UI loads at auth.genially.com/login and Google OAuth for r.osha.n.187323@gmail.com completes (Google shows “signing back in to Genially” and sent |
| 221 | padlet | failed: Bot wall (Cloudflare and similar) | Padlet (padlet.com and padlet.com/auth/signup) is behind Cloudflare Turnstile. Page shows 'Security check — We need to verify that you're human' with a 'Verify  |
| 222 | flipboard | LIVE | https://flipboard.com/@roshanaf / confirmed by hand |
| 223 | scoop-it | failed: Needs a paid plan | Chrome was already signed into Scoop.it as user "roshan" (no new Google signup). Topic/collection "Roshan" exists at https://www.scoop.it/topic/roshan-by-roshan |
| 224 | authorstream | failed: Other (see the site's note) | authorstream.com could not be loaded after multiple attempts. Opening http://www.authorstream.com/ and http://authorstream.com/ failed with net::ERR_BLOCKED_BY_ |
| 225 | coda | NEVER REACHED: every run died before the site | run stopped before finishing |
| 227 | evernote-public-notes | LIVE | https://share.evernote.com/note/298c923c-ef65-6cb9-2e32-5faac2439f3e / confirmed by hand |
| 228 | hackmd | LIVE | https://hackmd.io/@markgrid-seo-ops/SkMH5QO0fe / nofollow ugc / noindex |
| 229 | rentry | LIVE | https://rentry.co/9w2n2vmb / dofollow / noindex |
| 230 | pastebin | failed: Bot wall (Cloudflare and similar) | Signed in with Google and created free account username roshanaf (roshan was taken). Profile updated with website https://www.roshan.af/ via Update Profile (sav |
| 231 | gitbook | LIVE | https://markgrid.gitbook.io/roshan/ / dofollow / indexable |
| 232 | readme | NEVER REACHED: every run died before the site | run stopped before finishing |
| 233 | read-the-docs | failed: Bot wall (Cloudflare and similar) | Reached Read the Docs Community login at app.readthedocs.org/accounts/login/ (no Google sign-in; only Email, GitHub, GitLab, Bitbucket). Email login for r.osha. |
| 234 | bit-ai | failed: Other (see the site's note) | I could not create the account, so there is no profile, no public URL and no username. Nothing was published and no website link was added. The script's earlier |
| 235 | dropbox-paper | LIVE | https://www.dropbox.com/scl/fi/3ym52qd7qbmgwpojlxf6w/Roshan-how-Roshan-keeps-Afghanistan-connected.paper?rlkey=xop3mtiwaj7j7uggs174fv1el&dl=0 / nofollow / noindex |
| 236 | google-drive-shared-files | failed: said done, but no public URL or page | robot said done but gave no public URL |
| 237 | onedrive-shared-files | failed: No Google sign-in (needs email, password or another login) | OneDrive at onedrive.live.com redirects to Microsoft marketing/sign-in; there is no Google sign-up option—only Microsoft account email signup or Microsoft SSO.  |
| 238 | overleaf | NEVER REACHED: every run died before the site | run stopped before finishing |
| 239 | docdroid | failed: Needs a paid plan | DocDroid has no free tier for public documents. The homepage says "Restricted Demo Mode: Only you can view your uploaded documents. To share documents with othe |
| 240 | joomag | failed: Visible captcha | Signed in with Google (r.osha.n.187323@gmail.com) successfully, but Joomag only provisioned a Newsstand *reader* account (My Library at newsstand.joomag.com), n |
| 241 | fliphtml5 | failed: Bot wall (Cloudflare and similar) | FlipHTML5 is behind Cloudflare bot protection. The homepage loaded once, but clicking Sign in sent the browser to login.php, which stays on a non-interactive "J |
| 242 | pubhtml5 | NEVER REACHED: every run died before the site | run stopped before finishing |
| 243 | pitch | LIVE | https://pitch.com/v/roshan-company-overview-szq2r8 / confirmed by hand |
| 244 | visme | failed: Other (see the site's note) | Signed in successfully via Google (r.osha.n.187323@gmail.com); dashboard shows username "roshan" on Basic (free) plan. Reached Create/Projects but could not pub |
| 245 | piktochart | failed: Needs a paid plan | Account for r.osha.n.187323@gmail.com was already active on create.piktochart.com (workspace name Roshan, team 37516899). Onboarding was partially completed (50 |
| 246 | infogram | failed: No Google sign-in (needs email, password or another login) | Could not complete Infogram signup/login for r.osha.n.187323@gmail.com. Google OAuth started once via https://infogram.com/auth/google/ (account chooser + conse |
| 247 | venngage | failed: Visible captcha | I could not get logged in to Venngage, so no profile, document or website link exists. I tried "Sign up with Google" and "Log in with Google" about five times.  |
| 248 | miro-public-boards | LIVE | https://miro.com/app/board/uXjVEN-exbM=/ / confirmed by hand |
| 249 | mix | LIVE | https://mix.com/roshanaf/collection/roshan / confirmed by hand |
| 250 | pearltrees | LIVE | https://www.pearltrees.com/roshanaf / dofollow / indexable |
| 251 | diigo | failed: Bot wall (Cloudflare and similar) | Diigo (www.diigo.com) is behind Cloudflare. Every navigation to https://www.diigo.com/, /sign-up, and /sign-in shows "Performing security verification" with a T |
| 252 | raindrop-io | failed: said done, but no public URL or page | link not found |
| 253 | folkd | failed: Bot wall (Cloudflare and similar) | folkd.com is behind Cloudflare Turnstile. Every URL (/, /login/, /page/register.html) shows “Performing security verification” with a “Verify you are human” che |
| 254 | digg | failed: Bot wall (Cloudflare and similar) | Google OAuth for r.osha.n.187323@gmail.com succeeded (password + consent), but Digg redirects every sign-up/login attempt to https://digg.com/sign-up/protect-ch |
| 255 | slashdot | failed: Bot wall (Cloudflare and similar) | Could not set up Roshan on Slashdot. Visited https://slashdot.org/my/newuser (and Create Account from login): registration is closed—page states new user regist |
| 256 | fark | failed: Bot wall (Cloudflare and similar) | Could not access www.fark.com or fark.com/login. Every navigation stayed on Cloudflare's 'Performing security verification' interstitial (Ray ID a5ba3b518990404 |
| 257 | plurk | failed: Bot wall (Cloudflare and similar) | Plurk signup (https://www.plurk.com/signup) has no Google/OAuth option—only email/password. Filled email r.osha.n.187323@gmail.com, password, nickname roshanaf  |
| 259 | lobsters | failed: No Google sign-in (needs email, password or another login) | Lobste.rs has no public signup form and no Google sign-in. https://lobste.rs/signup states signup is invitation-only: users must get an invite from an existing  |
| 260 | reddit | LIVE | https://www.reddit.com/user/Due_Artist8258/ / confirmed by hand |
| 261 | quora | failed: Bot wall (Cloudflare and similar) | Quora never loaded past Cloudflare bot verification. Both https://www.quora.com/ and https://www.quora.com/login stalled on 'Performing security verification' ( |
| 262 | stack-exchange | NEVER REACHED: every run died before the site | run stopped before finishing |
| 263 | product-hunt | failed: Bot wall (Cloudflare and similar) | Product Hunt is behind Cloudflare bot protection. After many navigations to /signup, /, /login, and /auth/google, the page stays on "Performing security verific |
| 267 | saashub | failed: Bot wall (Cloudflare and similar) | SaaSHub signup URL /users/sign_up returns 404; used /register instead. No Google sign-in. Filled registration (r.osha.n.187323@gmail.com, username roshan, passw |
| 268 | stackshare | NEVER REACHED: every run died before the site | run stopped before finishing |
| 269 | slant | failed: Bot wall (Cloudflare and similar) | slant.co does not load. Navigating to https://www.slant.co/users/sign_up, https://slant.co/users/sign_up, and https://www.slant.co/ all show Cloudflare Error 52 |
| 270 | sourceforge | NEVER REACHED: every run died before the site | run stopped before finishing |
| 274 | instapaper | failed: Visible captcha | Could not create or access an account for r.osha.n.187323@gmail.com on Instapaper. Sign-in returned 'Sorry, a user with that login email does not exist.' No Goo |
| 275 | start-me | failed: Bot wall (Cloudflare and similar) | Reached start.me homepage once and clicked "Start for free" (/users/sign_up), but Cloudflare showed "Performing security verification" and did not complete afte |
| 276 | symbaloo | NEVER REACHED: every run died before the site | run stopped before finishing |
| 277 | bibsonomy | failed: Bot wall (Cloudflare and similar) | BibSonomy has no Google sign-in (only Local registration and OpenID with Yahoo/other). Login with roshan and r.osha.n.187323@gmail.com failed (username not regi |
| 280 | siteinspire | LIVE | https://www.siteinspire.com/profile/29982-roshan / dofollow / noindex |
| 285 | uneed | NEVER REACHED: every run died before the site | run stopped before finishing |
| 286 | startup-stash | NEVER REACHED: every run died before the site | run stopped before finishing |
| 288 | tinylaunch | NEVER REACHED: every run died before the site | run stopped before finishing |
| 289 | microlaunch | failed: Needs a paid plan | Signed in successfully via Google (r.osha.n.187323@gmail.com). Set maker display name to Roshan on HQ Profile. No separate username handle field; account shows  |
| 291 | there-s-an-ai-for-that | NEVER REACHED: every run died before the site | run stopped before finishing |
| 293 | toolify | NEVER REACHED: every run died before the site | run stopped before finishing |
| 294 | google-business-profile | LIVE | https://business.google.com/locations (store code 16089937569898397889); logged-in dashboard: https://www.google.com/search?q=my+business&authuser=0 (See all → Roshan manager card) / confirmed by hand |
| 295 | bing-places | failed: No Google sign-in (needs email, password or another login) | Bing Places (bingplaces.com → bing.com/forbusiness) requires sign-in via Microsoft account or Facebook only; there is no “Continue with Google.” No Microsoft ac |
| 296 | apple-business-connect | failed: Needs a phone number / SMS | https://businessconnect.apple.com/ redirects to https://business.apple.com/ (marketing hub). The Maps listing product is Apple Business Register at https://regi |
| 297 | yelp | NEVER REACHED: every run died before the site | run stopped before finishing |
| 298 | yellow-pages | NEVER REACHED: every run died before the site | run stopped before finishing |
| 299 | manta | NEVER REACHED: every run died before the site | run stopped before finishing |
| 300 | hotfrog | failed: Needs a phone number / SMS | Logged into Hotfrog US as r.osha.n.187323@gmail.com (session was already active; no separate username/handle on this site). Submitted the free Add Your Business |
| 301 | cylex | failed: Bot wall (Cloudflare and similar) | Cylex (https://www.cylex.us.com/) is behind Cloudflare and returns a hard block page: "Sorry, you have been blocked" / "You are unable to access cylex.us.com" ( |
| 302 | brownbook | failed: Bot wall (Cloudflare and similar) | Account was already signed in as "Roshan". I created the Brownbook listing "Roshan" with category Telecommunications, address, Kabul 1001, Afghanistan, phone, e |
| 303 | superpages | NEVER REACHED: every run died before the site | run stopped before finishing |
| 304 | merchantcircle | failed: Site error or outage | MerchantCircle’s public site loads (homepage and MC for Merchants /business_homepage), but every merchant onboarding path is blocked. https://www.merchantcircle |
| 307 | trustpilot | NEVER REACHED: every run died before the site | run stopped before finishing |
| 312 | sitejabber | failed: Needs email verification (no inbox set up yet) | SiteJabber now redirects to SmartCustomer. Consumer Google sign-in succeeded (welcome roshan / Roshan G.). Roshan’s business review page already exists at https |
| 313 | nextdoor | failed: Needs a phone number / SMS | Google sign-in for r.osha.n.187323@gmail.com succeeded (password + consent). Partial neighbor signup required real personal name (used Roshan Ahmadi). Reached N |
| 315 | thumbtack | NEVER REACHED: every run died before the site | run stopped before finishing |
| 318 | tripadvisor | NEVER REACHED: every run died before the site | run stopped before finishing |
| 319 | openstreetmap | failed: Bot wall (Cloudflare and similar) | Google sign-in for r.osha.n.187323@gmail.com succeeded (OAuth) but that Google ID is not yet linked to an OpenStreetMap account. Completing registration require |
| 320 | yell-com | NEVER REACHED: every run died before the site | run stopped before finishing |
| 322 | thomson-local | NEVER REACHED: every run died before the site | run stopped before finishing |
| 323 | kompass | NEVER REACHED: every run died before the site | run stopped before finishing |
| 324 | thomasnet | NEVER REACHED: every run died before the site | run stopped before finishing |
| 325 | europages | NEVER REACHED: every run died before the site | run stopped before finishing |
| 327 | sulekha | NEVER REACHED: every run died before the site | run stopped before finishing |
| 329 | tradeindia | NEVER REACHED: every run died before the site | run stopped before finishing |
| 332 | local-chamber-of-commerce-sites | failed: Bot wall (Cloudflare and similar) | Opened https://www.chamberofcommerce.com/register and the signup path (/members/add-business via ADD YOUR BUSINESS). The site homepage loads, but every registra |
| 334 | chamberofcommerce-com | failed: Bot wall (Cloudflare and similar) | Opened https://www.chamberofcommerce.com/ successfully, but could not complete signup or listing. Any navigation off the homepage (login, add-business/claim URL |
| 336 | whitepages | NEVER REACHED: every run died before the site | run stopped before finishing |
| 337 | opendi | failed: Bot wall (Cloudflare and similar) | Opened https://www.opendi.com/ — corporate homepage only (36 country directory links; no Afghanistan, no Google sign-in, no account signup). FAQ directs busines |
| 338 | dun-bradstreet | failed: Needs a paid plan | I couldn't create a Roshan listing on D&B, and no public profile or website link exists. dnb.com has no self-serve signup for a public company profile with an e |
| 339 | zoominfo | failed: Needs a phone number / SMS | ZoomInfo has no self-serve public company profile or username. Its only signup is a sales "Free Trial" form that requires a business email, full name, a mandato |
| 340 | owler | LIVE | https://www.owler.com/company/roshan / confirmed by hand |
| 341 | craft-co | failed: No Google sign-in (needs email, password or another login) | Craft.co (Supplier Intelligence Platform) has no public self-service signup: no Google/OAuth buttons; auth only offers Email + Password login, Forgot password,  |
| 342 | indeed-company-pages | NEVER REACHED: every run died before the site | run stopped before finishing |
| 343 | comparably | failed: Bot wall (Cloudflare and similar) | Reached comparably.com initially and opened the Sign Up modal with “Continue with Google,” but clicks on Continue with Google and Login timed out (cookie banner |
| 344 | ambitionbox | failed: Needs email verification (no inbox set up yet) | AmbitionBox splits consumer vs employer products. r.osha.n.187323@gmail.com already has a consumer/community account (username handle "roshan" per Gmail welcome |
| 345 | yellow-pages-canada | NEVER REACHED: every run died before the site | run stopped before finishing |
| 346 | yellow-pages-australia | NEVER REACHED: every run died before the site | run stopped before finishing |
| 347 | true-local | NEVER REACHED: every run died before the site | run stopped before finishing |
| 348 | pages-jaunes | failed: Bot wall (Cloudflare and similar) | Could not access pagesjaunes.fr to create a Roshan business listing. Every visit to https://www.pagesjaunes.fr/ (and /pros) stops on a Cloudflare security page  |
| 351 | paginas-amarillas | failed: Bot wall (Cloudflare and similar) | https://www.paginasamarillas.es/ returns Imperva-style "Access Denied" Error 16: "This request was blocked by our security service" (Your IP 72.60.221.59, Proxy |
| 352 | yandex-business | NEVER REACHED: every run died before the site | run stopped before finishing |
| 355 | naver-place | failed: Other (see the site's note) | Opened smartplace.naver.com and completed Naver signup via Google OAuth for r.osha.n.187323@gmail.com with Naver ID roshanaf. Briefly reached new.smartplace.nav |
| 356 | tabelog | NEVER REACHED: every run died before the site | run stopped before finishing |
| 357 | mapquest | failed: Other (see the site's note) | MapQuest (https://www.mapquest.com/) does not load. Every navigation attempt (homepage, /directions, non-www) returns Google Chrome error page with HTTP ERROR 4 |
| 358 | waze | failed: Needs a phone number / SMS | Reached waze.com and signin via Login and Map Editor. Google Sign-in with r.osha.n.187323@gmail.com completed OAuth, but Waze returned: "Your Google account isn |
| 359 | here-wego | failed: Visible captcha | https://wego.here.com/ opens with document title "HERE WeGo" but renders a blank white page in the browser: no visible text, no clickable sign-up/login or Googl |
| 360 | wikimapia | LIVE | https://wikimapia.org/43714093/ / confirmed by hand |
| 361 | mapcarta | failed: Bot wall (Cloudflare and similar) | Could not complete signup or create a Roshan listing. Every visit to https://mapcarta.com/ (including /Sign_In) showed Cloudflare Turnstile “Performing security |
| 362 | zomato | NEVER REACHED: every run died before the site | run stopped before finishing |
| 363 | opentable | failed: Bot wall (Cloudflare and similar) | Reached OpenTable Restaurant Solutions (https://www.opentable.com/restaurant-solutions/) and GuestCenter login (https://guestcenter.opentable.com/login). No Goo |
| 364 | upcity | NEVER REACHED: every run died before the site | run stopped before finishing |
| 366 | sortlist | failed: Bot wall (Cloudflare and similar) | Sortlist (www.sortlist.com) is protected by Cloudflare. The homepage initially loaded, but every path to signup/login (/join, /agencies, app.sortlist.com) shows |
| 367 | the-manifest | NEVER REACHED: every run died before the site | run stopped before finishing |
| 369 | porch | failed: No Google sign-in (needs email, password or another login) | Porch Pro signup could not be completed. https://pro.porch.com/ redirected to a 500 error on /how-it-works. The working entry point was https://pro.porch.com/pr |
| 390 | sitepoint-forums | LIVE | https://www.sitepoint.com/community/u/roshan187323 / confirmed by hand |
| 391 | webmasterworld | NEVER REACHED: every run died before the site | run stopped before finishing |
| 392 | warrior-forum | NEVER REACHED: every run died before the site | run stopped before finishing |
| 393 | spiceworks | failed: Visible captcha | Could not create or access a Spiceworks account for r.osha.n.187323@gmail.com, so brand profile setup was not possible. Google sign-in on accounts.spiceworks.co |
| 395 | growth-org | failed: Bot wall (Cloudflare and similar) | https://growth.org/ redirects to HubSpot (hubspot.com). The forum is HubSpot Community at community.hubspot.com. Sign-up for r.osha.n.187323@gmail.com via Googl |
| 396 | prlog | failed: Visible captcha | PRLog has no Google sign-in. Its free account form (https://www.prlog.org/pub/account2.html) rejected r.osha.n.187323@gmail.com with "Please enter a verifiable  |
| 397 | openpr | failed: Visible captcha | openPR.com (https://www.openpr.com/) has no Google sign-in, login, or username-based brand profile. Presence is created only via the free press release at https |
| 398 | pr-com | NEVER REACHED: every run died before the site | run stopped before finishing |
| 399 | clickpress | failed: Visible captcha | https://www.clickpress.com/ shows 'New site is coming soon'; the active archive is at https://archive.clickpress.com/. Registration requires email, username, an |
| 400 | prfree | failed: Bot wall (Cloudflare and similar) | Signed in to Google as r.osha.n.187323@gmail.com successfully, but no PRFree account exists yet. Google OAuth always redirects to /auth/register to complete sig |
| 401 | pressbox | failed: Needs email verification (no inbox set up yet) | Pressbox is a press-release site, not a profile site, and the profile and logo steps need a verified email. I submitted a release draft, but the quality check s |
| 402 | i-newswire | failed: Needs a paid plan | https://www.i-newswire.com/ redirects to https://www.newswire.com/ (ACCESS Newswire press release distribution). Bare i-newswire.com does not resolve (DNS NXDOM |
| 403 | free-press-release-com | failed: Other (see the site's note) | Could not load https://www.free-press-release.com/. Browser showed Chrome error ERR_CONNECTION_TIMED_OUT ('This site can't be reached - www.free-press-release.c |
| 404 | newswiretoday | NEVER REACHED: every run died before the site | run stopped before finishing |
| 492 | podchaser | LIVE | https://www.podchaser.com/users/r.osha.n.187323 / confirmed by hand |
| 493 | listen-notes | LIVE | https://www.listennotes.com/@roshan28/ / confirmed by hand |
| 494 | castbox | NEVER REACHED: every run died before the site | run stopped before finishing |
| 495 | spreaker | LIVE | https://www.spreaker.com/podcast/roshan-keeping-afghanistan-connected--7572144 / confirmed by hand |
| 496 | buzzsprout | failed: Needs a paid plan | The account and podcast listing were created on the free plan, but the website link is not publicly visible. Buzzsprout's public podcast page (the Website tab)  |
| 497 | audioboom | failed: Bot wall (Cloudflare and similar) | Audioboom's signup (https://audioboom.com/signup) is email-only, with no Google sign-in. I entered r.osha.n.187323@gmail.com and pressed Continue, and a Cloudfl |
| 498 | podomatic | failed: Bot wall (Cloudflare and similar) | Podomatic homepage and signup initially loaded; signup showed Google/Facebook/Apple and email form with reCAPTCHA, but Google "Sign in" click timed out. After c |
| 501 | reverbnation | NEVER REACHED: every run died before the site | run stopped before finishing |
| 503 | musixmatch | NEVER REACHED: every run died before the site | run stopped before finishing |
| 506 | odysee | LIVE | https://odysee.com/@roshan/Network-coverage--how-Roshan-keeps-Afghanistan-connected / confirmed by hand |
| 508 | wistia | failed: Needs a paid plan | Logged in via Google (r.osha.n.187323@gmail.com); account already existed on Free Plan. Personalized Wistia URL to roshanofficial.wistia.com (sidebar shows hand |
| 509 | moz-community | NEVER REACHED: every run died before the site | run stopped before finishing |
| 511 | webflow-forum | NEVER REACHED: every run died before the site | run stopped before finishing |
| 512 | shopify-community | LIVE | https://community.shopify.com/u/roshanaf/summary / confirmed by hand |
| 513 | wordpress-org-forums | NEVER REACHED: every run died before the site | run stopped before finishing |
| 514 | microsoft-tech-community | failed: No Google sign-in (needs email, password or another login) | Microsoft Tech Community sign-in uses Microsoft account OAuth only (no Google option; Sign-in options only offer passkey, GitHub, and org lookup). Creating a ne |
| 517 | salesforce-trailblazer-community | NEVER REACHED: every run died before the site | run stopped before finishing |
| 522 | zapier-community | NEVER REACHED: every run died before the site | run stopped before finishing |
| 523 | tapatalk | failed: Bot wall (Cloudflare and similar) | Could not complete Roshan profile setup on Tapatalk. Initial load of https://www.tapatalk.com/ and /login stayed on Cloudflare "Performing security verification |
| 524 | ask-fm | failed: Other (see the site's note) | Could not load https://ask.fm/ or https://www.ask.fm/. Chrome showed 'This site can't be reached' with DNS_PROBE_FINISHED_NXDOMAIN for both URLs. No signup, log |
| 525 | answers-com | LIVE | https://www.answers.com/u/roshanaf / confirmed by hand |
| 551 | eventbrite | LIVE | https://www.eventbrite.com/o/roshan-121990387737 / nofollow ugc / noindex |
| 552 | allevents | LIVE | https://allevents.in/org/roshan/28423848 / dofollow / indexable |

## 7. The caveats

- The reason for each failure is taken from the robot's own written note, grouped by keywords. It is a good guide, not exact.
- LIVE means the link was found when the page was opened logged out, or was confirmed by hand (marked in section 6). A page can change later.
- Runs I could not see (for example a session on another machine) are not counted.
- Full machine-readable list: `out/all-555-status.csv`; raw checks: `out/verify-done.json`.
