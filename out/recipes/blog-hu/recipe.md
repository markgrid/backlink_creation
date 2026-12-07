# Recipe: blog-hu

- Status: blocked_other
- Public URL: (none)
- Username: (none)
- Link added: null
- Saved: 2026-11-17T21:44:48.435Z
- Run: /root/offpage-runner/out/signup/roshan/blog-hu-20261117-214421

## What happened / how to repeat

Signup is blocked. https://www.blog.hu/regisztracio redirects to the homepage. The "Kezdd el!" / "Regisztrálok!" button leads to https://indapass.hu/regisztracio/bloghu/?redirect_to=http%3A%2F%2Fblog.hu%2Fadmin. That page, and the www.indapass.hu variant, return "403 Forbidden – Request forbidden by administrative rules" on 3 tries. No account, article or link was created.
Steps tried:
1. Open {signup_url}.
2. Click "Kezdd el!".
3. Click "Regisztrálok!".
4. Reload the indapass registration URL directly.
The login page offers only Facebook and Indapass logins, so there was no Google sign-in path.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_goto
5. mcp__browser__browser_goto
6. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
