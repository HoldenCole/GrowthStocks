# CAI skeptic review (fresh reader, 24 December 2026)

Method: I read the memo, workbook and dossier, reran the model about 60 times in a scratch copy with one or more inputs changed, and opened seven cited or related pages (listed at the end). "Weighted" is before the 2% big-idea odds. "Top" is the top of the start-buying range. As built: weighted $12.27, fair value $13.26, range $11.68 / $13.26 / $15.58, price $17.18. I reproduce those figures exactly.

**How close it is.** To read "Start buying" the model needs fair value of about $14.63 and a high-multiple value of $17.18. Any ONE of these is enough:

| Change | Weighted | Top | Signal |
|---|---|---|---|
| Odds 30/45/25 (bear 5 points lower, bull 5 higher) | 13.71 | 17.23 | Start buying |
| Odds 25/50/25 | 14.18 | 17.78 | Start buying |
| Big-idea odds 5% instead of 2% | 12.27 | 17.32 | Start buying |
| Base cases grow about 2.5 points a year faster to FY31 | 13.78 | 17.32 | Start buying |
| Base tissue price grows 2 points a year faster | 13.89 | 17.44 | Start buying |
| Base prices 10% higher from 2027 (the "19% is real" test) | 14.34 | 17.96 | Start buying |
| Exit value only, no DCF | 14.00 | 17.57 | Start buying |
| Year-5 multiples 18x base, 25x bull | 13.54 | 17.03 | Too dear, by 1% |
| Discount rate 9% | 14.23 | 16.86 | Too dear |
| Running costs 10% lower by FY30 | 13.31 | 16.77 | Too dear |
| Running costs 5% higher by FY30 | 11.75 | 14.98 | Too dear |
| Stock pay stays at 6.7% of sales, all cases | 11.87 | 15.12 | Too dear |
| Bull multiple 19x instead of 21x | 11.96 | 15.23 | Too dear |
| No blood price rise | 10.90 | 14.00 | Too dear |
| Odds 45/40/15 | 10.36 | 13.38 | Too dear |

## Objections, most serious first

1. **The memo shows that the inputs matter but hides that several of them flip the verdict. PRESENTATION (serious).**
   - It says odds of 25% bear and 25% bull give "$14.18". It does not say the range then becomes $13.33 to $17.78, which contains the price.
   - It says 5% odds of the big idea give "$14.75". It does not say that puts the top at $17.32, also above the price.
   - It says prices 10% higher give a base value of "about $16, still below the price". Base value against price is not the buy rule. By the rule the top is $17.96, so the signal is Start buying.
   - The sensitivity table rounds tissue +2 points to "$13 to $17". The real top is $17.44, above $17.18. The row for 18x/25x also says "$17" but is $17.03, below the price. The reader cannot tell a flip from a near miss.
   - Fix: add a Signal column, show tops to the cent, add rows for odds and big-idea odds, and say "a five-point shift in the odds flips this".

2. **The base case says "management delivers on time", but it is below management on both cases and price. ERROR in the claim, JUDGMENT in the numbers. Too harsh.**
   - Cases: the base has +18% in 2027. On the Q3 call the CFO was asked whether 2027 volume should accelerate from 2026's 20% and said "It's a fair assumption" (he did not guide). Q4 is guided at about +23%.
   - Price: the Q4 guide is about $265M of test revenue on 65,000 cases with no older payments, or $4,077 a case. The model has $4,026 (Base `p_all`, FY26) and fills the gap with $6M of older payments the company told people not to expect. The lower price then carries forward for ten years.
   - Effect: price at guide +$0.59 base, +$0.27 weighted. Cases +21% in 2027 with later growth unchanged +$0.96 base, +$0.43 weighted. Both: weighted $12.98, range $12.29 to $16.39. If the lead also widens by 2 points in each of 2028 and 2029: weighted $13.54, top $17.04.
   - Fix: use the guided Q4 price and 21% in the base, or drop "delivers on time" and say no case but the bull assumes it.

3. **The bear odds do not match the bear case. JUDGMENT. Too harsh in the bear, too kind in the base, and the two nearly cancel.**
   - The 35% is built as 20% for "two or more shocks" plus 15% for plain failure. The sums are right (62% at least one, 20% two or more, if independent). But the bear sheet has all four shocks plus a forced sale of the founder's shares. By the memo's own odds all four together have a 0.2% chance.
   - I put each shock alone and together through the base sheet, with running costs cut 10% for each operating shock (my assumption). Two or more shocks average $6.39 a share, not $2.25. One shock averages about $9.00, not the base case's $11.77. The tissue cut alone gives $5.81, blood rate $10.41, customer loss $9.43, settlement $11.63.
   - The memo's own odds give about 42% to exactly one shock, yet the base case contains none of them at full size. They leave 38% with no shock, which must hold all of the 20% bull.
   - Rebuilding from those odds (20% bull, 15% plain failure at $2.25, the rest as above) gives about $12.2, almost the same as $12.27. If plain failure is worth $5 rather than $2.25 it is about $12.7.
   - Fix: show this cross-check and rewrite the reason. As written it does not support 35% on a $2.25 outcome. Do not change only one side: cutting the bear odds without marking down the base would be cherry-picking.

4. **Evidence against the bear's main shock is missing from the memo. ERROR of omission. Too harsh.**
   - Medicare's 2027 rates were reset from what private payers paid in the first half of 2025 (CMS: "weighted median private payor rates"). The trade blog the memo cites says 0211U, the Caris tissue test, "was unchanged" at $8,455 in that reset.
   - The dossier has "unchanged in 2027 preliminary file". The memo does not. It warns instead that Medicare "could cut lab prices by up to 15% a year from 2028 to 2030" without saying the preliminary file shows no cut for this test. A cut to it would need a new reset, or a separate coverage or coding decision.
   - The bear cuts the average tissue price 6% in FY29 and 11% in FY30, before a new reset looks likely (management points to 2029 at the earliest).
   - Caveat: the page does not say whether enough private data was reported for 0211U or whether it simply kept its old rate. Commercial contracts can still be renegotiated.
   - Effect: stopping the bear tissue price at $3,700 instead of $3,050 lifts the bear to $2.94 and the weighted value by $0.24. The larger effect is on the 25% odds given to this shock.
   - Fix: state the fact in "One very high price", check the CMS raw file, and reconsider 25%.

5. **The same fact weakens the blood upside in the base and bull. JUDGMENT. Too generous.**
   - $5,250 is meant to be the middle of what private payers already paid in early 2025. It is a catch-up for Medicare, not proof that private payers will now pay 44% more. Management does say contracts are "generally priced as a percentage" of the Medicare rate, so some will follow.
   - Medicare alone is worth about 16% on the average price (44% x 37%, and the 37% is for all tests, not blood). The base takes the price up 26% by FY28 and 33% by FY31. The bull takes it up 51% by FY31.
   - Effect: no rise at all costs $3.05 on the base and $1.37 weighted. Stopping at Medicare-only would cost roughly half of that.
   - It also makes "rate not final" less likely than the 25% suggests: the number comes from a formula. CMS said final rates were due in November. I could not find them either.

6. **"Blood tests grew 67%" and "tissue up 13%" are not company numbers and probably overstate blood. ERROR in how firmly it is stated.**
   - The model puts blood at 20.5% of Q3 cases. The Q3 call gave no split. It said the mix was "in line with the trends from the past two quarters". Those were 17.4% and 18.1% (9,200 of 52,800; 10,700 of 59,200). The "79/21" remark comes from the Q2 call and was a loose forecast.
   - At 18% to 18.5% blood is about 11,100 to 11,400 cases, up roughly 47% to 51%, in line with the "50%" management gave in Q2. Tissue is then about 50,200, up about 16%, a clear speed-up from 13%.
   - Effect on value is small: about +$0.25 base, +$0.11 weighted. The effect on the story is not: "Blood tests grew 67%" is used as one of three reasons the market may be right.
   - Fix: say "about 50% to 67%, the company no longer says", and use about 18.5%.

7. **The DCF prices year ten far below the model's own year-ten multiple. JUDGMENT. Too harsh.**
   - The base DCF values Caris in FY36 at 7.5x EBITDA before stock pay (Valuation, "Implied year-10 value"). The year-ten exit uses 13x for the same company on the same date. In the bull it is 9.3x against 16x. That is a large part of why the DCF ($10.90 base, $25.46 bull) sits below the exit ($12.64, $36.42).
   - Cause: a 10.5% rate kept for ever on a business that by then grows under 5% and looks like Quest, which trades at 15x.
   - Effect: using 13x and 16x at year ten would add very roughly $2 to the weighted value, enough to flip the signal. I would not go that far, because 13x also assumes today's multiples hold for ten years.
   - Fix: print both multiples side by side and say the DCF is the cautious half. The memo reports the two values but not this reason.

8. **Stock pay falls from 6.7% of sales to 4.9% by FY31 and 4.1% by FY36 with no reason given. JUDGMENT. Too generous.** The first nine months of 2026 were 7.5% ($56.6M on $755.2M) and FY25 was 8.6%. The reason cell only repeats the Q3 figure. Holding 6.7% costs $0.39 base, $0.81 bull and $0.40 weighted; the top falls to $15.12. Fix: slow the decline or justify it.

9. **The base margin has no precedent at this company or among its closest rivals. JUDGMENT. Too generous, but disclosed.** Clean EBITDA after stock pay was $21M on about $907M of clean sales. The base needs $274M by FY31 and a 16% operating margin by FY36. In the last year about 18% of new clean sales became EBITDA before stock pay (Q3 on Q3: $14M on $80M). The base assumes about 25% to FY31. Running costs 5% higher by FY30 take the base to $10.61 and the top to $14.98. The memo should show the 18% next to its 25%.

10. **The bull multiple is above the best comparison it cites. JUDGMENT. Slightly generous.** The bull pays 24.8x EBITDA after stock pay and 5.5x sales for 16% growth and a 22% margin. Veracyte, growing 18% with a 19% margin, gets 22.9x and 4.3x. About 19x to 20x before stock pay would match it. At 19x the weighted value falls $0.31 and the top to $15.23. The base multiple (14x, or 2.6x sales) I reach on my own: fair.

11. **The bear is not a sensible company. JUDGMENT. Slightly harsh.** From FY31 to FY36 it loses money at the operating line every year while still paying $46M to $51M a year in stock, and holds over $1.0B of cash while rolling a $393M loan at 11%. The DCF says the whole business is worth $73M, about 0.07x sales, when shrinking Myriad gets 0.8x. The project guide asks memos to say so when a bear DCF is near zero ($1.54 a share, of which $1.29 is net cash). This one does not. Valuing the bear on its exit alone gives $2.95, +$0.25 weighted. Repaying the loan would also lift the year-ten bear price a little.

12. **Two different returns are given for the same purchase. PRESENTATION.** The verdict table and text say 6% a year from today's price, without the big idea. The buy table says 5%, with it. Adding a good outcome should not lower a return. The first uses year-five prices, the second lets fair value grow at the discount rate. On the year-five price of $23.12, the price that returns 7% is about $16.46, not $15.58. The range top would then be set by the high-multiple value, $16.11, and the gap is 6%, not 10%. This is a shared-engine choice, so raise it there. In the memo, explain the difference.

13. **The "good outcome" for the next report is below company guidance. ERROR in calibration.** catalysts.md calls a December price above $4,050 without older payments a good outcome. The guide already implies about $4,077, so merely meeting it counts as good news. Fix: good above about $4,130, bad below about $4,000, and use the same figures in the memo.

14. **Rival tissue rate is wrong in the table. ERROR (small).** The product table sets $8,455 for tissue against "$5,000 for the next best paid rivals". In the dossier's CMS list the $5,000 codes are blood tests (0242U, 0326U). The next tissue rate is $4,500 (0473U), so the gap is 88%, not 69%. The bear reason cell uses the same $5,000. This makes the price look slightly less exposed than it is.

15. **Share count shortcut. JUDGMENT (small).** Stock units are treated as options with a $15.46 strike, so in the DCF they vanish whenever value is below that, including the base. Units vest at any price. The vested options (13.0M at $9.72) are also averaged with unvested ones. Splitting them and counting all units costs $0.34 base and $0.32 weighted at most. The true figure is lower, because future stock pay is already a cost.

## Checked and found right
- Q3 revenue $275.358M, operating income $19.316M, stock pay $18.498M, cash and securities $769.21M, loan $393.27M in the books, supplies $138.372M, 286.784504M shares, options 16.257M at $11.33: all match the SEC data file. Revenue, volume, free cash flow and guidance match the Q3 release. The $33.6M of prior-year adjustments matches the 10-K page. The "roughly $90 million" for Q4 2025 matches the call.
- Balance sheets balance in all three cases. Taxes, losses, debt repayment, working capital and signs follow through. Older payments do not feed the price or the growth rate. The bridge, price check, reverse DCF and base-rate counts recompute. The memo's bear story matches the bear sheet.
- Base sales match consensus ($1,259M against $1,254M for FY27). Without the $30M of older payments the base is $1,229M, 2% below.

## Not verified
- The text of the 10-Q (legal note, pledges, prior-period revenue). The page was too large for the reader and SEC refused a direct download. I relied on the SEC data file and the release.
- The final 2027 Medicare list, and the raw CMS data for 0211U and 0485U.
- The all-shock rebuild in item 3 uses my own cost response.

## My own numbers
Odds 30 / 50 / 20. Year-five multiples 14x base and 20x bull (before stock pay). Q4 price at the guide, 21% case growth in 2027, stock pay never below 6% of sales. Result: weighted $13.13, fair value $14.10, start buying $12.42 to $16.56. The price is about 4% above the top, not 10%. The direction agrees with the memo; the distance does not.

## Strongest argument against the verdict
Growth has sped up three quarters running, the CFO calls more of it in 2027 a fair assumption, and the test price has risen every quarter this year on the same accrual basis ($3,797, $3,862, $3,992, then about $4,077 guided). A base case that takes that at face value for a few years puts today's price inside the range. The memo may be asking the reader to wait for a 9% fall that its own error bars cannot justify.

**Would I sign it: yes if** the memo says plainly that the price is within a few per cent of the range and that a five-point change in the odds flips the signal (items 1 and 3); if the base case is moved to the Q4 guide or stops claiming that management delivers on time (item 2); and if the unchanged $8,455 Medicare rate and the uncertain blood split are stated (items 4 and 6). "Watch" survives my corrections, narrowly. "Too dear by 10%" does not.

Pages opened: Q3, Q2 and Q1 2026 call transcripts (stockanalysis.com/stocks/cai/transcripts/725315-q3-2026, 662771-q2-2026, 540575-q1-2026); Q3 release (sec.gov/Archives/edgar/data/2019410/000201941026000067/cai_ex99-1.htm); 10-K R39 (sec.gov/Archives/edgar/data/2019410/000201941026000016/R39.htm); discoveriesinhealthpolicy.com posts of September and December 2026; CMS fact sheet on preliminary 2027 lab rates (cms.gov/newsroom/fact-sheets/preliminary-calendar-year-cy-2027-medicare-clinical-laboratory-fee-schedule-payment-rates).
