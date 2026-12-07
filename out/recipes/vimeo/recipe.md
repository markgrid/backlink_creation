# Recipe: vimeo

- Status: done
- Public URL: https://vimeo.com/roshanaf
- Username: roshanaf
- Link added: true
- Saved: 2026-11-17T23:34:42.592Z
- Run: /root/offpage-runner/out/signup/roshan/vimeo-20261117-233131

## What happened / how to repeat

The profile is public at https://vimeo.com/roshanaf and the link "Roshan Afghanistan" is visible on it. I did not open the video to check whether its description also carries the link. I did not check whether the logo upload I attempted this session changed anything, because the avatar already showed the Roshan logo.

The account was already created (user ID 265930591, free plan). The script had set the username to roshanaf, a bio containing https://www.roshan.af/, a website link titled "Roshan Afghanistan", and one video, "Building Mobile Connectivity in Afghanistan: A Look at Roshan". I did not create the video or the link myself.

Problems I hit:
- The /join URL came back with a trailing dot and showed a 404 page. Re-opening https://vimeo.com/join redirected to /home, so I was already logged in.
- My upload of the logo from the /app/ path failed because the file does not exist there. The same file under /root/offpage-runner/out/... went through with no error.
- The bio text I typed was not checked afterwards. The profile bio is the one the script set, not mine.
- The cover banner was not uploaded.
- https://vimeo.com/roshan is a different person's profile, so I did not use it.

Recipe:
1. Open {signup_url} and log in if needed.
2. Go to https://vimeo.com/settings/profile/general.
3. Turn on "Allow others to see your profile" (if "Allow others to see your profile" is off).
4. Upload {brand.logo} through "Upload new image" (use the path that exists on the local machine).
5. Fill the Bio textarea with {brand.bio}.
6. Click "+ Add a new link", enter Title "{brand.name} Afghanistan" and URL {brand.url}, then click Save.
7. Open https://vimeo.com/{username} and confirm the link and bio are visible.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_goto
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_click
6. mcp__browser__browser_click_xy
7. mcp__browser__browser_upload
8. mcp__browser__browser_upload
9. mcp__browser__browser_type
10. mcp__browser__browser_press
11. mcp__browser__browser_press
12. mcp__browser__browser_type
13. mcp__browser__browser_click
14. mcp__browser__browser_type
15. mcp__browser__browser_type
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_goto
22. mcp__browser__browser_look
23. mcp__browser__browser_goto
24. mcp__browser__browser_look
25. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
