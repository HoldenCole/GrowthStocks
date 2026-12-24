# SLX: skeptic review, 24 December 2026 (cold read)

**Verdict in one line:** AVOID is right at A$3.19, and I could not break it. The value is somewhat too harsh. My own number is about A$1.15 to A$1.25, against A$0.83 in the memo. Two statements in the memo are wrong, and the bull case leaves out a year of payments.

**How I tested.** I ran single changes in a scratch copy through the author's own rerun function. The unchanged copy gives A$0.8277, the same as the workbook. I did not run the full sensitivity script. Figures marked "rerun" come from that copy. "Weighted" means bear 35%, base 45%, bull 20%, without the 3% big idea. Effects overlap, so do not add them up. I read the CEO transcripts through a page-summarising tool, so check those quotes before printing them.

**My view before I read the author's reasons.** First plant funded and working: 25% to 32%. Uranium: US$85 to US$100 a pound in today's money. Enrichment: US$150 to US$180 a SWU, because about 10M SWU of rival US capacity is planned. Rate: 10% to 11%, since the odds already carry the technical risk.

## Objections, most serious first

**1. ERROR (memo). "The average target is above that. I cannot get there without much higher uranium prices."**
- The discount rate alone gets there. Rerun of management's full site, no risk, uranium still US$95: **A$6.50 at 12%, A$9.61 at 10%, A$11.75 at 9%**. The average target is A$9.25.
- The real gap is no risk weighting plus a lower rate. It is not mainly uranium.
- Value effect: none. It misstates why the author differs from the market.
- Fix: "At 10% the full site with no risk is worth A$9.61, about the average target. Brokers appear to be paying for the whole site with little allowance for failure." The second sentence is an inference, because I have not seen their models.

**2. ERROR (memo, `dshare` reason, research.md). The US$2B federal programme "I could not find" is a published document.**
- US energy department loan solicitation, restated 16 January 2020: https://www.energy.gov/sites/prod/files/2020/01/f70/DOE-LPO_Advanced_Nuclear_Loan_Guarantee_Solicitation_16Jan20.pdf
- It sets aside US$2,000,000,000 "exclusively" for the front end of the fuel cycle. It names projects that raise "uranium tails to a higher isotopic content of U235 including by ... (2) laser isotope separation". Guarantees go up to 80% of project cost.
- Limit: that version's last application date was 16 March 2022. I could not confirm that it is open today.
- Value effect: small. Rerun with funding odds of 15/60/90%, 70% debt and a 6% rate gives A$0.91.
- Fix: cite it, say its current status is unconfirmed, and remove "could not find" in all three places.

**3. ERROR (Plant_Bull, row "Paid into GLE before the investment decision"). The bull case skips the FY28 payment.**
- The input holds A$50M for FY27 and A$50M for FY28. The formula pays only before `yc1` = 2028, so FY28 is zero. Management guides to about A$50M in both years.
- The bull also starts a third of construction in July 2027. That is before the test ends (December 2027) and before the decision (early 2028).
- Effect, rerun: bull A$3.98 to A$3.82, weighted A$0.83 to **A$0.80**.
- Related gap (JUDGMENT): in every case GLE's running budget falls to zero from the decision to first output. GLE lost A$89M in FY26 and has more than 120 staff. Adding A$25M a year for Silex's half during building takes the weighted value to **A$0.75**.
- Fix: pay FY28 in the bull. Add an owner's cost line during building, or show that the US$1.3B covers it.

**4. JUDGMENT, too harsh. The base case makes the owners take a decision that loses money by the model's own measure.**
- Once funded, the first plant in the base case has a value of **-US$36M** at 12% for both owners together: 75% x 498 of receipts, less 410 of equity (Plant_Base). Cameco gets no royalty, so its 49% is negative. It would not vote yes, and a yes needs both owners.
- Raising the base funding odds *lowers* the value. The author's own test shows base falling from A$0.06 to A$0.02 with 20 points more.
- Giving away the whole 51% and keeping the royalty lifts base from A$0.06 to **A$0.23** (author's `roy` test).
- So the A$709M raise at a quarter of today's price is not the likely path. A sell-down, Cameco or government money is.
- Effect: about +A$0.08 weighted if base takes the better of the two routes.
- Fix: in the base case Silex sells down, or keeps only the royalty, when its stake is worth less than zero. Show the A$709M as the reason a sell-down happens, not as the plan.

**5. JUDGMENT, too harsh. The 12% rate counts building risk twice.**
- The reason given includes "first-of-a-kind building risk". That risk is already in the 75% chance of working, the 27% cost uplift, the two-year delay and the 92% output.
- Other models here that put technical risk in the odds, CRSP among them, use 11% and say why.
- Effect, rerun: 11% gives **A$1.00**, 10% gives A$1.22, 9% gives A$1.49.
- 9% is too kind for an unfunded, leveraged, single-site uranium plant. 11% is consistent.
- Fix: use 11%, or drop the building-risk argument and defend 12% on uranium price and debt alone.

**6. JUDGMENT, too harsh. Running cost of US$33 a pound takes the worst reading of the evidence.**
- November 2024, CEO: the figure under US$30 is "all in", covering capex, opex, feed and royalty, and "includes everything". October 2026 slide 15: "all-in cost currently <US$30/lb". Only the September 2026 talk calls it sustaining cost.
- The conversion credit in that figure is about US$10 a pound. At today's US$54 a kg, conversion is worth about US$21.
- The base ignores both points and then adds 10%. Some uplift is fair, since no study exists.
- Effect, rerun: 38/26/22 gives **A$0.95**. US$20 in all cases gives A$1.02.
- Fix: base US$28 to US$29. Keep US$33 to US$40 as the downside test.

**7. PRESENTATION. "The odds the price needs: 117%" is a product of the 12% rate.**
- It uses a plan with every risk removed but keeps a rate that includes risk. On the same formula the answer is about **82% at 10%** and about 68% at 9%.
- The conclusion survives, because 68% to 82% is far above 28%. "Above 100% means the first plant cannot do it alone" does not survive.
- Fix: show 9%, 10% and 12% side by side, and lead with the full-site figure of 44%.

**8. JUDGMENT, too harsh. The plant is fully paid for before first output and then takes four years to fill.**
- Slide 15: "Initial production utilising lead production cascade, followed by parallel cascade expansion to full capacity". Building in stages delays part of the cost. The model charges all of it up front and also charges 60% of full running cost from the first year (US$122M of cost on US$57M of sales in base FY33).
- Effect: a two-year ramp, as a rough stand-in, gives A$0.97. I would credit A$0.05 to A$0.10.
- Fix: spend about 60% before first output and the rest during the ramp.

**9. JUDGMENT, too harsh. The stake is worth only US$40M in the base case if the test passes and no plant is funded.**
- The anchor is a 2021 exit by a seller that wanted out, with uranium at US$30. Cameco paid US$123.8M for 24% in 2008. At that price 51% is US$263M, or about A$1.44 a Silex share.
- A 2021 broker note assumed A$160M for just the 26% option stake, with spot uranium near US$32: https://www2.asx.com.au/content/dam/asx/documents/unlinked-docs/broker-reports/2021/slx-initiation-july-21.pdf
- In this branch GLE has a passed full-size test, a 40-year licence and a site.
- Effect, rerun: 30/100/150 gives **A$0.88**. 50/150/250 gives A$0.92.
- Fix: base US$100M.

**10. PRESENTATION. A$0.01 and A$0.06 look like forecasts. They are averages and a floor.**
- Bear adds up to about -A$0.20 a share before the floor. The floor alone adds about A$0.07 to the weighted value.
- Base is a mix of failure near zero and success. No holder will ever own A$0.06.
- Managers would keep something. If Paducah is dropped, the author gets A$0.31 (bear) and A$0.36 (base). My bear is A$0.10 to A$0.20, which adds about A$0.05 weighted.
- The A$1.07 "perfect foresight" figure is correctly refused. Nobody knows the answer before the test and the study, and that spending is the price of finding out. The fair figure sits between the two and close to the lower one.
- Fix: show base as "if it works" and "if it does not", then the average.

**11. PRESENTATION. The uranium test hides the upside.**
- "US$120 in every case" shows A$0.85, almost no gain, because it *cuts* the bull from US$130 to US$120.
- Rerun with 20% more in every case: **A$1.05**. With 20% less: A$0.66.
- Fix: replace the line with plus and minus 20%.

**12. PRESENTATION. Evidence is left out in both directions.**
- *Against the author's view:* "Cameco carries its own stake at zero" is a 2014 write-off, not a current appraisal. Cameco paid about A$53M into GLE in FY26 (108.0 less 55.1) and signed for all output. The CEO also said an IPO has been discussed as a funding route. The memo mentions neither.
- *Against the author's view:* the memo quotes only Shaw's US$175 uranium. A search summary puts Canaccord's long-term figure at US$110 (secondary, not opened). The outlier should not stand for all four brokers.
- *For the author's view:* the tails contract was announced as about 300,000 tonnes in 2016 (ASX 01801000) and is now "over 200,000". The memo does not say so.
- *Small:* "I could not find estimates beyond FY2027". FNArena shows Shaw's FY28 loss at 13.2 cents a share: https://fnarena.com/stock-price-analysis/uranium/SLX

**13. JUDGMENT. The big idea is worth less than management's plan.**
- Frontier: 12M SWU plus 5M pounds, at higher prices, is worth A$6.22 today. ReversePlant: 6M SWU plus 5M pounds with no risk is worth A$6.50. Twice the plant should not be worth less.
- The gap comes from counting 200M new shares in one and none in the other, and from the exit multiple.
- Effect: about A$0.10 at 3% odds even if the Frontier value were A$10.
- Fix: put both on the same share count, or explain the gap beside the table.

**14. PRESENTATION. Two different returns at today's price.** The first table says -15% a year. "When to buy" says -11%. The second adds the big idea and grows value at 12%. Say so in one line, or print one figure.

## The points I was asked to judge

| Point | Verdict | Why |
|---|---|---|
| Base A$0.06, bear A$0.01 | **Too harsh** | Fair: base A$0.20 to A$0.35, bear A$0.10 to A$0.20. See 4, 9, 10 |
| Would managers stop spending? | **Mostly right** | They stop after the test or the study, not before. Worth about A$0.05 to A$0.10, not the full A$0.24 |
| Average target A$9.25 against A$6.50 | **Right to reject, wrong reason** | The targets fit the full site at 10% with no risk. See 1 |
| 117% | **Overstated** | About 82% at 10%. Still far above 28%. See 7 |
| 12% rate | **One point too high** | 11% fits the project's own rule. 9% is too kind. See 5 |
| Base needs A$709M | **Right that it cannot be raised** | A sell-down or Cameco paying is more likely. The model should follow that path. See 4 |
| 28% funded and works | **About right** | I get 25% to 32%. The 50% funding step in base is a little kind, because Cameco's side loses money there |

## Checked at source and correct

- **Ownership:** 51% Silex, 49% Cameco. Decisions need more than 51%, so both must agree (Annual Report 2026, note 15).
- **Royalty:** 7% to 12% of enrichment SWU revenue. The US$100M example uses about 8M SWU, and the licence notice counts "~8 million units" for a site whose fuel-grade part is 6M. So the first plant is charged on about 2M SWU, which **supports the author's method**.
- **Cameco option:** 26 points at fair market value, to April 2028. "At the present time we have no plans to exercise" (Cameco 2025 report).
- **Offtake:** Cameco's average realised price, net of selling costs. The slide excludes legacy contracts.
- **Cameco price table for 2030:** 63, 76, 88, 94 and 99. Matches.
- **Tails:** "over 200,000" tonnes in about 25,000 cylinders. The regulator's report says about 900 cylinders a year are processed. If all of those are tails, the feed lasts about 28 years, which backs the base case (29) over the bear (15). The report also gives 0.25% and, once, 0.2% assay.
- **Audit office:** authority to sell is "doubtful", still open in February 2026.
- **Licence:** building may not start before funds are "available or committed".
- **Also matched:** cash A$180.7M, contract revenue A$13.7M, net loss A$38.6M, GLE payments A$55.1M, uranium spot US$89.78 and long-term US$98.50. No check in the workbook fails.

## Tested in both directions (reruns, weighted value)

| Set | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Memo | 0.01 | 0.06 | 3.98 | **0.83** |
| Harsher: cost 45/38/32, building US$2.3B/1.85B/1.5B, funding 5/35/75% | 0.01 | 0.01 | 3.30 | **0.67** |
| Mine: 11%, cost 40/29/25, stake sale US$30M/100M/150M, ramp 4/3/3 years | 0.01 | 0.37 | 5.18 | **1.20** |
| Mine at 13% and at 9% | | | | **0.86 / 1.73** |
| Mine, plus uranium 80/115/140 and funding 15/60/90% | 0.01 | 0.56 | 5.75 | **1.40** |
| Generous: 10%, cost 35/22/19, stake sale US$50M/150M/250M, funding 30/65/95% | 0.01 | 0.68 | 6.85 | **1.68** |

My set does not include the missing costs in objection 3 (about -A$0.05 to -A$0.08) or a better bear (about +A$0.05). They roughly cancel.

**What would flip the verdict?** No single input does. Even the generous set is about half the price. A start-buying range built on my numbers would top out near A$1.60 to A$1.85, and "Watch" would end near A$2.30. On my inputs the bull needs about 60% odds to justify A$3.19. A signed federal loan plus a passed full-size test could do that. Those two events are the ones to watch.

**Strongest argument against AVOID.** The licence and the buyer are in hand, the price is 68% below its January high and short interest is at a high. A pass on the test or a federal loan could double the shares well before any plant value is proven. That is a case for a trade on an event. It is not a case that the shares are cheap.

## Would I sign it?

**Yes if** the two memo errors (1 and 2) and the missing bull payment (3) are fixed, and the base case stops funding a plant that loses money for its owners (4). I would also move to 11% (5). AVOID stands under every set I ran. Expect the weighted value to move to about A$1.00 to A$1.25.
