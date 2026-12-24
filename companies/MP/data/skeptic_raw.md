# MP: skeptic review, 24 December 2026

Price $40.08 (23 December close). Memo verdict: AVOID, weighted value $11.36, buy below $8.52.

**Independent recompute (own Python from the Inputs tab, no engine code).** Base DCF $1.497 a share (workbook $1.497). Year-5 price $13.248 and 5-year IRR -19.79% (workbook $13.248, -19.79%). Base value $4.853. All tie.

**How effects were measured.** "Re-run" = inputs changed in a scratch copy of model.xlsx and recalculated in LibreOffice. "Hand" = my arithmetic on workbook cells. Everything else is labelled an estimate. Where a re-run changes FY36 profit I moved the terminal margin (Inputs row 26) by the same amount, because it is a typed input and does not follow the forecast.

**Bottom line.** Avoid survives every test. The base case and the $8.52 buy price do not: they are too low, and part of the reason is a misread company figure.

| Test | Base | Weighted |
|---|---|---|
| As modelled | $4.85 | $11.36 |
| Everything I think is too harsh, fixed together (re-run) | $14.25 | $17.19 |
| Everything I think is too generous, fixed together (re-run) | $1.58 | $8.91 |

"Too harsh" = company EBITDA minimum reached in 2031, notes converted (year-5 exit and bear only), $66M of grants, bull mine cost $6 lower. "Too generous" = no cost progress, base mine multiple 10x, bull mine multiple 13x.

## Objections, most serious first

1. **ERROR (too harsh, and used to dismiss the market). The "over $650M" figure is a minimum, not a full-output upside case.**
   - research.md (DoW package table) builds it as $410M of Materials plus $255M of 10X. The memo then says consensus 2030 EBITDA is "far above the company's own illustration of 'over $650M' at full output". The Guidance tab row 16 repeats this.
   - Slide 7 of the July 2025 deck stacks three pieces: floor price at $110, *minimum* 10X EBITDA, and Independence. NdPr price upside, magnetics upside and "other" are listed separately as potential upside. Source: d43796dex992.htm (read as text; the chart does not show which bar carries the label, so the CFO quote below is the firmer proof).
   - The CFO confirmed it on the Q2 2025 call: "that six fifty just assumes the minimum contracted EBITDA from the Department of Defense for the 10x facility", with "relatively conservative" Independence and nothing for recycling or further products. Source: fool.com transcript, 8 August 2025 (secondary).
   - So the base at full 10X output ($508M in FY33, Base!Z209) is about 22% below what management calls its minimum, at almost the same $108-109 a kilo. The memo never says so.
   - Effect (re-run): base EBITDA of about $650M in FY31 gives base value $14.20 and weighted $16.03.
   - Fix: correct research.md, the memo and the Guidance tab. Show a line from the company's $650M to my $443M. I would still haircut the company number, but openly.

2. **ERROR (missing evidence). Management did give a cost target, and no case in the model reaches it.**
   - research.md fact 5 says "management gives no number". At the Jefferies conference on 4 September 2025 an MP speaker said "the vast majority of the move from where we are in the 60s range to the 40s range is fixed cost absorption", in answer to a question about a "roughly $40 per kilo target". Source: investing.com transcript 93CH-2092236 (secondary; speaker not named).
   - He also cited a company slide on fixed and variable cost from the Q1 2025 call. The memo calls that split pure judgment. I did not get the slide.
   - The lowest unit cost is $54 in the base and $49 in the bull (row 123). Even the bull fails the company's plan.
   - Effect (re-run): base cost near $44 from 2030 gives base $8.12, weighted $12.99. Bull cost $6 lower adds $0.47 to weighted.
   - Fix: quote the target and put it in the bull.

3. **JUDGMENT (too generous, the other side of item 2). The 70% fixed-cost split fails a back-test.**
   - Materials cost of sales was $36.9M on 525 t in Q3 2025 and averaged $68.1M on 1,006 t in the first half of 2026. Volume rose 92%, cost rose 85%. That behaves like a cost base that is over 90% variable.
   - The model's Q4 2026 split ($47M fixed, $20 a kilo) would have implied about $103 a kilo at Q4 2025 volume. The actual figure was about $67.
   - Management said cost would fall as "the denominator is going to double". It nearly doubled, and cost did not move. This is the best argument for the memo's caution, and the memo does not make it.
   - Effect (re-run): cost stuck near $67 gives base $2.25, weighted $10.06.
   - Fix: show the back-test, and present base cost as a midpoint between $67 and $44.

4. **JUDGMENT (too harsh). The government preferred is treated as debt that is paid in full. It is not payable in a going concern.**
   - The 10-K says the accumulated value "is only payable by the Company in cash or other assets upon the occurrence of certain insolvency events, including a deemed liquidation event". A merger or reorganization can also trigger redemption. There is no maturity and no cash dividend. Source: 2025 10-K, Note 14.
   - The base case deducts $436M today, $621M in 2031 and $871M in 2036 (row 246), while also saying MP carries on as a going concern to 2036.
   - Effect (hand): counting it as 13.3M shares gives base DCF $3.64 and exit about $9.55, so base about $6.60 and weighted about $12.23. The true answer is in between, because the holder does rank first and can wait.
   - Full deduction is right in the bear, where the plants are sold.
   - Fix: use a midpoint in the base, and state the payment terms in the memo. "A claim that grows 7% a year" leaves out that nobody can collect it.

5. **JUDGMENT (too harsh, and understated). The notes are modelled as a 2030 repayment, but MP can force them out in ten weeks.**
   - The memo says it could not find the price test. It is in the March 2024 pricing release: 130% of the conversion price ($28.26) for 20 of 30 trading days, from 5 March 2027. The stock is 42% above that.
   - If MP believes anything like this memo, calling is the obvious move: it swaps $863M of debt for shares the memo values at $5.
   - The memo's $12.60 seems to leave out the bear case. Without the notes, bear break-up value is $3.75, not $1.33 (re-run), and the bear's trigger date disappears.
   - Effect: base about $7.36, bear $3.75, weighted about $13.20 (hand for the DCF, re-run for the rest).
   - Fix: give conversion an explicit probability. At 50% it adds about $0.90 to weighted value.

6. **JUDGMENT (too harsh). A buy price of $8.52 is below the worst price the market has offered.**
   - The lowest close in the five-year price file is $10.49, on 7 August 2024. NdPr realised about $50 a kilo that year. There was no floor, no 10X, no magnet sales and no Apple.
   - Cash and debt were then about equal ($937M each), so enterprise value was about $1.73B. $8.52 implies about $1.64B, for a company with $540M more plant and a contract floor.
   - The bear value of $1.33 is 87% below that trough.
   - Effect: none on model value. It is a sanity check on the base and bear.
   - Fix: keep the project rule but say the price is not a realistic entry point. Give a conditional trigger instead, for example "notes converted and mine cost under $55".

7. **ERROR (omission, too generous). The bull uses 16x and the memo does not say so.**
   - The memo describes the exit as "13x for the mine and first magnet plant, 8x for 10X". Those are base numbers. The bull uses 16x and 9x (Inputs rows 38-39), or 15.6x blended before stock comp. The "13" typed for the bull in `exit_eb5` is overwritten by the Floor tab.
   - That multiple sits on 2031 EBITDA of $996M with Chinese NdPr at $163. The bull's own cash flow model ends at 6.7x (row 341). Freeport trades at 8x. The memo explains this gap only for the base.
   - The written reason covers only the base.
   - Effect (re-run): 13x in the bull gives bull $31.14, weighted $10.54.
   - Fix: disclose it. I would use 13x: high multiples do not usually sit on high commodity prices.

8. **ERROR (omission). The gap with consensus profit is explained away with only the weakest number.**
   - The memo is right that $1,063M of 2030 EBITDA looks inflated. But the same file has 2030 net income of $365M on average (range $311M to $453M). The base has a $20M loss and the bull $431M.
   - Working back from that net income gives EBITDA of roughly $750M (estimate). That is still twice the base $373M.
   - For 2028, consensus net income is $212M, above even the bull's $144M.
   - Fix: compare net income for 2028 and 2030, and say consensus sits close to the bull.

9. **ERROR (a fact called undisclosed is public). 10X grants.**
   - Inputs row 171 says "the cash part is not disclosed". The Texas governor's page gives it: $12,880,500 from the Texas Enterprise Fund and $53,457,500 from the semiconductor fund, or $66.3M.
   - Effect (re-run): the grants add $0.28 to base and $0.19 to weighted. The full $200M or so would add $0.84 and $0.58, but part of it is tax relief spread over ten years.
   - Two source errors: the capex row cites the 10-K for "over 1.25bn". A text search of the 10-K PDF does not find that figure; it is in the February 2026 announcement. The $58.5M 48C credit, which spot_check.md could not find, is in the 10-K ($31.2M already recorded).
   - Fix: include the grants and correct the citations.

10. **JUDGMENT. "10X earns a little less than its cost of capital" is too firm.**
    - The -$1.16 a share rests on a 13% overrun, no incentives and at most $35M above the guarantee.
    - An MP speaker at Jefferies put full 10X EBITDA at "nearly 400" and MP's share more than $100M above the minimum. The base gives about a third of that, without telling the reader what management claims.
    - Effect (estimate): the company's $115M plus the grants takes net present value from -$274M to about zero.
    - Against that, the guarantee needs money from Congress every year, and the profit definition (Schedule 1.01) was not filed. "About breakeven, with wide error" is what the evidence supports.

11. **ERROR (small, too harsh). 2027 volume is below the bottom of guidance.**
    - The memo says guidance is "above 5,000". At the D.A. Davidson conference, which the model cites, the CFO said "between 5,000 and 6,000". He put current all-in cost "in the low 60s"; the $65-67 was the moderator's figure.
    - The base has 4,950 t, and $67 for Q4.
    - Effect (re-run): 5,500 t in 2027 and 6,000 t in 2028 give base $5.25, weighted $11.56.
    - Fix: state the range. A figure just below it is defensible after the 2026 miss.

12. **JUDGMENT. The base DCF is a thin remainder, and half the base value rests on it.**
    - Enterprise value is $375M: -$608M to FY36 plus $983M after. More than all of it comes from after year 10, and $1.3B of claims sit on top.
    - Discount rate 9% gives a base DCF of $3.11; 11% gives $0.27 (re-run).
    - The exit method gives $8.21, or 5.5 times as much. The memo explains the gap honestly, but the average of the two is not a measured value.
    - Fix: lead with a base range of about $2 to $14.

13. **JUDGMENT. The stated $9 to $15 range is too narrow at the top.**
    - Fixing the harsh points together gives about $17 (re-run). Moving 5 points from bear to bull gives $13.01 (Valuation row 46).
    - Fix: say $9 to $17. The verdict does not change.

14. **PRESENTATION. The Frontier section is missing.** MODEL_GUIDE.md now asks every model except ILMN and BWXT for a `frontier` entry and an "If the future arrives" section. MP has neither. The owner asked for frontier companies, and robotics demand is the main long-run argument on the Q3 call. The $57 tail case is not a substitute.

## What I checked and accept

- **Inputs that tie:** cash $1,337.9M, notes $862.8M face and $848.3M carried, preferred $435.6M, 178.27M shares, Q3 revenue $147.7M, $31.6M one-off sale excluded, nine-month capex $420.3M.
- **Price floor:** $110 on the China index, ten years, 30% upside share only after 10X reaches full output, internal magnet tonnes covered. All match the contract text. It does not mention VAT, so running both cases is right.
- **10X guarantee:** $140M, up 2% a year, prorated in the ramp, DoW takes the first $30M above and then half. Matches.
- **Funding risk:** both contracts say appropriated funds are "not presently available". The bear is fair on this.
- **Share count:** 236.2M today is right. No double count of notes in the year-5 price.

**What single change flips the verdict?** None that I tested. Even the bull case is worth less than the price. The only run above it is the memo's own tail case (Chinese prices at $225 and 10,000 t, about $57), which I did not re-run.

**Strongest argument against the verdict:** MP removes its notes in March, reaches its own $650M minimum, and keeps every dollar above $110 until 10X is full. That still supports only $17 to $18 of weighted value on these methods. The price needs the bull case, or a scarcity premium that a cash flow model does not capture.

**Would I sign it: yes if** (a) the $650M figure and the cost target are corrected and the base is bridged to them, (b) the preferred and note-call terms are stated and reflected, (c) the bull's 16x is disclosed, and (d) the $8.52 buy price is replaced or joined by a conditional trigger. I would sign AVOID today. I would not sign $4.85 as the base value.
