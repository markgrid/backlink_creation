# Roshan signup workflow (Cursor copy)

> **Local download?** Start with [LOCAL-HANDOFF.md](LOCAL-HANDOFF.md).

This folder is a separate copy of the signup bot for Cursor. The Claude Max driver in `offpage-runner` (`OFFPAGE_RUNNER`) is unchanged and has been the other parallel lane.

## What the bot does

For one platform at a time, open that site's signup page in a Chrome window that is already signed into Roshan's Google account, create the free account, and publish one public item that links to https://www.roshan.af/.

The item matches the site. A profile site gets a profile. A document site gets the overview file. A directory gets a listing. A blog gets one short article. If the site asks for a list, event, podcast, image, or bookmark, create that item from the facts in the task. Do not wait for another file.

## Accounts

- Client: Roshan (Telecom Development Company Afghanistan LLC)
- Google account already signed in: r.osha.n.187323@gmail.com
- The password for that Google account is not stored in this folder. The task file prepared for each run includes it when Google asks. Type that password and continue.
- Public brand email on the website: media.relations@roshan.af
- Brand facts, bios, and the article template: `memory/roshan.yaml`
- Logo, cover, and overview PDF/DOCX/PPTX paths are listed in that file and are copied into the run folder before the browser starts.

## How a run is prepared

`cursor-signup.sh` does not modify the Claude scripts. It asks the existing preparer in offpage-runner to write `task.txt` and to copy the Chrome profile and the upload files. Then it starts a separate Chrome container (ports 9400–9499, name `offpage-cursor-<platform>`) and hands the task to the Cursor agent in this folder.

The Chrome profile lives in `/root/offpage-runner/profiles/roshan` and per-site copies in `profiles/roshan.sites/<platform>/`.

## Catalog

220 platforms were probed. The route for each one is in `memory/probe-summary.md`. The site list is in `memory/platforms.yaml`.

Routes the bot already understands:

- google_account — the product is Google itself (Blogger, Docs, Drive, Sites, YouTube). Stay on the signed-in account.
- sso_google — prefer Continue with Google.
- api_ready — an article may already exist from the API lane. The browser path is only for a site that does not already have a live link.
- sso_other — use Google if a Google button exists, otherwise the email form for the Google account, then open Gmail to confirm.
- form_clean and form_invisible_check — email form with the Google account, then confirm in Gmail.
- phone_only, paid_only, apple_account — look for an email or Google path. If the only path is a phone, a card, or an Apple ID, stop with the matching status.

## What is already live

Do not create a second account on a site that already has a public Roshan link. As of the last full pass, 29 sites had a live link (18 browser pages plus 11 API articles). YouTube `https://www.youtube.com/@roshanofficial-u7p` was the last new one. The API articles are on Kunal or MarkGrid ops accounts; they still count as posted.

## What this bot does not do

It does not enter card numbers. It does not buy a plan. It does not switch Google accounts. It does not add third-party captcha services, proxies, or phone-number services. If a human-check is still on the page after several real tries, it records blocked_challenge and says what the page showed.
