# Recipe: maven-central

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-19T04:21:54.820Z
- Run: /root/offpage-runner/out/signup/roshan/maven-central-20261119-041928

## What happened / how to repeat

The account was created and signed in, but I could not put the Roshan website link on a public page. Maven Central has no public profile or listing page with a website field. The script's fill failed because the "website" label matched a "Copy PURL" button on a component page, not a form field. No public URL exists and the website link is not visible anywhere. Username: none (the account is tied to the Google login r.osha.n.187323@gmail.com).

What I did:
1. Opened https://central.sonatype.com/ and clicked Sign In.
2. Clicked "Continue with Google" and chose r.osha.n.187323@gmail.com.
3. Typed the Google password when asked, pressed Enter, then clicked Continue on the consent screen. This signed me into Central Portal.
4. Opened /publishing/namespaces. The page showed "No Namespace(s) Found" and a "No verified namespaces" modal. The Close and Register New Namespace clicks timed out because the modal kept covering the page.

What the site offers: the only account-level item is a namespace, such as af.roshan. Registering one requires DNS TXT verification on the roshan.af domain, which I cannot do from the browser. A namespace page does not show a website link publicly either. A component POM could carry a URL, but that needs a verified namespace and a published artifact, which was not part of this task.

Reusable recipe:
1. Go to the signup URL and click Sign In.
2. Click Continue with Google and pick {brand.email}.
3. Enter the Google password if asked, then click Continue.
4. Open /publishing/namespaces. Expect no profile or website field, only namespace registration that needs domain DNS verification of {brand.url}.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_press
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_goto
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
