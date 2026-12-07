# Recipe: goodfirms

- Status: blocked_challenge
- Public URL: (none)
- Username: r.osha.n.187323@gmail.com (Google sign-in; company name "Roshan")
- Link added: true
- Saved: 2026-11-18T14:30:09.362Z
- Run: /root/offpage-runner/out/signup/roshan/goodfirms-20261118-140737

## What happened / how to repeat

The Goodfirms company listing for Roshan is created and saved, but it is marked PENDING review. I could not open or confirm the public page: https://www.goodfirms.co/company/roshan is my guess at the URL, not a confirmed one, and it only showed a Cloudflare "Performing security verification / Just a moment..." page on two tries. So I have not seen the website link on a public page. The link https://www.roshan.af/ is saved in the dashboard Website field and is also in the Company Description text as plain text, not a clickable "Roshan" anchor.

Username: Goodfirms has no username step. The account is r.osha.n.187323@gmail.com via Google sign-in, with the company name "Roshan".

Gaps and judgement calls:
- Employee count: I picked 1,000 - 9,999, which was not in the brand facts but is a required field.
- AI tool: a required field. I entered Grammarly with "Proofreading written content". That is a placeholder, not a Roshan fact, and may need changing.
- Service category: "IT & Networking" at 100%, since the site has no telecom category.
- Logo: I used the 180px icon because the 512px logo was rejected for exceeding 500px. I did not upload a cover image; I saw no cover slot.
- Tagline: "Afghanistan's leading total communications provider" (51 characters).
- Why-choose-us reason 3: the "$" was rejected, so it reads "700 million USD invested in Afghanistan".

Recipe:
1. Open {signup_url} (goodfirms.co/get-listed) and click "List your company for free". The email form rejected the Gmail address ("Please use your business email address"), so use Google sign-in instead.
2. Go to myaccount.goodfirms.co/users/login and click "Continue with Google". Choose {brand.email}, type the Google password if asked, and click Continue on the consent screen.
3. On the Get Listed page, click "Get Started" under "List Your Company".
4. Step 1, General Information:
   - Company name: {brand.name}.
   - Tagline: {brand.tagline}, at most 75 characters.
   - Logo: upload an image of 500px or less.
   - Founded: {brand.founded}.
   - Employees and hourly rate: these selects only respond to keyboard. Click the select, press ArrowDown until the right option is highlighted, then Enter.
   - Contact: Website {brand.url}, Phone {brand.phone}, Sales Email {brand.public_email}.
   - Social media: LinkedIn, X, Facebook and Instagram URLs.
   - Company Description: {brand.long_bio} plus "{brand.name}: {brand.url}".
   - Three "why choose you" reasons, 50 characters or fewer each, with no "$".
   - Expand "AI Tools & Purpose" and add one tool with a short purpose. This is required.
   - Click Save & Next.
5. Click "Continue Setup" if it appears. Step 2, Locations: type the city in the Address search and pick the result. Fill Street and Postal Code, then Save & Next.
6. Step 3, Services: search for a category, for example "Network", and pick "IT & Networking". Set the main service percentage to 100 and the Service Focus percentage to 100, then Save & Next.
7. Step 4, Clients & Industries: tick "Telecommunications" and set it to 100%. Click Save & Finish. The listing then shows as pending review in the dashboard.

## Tool sequence (this run)

1. mcp__browser__browser_goto
2. mcp__browser__browser_click
3. mcp__browser__browser_look
4. mcp__browser__browser_click
5. mcp__browser__browser_click_xy
6. mcp__browser__browser_goto
7. mcp__browser__browser_type
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_type
10. mcp__browser__browser_click_xy
11. mcp__browser__browser_type
12. mcp__browser__browser_click_xy
13. mcp__browser__browser_type
14. mcp__browser__browser_click_xy
15. mcp__browser__browser_type
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_type
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_type
20. mcp__browser__browser_click_xy
21. mcp__browser__browser_type
22. mcp__browser__browser_click_xy
23. mcp__browser__browser_click
24. mcp__browser__browser_click
25. mcp__browser__browser_click
26. mcp__browser__browser_click
27. mcp__browser__browser_type
28. mcp__browser__browser_press
29. mcp__browser__browser_look
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_look
33. mcp__browser__browser_click
34. mcp__browser__browser_click
35. mcp__browser__browser_click_xy
36. mcp__browser__browser_click
37. mcp__browser__browser_click_xy
38. mcp__browser__browser_click
39. mcp__browser__browser_type
40. mcp__browser__browser_click_xy
41. mcp__browser__browser_type
42. mcp__browser__browser_upload
43. mcp__browser__browser_type
44. mcp__browser__browser_upload
45. mcp__browser__browser_upload
46. mcp__browser__browser_click_xy
47. mcp__browser__browser_click
48. mcp__browser__browser_click_xy
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_press
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_press
53. mcp__browser__browser_click
54. mcp__browser__browser_click_xy
55. mcp__browser__browser_type
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_type
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_type
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_type
62. mcp__browser__browser_press
63. mcp__browser__browser_click
64. mcp__browser__browser_click_xy
65. mcp__browser__browser_type
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_type
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_type
70. mcp__browser__browser_press
71. mcp__browser__browser_press
72. mcp__browser__browser_click
73. mcp__browser__browser_click_xy
74. mcp__browser__browser_press
75. mcp__browser__browser_press
76. mcp__browser__browser_click
77. mcp__browser__browser_press
78. mcp__browser__browser_press
79. mcp__browser__browser_press
80. mcp__browser__browser_press
81. mcp__browser__browser_press
82. mcp__browser__browser_press
83. mcp__browser__browser_press
84. mcp__browser__browser_press
85. mcp__browser__browser_click
86. mcp__browser__browser_press
87. mcp__browser__browser_click
88. mcp__browser__browser_press
89. mcp__browser__browser_click
90. mcp__browser__browser_press
91. mcp__browser__browser_click
92. mcp__browser__browser_click
93. mcp__browser__browser_press
94. mcp__browser__browser_click
95. mcp__browser__browser_press
96. mcp__browser__browser_click
97. mcp__browser__browser_type
98. mcp__browser__browser_click
99. mcp__browser__browser_click
100. mcp__browser__browser_click
101. mcp__browser__browser_click
102. mcp__browser__browser_type
103. mcp__browser__browser_type
104. mcp__browser__browser_type
105. mcp__browser__browser_type
106. mcp__browser__browser_click
107. mcp__browser__browser_press
108. mcp__browser__browser_click
109. mcp__browser__browser_click_xy
110. mcp__browser__browser_press
111. mcp__browser__browser_press
112. mcp__browser__browser_press
113. mcp__browser__browser_click
114. mcp__browser__browser_click
115. mcp__browser__browser_press
116. mcp__browser__browser_click
117. mcp__browser__browser_click_xy
118. mcp__browser__browser_click
119. mcp__browser__browser_press
120. mcp__browser__browser_press
121. mcp__browser__browser_click
122. mcp__browser__browser_type
123. mcp__browser__browser_type
124. mcp__browser__browser_click
125. mcp__browser__browser_click
126. mcp__browser__browser_type
127. mcp__browser__browser_click
128. mcp__browser__browser_click
129. mcp__browser__browser_click_xy
130. mcp__browser__browser_type
131. mcp__browser__browser_click
132. mcp__browser__browser_click_xy
133. mcp__browser__browser_click_xy
134. mcp__browser__browser_type
135. mcp__browser__browser_click_xy
136. mcp__browser__browser_type
137. mcp__browser__browser_click
138. mcp__browser__browser_click
139. mcp__browser__browser_click_xy
140. mcp__browser__browser_type
141. mcp__browser__browser_click
142. mcp__browser__browser_type
143. mcp__browser__browser_click
144. mcp__browser__browser_type
145. mcp__browser__browser_click
146. mcp__browser__browser_click_xy
147. mcp__browser__browser_click
148. mcp__browser__browser_type
149. mcp__browser__browser_click
150. mcp__browser__browser_click_xy
151. mcp__browser__browser_type
152. mcp__browser__browser_click
153. mcp__browser__browser_click_xy
154. mcp__browser__browser_type
155. mcp__browser__browser_click
156. mcp__browser__browser_click
157. mcp__browser__browser_click
158. mcp__browser__browser_click_xy
159. mcp__browser__browser_click
160. mcp__browser__browser_type
161. mcp__browser__browser_click
162. mcp__browser__browser_click
163. mcp__browser__browser_goto
164. mcp__browser__browser_look
165. mcp__browser__browser_look
166. mcp__browser__browser_goto
167. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
