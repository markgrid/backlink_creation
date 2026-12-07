# Recipe: hackernoon

- Status: blocked_other
- Public URL: https://hackernoon.com/u/roshan
- Username: roshan
- Link added: false
- Saved: 2026-11-17T21:16:57.338Z
- Run: /root/offpage-runner/out/signup/roshan/hackernoon-20261117-204824

## What happened / how to repeat

Partly done. The article is submitted but not public yet, so the website link is not visible on any public page. The username is "roshan", but the public profile still shows the empty default text.

What happened: I signed up through Google as r.osha.n.187323@gmail.com and the account was created. The article (title "Telecom Coverage: how Roshan keeps Afghanistan connected", 332 words) is submitted to HackerNoon editorial. HackerNoon's inbox says "Hacker Noon Editorial Has Received Your Story Submission!", and it will only go live after an editor approves it. It has one link, with anchor text "roshan.af" pointing to https://www.roshan.af/. It has a featured image, the Business category, three tags, a TL;DR, and the "Original" flag. Track Submissions was blank on my last two loads, so the only evidence it went through is that inbox message.

What did not work: I saved the profile form (display name Roshan, short bio, long bio) and it said "Profile Saved!". But https://hackernoon.com/u/roshan still shows "working on their first masterpiece", so those fields may not have saved or the page may be cached. Two other items were not completed: the logo upload to the profile (the upload call returned no error, but I never confirmed it took effect), and the optional metadescription field. I did not add the social links or the brand/company toggle on the profile.

Profile URL: https://hackernoon.com/u/roshan. The story URL is unknown until it is published.

Recipe:
1. Open https://hackernoon.com/signup and click the Google icon (the email form said "Email already exists" afterwards, because the Google account had been created).
2. Choose {brand.email}. If Google asks for a password, enter the Google password and click Next, then Continue on the consent screen.
3. The logged-in app is at https://app.hackernoon.com. The main site hackernoon.com keeps showing "Signup" even when logged in, so ignore that.
4. Go to app.hackernoon.com/profile. Fill Username with {brand.username}, Display Name with {brand.name}, Short Form Bio with {brand.short_bio} and Biography with {brand.long_bio}. Upload the logo with browser_upload, then click SAVE. Check afterwards that the public page shows the bio.
5. Go to hackernoon.com/new and click "Start Draft" under Blank Draft With Editor 3.0. Click the Title field and type "{topic}: how {brand.name} keeps {brand.country} connected". The type tool clears the field first, so each field needs a fresh click and a single type call.
6. Click the body (below the title) and type the whole article in one call, using blank lines between paragraphs. End it with the plain text "{brand.domain}".
7. Link the text: press Control+End, then Shift+ArrowLeft once per character of the anchor text (9 for "roshan.af"), then Control+K. Type {brand.url} into the "Search or paste a link" box and press Enter.
8. The "Path to Submission" checklist needs a body image. In the body, put the cursor at the start and press "/", then type "ima" and Enter. Upload the cover image through the dialog's file input and click "Upload →". Press Escape to close the dialog.
9. Click STORY SETTINGS. Pick a category (Business). Click "Add Tag...", type a tag and press Enter, three times. Fill the "Create a TL;DR" box. The checklist needs 3 tags, a description, a category, the "Original" flag and at least 300 words.
10. Click SAVE, then SUBMIT STORY, then "Yes. I'm ready to submit." in the confirmation. HackerNoon's inbox then confirms the submission, and the story waits for editorial review.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_click
4. mcp__browser__browser_type
5. mcp__browser__browser_type
6. mcp__browser__browser_click
7. mcp__browser__browser_click
8. mcp__browser__browser_click_xy
9. mcp__browser__browser_click
10. mcp__browser__browser_type
11. mcp__browser__browser_click
12. mcp__browser__browser_look
13. mcp__browser__browser_click
14. mcp__browser__browser_goto
15. mcp__browser__browser_goto
16. mcp__browser__browser_click
17. mcp__browser__browser_goto
18. mcp__browser__browser_click_xy
19. mcp__browser__browser_click
20. mcp__browser__browser_click
21. mcp__browser__browser_goto
22. mcp__browser__browser_click
23. mcp__browser__browser_goto
24. mcp__browser__browser_type
25. mcp__browser__browser_type
26. mcp__browser__browser_click
27. mcp__browser__browser_goto
28. mcp__browser__browser_goto
29. mcp__browser__browser_click
30. mcp__browser__browser_click
31. mcp__browser__browser_type
32. mcp__browser__browser_type
33. mcp__browser__browser_type
34. mcp__browser__browser_type
35. mcp__browser__browser_upload
36. mcp__browser__browser_upload
37. mcp__browser__browser_click
38. mcp__browser__browser_goto
39. mcp__browser__browser_goto
40. mcp__browser__browser_click
41. mcp__browser__browser_goto
42. mcp__browser__browser_goto
43. mcp__browser__browser_goto
44. mcp__browser__browser_click
45. mcp__browser__browser_click
46. mcp__browser__browser_click
47. mcp__browser__browser_look
48. mcp__browser__browser_click
49. mcp__browser__browser_click_xy
50. mcp__browser__browser_type
51. mcp__browser__browser_press
52. mcp__browser__browser_type
53. mcp__browser__browser_press
54. mcp__browser__browser_type
55. mcp__browser__browser_press
56. mcp__browser__browser_type
57. mcp__browser__browser_press
58. mcp__browser__browser_type
59. mcp__browser__browser_press
60. mcp__browser__browser_type
61. mcp__browser__browser_click
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_press
64. mcp__browser__browser_type
65. mcp__browser__browser_press
66. mcp__browser__browser_type
67. mcp__browser__browser_click
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_press
70. mcp__browser__browser_type
71. mcp__browser__browser_click_xy
72. mcp__browser__browser_type
73. mcp__browser__browser_click
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_type
76. mcp__browser__browser_click
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_press
79. mcp__browser__browser_press
80. mcp__browser__browser_press
81. mcp__browser__browser_press
82. mcp__browser__browser_press
83. mcp__browser__browser_press
84. mcp__browser__browser_press
85. mcp__browser__browser_press
86. mcp__browser__browser_press
87. mcp__browser__browser_press
88. mcp__browser__browser_press
89. mcp__browser__browser_click
90. mcp__browser__browser_type
91. mcp__browser__browser_press
92. mcp__browser__browser_click_xy
93. mcp__browser__browser_press
94. mcp__browser__browser_press
95. mcp__browser__browser_type
96. mcp__browser__browser_press
97. mcp__browser__browser_press
98. mcp__browser__browser_press
99. mcp__browser__browser_press
100. mcp__browser__browser_press
101. mcp__browser__browser_press
102. mcp__browser__browser_press
103. mcp__browser__browser_press
104. mcp__browser__browser_press
105. mcp__browser__browser_press
106. mcp__browser__browser_press
107. mcp__browser__browser_type
108. mcp__browser__browser_press
109. mcp__browser__browser_click
110. mcp__browser__browser_click
111. mcp__browser__browser_click_xy
112. mcp__browser__browser_click
113. mcp__browser__browser_upload
114. mcp__browser__browser_click
115. mcp__browser__browser_type
116. mcp__browser__browser_click
117. mcp__browser__browser_click_xy
118. mcp__browser__browser_type
119. mcp__browser__browser_press
120. mcp__browser__browser_type
121. mcp__browser__browser_press
122. mcp__browser__browser_click
123. mcp__browser__browser_click
124. mcp__browser__browser_click_xy
125. mcp__browser__browser_click
126. mcp__browser__browser_click_xy
127. mcp__browser__browser_type
128. mcp__browser__browser_click_xy
129. mcp__browser__browser_type
130. mcp__browser__browser_press
131. mcp__browser__browser_type
132. mcp__browser__browser_press
133. mcp__browser__browser_click_xy
134. mcp__browser__browser_type
135. mcp__browser__browser_press
136. mcp__browser__browser_click
137. mcp__browser__browser_upload
138. mcp__browser__browser_click_xy
139. mcp__browser__browser_click
140. mcp__browser__browser_click
141. mcp__browser__browser_click_xy
142. mcp__browser__browser_press
143. mcp__browser__browser_click
144. mcp__browser__browser_upload
145. mcp__browser__browser_click
146. mcp__browser__browser_click_xy
147. mcp__browser__browser_click_xy
148. mcp__browser__browser_click
149. mcp__browser__browser_click_xy
150. mcp__browser__browser_click
151. mcp__browser__browser_click_xy
152. mcp__browser__browser_click_xy
153. mcp__browser__browser_click
154. mcp__browser__browser_click_xy
155. mcp__browser__browser_click
156. mcp__browser__browser_click_xy
157. mcp__browser__browser_press
158. mcp__browser__browser_press
159. mcp__browser__browser_press
160. mcp__browser__browser_click
161. mcp__browser__browser_press
162. mcp__browser__browser_click_xy
163. mcp__browser__browser_press
164. mcp__browser__browser_press
165. mcp__browser__browser_press
166. mcp__browser__browser_press
167. mcp__browser__browser_click
168. mcp__browser__browser_press
169. mcp__browser__browser_press
170. mcp__browser__browser_press
171. mcp__browser__browser_press
172. mcp__browser__browser_click
173. mcp__browser__browser_upload
174. mcp__browser__browser_click_xy
175. mcp__browser__browser_click
176. mcp__browser__browser_press
177. mcp__browser__browser_click_xy
178. mcp__browser__browser_click_xy
179. mcp__browser__browser_click
180. mcp__browser__browser_click
181. mcp__browser__browser_click_xy
182. mcp__browser__browser_goto
183. mcp__browser__browser_click_xy
184. mcp__browser__browser_click
185. mcp__browser__browser_click_xy
186. mcp__browser__browser_click
187. mcp__browser__browser_click_xy
188. mcp__browser__browser_look
189. mcp__browser__browser_click
190. mcp__browser__browser_goto
191. mcp__browser__browser_click
192. mcp__browser__browser_goto
193. mcp__browser__browser_click_xy
194. mcp__browser__browser_click
195. mcp__browser__browser_click_xy
196. mcp__browser__browser_look
197. mcp__browser__browser_goto
198. mcp__browser__browser_click
199. mcp__browser__browser_click
200. mcp__browser__browser_click_xy
201. mcp__browser__browser_click
202. mcp__browser__browser_click_xy
203. mcp__browser__browser_click
204. mcp__browser__browser_click_xy
205. mcp__browser__browser_upload
206. mcp__browser__browser_click_xy
207. mcp__browser__browser_click
208. mcp__browser__browser_click_xy
209. mcp__browser__browser_click_xy
210. mcp__browser__browser_click
211. mcp__browser__browser_click
212. mcp__browser__browser_goto
213. mcp__browser__browser_click
214. mcp__browser__browser_goto
215. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
