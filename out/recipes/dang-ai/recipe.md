# Recipe: dang-ai

- Status: blocked_paid
- Public URL: (none)
- Username: (none)
- Link added: false
- Saved: 2026-11-18T13:50:31.852Z
- Run: /root/offpage-runner/out/signup/roshan/dang-ai-20261118-134757

## What happened / how to repeat

No Roshan listing was created and no website link is on a public Dang.ai page. Dang.ai only lists AI tools. Every route to a listing needs either a payment or something I can't do.

What I did:
1. Opened https://dang.ai/, clicked Submit, then "Submit for free". That went to /login.
2. Entered r.osha.n.187323@gmail.com and clicked "Continue with email". The site sent a sign-in email with a link and a code.
3. Opened mail.google.com in the same tab. Google asked for the password, so I typed the one provided. I opened the "Sign in to Dang.ai" email and loaded its confirm URL (https://dang.ai/auth/confirm?token_hash=…). That created the free account and signed me in.
4. On /pricing the plans were:
   - Basic: $49 one-time.
   - Pro: $49 today, then $19/month.
   - Free: needs a crawlable dofollow backlink to dang.ai on the brand's own site, plus a backlink page URL. It also needs ticked confirmations that the product is an AI tool and that the backlink will stay live. Review takes up to 4 weeks.
5. Clicked "Select Free". The form asked for name, email, tool website URL, backlink page URL and those confirmations.

Why I stopped:
- The paid plans need a card, which I must not enter.
- The free plan needs a dang.ai link placed on roshan.af, which I can't edit.
- Roshan is a telecom company, not an AI tool. Ticking the "this is an AI tool" box would be false.

Username: none, because the site has no username or profile step. The account exists for r.osha.n.187323@gmail.com.

Reusable recipe:
1. Go to {site}/pricing and click "Submit for free".
2. Enter {brand.email} and click "Continue with email".
3. Open Gmail, open the "Sign in to Dang.ai" email and use the confirm link or the 6-digit code.
4. On /pricing, click "Select Free". The form then needs {brand.url}, a backlink page URL carrying a dang.ai link, and the confirmations.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_click
6. mcp__browser__browser_goto
7. mcp__browser__browser_click
8. mcp__browser__browser_look
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_look
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_click_xy
18. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
