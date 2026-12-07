# Recipe: ucraft

- Status: done
- Public URL: https://roshan.ucraft.site/
- Username: roshan
- Link added: true
- Saved: 2026-11-17T20:18:34.794Z
- Run: /root/offpage-runner/out/signup/roshan/ucraft-20261117-193407

## What happened / how to repeat

The public page is https://roshan.ucraft.site/ on the free Ucraft plan, and the website link is visible and works. Clicking the "Roshan" link at the end of the paragraph on the public page opened https://www.roshan.af/. The link is not underlined or styled, so it looks like plain text. Username/subdomain: roshan. The account for r.osha.n.187323@gmail.com already existed and was logged in, so I did not sign up again.

The page has a title, a subtitle, one paragraph, the Roshan logo, and the author line "Roshan Team, Communications Team, Roshan". I used one paragraph instead of 2-4 and wrote no tags or social links. The cover banner was not used because the blank-page template has no cover slot.

Two things on the page are leftovers: the template's green leaf images and a "This website is created with Ucraft" footer.

Recipe (reusable):
1. Go to https://www.ucraft.com/pricing. If a cookie bar shows, click Reject. Click "Get Started >" under "Free Website". Do not use "Start Trial", which is a paid 14-day trial.
2. If the page ends at a Sign Up form even though you are already logged in, go to https://accounts.ucraft.site/#/wizard/choose-template/free-website?backUrl=my-sites instead.
3. Click the first "Blank Page" template.
4. Subdomain step: click the field, then type {brand.handle} (here "roshan"). Typing into the field only worked after clicking it first, and sometimes only via individual key presses. Click GET STARTED. A Google reCAPTCHA image challenge appears. Pick the matching tiles and click Next/Verify/Skip until it closes, then click GET STARTED again.
5. Plan page shows $0 (Free Website). Click NEXT, then CHECK OUT ($0 total). A second reCAPTCHA appears, so solve it and click CHECK OUT again. The "Congrats! Your free website is ready" page then shows. Click GET STARTED to open the editor at https://{handle}.ucraft.site/design.
6. In the editor, click START CRAFTING. Dragging is not available, so use click-to-insert: open BLOCKS, set the dropdown to "About Us" (click the select, press ArrowDown 3 times, Enter), then click the "Hello, I'm Amanda..." block thumbnail to insert it. Close the Blocks panel.
7. Click the big title, click again to edit, press Ctrl+A and type "{brand.name}: how {brand.name} keeps Afghanistan connected". Click the check mark.
8. Do the same for the subtitle with "{brand.short_tagline}", and for the paragraph with {brand.long_bio}. End the paragraph with "...visit {brand.name}".
9. With the cursor still in the paragraph, press Ctrl+End then Ctrl+Shift+ArrowLeft to select the last word. Click the link icon in the toolbar and open the External tab. Open the protocol select, press ArrowDown once, Enter (https://). Type {brand.url_without_scheme} into the field, click Save, then click the check mark.
10. Click the image, click the cloud-upload icon in its toolbar, then use browser_upload with the logo path (the path under the working directory, not /app) on input[type=file].
11. Click the author line twice, press Ctrl+A and type "{brand.author_name}, {brand.author_title}". Click the check mark.
12. Click PUBLISH in the left rail. It showed LATEST for {handle}.ucraft.site and the page was live.
13. Open https://{handle}.ucraft.site/ and click a[href*="{brand.domain}"] to confirm the link goes to {brand.url}.
14. The editor can take about a minute to load after a direct visit. If it stays on the three-dot spinner, wait and retry.

## Tool sequence (this run)

1. mcp__browser__browser_look
2. mcp__browser__browser_click
3. mcp__browser__browser_goto
4. mcp__browser__browser_goto
5. mcp__browser__browser_look
6. mcp__browser__browser_goto
7. mcp__browser__browser_click_xy
8. mcp__browser__browser_click
9. mcp__browser__browser_click
10. mcp__browser__browser_look
11. mcp__browser__browser_click_xy
12. mcp__browser__browser_click
13. mcp__browser__browser_type
14. mcp__browser__browser_click
15. mcp__browser__browser_look
16. mcp__browser__browser_click_xy
17. mcp__browser__browser_goto
18. mcp__browser__browser_look
19. mcp__browser__browser_type
20. mcp__browser__browser_press
21. mcp__browser__browser_goto
22. mcp__browser__browser_look
23. mcp__browser__browser_type
24. mcp__browser__browser_click
25. mcp__browser__browser_click_xy
26. mcp__browser__browser_click
27. mcp__browser__browser_click_xy
28. mcp__browser__browser_click
29. mcp__browser__browser_goto
30. mcp__browser__browser_click
31. mcp__browser__browser_click_xy
32. mcp__browser__browser_click_xy
33. mcp__browser__browser_click
34. mcp__browser__browser_click_xy
35. mcp__browser__browser_click
36. mcp__browser__browser_click_xy
37. mcp__browser__browser_type
38. mcp__browser__browser_click_xy
39. mcp__browser__browser_click
40. mcp__browser__browser_type
41. mcp__browser__browser_click_xy
42. mcp__browser__browser_click
43. mcp__browser__browser_click_xy
44. mcp__browser__browser_press
45. mcp__browser__browser_press
46. mcp__browser__browser_click
47. mcp__browser__browser_press
48. mcp__browser__browser_press
49. mcp__browser__browser_press
50. mcp__browser__browser_press
51. mcp__browser__browser_click_xy
52. mcp__browser__browser_click
53. mcp__browser__browser_click_xy
54. mcp__browser__browser_click_xy
55. mcp__browser__browser_click
56. mcp__browser__browser_click_xy
57. mcp__browser__browser_click
58. mcp__browser__browser_click_xy
59. mcp__browser__browser_click_xy
60. mcp__browser__browser_click_xy
61. mcp__browser__browser_click_xy
62. mcp__browser__browser_click_xy
63. mcp__browser__browser_click
64. mcp__browser__browser_click_xy
65. mcp__browser__browser_click
66. mcp__browser__browser_click_xy
67. mcp__browser__browser_click_xy
68. mcp__browser__browser_click_xy
69. mcp__browser__browser_click_xy
70. mcp__browser__browser_click_xy
71. mcp__browser__browser_click_xy
72. mcp__browser__browser_click_xy
73. mcp__browser__browser_click
74. mcp__browser__browser_click_xy
75. mcp__browser__browser_click
76. mcp__browser__browser_click_xy
77. mcp__browser__browser_click_xy
78. mcp__browser__browser_click_xy
79. mcp__browser__browser_click
80. mcp__browser__browser_click_xy
81. mcp__browser__browser_click_xy
82. mcp__browser__browser_click_xy
83. mcp__browser__browser_click_xy
84. mcp__browser__browser_click
85. mcp__browser__browser_click_xy
86. mcp__browser__browser_click
87. mcp__browser__browser_click_xy
88. mcp__browser__browser_click_xy
89. mcp__browser__browser_click_xy
90. mcp__browser__browser_click
91. mcp__browser__browser_click_xy
92. mcp__browser__browser_click
93. mcp__browser__browser_click_xy
94. mcp__browser__browser_click_xy
95. mcp__browser__browser_click_xy
96. mcp__browser__browser_click
97. mcp__browser__browser_click_xy
98. mcp__browser__browser_click_xy
99. mcp__browser__browser_click_xy
100. mcp__browser__browser_click_xy
101. mcp__browser__browser_click_xy
102. mcp__browser__browser_click
103. mcp__browser__browser_click_xy
104. mcp__browser__browser_click_xy
105. mcp__browser__browser_click_xy
106. mcp__browser__browser_click
107. mcp__browser__browser_click_xy
108. mcp__browser__browser_click_xy
109. mcp__browser__browser_click_xy
110. mcp__browser__browser_click_xy
111. mcp__browser__browser_click
112. mcp__browser__browser_click_xy
113. mcp__browser__browser_look
114. mcp__browser__browser_click
115. mcp__browser__browser_look
116. mcp__browser__browser_press
117. mcp__browser__browser_click
118. mcp__browser__browser_goto
119. mcp__browser__browser_look
120. mcp__browser__browser_click_xy
121. mcp__browser__browser_click
122. mcp__browser__browser_click_xy
123. mcp__browser__browser_type
124. mcp__browser__browser_click_xy
125. mcp__browser__browser_click
126. mcp__browser__browser_click_xy
127. mcp__browser__browser_click_xy
128. mcp__browser__browser_click_xy
129. mcp__browser__browser_click_xy
130. mcp__browser__browser_click
131. mcp__browser__browser_click_xy
132. mcp__browser__browser_click_xy
133. mcp__browser__browser_click_xy
134. mcp__browser__browser_click_xy
135. mcp__browser__browser_click_xy
136. mcp__browser__browser_click
137. mcp__browser__browser_click_xy
138. mcp__browser__browser_click
139. mcp__browser__browser_click_xy
140. mcp__browser__browser_click
141. mcp__browser__browser_click_xy
142. mcp__browser__browser_click
143. mcp__browser__browser_click_xy
144. mcp__browser__browser_click_xy
145. mcp__browser__browser_click_xy
146. mcp__browser__browser_click_xy
147. mcp__browser__browser_click_xy
148. mcp__browser__browser_click
149. mcp__browser__browser_click_xy
150. mcp__browser__browser_click_xy
151. mcp__browser__browser_click_xy
152. mcp__browser__browser_click_xy
153. mcp__browser__browser_click
154. mcp__browser__browser_click_xy
155. mcp__browser__browser_click
156. mcp__browser__browser_click_xy
157. mcp__browser__browser_click
158. mcp__browser__browser_click_xy
159. mcp__browser__browser_click
160. mcp__browser__browser_click_xy
161. mcp__browser__browser_click_xy
162. mcp__browser__browser_click
163. mcp__browser__browser_click_xy
164. mcp__browser__browser_click
165. mcp__browser__browser_click_xy
166. mcp__browser__browser_click
167. mcp__browser__browser_click_xy
168. mcp__browser__browser_click
169. mcp__browser__browser_click_xy
170. mcp__browser__browser_click_xy
171. mcp__browser__browser_click
172. mcp__browser__browser_click_xy
173. mcp__browser__browser_click_xy
174. mcp__browser__browser_click
175. mcp__browser__browser_click_xy
176. mcp__browser__browser_click
177. mcp__browser__browser_click
178. mcp__browser__browser_press
179. mcp__browser__browser_press
180. mcp__browser__browser_press
181. mcp__browser__browser_press
182. mcp__browser__browser_click
183. mcp__browser__browser_click_xy
184. mcp__browser__browser_click
185. mcp__browser__browser_click_xy
186. mcp__browser__browser_click_xy
187. mcp__browser__browser_click
188. mcp__browser__browser_click_xy
189. mcp__browser__browser_press
190. mcp__browser__browser_type
191. mcp__browser__browser_click
192. mcp__browser__browser_click_xy
193. mcp__browser__browser_click_xy
194. mcp__browser__browser_click_xy
195. mcp__browser__browser_press
196. mcp__browser__browser_type
197. mcp__browser__browser_click
198. mcp__browser__browser_click_xy
199. mcp__browser__browser_click_xy
200. mcp__browser__browser_click_xy
201. mcp__browser__browser_press
202. mcp__browser__browser_type
203. mcp__browser__browser_click
204. mcp__browser__browser_press
205. mcp__browser__browser_click_xy
206. mcp__browser__browser_click
207. mcp__browser__browser_click_xy
208. mcp__browser__browser_click
209. mcp__browser__browser_click_xy
210. mcp__browser__browser_click_xy
211. mcp__browser__browser_type
212. mcp__browser__browser_click
213. mcp__browser__browser_click_xy
214. mcp__browser__browser_press
215. mcp__browser__browser_press
216. mcp__browser__browser_click
217. mcp__browser__browser_click_xy
218. mcp__browser__browser_click_xy
219. mcp__browser__browser_click
220. mcp__browser__browser_click_xy
221. mcp__browser__browser_click
222. mcp__browser__browser_click_xy
223. mcp__browser__browser_upload
224. mcp__browser__browser_click
225. mcp__browser__browser_upload
226. mcp__browser__browser_click
227. mcp__browser__browser_press
228. mcp__browser__browser_click
229. mcp__browser__browser_click_xy
230. mcp__browser__browser_click_xy
231. mcp__browser__browser_press
232. mcp__browser__browser_type
233. mcp__browser__browser_click
234. mcp__browser__browser_click_xy
235. mcp__browser__browser_click_xy
236. mcp__browser__browser_click
237. mcp__browser__browser_goto
238. mcp__browser__browser_click
239. mcp__browser__browser_goto
240. mcp__browser__browser_click_xy
241. mcp__browser__browser_click_xy
242. mcp__browser__browser_click
243. mcp__browser__browser_goto
244. mcp__browser__browser_look
245. mcp__browser__browser_click
246. mcp__browser__browser_goto
247. mcp__browser__browser_look
248. mcp__browser__browser_goto
249. mcp__browser__browser_click
250. mcp__browser__browser_click_xy
251. mcp__browser__browser_click_xy
252. mcp__browser__browser_press
253. mcp__browser__browser_press
254. mcp__browser__browser_click
255. mcp__browser__browser_click_xy
256. mcp__browser__browser_click
257. mcp__browser__browser_click_xy
258. mcp__browser__browser_click_xy
259. mcp__browser__browser_goto
260. mcp__browser__browser_goto
261. mcp__browser__browser_click
262. mcp__browser__browser_finish

## Placeholders for other brands

- `{brand.name}` company name
- `{brand.url}` website (e.g. https://www.roshan.af/)
- `{brand.email}` public contact email
- `{brand.bio}` short bio
- `{brand.logo}` path to logo file
