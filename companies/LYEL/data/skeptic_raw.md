# LYEL: skeptic review, 26 December 2026

## Blind view

Written before I opened model.py, inputs.py, memo.md, results.json, scorecard.json or strict.json. I had read research.md, facts.csv and the registry files. One limit: my task note already gave me the model's weighted value ($7.98), its buying range, the bull weight (25%), the FDA odds (68%) and the head-to-head odds (36%). So this view is my own build, but not fully blind. Not changed afterwards.

**Method.** A small yearly cash model, 2027 to 2041, 12% discount rate, no value after 2041, 33.3M shares to start, $235M net cash, forced share sales when cash falls under $60M. Facts are from research.md and facts.csv. All sales, cost and share-sale prices are my judgment.

**Odds**
- FDA approves third line on one trial by the end of 2028: 70%. The response goal is nearly met. Zenddmya is the closest case and got through. Tab-cel and RP1 are the warnings.
- Head-to-head win, given approval: 40% (range 30% to 50%). About 190 to 230 events among 400 patients. That needs an observed hazard ratio near 0.75 to 0.77. If the true ratio is 0.80, give or take 0.18 on the log scale, I get 40% to 44%. At 0.85 it is 30% to 33%.
- Both: about 28%. I use 27% for bull because the launch must work too.

| Case | Odds | What happens | Peak US sales | Shares at the end | Value today, alone | Value today, to a buyer | My value |
|---|---|---|---|---|---|---|---|
| Bear | 31% | FDA waits for the head-to-head trial, or remissions fade. Cash mostly spent before a wind-up | about 0 | 33M to 45M | | | $2 |
| Base | 42% | Approved 2H28, no head-to-head win. Third line only | $280M (2032) | 60M to 80M | $2.1 | $7.8 | $4.6 |
| Bull | 27% | Approved, head-to-head win in 2030, second line from 2031 | $850M (2035) | 50M to 56M | $19.1 | $32.7 | $25 |

- Third line alone loses money until about 2031, then makes $30M to $55M a year for a few years. A buyer who drops the head office and half the selling cost makes $120M to $150M.
- Buyer odds I used: 45% in bull, 40% in base after the head-to-head trial. No premium.
- Weighted: 0.31 x 2 + 0.42 x 4.6 + 0.27 x 25.2 = **$9.4**, plus about $0.5 for the colon cancer drug = **about $9.9**. At 10% and 14% discount rates: about $11 and $8.5.
- **Word: Avoid (too dear).** The top of my range is about $11. A quarter above that is $13.8, under the $14.84 price. It is close to Watch. Sureness: 65%.

## After opening the model

I read the memo, inputs.py, model.py, the second calculation, the event, strict and score files. I copied the second calculation to scratch and reran it. The copy gives the published $7.98 and $6.64 to $9.30, and the same numbers sit in results.json. Each line below is one rerun. "Top" is the top of the start range.

**How the two views compare**

| | Mine, blind | Model |
|---|---|---|
| Weights, bear / base / bull | 31 / 42 / 27 | 35 / 40 / 25 |
| Value, bear / base / bull | $2 / $4.6 / $25 | $0.72 / $2.96 / $26.15 |
| FDA yes | 70% by the end of 2028 | 63% on time, 75% by the end of 2029 (both after the 92% for good data) |
| Head-to-head win | 40% | 36% |
| Weighted | $9.9 | $7.98 |
| Word on price | Avoid | Too dear |

The build is sound. It is a little harsh on the size of the class and on foreign income. It is a little kind on share after a win and on selling cost. These mostly cancel.

## Objections, most serious first

1. **ERROR (rule). The word cannot be Watch. It must be Avoid (too dear).** The only event used is the head-to-head result. The earliest date in the model is the end of 2029, 3.02 years away. The average date is 3.6 years. The bear case has the end of 2031, so "between the end of 2029 and the end of 2030" is also wrong. The guide counts only events within three years. No effect on value. Fix: `VERDICT` in model.py (line 335), event.json (remove it), memo verdict box, "How to read the word", "The signal today is watch", the bold catalyst row, and catalysts.md ("The word is Watch").

2. **JUDGMENT, and the closest thing to an argument for Watch: the FDA yes.** It is about two years away and has a 63% chance. The model's range that day is $10.42 to $13.89, so it misses $14.84 by 95 cents. Any one of these small changes closes the gap:

| Change | Top after an FDA yes |
|---|---|
| Bull 27% (base 40, bear 33) | $14.95 |
| 5% more cell doses | $15.25 |
| Head-to-head odds 5 points higher | $15.29 |
| Net price 3% higher | $14.86 |
| Second-line sales a year sooner | $16.69 |
| Share after a win 36% base, 50% bull | $10.57 (the other way) |
| Selling cost like Autolus | $11.63 (the other way) |
| Inputs drawn apart (stricter test) | $6.32 (the other way) |

   Nothing in the file as published argues for more than Avoid. But the memo says "not enough" as if it were clear. Fix: say it misses by 6%, and that small changes go both ways.

3. **JUDGMENT, too harsh: the class grows too slowly.** US sales of the two leaders were $1,253M in 2024 and $1,589M in 2025 (up 27%), and run at $1,892M now (facts.csv 212, 214, 219, 221). The company quotes a forecast of $5B by 2030 from $2.8B. The model has doses growing 4.7% a year to 2031 in base and 7.3% in bull. Part of the recent growth is price and other cancers, so I go only part of the way. Second line at 14% a year in base and 17% in bull, third line at -1% in base: **$9.59, top $11.20, Avoid on price.** At 18% and 22%, third line flat: **$11.74, top $13.72, Watch on price.** This is the most important open input. The memo's flip table already shows 15% more patients is enough for Watch.

4. **JUDGMENT, too kind: share after a win.** Base 40% and bull 60% of all US doses. The model's own best example, Brukinsa, beat the leader head to head and has 33% to 40%. So base sits at the top of that record and bull is far above it. The edge of Breyanzi over Yescarta (76% of the pair) is a two-horse race. Here there are three or more, with zamto-cel and prizlon-cel behind. At 20 / 35 / 50%: **$6.11, top $7.09, Avoid.** With item 3 (part way) and 22 / 36 / 50%: $7.63, top $8.89, Avoid.

5. **JUDGMENT, too kind: selling and overhead of $90M.** Lyell's head office already costs $37M a year with no sales team. Autolus, a small company with one cell drug, spent $35.8M in 4Q25 and about $36M in 3Q26, or about $144M a year ([results, 27 March 2026](https://autolus.gcs-web.com/news-releases/news-release-details/autolus-therapeutics-reports-fourth-quarter-and-full-year-2025); [summary, 10 November 2026](https://quartr.com/events/autolus-therapeutics-plc-autl-q3-2026_FLfrkLCa), secondary). At $130M before the result, 170 / 180 / 200 after a win and 80 after a loss: **$6.82, top $7.92, Avoid.**

6. **JUDGMENT, slightly harsh: third line alone.** Does it lose money every year in base? In the model, yes: about $186M in 2029, $148M in 2030, then $54M to $96M a year after a loss. Checks:
   - After a loss it needs about 360 doses in 2032 to break even, 27% of the third-line class. The model has 233. A buyer who halves the selling cost needs about 273.
   - Base US sales are $56M, $112M and $159M in years one to three (the third in the win table). Breyanzi sold $87M, $182M and $364M worldwide in 2021 to 2023 (companies/ALLO facts; 2023 is secondary). Yescarta sold $264M in 2018 and $456M in 2019 ([Gilead, 4 February 2020](https://www.gilead.com/news-and-press/press-room/press-releases/2020/2/gilead-sciences-announces-fourth-quarter-and-full-year-2019-financial-results)). Carvykti sold $500M in its first full year ([Legend, 11 March 2024](https://www.businesswire.com/news/home/20240311811905/en)). Those had large owners.
   - The fairest peer is Autolus: $74M in 2025, at or above $150M guided for 2026, and still a net loss of $55M in 3Q26 ([results, 10 November 2026](https://finviz.com/news/419852/autolus-therapeutics-reports-third-quarter-2026-financial-results-and-business-updates)). So sales are a bit low, but the loss is believable.
   - Third-line share of 15 / 32 / 45%: $8.43, top $9.84. With Autolus-like selling cost too: $7.22, top $8.39. Avoid both times. I did not find Tecartus launch figures, so I did not test against it.
   - Fix: write "loses money every year at a 25% share; it breaks even near 27% after a loss, or 39% before one".

7. **JUDGMENT, about right: head-to-head odds of 36%.** In second line ronde-cel has 63% growth-free at 12 months. Breyanzi had 63.1% in its own trial, counted from the day of the draw ([TRANSFORM, Blood 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10646768)). Ronde-cel's harder patients (86% against 73%) help it. But its count starts at treatment, which hurts the comparison, and the memo does not say so. My power sum: a true hazard ratio of 0.80 wins 34% to 39%, 0.85 wins 20% to 23%, 0.75 wins 51% to 59%. Newer against older drugs go both ways: Brukinsa and divarasib won ([ALPINE](https://cm.healio.com/news/hematology-oncology/20221213/zanubrutinib-prolongs-pfs-with-fewer-cardiac-events-vs-ibrutinib-in-advanced-cll-sll), December 2022; [divarasib](https://www.cancernetwork.com/view/divarasib-improves-survival-vs-sotorasib-or-adagrasib-in-kras-g12c-nsclc), 25 October 2026). Gazyva against Rituxan in this same lymphoma lost ([GOYA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7276080), 2020), and Kyprolis against Velcade lost ([CLARION](https://onclive.com/view/frontline-carfilzomib-not-superior-to-bortezomib-in-phase-iii-myeloma-study)). That is a hand-picked list, not a rate. At 30 / 45 / 60%: $8.79, top $10.25. At 15 / 28 / 45%: $6.48, top $7.54. Avoid both ways. Stopping after a loss is modelled: the board stops, sells the drug cheaply, or closes. Good. But in bear the board always sells out after one year, so that case's 20% is never played. The memo's 36% is a trial odd. The chance that counts for holders is 22%.

8. **JUDGMENT, about right: a sale.** The drugs are priced at about $240M (about $220M if the cash is counted before the loan). The model has a buyer paying nothing in bear, $202M in base and $2.5B in bull on approval day, or about $710M on average. That sits between the cheap sales (2seventy $102M after cash, [10 March 2025](https://www.businesswire.com/news/home/20250310482749/en/)) and the winners ($7.8B to $11.9B). A buyer only halves selling cost and gets the same 11% rate. Real buyers already own plants and sales teams.

| Buyer test | Weighted | Top | Word |
|---|---|---|---|
| 40% odds | $8.50 | $9.72 | Avoid |
| Keeps a quarter of selling cost | $8.23 | $9.57 | Avoid |
| Uses a 9% rate | $8.26 | $9.60 | Avoid |
| All three | $9.52 | $10.82 | Avoid |
| A second 22% chance after a trial win (breaks the count-once rule) | $8.21 | $9.58 | Avoid |

   No buyer view reaches the price. The memo says "two of 10 similar companies were bought at a high price". Its own Deals tab also has Juno at $9B, bought before the result. Say so.

9. **JUDGMENT, slightly harsh: dates and foreign income.** Second-line sales start two calendar years after the result. With a fast review it could be one: **$9.38, top $10.94, Avoid.** Partner income assumes foreign sales of 20% to 40% of US sales. For the two leaders in 2025 it was about 80% (facts.csv 211, 212, 218, 219). At 2 / 8 / 14% of US sales: $8.75, top $10.21, Avoid.

10. **JUDGMENT, slightly kind: price of new shares.** The 1.18 times comes from firms whose trials were far from certain. Here good data have 92% odds, so little is left to cheer. At 1.07 times: $7.82. At today's price: $7.72. At today's price, and later shares at own worth: $7.43. Number and timing are fair: 9M in 2027, 17M after approval, 63M in all. No share is worth less than zero. If the trial must come first, the model sells 94M shares at about $3.20 when the whole company trades near $155M. That may not be possible. Closing instead gives $7.78.

11. **JUDGMENT, about right.**
   - **FDA 68%.** At 75%: $8.31. At 55%: $7.33. Avoid.
   - **Bull 25% or 33%.** With the raw list $9.81, top $11.46. With 30 / 40 / 30: $9.43, top $11.00. Avoid. I find no double count. Sales are after a yes, and trial odds are applied once. The lower weight is argued fairly, but 27% to 30% is as easy to defend.
   - **In-body cells.** From 2030 / 2031 / 2033 at 20 / 12 / 8% a year: $5.54, top $6.44. Never: $10.31, top $12.05. Dates are a guess, and the memo says so.
   - **Cash, shares, tax.** $255M, 32.0M shares and 33.3M counted all hold. No warrants found. All tax losses usable: $8.30.

12. **ERROR, small, memo reads too harsh: follow-up.** "The typical follow-up is only eight months" is true for people in complete response. For growth-free time it is 12 months ([8-K, 15 December 2026](https://www.sec.gov/Archives/edgar/data/1806952/000119312526496741/d199330d8k.htm)). Give both.

13. **ERROR, small: "the launch loses $150M to $210M a year".** Those are typed numbers. The model has $186M and $148M in base, and $220M, $213M and $201M in bear. The story told there is the bear one, but its date (2030) is the base one. Use one case.

14. **PRESENTATION: catalysts.md, "one trial is enough".** The $11.00 shown there also removes the plant refusal, which FDA minutes would not do. With the plant risk kept the top is $10.16 (value $8.74).

## Checks against originals

| Item | Model | Original |
|---|---|---|
| Shares, 6 November 2026 | 32.016M | 32,015,715 ([resale filing](https://www.sec.gov/Archives/edgar/data/1806952/000119312526460585/d186264ds3.htm)). 7,428,040 sold at $10.77. No warrants mentioned |
| Loan | $20M, 55, 50; at least 8.85% | Same ([8-K, December 2026](https://www.sec.gov/Archives/edgar/data/1806952/000119312526492746/d178954d8k.htm)). There is also a liquidity covenant, size not given. The memo does not mention it |
| Third-line data | 92%, 79%, 71%, 64%, 13% | Same ([8-K](https://www.sec.gov/Archives/edgar/data/1806952/000119312526496741/d199330d8k.htm)) |
| Breyanzi second line at 12 months | 63%, 73% hard to treat | 63.1%, 67 of 92 ([Blood 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10646768)) |
| Head-to-head trial | 400 people, December 2029 | Same (saved registry file; the live page did not open) |
| Prices on 13 October, 3 and 4 November, 14 December | $7.51, $10.77, $15.43, -15.7% | Same (saved price file) |

## My version of the model

All my changes at once, in the scratch copy. Bear / base / bull:

| Input | Model | Mine |
|---|---|---|
| Weights | 35 / 40 / 25 | 33 / 40 / 27 |
| Second-line dose growth to 2031 | 5 / 10 / 13% | 5 / 14 / 17% |
| Third-line dose growth | -5 / -2 / 0% | -5 / -1 / 0% |
| Third-line share | 10 / 25 / 40% | 13 / 30 / 42% |
| Share after a win | 22 / 40 / 60% | 22 / 38 / 52% |
| Partner income, share of US sales | 0 / 4 / 8% | 2 / 6 / 11% |
| Selling: before the result | $90M | $115M |
| Selling after a win; after a loss | 140 / 150 / 170; 65 | 160 / 170 / 190; 70 |
| Head-to-head odds | 20 / 38 / 55% | 24 / 40 / 55% |
| FDA yes / plant / trial first | 68 / 14 / 18% | 70 / 14 / 16% |
| Buyer odds; selling cost the buyer keeps | 22%; 50% | 25%; 40% |
| Price of the 2027 shares, times today | 1.18 | 1.07 |

| Result | Weighted | Start range | Word on price |
|---|---|---|---|
| Mine, bull 27% | **$8.91** ($0.54 / $3.97 / $26.46) | $7.41 to $10.33 | Avoid |
| Mine, bull 25% | $8.32 | $6.91 to $9.64 | Avoid |
| Mine, stricter test | $4.63 | $3.82 to $5.25 | Avoid |
| Kindest set (all kind changes at once) | $17.34 | $14.77 to $19.88 | Start buying |
| Harshest set | $4.36 | $3.67 to $4.95 | Avoid |
| Model, FDA minutes accept one trial, plant risk kept | $8.74 | up to $10.16, not $11.00 | Avoid |

**One honest snag.** On my numbers an FDA yes in late 2028 (64%) would give a range of $11.55 to $15.40. That covers $14.84 by 56 cents. Read by the letter, the rule would then allow Watch. With bull at 25% the top is $14.35 and it would not. I do not rest a word on two points of a guess, and the stricter test is far below. So I stay at Avoid.

**Is the price sensible?** It is not foolish. The market likely sees the best numbers in the class, a growing class, and a buyer. To make $14.84 the fair value, the model needs a 50% bull weight, or half as many patients again. The kindest set gets there only with every kind change together.

## Errors found

**Fix**
1. Watch must become Avoid (too dear): model.py `VERDICT`, event.json, memo, catalysts.md. The event is more than three years away, and the date range leaves out the bear case (end of 2031).
2. Memo: eight months is the follow-up of complete responders only. For growth-free time it is 12.
3. Memo: the launch loss of $150M to $210M mixes base and bear.
4. catalysts.md: $11.00 for "one trial is enough" also drops the plant risk. With it kept, $10.16.

**Judgment**
- Class growth and foreign income too low. Share after a win and selling cost too kind. They nearly cancel.
- Say that the FDA yes misses the price by only 95 cents.
- Name Juno in the buyer sentence. Say how patients were counted in the 63% against 63% table. Mention the loan's liquidity covenant.

I found no error in the arithmetic, no double count of odds and no value below zero.

**My weighted value: $8.9. My word: Avoid (too dear). How sure: 70% that Avoid on price is right. The main way I am wrong is faster class growth.**

**Would I sign it: yes, if the word is changed to Avoid and the three memo and catalyst errors are fixed.**

The strongest argument against it: the word turns to Watch on price if the class grows at close to its recent pace ($11.74, top $13.72).
