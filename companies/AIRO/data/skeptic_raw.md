# AIRO: skeptical review, 25 December 2026

I reran the whole model with `shared/strict/evaluator.py`, solving the share price path again each time. The published result comes back to the cent (0.37, 1.16, 14.41; weighted 2.79; range 2.83 to 3.77). Value figures are US$ a share. "Top" is the top of the start-buying range; the price is 3.46. My scripts are in the scratch folder `AIRO_review/`.

**View: I would not sign Start buying. I would sign Watch.** My ranges: start 2.40 to 3.20, buy more 1.80 to 2.40.

## Objections, most serious first

**1. JUDGMENT, too high. The 15% bull is not earned by a stated rule, and it decides the signal.**
- 78% of the weighted value is the bull. Start needs 13.5%.
- The rule written down was "keep 15% if the base rate lies between 10% and 20%". The rate came out at 20.1%, outside the rule, on a sample the memo itself says flatters.
- That rate measures sales growth only. The bull also needs a 25% EBITDA margin, a product not yet made, and no cash accident. No count of small drone makers with two big customers and 10 to 15 months of cash was made. In the Comps tab only Primoco of 14 names earns that margin.
- I use 12%, which is also judgment: 20% for growth, times a bit more than half for the margin. Rest to the base: weighted 2.39, top 3.29, Watch. At 10%: 2.13 and 2.98.
- Fix: write the rule and the list, losers in, before touching the odds.

**2. JUDGMENT, too high. The strict test contradicts the headline.**
- Strict top is 2.60, so the price is 33% above it: Avoid. The memo says "the truth is probably between the two". Halfway linked gives weighted 2.31 and a range of 2.39 to 3.19: Watch. By the memo's own words the signal is Watch.
- A buyer should read it so: Start holds only if European orders and US plus RQ-70 orders succeed together. If only Europe wins the shares are worth 3.86 to 6.34 (America at bear or base). If only America wins, 0.87 to 5.48.
- With objection 3 corrected, strict top is about 2.81 and halfway 3.41, still Watch (approximate: path not re-solved in full).

**3. ERROR, too low. The 20% claim is in head office cost already. The memo says this cannot be verified; the filings settle it.**
- Note 11 of the 10-Q (R21.htm) and Note 18 of the 10-K (R24.htm) give the expense, all in administration: $6.5M in 2025, $3.7M in nine months of 2026, $2.9M in Q2 2026, $2.0M in Q2 2025. These include the 2.5% in objection 4.
- In Q2 2025 the drone unit's whole administration cost was $1.748M (Q2 10-Q, R47.htm). A $2.0M charge cannot be inside it. Unallocated corporate cost follows the charge: without it, 4.1, 6.8 and 6.2 in the three quarters of 2026. This is my inference from the numbers; no filing names the segment in words.
- So 2025 and 2026 actuals count it once, in head office. The drone forecast is clean. The head office forecast is not: it starts from "about 24.5 a year", which holds the claim, and the claim is then taken off again. Without it the run rate is about $19.6M.
- Size: same percentage cuts from 19.6 give weighted 3.19 and top 4.24 (+0.40). If the relief stops in 2029 the gain is nearly nil. If the typed dollars are kept on purpose the gain is zero, but then "cuts of a third" is really a cut of about a fifth, and 2027 has no cut at all.
- Also wrong: the input note "17 a year before the claim in 2025" for drone overhead takes the claim off a cost that never held it. The memo's "+$3M to $5M a year, 2.96" puts the double count in the wrong place.

**4. ERROR, too high. A second claim is missing.**
- Director Svehag also gets 2.5% of Sky-Watch EBITDA: proxy 2026 ("annual variable compensation equal to 2.5%"), $0.9M paid in June 2026 for 2025. No end date was found. Dangroup also gets DKK 1.3M ($0.2M) under a June 2026 amendment.
- The total is 22.5% to 2029, then 2.5%. Size: -0.12, top 3.63. Objections 3 and 4 together: weighted 3.07, top 4.09.
- The research file and the memo do not mention it.

**5. JUDGMENT, too high. The path to the result.** First run: top 3.42, Watch. Each change undone alone, from the final model:

| Undone | Weighted | Top | Would it have been made if the first result had been Start? |
|---|---|---|---|
| 1 Bear costs cut | 2.75 | 3.73 | Probably. The old path was absurd |
| 2 Smaller base share sale | 2.80 | 3.78 | Yes. A check failed |
| 3 Big idea on 60M shares, was 85M | 2.79 | 3.63 | Doubtful. No check failed, and it is pure judgment |
| 4 Unvested units removed | 2.73 | 3.71 | Yes. A written rule |
| 5 Head office capped at what the group can pay | 2.72 | 3.70 | Doubtful. It extends change 1 to the base |
| All five | 2.60 | 3.42 | |

No single one decides the signal. Undo 1, 3 and 5 and the top is 3.47, one cent. Undo 1, 3, 4 and 5 and it is 3.41, Watch. Corrections of the opposite sign that were open and not made: objections 4, 6, 7 and 8. Objections 3 and 9 are upward ones also missed, so I do not see a one-way search, only a thin result.

**6. ERROR in the derivation, too high. Exit multiples.**
- The 13.5x starting point is after stock pay. The guide says to convert. Less two cuts of 15% it is 9.8x after stock pay. The model uses 9x and 11x before stock pay, which is 18x to 19x and 12.8x after it.
- The base survives another test: its own cash flows after 2031 are worth $108M, or 9.8x EBITDA before stock pay. The bull does not: $636M, or 7.1x, against the 11x ($990M) used.
- Size: 9.8x after stock pay in both cases gives weighted 2.39, top 3.22, Watch. Bull at 7.1x: 2.34 and 3.16. The deals at 11.6x and 12.8x support 11x only for a winner.

**7. JUDGMENT, too high. The 2% big idea turns Watch into Start, and overlaps the bull.**
- Without it the top is 3.36: Watch. It adds 0.42 to fair value. The 2% has no source: the workbook labels it judgment, the memo does not.
- It is the bull continued (same drone, same armies), yet its odds are taken from all three cases. The modeler's brief says they come out of the bull. Done that way fair value is 2.98 and the top 3.49, three cents above the price.

**8. JUDGMENT, too high. Bull shares are sold in 2027 at $8.08.**
- The memo says the first sales come within months, before anyone knows which case is true. The guide lets the next sale follow today's price. Capped at 3.46 the bull is 13.44: weighted 2.64, top 3.58.
- In the 2028 sale the bull buyer pays $24.09 a share, about 4.4x drone sales and 38x EBITDA, not the 2.2x shown. At 2.2x: -0.15, top 3.63.

**9. ERROR, too low. The exit multiple is applied to EBITDA after Danish tax.** The extra tax ($3.9M base, $3.3M bull in 2031) sits in operating cost, so 9x to 11x is lost on it. Peers' EBITDA is before tax. Size: up to +0.12, top 3.90. Less if the tax is then valued as a cash cost.

**10. JUDGMENT, too high. Cash inside the quarter.**
- Base cash at quarter ends in 2027 and 2028 is 16 to 28, while cash moves by 20 to 30 inside a quarter. A repeat of the first half of 2026 (cash -48.5 after drawing 5.5 on the overdraft) from 33 plus a 9 overdraft ends about 12 short before any share sale. The model tests year ends and a 10 floor, not this.
- The next sale is reachable: 15% of volume ($1.74M a day over 60 days, about $1.3M over the last 20) sells $20M in roughly 80 to 100 trading days. The plan was not effective on 24 December, and the May overdraft renewal matters. The cap on sales for small companies needs a price below about 3.04.
- $40M sold in base and bull at no more than today's price gives weighted 2.53, top 3.41, Watch. Selling more *raises* the base value (1.20), because the model sells at 2.70 shares it values at 1.16. Say so.

**11. JUDGMENT, too high. What the bull needs together.** Bull 14.41, with one group put back to its base inputs:

| Group back at base | Bull | Step when added in turn from base |
|---|---|---|
| European armies | 8.22 | +1.37 |
| United States, new orders | 8.55 | +2.45 |
| RQ-70 | 8.93 | +4.80 |
| RQ-35 price and cost | 10.39 | +3.34 |
| Gifts to Ukraine and peace odds | 11.02 | +0.02 |
| Multiples and long-run margin | 12.01 | +2.40 |
| Order book | 14.06 | +0.01 |

(The bull's higher costs take 1.14 off first. The early steps are squeezed by the zero floor.) The RQ-70 has no published price and no sales; I searched and found none. It carries 0.88 of the 2.79. US drone sales were $98,000 in 2025, and US orders carry 1.20.

**12. JUDGMENT, slightly too low. The bear.** "Only what past deliveries prove" is said of 55% of the foreign book, but the record shown is 69% to 82%, and no large cancellation was found. At 69%: +0.06. Falls of 90% from the peak are used for a 45% chance of losing 84% more, but AIRO has already fallen 89%. Odds of 40/45/15: +0.04. The record itself is generous, since it counts all group sales.

**13. JUDGMENT. Consensus.** For 2027 the model is nearer. $159M needs about 95% of the foreign book, 80% of the US part and $45M of new orders. That is the bull. But the model's average over its cases is $95M, below 2026, while management expects most of a $200M book within 12 months. I would centre on $105M to $125M. For 2026 the EBITDA consensus is stale (-7 against a guide of -15 to -19).

**14. PRESENTATION. Other units.** No value for training's plant ($6.8M on the books, R48.htm). Closing costs of $4M in the base are a guess. These about cancel: under 0.10 either way. Goodwill has no value effect, as stated. Shares, options and warrants tie to the 10-Q and are counted once. The peace test does not cut the existing book, much of it gifts to Ukraine, so "certain ceasefire" (2.32) is a little kind.

## Checked and found right
Sales, segment results, cash, debt, guide, the 25% US share of the book, the 20% claim and its five-year term, the overdraft (DKK 60M, undrawn), and the DZYNE and Edge Autonomy prices all match the pages I opened. The price fall and the drone margin path (61% to 54% base) are fair. The shared buying rules were applied as written, except the conversion of multiples and the source of the big idea's odds.

## Putting it together
Head office and both claims corrected, 9.8x and 11x after stock pay, exit on EBITDA before the extra tax, 2027 shares sold at no more than today's price, bull 12%, base 43%: 0.47, 1.41, 13.07. Weighted 2.39, fair 2.82, start 2.40 to 3.20: **Watch**. With the bull at 15% the same model gives 2.71 to 3.61: Start. So the call rests on odds nobody has sourced. That is the reason not to put money in at 3.46, and also the reason not to call it Avoid.

**Would I sign it: no at Start buying. Yes at Watch, start 2.40 to 3.20, buy more 1.80 to 2.40,** if objections 3 and 4 are corrected and the strict range is shown beside the headline. What would move me: the signed share of the book, or a 2027 guide above $125M, in the March report.

**Strongest argument against me:** correcting head office adds up to 0.40, and at 15% bull odds the corrected stock is still a Start.
