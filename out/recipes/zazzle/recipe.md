# Recipe: zazzle

- Status: done
- Public URL: https://www.zazzle.com/mbr/238641453597146726
- Username: roshan
- Link added: true
- Saved: 2026-11-19T03:24:55.458Z
- Run: /root/offpage-runner/out/signup/roshan/zazzle-20261119-032224

## What happened / how to repeat

Profile is live at https://www.zazzle.com/mbr/238641453597146726 (username shown "roshan"; account handle r.osha.n.187323). The website link https://www.roshan.af/ is visible as a globe icon under "Connect". It is NOT shown with the custom anchor text "Afghanistan's fastest 4G network", because Zazzle only has a Website URL field. Name, tagline and About text were saved. The logo and banner were not uploaded: the media dialog opened, but the upload showed "0 results" and the profile still shows the default avatar and banner. The /app/... file paths did not exist, so I used the /root/offpage-runner/out/... copies.

Recipe:
1. Open https://www.zazzle.com/, click Sign in, then Continue with Google, pick {brand.email}, type the Google password and click Next, then Continue.
2. Click the account icon, then My Account, then My Profile (/mbr/<id>), then Settings.
3. Fill First Name={brand.name}, Tagline={short tagline}, About={unique bio}, Website URL={brand.url}. Click Submit; "Your settings have been updated" appears.
4. For the banner or avatar, click "Add image" and upload the file ({brand.logo} / {brand.cover}). This did not complete for me.
5. Click View public profile and confirm the globe link under Connect.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_click
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_look
8. mcp__browser__browser_click
9. mcp__browser__browser_goto
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_click
12. mcp__browser__browser_click
13. mcp__browser__browser_click
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_type
17. mcp__browser__browser_type
18. mcp__browser__browser_upload
19. mcp__browser__browser_upload
20. mcp__browser__browser_click
21. mcp__browser__browser_click
22. mcp__browser__browser_upload
23. mcp__browser__browser_look
24. mcp__browser__browser_goto
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
