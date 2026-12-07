# Recipe: thomasnet

- Status: blocked_challenge
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-18T14:24:47.955Z
- Run: /root/offpage-runner/out/signup/roshan/thomasnet-20261118-142420

## What happened / how to repeat

I could not create the ThomasNet listing, so no account, profile or website link exists. The first load of https://www.thomasnet.com/suppliers/ showed "Access is temporarily restricted – We detected unusual activity from your device or network" (IP 72.60.221.59). I then reloaded /suppliers/ twice and the homepage once. Every load stayed on "Verifying the device... The requested content will be available after verification." with a spinner, and no signup form ever appeared. Nothing was filled or submitted. Recipe for another brand: 1. Open the signup URL. 2. Wait for the device verification page to clear. 3. Choose Google sign-in with {brand.email}, or fill the form. 4. Add {brand.name}, {brand.url}, {brand.bio}. This session was blocked at step 2.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_look
4. mcp__browser__browser_look
5. mcp__browser__browser_goto
6. mcp__browser__browser_look
7. mcp__browser__browser_goto
8. mcp__browser__browser_look
9. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
