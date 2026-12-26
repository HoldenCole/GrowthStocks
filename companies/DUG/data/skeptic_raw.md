# DUG skeptic review (fresh reader)

## Part 1. My own value, written 2026-12-26 01:27 UTC before I opened model.py, memo.md, results.json, strict.json or multiple_inputs.json

I had read only data/research.md, the FY26 annual report, the August clarification, the 9 and 16 November 2026 releases and the AGM deck. One caution: my task note told me the draft's answer (A$1.18, Watch), so this is not fully blind.

Method: sales by line to FY31 in US$, operating profit after stock pay and **without** the research credit, computers paid in cash, all leases as debt plus the US$12.9M of unpaid machines, 5% of value to the Malaysian outside owners. Year-five worth on operating cash earnings (EBITDA) and on net profit, averaged. Discount 11%. A$1 = US$0.6519.

| Case | Odds | FY31 sales, US$M | EBITDA | Multiple of EBITDA | Same in sales | Shares, M | 2031 price, A$ | Worth today, A$ |
|---|---|---|---|---|---|---|---|---|
| Bear | 27% | 70 | 14 | 4.0x | 0.8x | 165 | 0.04 | 0.02 |
| Base | 48% | 133 | 39 | 6.0x (17x profit) | 1.7x | 148 | 1.90 to 2.02 | 1.23 |
| Bull | 25% | 206 | 72 | 7.5x (20x profit) | 2.6x | 146 | 5.47 to 5.83 | 3.53 |

Weighted: A$1.48. My bear leaves almost nothing, which is harsh for a firm with three cooled halls and US$103M of signed work; a bear worth A$0.25 gives A$1.55.

**My value: A$1.50 a share. Range A$1.00 to A$2.10.** At A$1.70 that is close to fair, a little full. Before seeing the draft I would call it a small Start buying or a near Watch, not a clear call.

## Part 2. The draft, attacked in both directions (2026-12-26 01:32 UTC)

I reran the draft's own what-if code on a copy. It gave the published A$1.18 to the cent. `independent_check.py` also ties. Peer pages are StockAnalysis, opened by me on 26 December 2026. "Value" is the weighted value and "top" the top of the start-buying range, in A$ a share. Draft: value 1.18, top 1.55.

### Objections, ranked by effect

**1. JUDGMENT. The 2031 sale multiple decides the word, and the evidence pulls both ways. Effect: top 1.19 to 1.75.**
- *Too low?* The exception mixes a raw peer multiple with the formula. None of the eight peers has DUG's bull growth and most are shrinking, so the raw 2.14x marks the bull down for slow growth DUG does not have in that case. The cleaner form takes the draft's own finding, that peers sell at 0.82 of the formula at their own numbers, and goes halfway: 2.64x base and 3.88x bull. That gives value 1.31, top 1.75, **Start buying by five cents**. At the draft's other figure (0.76), top 1.69, Watch by one cent.
- *Too high?* The base's 2.5x sales is 26 times operating profit. The eight peers sell at a middle of **14.1 times**: [TGS 10.2](https://stockanalysis.com/quote/osl/TGS/statistics/), [Viridien 14.8](https://stockanalysis.com/quote/epa/VIRI/statistics/), [Pulse 9.5](https://stockanalysis.com/quote/tsx/PSD/statistics/), [SLB 15.4](https://stockanalysis.com/stocks/slb/statistics/), [CMG 15.9](https://stockanalysis.com/quote/tsx/CMG/statistics/), [Core Lab 13.3](https://stockanalysis.com/stocks/clb/statistics/), [Halliburton 10.8](https://stockanalysis.com/stocks/hal/statistics/), [Baker Hughes 17.5](https://stockanalysis.com/stocks/bkr/statistics/). At 14.1 times, base is 1.34x sales and bull 2.68x: value 0.94, top 1.19, Avoid. The bull's 3.03x is 16 times profit, which is fair.
- *Are the peers right?* Only half. None rents out computing, which is 25% of base 2031 sales. I added five that do: [OVHcloud 3.5x](https://stockanalysis.com/quote/epa/OVH/statistics/) (7% margin, 6% growth, the closest on economics), [IONOS 4.3x](https://stockanalysis.com/quote/etr/IOS/statistics/), [Rackspace 1.4x](https://stockanalysis.com/stocks/rxt/statistics/), [CoreWeave 9.5x](https://stockanalysis.com/stocks/crwv/statistics/), [DigitalOcean 10.0x](https://stockanalysis.com/stocks/docn/statistics/). Middle 4.3x. Weighting the four lines by base 2031 sales (Viridien, TGS, CMG, then OVH or the middle of five) gives **2.5x to 2.7x**.
- *Still an oil-service company in 2031?* By customer, yes: every large contract is an oil company. By what it sells, about 40% is software and computing. So a half discount is fair and a full one is not.
- *Does the formula already carry thin margins and slow growth?* Yes, both. Oil dependence it does not. The rule's text was followed as written.
- **Fix:** keep 2.5x and 3.0x. Drop the claim that oil peers alone support them. Add the computing peers, the mix check and the 14.1 times profit check to the memo. Say plainly that the word rests on this.

**2. JUDGMENT, close to a double count. Survey spending. Too low by A$0.09 to 0.18.** The model charges 30% of survey sales as spending **on top of** cash costs already set to the actual July to October pace. Those costs include the staff and computing that make the surveys. The 25% paid to data owners is a third charge. At 30 June 2026 the balance sheet shows no survey asset at all, after a first year of US$4.1M in sales, and intangibles of only US$0.7M ([annual report, note 15](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf), 27 Aug 2026). TGS's half of sales is for shooting new data at sea. Half the charge: value 1.27, top 1.65. None: 1.36, top 1.74, Start buying. **Fix:** 15% in base and bull until a report shows a survey asset.

**3. ERROR in the reasoning, with a small honest effect on the number. The bear. Too low by A$0.03 to 0.05 (up to 0.19 by the record).**
- The memo leans to the small-loss-maker record because profit (US$2.6M) was below the research credit (US$4.3M). That is wrong. The credit sits in income **and** again in the tax charge. Take it out of both and profit before tax is US$4.3M, tax US$1.6M, profit still US$2.6M (roadshow deck, 31 Aug 2026, says the same). Operating profit without any other income was US$7.6M after the US$1.5M legal cost. DUG was an earner in FY26. The draft also treats it as one when it picks the bear multiple (0.8, not 0.5).
- But the doubt has a better reason: DUG lost money in FY20, FY21, FY22 and FY25. So it sits between the two rows. The worst third keeps 26% or 73%.
- The bear stacks a bust, lower prices, a lower share, the total loss of PETRONAS and the end of survey prepayments, at 35%. That 35% was derived for the bust alone. Cash is negative in all ten years, which the guide forbids ("management cuts spending"). FY31 cash profit is 13% of US$56M of sales; DUG made 25% without the credit on US$51M in FY23.
- Keep a third of PETRONAS and cut fixed costs 12% from FY29: bear 0.32, value 1.21. The bear's own low point barely moves the word unless its price in 2031 roughly triples.
- **Fix:** correct the sentence; rebuild the bear as an average bad case (2031 price A$0.60 to 0.80); show the chance of losing half as 8% to 29%, middle about 18%.

**4. JUDGMENT. Two methods, A$0.57 and A$1.74. The truth is nearer the middle, and a little nearer the low one.** The gap has one cause: 26 times operating profit for a firm growing 4%, whose machines cost about as much each year as they wear. The first method also dilutes nothing and uses a 12.5% end margin, which is fair. Base operating margin of 9.5% in 2031 is slightly stern against 10.9% in FY26 (no credit, no legal cost). At peers' 14 times profit the 2031 price is worth about A$0.84 today. At OVH-style prices A$1.7 is right. Equal weights are fair. All on the sale price: top 1.87. All on cash flows: top 0.81. **Fix:** none to the number; put the 14.1 in the memo.

**5. PRESENTATION and process. The big idea. A$0.08.** Taking it to zero because no source supports it is defensible. Taking it out **after** seeing it decide the word is not good practice: 2% was written down before the first run. Today it changes nothing on the draft's numbers (top 1.63, Watch). On my corrected numbers it would: 1.66 without, 1.73 with. **Fix:** keep zero, keep the disclosure, and say it could decide the word again.

**6. JUDGMENT. Share sales are in the model as certain, not 60%. Too low by about A$0.05.** All three cases sell shares in FY28 or earlier: A$30M at about A$1.80 in base, A$40M at A$2.39 in bull, A$50M at A$0.81 to 1.26 in bear, then more near A$0.43 to 0.63. Base sells A$30M again in FY31, the very year it is priced, while holding A$90M of cash and paying 9.65% on machine debt. No planned sales: value 1.23, top 1.68. **Fix:** drop the FY31 sale. State the prices in the memo.

**7. ERROR of omission. The market excuse for falling imaging is out of date. Too generous in tone.** The memo says Viridien's imaging fell 8% in nine months. The same release says it **grew 3% in the third quarter and 17% on the quarter before** ([Viridien](https://stockanalysis.com/news/pr/187-viridien-2026-third-quarter-results/)). DUG's fell 22% in July to October. So in the latest months the fall is DUG's own: work moved to rentals, or was lost. TGS's 65% growth is "pro-forma" for its merger and should say so. The base's imaging share (6.6%) rests on 4.4 months of orders; at FY26's 5.2% value is 0.98, Avoid. **Fix:** add both facts.

**8. JUDGMENT. Money that is not DUG's. Too high by about A$0.02 to 0.04.** Cegal's part is out as a cost, correctly. But it stays in the sales that get 2.5x (about 2% of base 2031 sales). It is also inside the US$103.4M; I put about US$8M of that as Cegal's, so DUG's own signed work is nearer US$95M. The 51% outside owners of the Malaysian unit are taken at ten times US$0.8M. That unit's sales rose 2.5 times in FY26. Double the claim and value is 1.14. **Fix:** cut the multiple 2%; say the contracted figure is gross.

**9. PRESENTATION. Three lines on the first pages would mislead a newcomer.** (a) "US$27.4M... after US$15.0M... and US$11.6M... came up US$5.7M short": those figures leave plus US$0.8M. The sum starts from US$20.9M of operating cash. (b) The 9% a year is the return on the weighted price. The average of the three returns is 2% (results.json) and the guide asks for both. (c) The paragraph on how rules and runs moved the word comes before the reader knows what DUG does. Move it down.

### Checked and sound
- **US$12.9M of unpaid computers:** in opening debt (36.4 = 23.5 + 12.9), out of payables, and in the machine count. Once only.
- **Leases:** old ones are debt, new ones are spending. Not counted twice. Peers' figures include leases too: Viridien, TGS and Core Lab all show lease lines inside total debt. DUG at 2.4x includes the unpaid machines; StockAnalysis has 2.2x. Same footing.
- **Machine life:** five years matches note 13. Five-year wear on past purchases leaves US$51.4M of book value; the model opens at 50.7. My own raw value used too little replacement cost, so I lower it. Replacement at 0.75 of past buying is a fair middle (0.5 gives top 1.71, 1.0 gives 1.33).
- **Tax:** no yearly cap in the [PwC page](https://taxsummaries.pwc.com/australia/corporate/deductions). At base profits 28% is a few points high, worth about a cent. Proposed higher research offsets from July 2028 ([PwC](https://taxsummaries.pwc.com/australia/corporate/tax-credits-and-incentives)) are not law and are left out, rightly.
- **Costs:** FY27 cash costs of US$76M match the July to October pace (my sum: 77).
- **Sales by line:** FY27 and FY28 are within about 2% of [consensus](https://stockanalysis.com/quote/asx/DUG/forecast/). Survey projects are still twelve in November as in August, so six new ones a year is not yet shown.
- **Lost core or a switch?** Both. Of the US$15M rise in contracted sales in FY26 (August clarification), imaging fell 18.4 and hosted work rose about 33, nearly all PETRONAS, Cegal's part included. The US$43M since June is new work from state oil companies that DUG does not name.
- **Fall on results:** the chair blames an unclear view of work ahead. The draft says the cause is unproven. Fair.
- **Asteroids:** fair and sourced. The [2026 abstract](https://meetingorganizer.copernicus.org/EGU26/EGU26-8480.html) is numerical only, and [CNES](https://cnes.fr/en/projects/hera) does plan the first radar survey of an asteroid's inside in 2027.
- **about.json:** clear on what DUG does and earns. It does not say what to do; the memo's first box does.

### My final numbers
Changes I would make: survey spending at 15%, bear at A$0.30, multiples near 2.45x (Cegal out) and 3.05x. Result from the same workbook: bear 0.30, base 1.25, bull 3.06.

| | Draft | Mine |
|---|---|---|
| Value | A$1.18 | **A$1.28** |
| Start buying | A$0.99 to 1.55 | **A$1.09 to 1.66** |
| Buy more (25% lower) | A$0.74 to 0.99 | A$0.82 to 1.09 |
| Fair span, all doubts | | A$0.80 to 1.90 |

My raw A$1.50 came down because the draft's machine costs are better evidenced than mine.

**Word I would sign: Watch, at A$1.70, by four cents. I am about 55% sure.** Start buying about 35%, Avoid about 10%. The memo should call it a coin-flip near the line, not "10% above my range" as if that were firm.

**Would I sign it: yes, if** objections 2, 3 and 9 are fixed and the memo shows the 14.1 times profit check beside the computing peers. Strongest argument against Watch: remove the survey charge, or adjust the peers for growth, and it is Start buying. Strongest argument against buying: on profit, not sales, oil peers imply A$0.94.
