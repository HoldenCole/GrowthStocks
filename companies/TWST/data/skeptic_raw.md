# TWST: skeptic review, 24 December 2026

Price $124.91. Memo verdict: AVOID, weighted value $42.35, buy below $32.

**Independent recompute (own Python, not the engine).** Base DCF $30.20 a share (workbook $30.204). Year-5 price $77.83 and 5-year IRR -9.4% (workbook $77.829, -9.44%). Bear $3.98 / -32.5% and bull $80.91 / +10.0% also tie.

Effects marked "re-run" come from changing inputs in a scratch copy of model.xlsx and recalculating it in LibreOffice. Others are estimates.

## Objections, most serious first

1. **JUDGMENT (evidence left out). The AI account story contradicts what the CFO said.**
   - Inputs rows 50-57 and the memo treat five large accounts, 54% of FY26 AI sales, as "training-data orders in the millions" that need not repeat. The bear case is built on three of them stopping.
   - At the Evercore conference, a page the model itself cites, the CFO said recurring discovery work is now "where the majority of revenue from some of the larger accounts is coming from". He also said "no one of those three groups is a majority of the volume". On the Q4 call the CEO said "several cohorts of customers" are "returning in a similar pattern".
   - The memo quotes only the older half of that answer ("only a handful of customers, very lumpy").
   - Source: https://stockanalysis.com/stocks/twst/transcripts/798448-9th-annual-evercore-isi-healthconx-conference/ (secondary transcript, read through a summarising tool).
   - Effect: mainly on the odds. Moving 10 points from bear to base adds $3.1 to weighted value; moving them to bull adds $9.4.
   - Fix: quote both halves, relabel the large accounts, and defend 30% bear on other grounds (no contracts, no concentration figure) or cut it.

2. **ERROR (undisclosed setting that flatters the headline claim). "Sales must grow about 27% a year" is about 25% on the method described.**
   - The ReverseDCF formulas contain MIN(0.2, growth), which caps growth at 20% from year 11. The tab and memo say only that growth "fades". At 27% growth, the cap forces an instant drop.
   - My rebuild gives 26.9% with the cap and 25.0% without it.
   - The solve also gives no credit for the $1.05B of tax losses (about 0.1 to 0.3 points, my estimate).
   - Fix: say "25% to 27%" and disclose the cap. No effect on value per share.

3. **ERROR of omission. The base-rate argument rests on one company, and an obvious counterexample exists.**
   - The memo title, point 5 and the bull odds all lean on Illumina's 19% a year. The ReverseDCF tab admits it is the only comparison checked; the memo does not.
   - DexCom went from $402.0M (2015) to $4,662.0M (2025), or 27.8% a year for ten years, from a slightly smaller base. Its 2025 operating margin was 19.6%. Source: SEC XBRL company facts, CIK 1093557.
   - DexCom's margin is still below the 25% the price needs, so the point survives in weaker form.
   - Fix: add DexCom, run a proper base-rate count, and change the title.

4. **JUDGMENT (too harsh). FY27 sits barely above guidance when the record and management point higher.**
   - Base FY27 is $564.3M. The first FY26 guide was beaten by 7% and the FY25 guide by 1%. The same 7% on the FY27 midpoint is about $593M.
   - Base AI is $105M. The CEO called $100M "guaranteed" and repeated "triple-digit" order growth, with "no dynamic between orders and revenue". None of this is in the memo.
   - The base has growth falling from 28% in Q4 FY26 to 17% by Q4 FY27.
   - Effect (re-run): AI doubling to $118M in FY27, carried through, lifts base value from $39.27 to $43.17 and weighted to $44.30. All revenue 5% higher every year gives base $44.21 and weighted $44.81.
   - Fix: raise base FY27 to $575-590M, or explain why this guide is less cautious than the last one.

5. **JUDGMENT. The buy price of $32 is a multiple the market did not offer even before the AI surge.**
   - $31.76 implies about 3.6x trailing and 3.0x FY27 base sales. On 31 December 2025, at $31.72, the stock traded at about 4.3x trailing sales (basic shares), with growth at 17% and AI under $60M.
   - The Comps tab puts the peer median at 8.5x trailing sales, or $62 a share for Twist. The memo never states that figure.
   - Fix: report the $62, and give a buy range of $32 to $42. The upper end is 25% below the $56 in objection 6.

6. **JUDGMENT. Exit multiples are low against sales, although profit supports them.**
   - The base exit is 4.95x FY31 sales for a business growing 14%. The bull exit is 8.45x at about 20% growth, which is today's peer median and well below GenScript's 12.6x.
   - Effect (re-run): base at 8.5x, bull at 12.6x and bear at 3.0x sales give $10 / $54 / $129, weighted $56. The weighted year-5 price is then $128, so the expected return is still about zero.
   - Fix: show this table. It is the best proof that the verdict does not depend on stingy multiples.

7. **JUDGMENT. The discount rate is generous and its defence is thin.**
   - Inputs row 19 admits that a beta of 2.3 implies over 15%, then uses 10.5%.
   - Effect: 12% gives weighted $37.25 (re-run); 15% gives about $30; 9.5% gives about $47.
   - Fix: put the 9.5% to 12% range in the memo in dollars per share.

8. **JUDGMENT. Stock pay assumes a sharp cut in grants with no evidence.**
   - FY26 grants were 1.712M stock units at $35.91 and 0.961M performance units at $27.58: 2.67M shares, worth about $88M (10-K R84). The same number at today's price is $334M.
   - The base has stock pay at only $80M in FY27 and 6.2% of sales by FY36. The memo states the assumption but not its size or its effect.
   - Effect (re-run): three points more of sales every year takes weighted value to $40.69.
   - Fix: give the sensitivity and name the February 2027 proxy as the test.

9. **ERROR (small double count). Unvested awards are charged twice.**
   - The Shares tab counts all 4.36M unvested units. The $108.9M of cost not yet recognised on them ($80.3M + $28.6M, 10-K R82) is then charged again inside FY27-FY29 stock pay, both as DCF cash cost and as new shares.
   - Effect: roughly +$1 on base value (estimate). The memo is slightly too harsh here.
   - Fix: count vested shares only, or take the $108.9M out of forecast stock pay.

10. **JUDGMENT (too generous). Selling cost must do something Twist has never done.**
    - Fixed cash SG&A grows 5% in FY27 and about 4% a year after, against 24% growth in total cash SG&A in FY26. Total cash SG&A falls from 52% to 33% of sales by FY31.
    - The memo flags this for FY27 but not for the full path, which carries most of the FY31 EBITDA of $210M.
    - Guidance for positive FY27 adjusted EBITDA does support the first year.
    - Fix: add a sensitivity with fixed SG&A growing 8% a year.

11. **JUDGMENT. The bear is severe on price but not on operations.**
    - The bear uses 2.0x FY31 sales. The cheapest peer in the Comps tab, Bruker, trades at 3.0x with 2% growth. The memo's own post-mortem says "two or three".
    - Effect (re-run): 3.0x lifts bear value from $7.94 to $10.03 and weighted to $42.97.
    - Small, but a value below net cash (about $8.65 a share) invites attack. Use 2.5x or defend 2.0x.

12. **PRESENTATION. "The closest rival is growing faster" uses mismatched periods.**
    - The table sets GenScript's January-June 2026 growth (28.8%) against Twist's fiscal year (22.0%). Twist grew about 21% in the same six months, but 28% in the latest quarter.
    - Fix: show all three. The margin gap is the stronger point; I confirmed it in the HKEX filing (adjusted operating profit 94.0 on revenue of 319.0).

13. **ERROR (memo against model).**
    - The memo says "4.7M unvested awards are already in my count". The model counts 4.36M (1.997 + 2.366), after removing 0.366M assumed issued.
    - The memo gives Natera at 15.3x sales; the Comps tab has 15.44x.
    - Fix both numbers.

14. **PRESENTATION. Facts in research.md that belong in the memo are missing.**
    - Short interest is 17% of float. That cuts both ways and matters for a stock moving 8% a day.
    - Inventory rose 64% to $46.4M against 28% sales growth in Q4.
    - Related-party sales fell from $12.2M to $6.4M.

15. **PRESENTATION. Precision is overstated.**
    - 96% of base DCF value sits after year 10, and the two methods differ by 60% ($30 against $48), yet the memo gives "$32" and "$12.88" as if exact.
    - Fix: lead with a range of about $37 to $58 (see below) and round.

## Does anything flip the verdict?

No single change I tested does. Stacking favourable ones (5% more base revenue every year, 9.5% discount rate, bear at 3x sales, odds of 25/45/30) gives weighted value of $58.53, 53% below the price (re-run). The verdict flips only if AI demand is far larger than even the bull case, as the memo says.

**Strongest argument against AVOID:** management says demand exceeds capacity, big accounts have moved to repeat work, growth has sped up for four quarters, and the capacity is funded. If the bull case gets GenScript's present sales multiple, the stock returns about 19% a year. The memo underplays the first two points.

## Inputs traced

| Input | Model | Source | Match |
|---|---|---|---|
| Price, 23 Dec 2026 | 124.91 | px_TWST.json | Yes |
| Shares, 11 Nov 2026 | 68.179M | XBRL 68,178,692 | Yes |
| Cash and securities | 585.523 | XBRL 537.608 + 47.915 | Yes, includes 3.6 restricted |
| FY26 revenue | 459.433 | XBRL | Yes |
| Q4 FY26 revenue / gross margin | 126.644 / 53.1% | Q4 release (opened): 126.6 / 53.1% | Yes |
| Q4 stock pay / adjusted EBITDA | 19.471 / 2.155 | Q4 release: 19.471 / 2.2 | Yes |
| Operating loss, capex, operating cash flow | -139.455, 47.583, -41.431 | XBRL | Yes |
| FY27 and Q1 guidance | 550-560, 130-132, AI 100, margin 52.5-53%, capex 75 | Q4 release | Yes |
| Contracted work | 21.6 | XBRL | Yes |
| Unvested units | 2.363M / 2.366M | 10-K R84 (opened) | Yes, before the 0.366M cut |
| AI revenue FY25 / FY26 | 21.5 / 59.1 | Q4 call transcript (opened) | Yes, secondary source |
| GenScript life science, first half 2026 | 318.979 / 184.514 | HKEX PDF (opened) | Yes |

**Not checked:** debt and segment splits were not traced to a filing page. The $150M / over $1.0B capacity claim was confirmed on the Q4 call, not in the 10-K, because the 10-K page came back truncated. Transcript quotes came through a summarising tool; re-read them before printing.

## Would I sign it

**Yes, if** objections 1, 2, 3 and 13 are fixed and the memo shows the peer-multiple case (6) and the FY27 upside case (4). I agree with AVOID at $124.91. I would not sign the $32 buy price as a single number, or the title.
