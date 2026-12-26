# Skeptic review: Ouster (OUST)

## Part 1. Blind valuation (written before opening the model, memo, scripts or JSON results; 26 December 2026)

Read first: `data/research.md`, `data/processed/*.csv`. Opened myself: Q3, Q2 and Q1 2026 and Q4 2025 calls, 10-Q notes 3 (deal), revenue and customers. Price $28.91.

**What I think of the quarter.** Laser units fell from over 9,000 to over 7,000. Managers said demand "began to shift" to Rev8, only "hundreds" of Rev8 shipped, and "many thousands" wait in the backlog. But the unit drop is also one buyer: customer E went from about $14.2M in Q3 2025 to about $8.9M, of which $5.4M was an old prepaid contract. Outside E, laser units grew about 20% (my arithmetic at $5,400 to $5,800 each). So "stalled" is too harsh, and "a pause for Rev8" is only part of the story.

**Camera money looks undercounted in the research.** $300 to $500 a camera is a guess from list prices. The filing shows about $2.0M of Stereolabs sales in January 2026 alone (164.514 less 162.529), and the company said $16M for 2025, 60% of it in the second half. That is $4M to $5M in Q3 2025. The firm also sells computers at much higher prices.

| | Bear | Base | Bull |
|---|---|---|---|
| Odds | 35% | 40% | 25% |
| 2027 product growth | 8.5% | 26% | 36% |
| Growth a year, 2026 to 2031, products | 9% | 22% | 35% |
| 2031 sales, $M | 333 | 604 | 966 |
| Gross margin / operating margin after stock pay, 2031 | 37% / -7% | 42% / 4% | 45% / 12% |
| Sale multiple by the project formula (peer ratio 0.90) | 1.8 | 3.25 | 4.7 |
| Net cash, $M / shares, M | 170 / 95 | 330 / 92 | 410 / 91 |
| Share price end 2031 | $8 | $25 | $55 |
| Worth today at 12% | $4.60 | $14.10 | $31.00 |

Big idea at 3%: about +$1.50. **Middle about $16.50. Start buying about $13 to $21** (top set by the 7% test). Word: Watch only for the March guide, else Avoid.

**After a good 2027 guide** (odds 20/42/38): about $16 to $25. **After a poor one** (55/35/10): about $10 to $15. I would call it good at product sales guided 30% up or more with laser units back over 9,000, and poor under about 18%.

What would raise my number: proof that sales outside E keep growing over 30%, or product margin above 42%. My figures are one pass and rough: about 20% either way.

## Part 2. After opening the model (26 December 2026)

Every test below is a rerun of the whole model on a scratch copy. My copy first reproduced the published $6.07 / $10.61 / $30.28, weighted $14.65, range $13.55 to $18.06, top after a good guide $26.94. All checks in the workbook pass.

| | My blind | The model |
|---|---|---|
| Odds, bear / base / bull | 35 / 40 / 25 | 36 / 35 / 29 |
| 2031 sales, $M | 333 / 604 / 966 | 321 / 491 / 913 |
| Gross margin, 2031 | 37% / 42% / 45% | 34% / 44% / 50% |
| Multiple | 1.8 / 3.25 / 4.7 | 1.66 / 2.74 / 4.82 |
| Worth today | $4.60 / $14.10 / $31.00 | $6.07 / $10.61 / $30.28 |
| Fair value with the big idea | $16.50 | $15.91 |
| Start buying | $13 to $21 | $13.55 to $18.06 |
| After a good / poor guide | $16 to $25 / $10 to $15 | $20 to $27 / $9 to $12 |

The two agree within 5% at the middle. My base has more growth. The model's bull has a richer margin.

### Objections, most serious first

1. **ERROR, value too low. Stock pay is priced against the rule.** Guide point 6(c) says to divide stock pay by the market price path. `path.py` uses the lower of that path and the case's own worth (`np.minimum(mk, own)`), and `spot_check.md` rule 6 says so. The bear prices 2027 stock pay at 0.228 x $28.91 = $6.59 a share. By the rule, bear shares in 2031 are 1.20 times today's, not 1.35. Bear $6.07 to $6.76, base $10.61 to $11.00, weighted $14.65 to **$15.04**, range $13.86 to $18.48, after a good guide $27.14. Word unchanged. Fix: price stock pay on the market path and only the extra sales on the lower one.

2. **ERROR, value too low. The fall in laser prices is measured on two different footings.** The memo says $6,000 in 2023 to $5,300 in 2026, "about 4% less each year". The 2023 figure is all sales over all lasers ($83.3M / 13,500 = $6,170). The 2026 figure takes the $11.6M contract and software out of the dollars but leaves the contract's lasers in the count. On one footing 2026 is about $5,670 with the contract, $5,800 with software too: **about 2% a year**. The bull's "same pace as the last three years" then means 2%, not 4%. Against that, Rev8 is "designed to be more affordable" (Q1 2026 call, opened), so a faster fall in the base can stand as a judgment. Two points slower in every case, with cost falling in step: weighted $16.61, range $15.21 to $20.28, after a good guide **$30.34, which is Watch**. Bull and base only, with objection 3 as well: $15.15.

3. **JUDGMENT, value too high. The bull margin.** The bull reaches a 50.0% gross margin in 2031. Products have never passed 42.5% in a quarter and the chief executive repeated 35% to 40% in November. The case text says "mid-forties after all costs", which is not what the sheet does (**ERROR** in wording). At about 45%: bull $27.55, weighted $13.86.

4. **ERROR in the memo, no direct effect on value. The third-quarter story is overstated both ways.**
   - Q2 alone is in the filing and was not used: customer E was **32%** in Q2 ([10-Q note](https://www.sec.gov/Archives/edgar/data/1816581/000162828026054467/R9.htm)). Less the $6.1M contract, their cash orders fell from about $11.4M to $3.5M, which is 1,500 to 1,600 lasers, not 1,900. That is about three quarters of the fall of 2,000, not "the whole fall". The model used the half-year average.
   - "Other customers' units were flat, not up" is offered as proof of weak demand. But their sales without royalties rose from about $35.2M to $47.1M in one quarter, or about 22% after taking out the model's own camera sales. Units flat and dollars up 22% do not fit together unless prices jumped or cameras brought in more than $430 each. The memo should say so.
   - Customer F was 12% of Q2 sales. Neither research nor memo mentions them.
   - Management's words support a product change: "hundreds" of Rev8 in Q3, "thousands next quarter", and a two-year changeover (Q2 call). No history of units around an earlier change (Rev7) is given. That test is missing.

5. **JUDGMENT, could go either way. Camera price is a hidden switch.** $430 a camera is a guess. The model's own note says reported sales allow $370 to $810. At $600, with laser sales lowered to match: weighted $16.03, after a good guide **$29.46, Watch**. At $350: $14.00. The memo marks the better side "not tested". It belongs in the flip table. I said in Part 1 that the research undercounts cameras. That is not proven: Q1 fits $430.

6. **JUDGMENT, value too high. The two lists.**
   - Growth is averaged to the year a company left. 10 of 22 bull rows cover under five years (Foundation Medicine one year, Fusion-io and Quantenna two). First years are the fast ones. Six bear and seven base rows are short too. Only full five-year or bankrupt rows give 40 / 35 / 25: weighted $13.17, range $12.30 to $16.40.
   - Impinj, Palo Alto, 10x Genomics, Forescout and FireEye/Mandiant sit in both lists.
   - 25 of the 36 companies in list 2 make medical devices or tests. The Similar tab says "mostly"; **the memo does not**. Leaving them out, list 2 is 3 / 3 / 5, still generous.
   - **PRESENTATION, important.** `spot_check.md` admits the switch from list 1 to two lists came after "a rough hand sum of value". The memo says only "before the first run". It moved the weighted value from $11.82 to $14.65. The reason (investors know things) is fair, but the reader must be told.

7. **JUDGMENT, too harsh and too kind at once. The March event.** Good needs three things together: a first-quarter middle of $61M, 9,000 lasers and the growth goal kept. The model's own base misses two of them (Q1 2027 is $59.5M without royalties, Q4 lasers about 8,700), yet gets 45%. I would put the base at a third and all cases at about 35%. Everything short of all three counts as "poor", so 8,900 lasers and a $62M guide would send the range to $8.70 to $11.59. Add a middle outcome. At 35% the good range is about $21 to $28 and the other $10 to $13.

8. **JUDGMENT. The March 2028 event.** The verdict rule says a dated event within three years that can lift the range to the price means Watch. The memo gives a March 2028 range of $28 to $37 and declines, in its own words, a "literal reading". I agree with Avoid: a year of results is not one event, and by that reading every growth stock is a Watch. Other companies here use only the next guide. But this must be settled in the guide for all names, not in one memo.

9. **ERROR in the memo. "Of the five Western laser makers that listed".** There were more. Velodyne (2020, later merged into Ouster) and AEye (2021) listed too ([Optica](https://www.optica-opn.org/home/industry/2022/november/velodyne_and_ouster_plan_merger), [TechCrunch](https://techcrunch.com/2021/02/17/aeye-becomes-latest-lidar-company-to-go-public-via-spac)), and MicroVision is in the folder's own peer list. "The Chinese makers grow faster and earn about the same margin" is half wrong: Hesai grows 23% this year, and RoboSense earned 21.8% in the first half and 3.7% in Q3.

10. **The multiple: the rule was followed.** Six peers, listed first; middle ratio 0.90, so 3% off. I checked Hesai (3.52), Cognex (6.74) and Novanta (5.63) on StockAnalysis: all match. Leaving out Innoviz and Aeva, which are poor matches, the ratio is still 0.90.

| Multiple used, base / bull | Weighted | Top now | After a good guide |
|---|---|---|---|
| Formula: 2.74 / 4.82 | $14.65 | $18.06 | $26.94 |
| Middle of the six listed peers: 4.6 / 4.6 | $15.15 | $18.78 | $27.40 |
| Deals and healthy peers: 3.5 / 5.6 | $15.78 | $19.50 | $29.33 |
| The memo's own set: 3.45 / 5.88 | $15.82 | $19.54 | $29.93 |

   So real peers are kinder than the formula in the base, because they grow faster than 11% today. The memo's test uses deals, not listed peers, in the base; the six listed peers alone leave it an Avoid. RealSense closed on 1 December for about $500M ([Cognex 8-K](https://www.sec.gov/Archives/edgar/data/0000851205/000085120526000092/cgnx-20261201.htm)); $21.50 a share checks out. FARO's $920M and $340M check out.

11. **The share of robots that use lasers: partial sources exist.** The memo says "No source found for any type."
   - Warehouse robots: laser navigation had [40.9% of revenue in 2025](https://www.mordorintelligence.com/industry-reports/autonomous-mobile-robot-market), with camera systems growing about 21% a year (Mordor, updated 29 July 2026, method not shown). Other sellers of reports say 49% to 65% (search results, not opened). The memo's 60% for 2031 is at the high end.
   - Mowers: 1.99 million sold in 2025 ([IDC](https://www.idc.com/?p=110440)). Hesai and RoboSense sold about 540,000 robot lasers of all kinds (search results). So at most about a quarter had one (my sum).
   - Humanoids: "many prominent developers" use lasers, no percentage ([IDTechEx, 12 November 2026](https://www.idtechex.com/en/research-article/cameras-vs-lidar-in-the-us-6-59b-humanoid-robot-sensor-market/35582)).
   - Trucks and drones: nothing found.
   - None of this moves the value: the Robots tab is a cross-check. It leaves out heavy machines, drones and forklifts, which are what Ouster sells. So "a third" and "half" of its price class overstate the share the cases need.

12. **JUDGMENT, slightly too high. The big idea.** 2 of 50 counts only companies that still had sales ten years later. With the dead and the bought in the count the rate is lower. 3% is the top of fair. It adds about $1.26 at most and does not decide the word.

13. **Units, prices and mix: nothing counted twice.** The contract drops to zero in 2027, royalties are separate, the Amazon warrant is out, unvested units are handled once (the $16.70 device is odd but right). Cash of $421M is right. Purchases are zero and said so.

14. **Against the other models.** Discount rate 12% matches SEYE, MOBI and 475040 (AMBQ 11.5%, LASR 11%). Share growth fits. Bull odds of 29% are higher than SEYE 18%, 475040 20%, LASR 15% and AIRO 6%, near AMBQ 28%, below MOBI 34%. A bull that also grows 32% a year makes this one of the kinder models, not a harsh one.

### What I would change

Fix 1; slow the price fall by about 1.5 to 2 points in base and bull; cut the bull margin to about 46%; set odds near 37 / 36 / 27. Together: $6.76 / $11.86 / $30.94, weighted $14.63, **range $13.50 to $18.00**, and about $20 to $28 after a good guide. The errors offset almost exactly.

### Final word

**AVOID, narrow, range about $13.50 to $18, good guide about $20 to $28.** The strongest argument against it: sales outside the largest customer grew about 61% in a year with the camera firm in both years, and one of three unproven inputs (camera price, laser price fall, deal multiples) is enough to make it a Watch.

**Would I sign it: yes, if** the stock-pay price is fixed, the price-fall footing is corrected, the hand sum is disclosed next to the odds, the Q3 paragraph uses the Q2 figure of 32%, and camera price joins the flip table.

### Not checked

- Name of customer E, camera and software sales, lasers under the prepaid contract: not published.
- The memo's "152 cases, worth 1.5 times": the calibration file has no sales multiple column, so I could not rebuild it.
- Growth figures of the 72 past companies against SEC data; I tested only how they were counted.
- Goldman, Yole and Interact figures (second-hand), and whether the vehicle act was signed (no report found).
- Unit numbers for Ouster or others around earlier product changes.
