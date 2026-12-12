# The schematic

Project `tally`, package `tally`. Status: Signed off by Trial User (played by Claude) on 2026-12-12.

This file is the source. Boxes are modules, arrows are allowed dependencies. Nothing may import across a missing arrow. NO PATTERNS. Every tracked file belongs to exactly one module: the module lists the file by its full path in files, or the file sits under one of the module's homes, and a listed file wins over a home. A built module owns its implementation folder tally/<module>/_impl and its test folder tests/<module>, and nothing else. The module contracts belongs to the design stage: it lists every interface.py, every test_contract.py and every package marker by full path, and its home is fakes. So an interface and its implementation are never in the same module, and the agent that builds a module cannot commit a change to its contract, its fake or its gating tests. The module app belongs to the join stage: the composition root and the acceptance tests. The module project holds this folder and the README. A card names modules in surface and its box is exactly those modules. No box is written by hand.

## Modules

| id | name | layer | tier | clause prefix |
|---|---|---|---|---|
| store | Store | domain | - | STO |
| categories | Categories | domain | - | CAT |
| budget | Budget | domain | - | BUD |
| report | Report | domain | - | REP |
| cli | Cli | domain | - | CLI |
| contracts | Contracts | group | - | CON |
| app | Composition root | composition | - | ACC |
| project | Project | group | - | PRJ |

## Arrows

An arrow from A to B means A may import the interface of B. Nothing else may be imported.

```mermaid
graph TD
    budget --> store
    report --> store
    report --> categories
    report --> budget
    cli --> store
    cli --> categories
    cli --> budget
    cli --> report
    contracts
    app
    project
```

## Cards

- **1-brief** (project): Say what is being built, in the person's own words. Box: 
- **2-settings** (project): See our defaults and change the few settings you care about. Box: 
- **3-soft-contracts** (project): Write what the project believes, the words it uses and what it looks like. Box: 
- **4-schematic** (project): Draw the modules, the arrows between them and who owns each file. Box: 
- **5-interfaces** (project): Write the hard contracts: an interface, a fake and a contract test for each module. Box: 
- **6-acceptance** (project): The person accepts the founding, by name. Box: 
- **7-first-cards** (project): Cut the first building cards from the schematic. Box: 
- **build-store** (store): Build store. Box: 
- **build-categories** (categories): Build categories. Box: 
- **build-budget** (budget): Build budget. Box: 
- **build-report** (report): Build report. Box: 
- **build-cli** (cli): Build cli. Box: 
- **store-001** (store): Hold rule 1. Box: 
- **categories-002** (categories): Hold rule 2. Box: 
- **budget-003** (budget): Hold rule 3. Box: 
- **report-004** (report): Hold rule 4. Box: 
- **store-005** (store): Hold rule 5. Box: 
- **categories-006** (categories): Hold rule 6. Box: 
- **budget-007** (budget): Hold rule 7. Box: 
- **report-008** (report): Hold rule 8. Box: 
- **store-009** (store): Hold rule 9. Box: 
- **categories-010** (categories): Hold rule 10. Box: 
- **budget-011** (budget): Hold rule 11. Box: 
- **report-012** (report): Hold rule 12. Box: 
- **store-013** (store): Hold rule 13. Box: 
- **categories-014** (categories): Hold rule 14. Box: 
- **budget-015** (budget): Hold rule 15. Box: 
- **report-016** (report): Hold rule 16. Box: 
- **store-017** (store): Hold rule 17. Box: 
- **categories-018** (categories): Hold rule 18. Box: 
- **budget-019** (budget): Hold rule 19. Box: 
- **report-020** (report): Hold rule 20. Box: 
- **store-021** (store): Hold rule 21. Box: 
- **categories-022** (categories): Hold rule 22. Box: 
- **budget-023** (budget): Hold rule 23. Box: 
- **report-024** (report): Hold rule 24. Box: 
- **contract-025** (contracts): Say more in the store contract. Box: 
- **store-025** (store): Hold rule 25. Box: 
- **categories-026** (categories): Hold rule 26. Box: 
- **budget-027** (budget): Hold rule 27. Box: 
- **report-028** (report): Hold rule 28. Box: 
- **store-029** (store): Hold rule 29. Box: 
- **categories-030** (categories): Hold rule 30. Box: 
- **budget-031** (budget): Hold rule 31. Box: 
- **report-032** (report): Hold rule 32. Box: 
- **store-033** (store): Hold rule 33. Box: 
- **categories-034** (categories): Hold rule 34. Box: 
- **budget-035** (budget): Hold rule 35. Box: 
- **report-036** (report): Hold rule 36. Box: 
- **store-037** (store): Hold rule 37. Box: 
- **categories-038** (categories): Hold rule 38. Box: 
- **budget-039** (budget): Hold rule 39. Box: 
- **report-040** (report): Hold rule 40. Box: 
- **store-041** (store): Hold rule 41. Box: 
- **categories-042** (categories): Hold rule 42. Box: 
- **budget-043** (budget): Hold rule 43. Box: 
- **report-044** (report): Hold rule 44. Box: 
- **store-045** (store): Hold rule 45. Box: 
- **categories-046** (categories): Hold rule 46. Box: 
- **budget-047** (budget): Hold rule 47. Box: 
- **report-048** (report): Hold rule 48. Box: 
- **contract-049** (contracts): Say more in the store contract. Box: 
- **store-049** (store): Hold rule 49. Box: 
- **categories-050** (categories): Hold rule 50. Box: 
- **budget-051** (budget): Hold rule 51. Box: 
- **report-052** (report): Hold rule 52. Box: 
- **store-053** (store): Hold rule 53. Box: 
- **categories-054** (categories): Hold rule 54. Box: 
- **budget-055** (budget): Hold rule 55. Box: 
- **report-056** (report): Hold rule 56. Box: 
- **store-057** (store): Hold rule 57. Box: 
- **categories-058** (categories): Hold rule 58. Box: 
- **budget-059** (budget): Hold rule 59. Box: 
- **report-060** (report): Hold rule 60. Box: 
- **store-061** (store): Hold rule 61. Box: 
- **categories-062** (categories): Hold rule 62. Box: 
- **budget-063** (budget): Hold rule 63. Box: 
- **report-064** (report): Hold rule 64. Box: 
- **store-065** (store): Hold rule 65. Box: 
- **categories-066** (categories): Hold rule 66. Box: 
- **budget-067** (budget): Hold rule 67. Box: 
- **report-068** (report): Hold rule 68. Box: 
- **store-069** (store): Hold rule 69. Box: 
- **categories-070** (categories): Hold rule 70. Box: 
- **budget-071** (budget): Hold rule 71. Box: 
- **report-072** (report): Hold rule 72. Box: 
- **contract-073** (contracts): Say more in the store contract. Box: 
- **store-073** (store): Hold rule 73. Box: 
- **categories-074** (categories): Hold rule 74. Box: 
- **budget-075** (budget): Hold rule 75. Box: 
- **report-076** (report): Hold rule 76. Box: 
- **store-077** (store): Hold rule 77. Box: 
- **categories-078** (categories): Hold rule 78. Box: 
- **budget-079** (budget): Hold rule 79. Box: 
- **report-080** (report): Hold rule 80. Box: 
- **store-081** (store): Hold rule 81. Box: 
- **categories-082** (categories): Hold rule 82. Box: 
- **budget-083** (budget): Hold rule 83. Box: 
- **report-084** (report): Hold rule 84. Box: 
- **store-085** (store): Hold rule 85. Box: 
- **categories-086** (categories): Hold rule 86. Box: 
- **budget-087** (budget): Hold rule 87. Box: 
- **report-088** (report): Hold rule 88. Box: 
- **store-089** (store): Hold rule 89. Box: 
- **categories-090** (categories): Hold rule 90. Box: 
- **budget-091** (budget): Hold rule 91. Box: 
- **report-092** (report): Hold rule 92. Box: 
- **store-093** (store): Hold rule 93. Box: 
- **categories-094** (categories): Hold rule 94. Box: 
- **budget-095** (budget): Hold rule 95. Box: 
- **report-096** (report): Hold rule 96. Box: 
- **contract-097** (contracts): Say more in the store contract. Box: 
- **store-097** (store): Hold rule 97. Box: 
- **categories-098** (categories): Hold rule 98. Box: 
- **budget-099** (budget): Hold rule 99. Box: 
- **report-100** (report): Hold rule 100. Box: 
- **store-101** (store): Hold rule 101. Box: 
- **categories-102** (categories): Hold rule 102. Box: 
- **budget-103** (budget): Hold rule 103. Box: 
- **report-104** (report): Hold rule 104. Box: 
- **store-105** (store): Hold rule 105. Box: 
- **categories-106** (categories): Hold rule 106. Box: 
- **budget-107** (budget): Hold rule 107. Box: 
- **report-108** (report): Hold rule 108. Box: 
- **store-109** (store): Hold rule 109. Box: 
- **categories-110** (categories): Hold rule 110. Box: 
- **budget-111** (budget): Hold rule 111. Box: 
- **report-112** (report): Hold rule 112. Box: 
- **store-113** (store): Hold rule 113. Box: 
- **categories-114** (categories): Hold rule 114. Box: 
- **budget-115** (budget): Hold rule 115. Box: 
- **report-116** (report): Hold rule 116. Box: 
- **store-117** (store): Hold rule 117. Box: 
- **categories-118** (categories): Hold rule 118. Box: 
- **budget-119** (budget): Hold rule 119. Box: 
- **report-120** (report): Hold rule 120. Box: 
- **contract-121** (contracts): Say more in the store contract. Box: 
- **store-121** (store): Hold rule 121. Box: 
- **categories-122** (categories): Hold rule 122. Box: 
- **budget-123** (budget): Hold rule 123. Box: 
- **report-124** (report): Hold rule 124. Box: 
- **store-125** (store): Hold rule 125. Box: 
- **categories-126** (categories): Hold rule 126. Box: 
- **budget-127** (budget): Hold rule 127. Box: 
- **report-128** (report): Hold rule 128. Box: 
- **store-129** (store): Hold rule 129. Box: 
- **categories-130** (categories): Hold rule 130. Box: 
- **budget-131** (budget): Hold rule 131. Box: 
- **report-132** (report): Hold rule 132. Box: 
- **store-133** (store): Hold rule 133. Box: 
- **categories-134** (categories): Hold rule 134. Box: 
- **budget-135** (budget): Hold rule 135. Box: 
- **report-136** (report): Hold rule 136. Box: 
- **store-137** (store): Hold rule 137. Box: 
- **categories-138** (categories): Hold rule 138. Box: 
- **budget-139** (budget): Hold rule 139. Box: 
- **report-140** (report): Hold rule 140. Box: 
- **store-141** (store): Hold rule 141. Box: 
- **categories-142** (categories): Hold rule 142. Box: 
- **budget-143** (budget): Hold rule 143. Box: 
- **report-144** (report): Hold rule 144. Box: 
- **contract-145** (contracts): Say more in the store contract. Box: 
- **store-145** (store): Hold rule 145. Box: 
- **categories-146** (categories): Hold rule 146. Box: 
- **budget-147** (budget): Hold rule 147. Box: 
- **report-148** (report): Hold rule 148. Box: 
- **store-149** (store): Hold rule 149. Box: 
- **categories-150** (categories): Hold rule 150. Box: 
- **budget-151** (budget): Hold rule 151. Box: 
- **report-152** (report): Hold rule 152. Box: 
- **store-153** (store): Hold rule 153. Box: 
- **categories-154** (categories): Hold rule 154. Box: 
- **budget-155** (budget): Hold rule 155. Box: 
- **report-156** (report): Hold rule 156. Box: 
- **store-157** (store): Hold rule 157. Box: 
- **categories-158** (categories): Hold rule 158. Box: 
- **budget-159** (budget): Hold rule 159. Box: 
- **report-160** (report): Hold rule 160. Box: 
- **store-161** (store): Hold rule 161. Box: 
- **categories-162** (categories): Hold rule 162. Box: 
- **budget-163** (budget): Hold rule 163. Box: 
- **report-164** (report): Hold rule 164. Box: 
- **store-165** (store): Hold rule 165. Box: 
- **categories-166** (categories): Hold rule 166. Box: 
- **budget-167** (budget): Hold rule 167. Box: 
- **report-168** (report): Hold rule 168. Box: 
- **contract-169** (contracts): Say more in the store contract. Box: 
- **store-169** (store): Hold rule 169. Box: 
- **categories-170** (categories): Hold rule 170. Box: 
- **budget-171** (budget): Hold rule 171. Box: 
- **report-172** (report): Hold rule 172. Box: 
- **store-173** (store): Hold rule 173. Box: 
- **categories-174** (categories): Hold rule 174. Box: 
- **budget-175** (budget): Hold rule 175. Box: 
- **report-176** (report): Hold rule 176. Box: 
- **store-177** (store): Hold rule 177. Box: 
- **categories-178** (categories): Hold rule 178. Box: 
- **budget-179** (budget): Hold rule 179. Box: 
- **report-180** (report): Hold rule 180. Box: 
- **store-181** (store): Hold rule 181. Box: 
- **categories-182** (categories): Hold rule 182. Box: 
- **budget-183** (budget): Hold rule 183. Box: 
- **report-184** (report): Hold rule 184. Box: 
- **store-185** (store): Hold rule 185. Box: 
- **categories-186** (categories): Hold rule 186. Box: 
- **budget-187** (budget): Hold rule 187. Box: 
- **report-188** (report): Hold rule 188. Box: 
- **store-189** (store): Hold rule 189. Box: 
- **categories-190** (categories): Hold rule 190. Box: 
- **budget-191** (budget): Hold rule 191. Box: 
- **report-192** (report): Hold rule 192. Box: 
- **contract-193** (contracts): Say more in the store contract. Box: 
- **store-193** (store): Hold rule 193. Box: 
- **categories-194** (categories): Hold rule 194. Box: 
- **budget-195** (budget): Hold rule 195. Box: 
- **report-196** (report): Hold rule 196. Box: 
- **store-197** (store): Hold rule 197. Box: 
- **categories-198** (categories): Hold rule 198. Box: 
- **budget-199** (budget): Hold rule 199. Box: 
- **report-200** (report): Hold rule 200. Box: 
- **store-201** (store): Hold rule 201. Box: 
- **categories-202** (categories): Hold rule 202. Box: 
- **budget-203** (budget): Hold rule 203. Box: 
- **report-204** (report): Hold rule 204. Box: 
- **store-205** (store): Hold rule 205. Box: 
- **categories-206** (categories): Hold rule 206. Box: 
- **budget-207** (budget): Hold rule 207. Box: 
- **report-208** (report): Hold rule 208. Box: 
- **store-209** (store): Hold rule 209. Box: 
- **categories-210** (categories): Hold rule 210. Box: 
- **budget-211** (budget): Hold rule 211. Box: 
- **report-212** (report): Hold rule 212. Box: 
- **store-213** (store): Hold rule 213. Box: 
- **categories-214** (categories): Hold rule 214. Box: 
- **budget-215** (budget): Hold rule 215. Box: 
- **report-216** (report): Hold rule 216. Box: 
- **contract-217** (contracts): Say more in the store contract. Box: 
- **store-217** (store): Hold rule 217. Box: 
- **categories-218** (categories): Hold rule 218. Box: 
- **budget-219** (budget): Hold rule 219. Box: 
- **report-220** (report): Hold rule 220. Box: 
- **store-221** (store): Hold rule 221. Box: 
- **categories-222** (categories): Hold rule 222. Box: 
- **budget-223** (budget): Hold rule 223. Box: 
- **report-224** (report): Hold rule 224. Box: 
- **store-225** (store): Hold rule 225. Box: 
- **categories-226** (categories): Hold rule 226. Box: 
- **budget-227** (budget): Hold rule 227. Box: 
- **report-228** (report): Hold rule 228. Box: 
- **store-229** (store): Hold rule 229. Box: 
- **categories-230** (categories): Hold rule 230. Box: 
- **budget-231** (budget): Hold rule 231. Box: 
- **report-232** (report): Hold rule 232. Box: 
- **store-233** (store): Hold rule 233. Box: 
- **categories-234** (categories): Hold rule 234. Box: 
- **budget-235** (budget): Hold rule 235. Box: 
- **report-236** (report): Hold rule 236. Box: 
- **store-237** (store): Hold rule 237. Box: 
- **categories-238** (categories): Hold rule 238. Box: 
- **budget-239** (budget): Hold rule 239. Box: 
- **report-240** (report): Hold rule 240. Box: 
- **contract-241** (contracts): Say more in the store contract. Box: 
- **store-241** (store): Hold rule 241. Box: 
- **categories-242** (categories): Hold rule 242. Box: 
- **budget-243** (budget): Hold rule 243. Box: 
- **report-244** (report): Hold rule 244. Box: 
- **store-245** (store): Hold rule 245. Box: 
- **categories-246** (categories): Hold rule 246. Box: 
- **budget-247** (budget): Hold rule 247. Box: 
- **report-248** (report): Hold rule 248. Box: 
- **store-249** (store): Hold rule 249. Box: 
- **categories-250** (categories): Hold rule 250. Box: 
- **budget-251** (budget): Hold rule 251. Box: 
- **report-252** (report): Hold rule 252. Box: 
- **store-253** (store): Hold rule 253. Box: 
- **categories-254** (categories): Hold rule 254. Box: 
- **budget-255** (budget): Hold rule 255. Box: 
- **report-256** (report): Hold rule 256. Box: 
- **store-257** (store): Hold rule 257. Box: 
- **categories-258** (categories): Hold rule 258. Box: 
- **budget-259** (budget): Hold rule 259. Box: 
- **report-260** (report): Hold rule 260. Box: 
- **store-261** (store): Hold rule 261. Box: 
- **categories-262** (categories): Hold rule 262. Box: 
- **budget-263** (budget): Hold rule 263. Box: 
- **report-264** (report): Hold rule 264. Box: 
- **contract-265** (contracts): Say more in the store contract. Box: 
- **store-265** (store): Hold rule 265. Box: 
- **categories-266** (categories): Hold rule 266. Box: 
- **budget-267** (budget): Hold rule 267. Box: 
- **report-268** (report): Hold rule 268. Box: 
- **store-269** (store): Hold rule 269. Box: 
- **categories-270** (categories): Hold rule 270. Box: 
- **budget-271** (budget): Hold rule 271. Box: 
- **report-272** (report): Hold rule 272. Box: 
- **store-273** (store): Hold rule 273. Box: 
- **categories-274** (categories): Hold rule 274. Box: 
- **budget-275** (budget): Hold rule 275. Box: 
- **report-276** (report): Hold rule 276. Box: 
- **store-277** (store): Hold rule 277. Box: 
- **categories-278** (categories): Hold rule 278. Box: 
- **budget-279** (budget): Hold rule 279. Box: 
- **report-280** (report): Hold rule 280. Box: 
- **store-281** (store): Hold rule 281. Box: 
- **categories-282** (categories): Hold rule 282. Box: 
- **budget-283** (budget): Hold rule 283. Box: 
- **report-284** (report): Hold rule 284. Box: 
- **store-285** (store): Hold rule 285. Box: 
- **categories-286** (categories): Hold rule 286. Box: 
- **budget-287** (budget): Hold rule 287. Box: 
- **report-288** (report): Hold rule 288. Box: 
- **contract-289** (contracts): Say more in the store contract. Box: 
- **store-289** (store): Hold rule 289. Box: 
- **categories-290** (categories): Hold rule 290. Box: 
- **budget-291** (budget): Hold rule 291. Box: 
- **report-292** (report): Hold rule 292. Box: 
- **store-293** (store): Hold rule 293. Box: 
- **categories-294** (categories): Hold rule 294. Box: 
- **budget-295** (budget): Hold rule 295. Box: 
- **report-296** (report): Hold rule 296. Box: 
- **store-297** (store): Hold rule 297. Box: 
- **categories-298** (categories): Hold rule 298. Box: 
- **budget-299** (budget): Hold rule 299. Box: 
- **report-300** (report): Hold rule 300. Box: 
- **lost-1** (store): Abandoned. Box: 
- **next-1** (store): Next. Box: 
