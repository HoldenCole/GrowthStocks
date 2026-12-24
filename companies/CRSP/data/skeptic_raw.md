# CRSP: skeptical portfolio manager review

2026-12-24. Prices at the 2026-12-23 close. Sizes are US$ per share. "Weighted" is the 35/45/20 probability-weighted value, $14.39 today. Each size is a single change with everything else held, so sizes do not add exactly.

## Independent recomputation

I rebuilt the model in my own script from the Inputs tab.

| | My figure | Workbook |
|---|---|---|
| Casgevy, base, US$ m | 282.0 | 282.03 (rNPV_Base!C6) |
| Base value per share | 7.31 | 7.3121 |
| Bear / bull / weighted | 3.17 / 49.98 / 14.39 | the same |

I took one line from the workbook instead of rebuilding it: capital spending and working capital (rNPV_*!C20). The arithmetic is sound. My objections are to a few method points and to the assumptions.

**Inputs traced, no mismatch:** price 39.97; cash 2,276.6; notes 600.0 at 76.56, due 1 March 2031; Casgevy 99.2 (3Q26) and 218.5 (nine months); CRSP loss share 41.3; R&D 71.9; G&A 17.9; Vertex guidance of 500 or more; 40/60 split; capped repayment of deferred costs; more than 750 started and about 200 infused. Pages opened: CRSP 3Q26 release, Vertex 3Q26 release, CRSP 10-Q notes R16 and R18, Vertex 3Q26 call, CRSP Citi conference report, CTX310 heart-meeting release, Beam 3Q26 release, and the FY2025 10-K text.

## Objections, most serious first

**1. ERROR. The $21 top of the stated range is wrong (memo, "How exact is this?").**
- It adds the full $1.81 royalty-swap gain to the weighted value. That gain is measured in the base case only (rNPV!E53), so its weighted worth is 0.45 x 1.81 = $0.81. With that fixed, the top is $19.64.
- It also adds $4.44 for a "clean sweep" that "my cases leave out". They do not leave it out. An rNPV is an average over all outcomes, all four approvals included. The bull case's own odds put that at 1.5% (0.41 x 0.34 x 0.36 x 0.30). Adding 5% more counts it again, unless the memo argues that the successes are linked.
- **Fix:** top of range about $15.20 on the memo's own logic. Better, use tested ranges from items 2 to 6, about $10 to $20. Drop "my cases leave out a clean sweep".

**2. ERROR of consistency; it makes the bear too generous. The bear relies on a contract right the filing does not show for Casgevy.**
- Inputs!E31 has CRSP swap its 40% share for an 8% royalty in 2029. The FY2025 10-K says a party "may opt out of the development of a product candidate ... after predetermined points in the development". Casgevy is an approved product. The 10-Q collaboration note does not mention the right.
- The base says the right is unproven and gives it no value. A right cannot exist only in the bad case.
- **Size:** without the swap the bear is $0.23, not $3.17, and weighted is $13.37 (-$1.02). The memo should print the $0.23.
- **Fix:** remove it from the bear, or give it the same odds in every case.

**3. JUDGMENT, too generous. The Casgevy cost split does not fit the seven quarters of data.**
- The model uses 32% variable cost, with fixed cost falling from $660M in 2027 to $360M in 2036.
- Implied total cost from data/research.md, 1Q25 to 3Q26: 158, 143, 160, 189, 158, 177, 202. Fitted against sales, each extra $1 of sales came with about $0.55 of cost, and $0.78 in 2026 alone.
- The chief executive says "we are investing quite a bit in expanding capacity", ahead of demand.
- **Size:** a 55% variable cost, with fixed cost starting at $573M and falling at the model's pace, takes the base to $2.97 and weighted to $9.57 (-$4.82). Applied to the base only, weighted is $12.44. Seven lumpy quarters are weak evidence, and some of the rise is a one-off build-out. But the evidence points this way and the memo does not say so.
- **Fix:** use about 40% variable cost (weighted $11.81) and show the fit.

**4. JUDGMENT, cuts both ways. Casgevy volume and price.**
- **Too generous:** patient starts have run a little over 100 a quarter for four quarters. The base needs 990 a year by 2034. If base starts stay at 450 a year, the base is worth -$0.25 and weighted is $10.99.
- **Too harsh:** revenue per infusion is flat at $1.70M for ten years, while every pipeline price rises 2% a year. Raising Casgevy 2% a year gives $17.11 (+$2.72); 1% gives $15.67.
- **Too harsh:** base sales 50% higher with the same fixed cost give $18.50 (+$4.11).
- **Missing from the memo:** management says Casgevy has "multi-billion dollar potential in its current form", in the same Citi report the model cites. My base would stay near $1.1B, but the reader should know the company disagrees.
- **Fix:** show both tests and quote the claim.

**5. ERROR, too generous. The CTX310 late-stage trial design contradicts the cited source.**
- Inputs!H40 assumes a "one-year endpoint", with $240M of cost and a 2032 launch. The Citi report cited for the start date quotes the chief executive: "the trial we have to do is against acute pancreatitis". Counting pancreatitis attacks usually needs a larger or longer trial than measuring triglycerides. The memo, dossier and catalyst list do not mention it.
- **Size:** one more year and 60% more cost gives $13.66 (-$0.73).
- **Fix:** add the quote, then lengthen the trial or explain why not.

**6. JUDGMENT, too harsh. Sales are weighted by success, but company costs are not.**
- On the model's odds, the chance that no pipeline drug is approved is 67% in bear, 32% in base and 9% in bull. The base still charges $149M a year in 2036 for unallocated research, overhead and stock pay.
- **Size:** cutting costs from 2032 by the full chance of failure adds $1.51. Half of it adds $0.76.
- **Against that:** the base cuts unallocated research from $150M to $60M by 2036, which this company has never done. Holding it at $150M costs $1.30. The two roughly cancel, so the $1.5B charge is fair in total.
- **Fix:** tie the late-year costs to the number of drugs approved.

**7. JUDGMENT, too harsh. The model funds drugs it says lose money.**
- In the bear all seven programmes have negative value, -$2.99 a share together. In the base three do, -$0.86. A board can stop before the late-stage trial.
- **Size:** stopping where later cash flows are negative adds $1.09 to bear and $0.31 to base, or $0.52 weighted. Using the model's own wind-up value of $5.17 as the bear floor adds $0.70 instead. Do not add both.
- **Fix:** put the stop decision into the model at the start of each late-stage trial.

**8. JUDGMENT, too harsh. The bull is not a full bull.**
- Casgevy fixed cost rises to $845M a year at $3.1B of sales, a 45% programme margin. Letting it fall to $550M adds $4.99 to the bull ($1.00 weighted).
- Cash flows stop in 2050, when the bull still earns $442M a year. Five times that adds $1.92 to the bull ($0.38 weighted).
- The bull works out at $50, against a median analyst target of about $80.
- With item 9, a fuller bull is about $58, which adds about $1.60 to weighted.

**9. ERROR, too harsh, small. Tax ignores company costs once old losses run out.**
- Each drug is taxed on its own profit (rNPV rows 42, 58 and so on). Overhead, research and stock pay give no relief beyond the loss pool. In base 2041, tax is about $53M before the minimum tax. 13% of the company's own pretax result (row 164) is $45M.
- **Size:** $0.08 bear, $0.23 base, $1.16 bull, or $0.36 weighted.
- **Fix:** cap total tax at the rate times row 164 when that is positive.

**10. JUDGMENT, too harsh. The notes are deducted at face value.**
- $600M due in March 2031 at a 1.73% coupon is worth about $470M to $490M today at 7% to 8%. Every other future payment is discounted.
- **Size:** about +$1.10 to +$1.30 in any case where the notes do not convert.
- The memo also says the notes convert in the bull, while the bull value deducts them as debt (rNPV_Bull!C23). The effect there is small.
- **Fix:** show the present value as a sensitivity, and make the bull wording match.

**11. JUDGMENT. The early-platform $250M carries too much weight for a guess.**
- It is 35% of base equity, and $3.13 of the $14.39 weighted. At zero, weighted is $11.26. At $600M in the base it is $15.99.
- The memo does label it a judgment. But it does not say that part of the $771M unallocated research charge pays for this same work. The honest figure is the net one.
- **Fix:** show the platform beside the early-research cost it needs.

**12. ERROR, small. The peer cross-check mixes definitions (memo: $35 at Beam's value, $27 at Intellia's).**
- The peer figures are the vendor's enterprise values. For CRSP that vendor counts leases as debt ($779.8M = $586.9M of notes + $192.9M of leases). The model adds peer values to CRSP cash without taking off CRSP's leases.
- **Size:** $33.3 and $24.6, both $1.95 lower.
- **Fix:** deduct $192.9M in rNPV row 78.

**13. PRESENTATION. "Remove every company-level cost" and get $31 is not an achievable price.**
- The model's own note says the unallocated $150M is staff, labs and the factory. Those people run the trials being valued. A buyer could cut some of it, not all.
- **Fix:** show a case that removes half, about $22.50 before other items.

**14. PRESENTATION. "My odds are not harsh" is right overall, but the example is picked.**
- CTX310 at 23% is above its base rates (6.6% and 15.2%). Zugo-cel in lymphoma, at 19%, is far below its Phase 2 rate of 39%. CTX460, at 16%, is just below its Phase 1 rate of 17%.
- Resetting all seven to the base rate nearest their stage gives $12.86 (-$1.53). So the odds are not why the value is low.
- **Fix:** say that in the memo.

**15. PRESENTATION. Pipeline peak sales are in 2040s dollars; Casgevy's is not inflated.**
- CTX310's $851M is a 2043 figure, about $608M in 2026 money. CTX611's $1.3B is a 2042 figure, about $972M. The table puts them next to Casgevy's $1.1B with no note.
- **Fix:** show 2026 dollars.

## Is risk charged twice?

Partly, and it does not decide the verdict.

- **Success odds and bear weight:** no double charge. Weighted odds are at or above base rates overall (item 14).
- **Discount rate:** 11% sits within the 10% to 13% range the model cites. At 9%, weighted is $16.87. A high rate also shrinks future costs, so the bear falls when the rate falls.
- **Margin of safety:** this does stack, but only on the buy price. Without it the buy price would be $11.87 (the 15% return test), not $10.80.
- **Value below net cash:** this follows from assuming the company keeps spending. It is defensible for the base case. It is weaker for the bear, where a wind-up returns more (item 7).

## Totals

- **Tested harshly:** later launches, base-rate odds, slower research cuts and no swap give $10.35. The item 3 cost split would lower it further.
- **Tested kindly:** lower Casgevy fixed cost, prices up 1% a year, higher CTX310 odds, a $5.17 bear, corrected tax and success-linked costs give about $20.
- **What would flip the verdict:** Casgevy sales about 2.8 times my-case levels in all three cases, or a buyer for the company. No single accounting or method fix does it.

**Strongest argument against the verdict.** The model says a company with $16.94 a share of net cash, an approved drug growing nearly sixfold and seven programmes is worth less than its cash. The market gives Beam and Intellia clearly positive values for their pipelines. If the method would put every gene-editing company below cash, the method may be the outlier. A takeover, as happened to Verve, would not wait for the cash to be spent.

**Would I sign it: yes, if** items 1, 2, 5, 9 and 12 are fixed, the bear without the swap ($0.23) is shown, and the range is restated as about $10 to $20. AVOID at $39.97 survives every test I ran. The $14.39 is a rough midpoint, not a measurement.
