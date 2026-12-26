# Skeptic review of BWXT and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base cash flow value and five-year return independently and matched the workbook, then raised 15 objections. I checked each one. Weighted value moved from $110.72 to $112.43 and the buy price from $83.04 to $84.32. The total barely moves because the fixes offset each other. The verdict stays Watch.

| | Before | After |
|---|---|---|
| Value: bear / base / bull | $28.80 / $112.43 / $208.41 | $34.19 / $113.36 / $207.67 |
| Base cash flow value / exit value | $87.54 / $137.33 | $100.17 / $126.55 |
| Five-year return: bear / base / bull / weighted | -16.2% / 9.0% / 21.9% / 7.7% | -15.5% / 6.8% / 18.7% / 6.1% |
| Discount rate | 9.0% | 8.5% |
| Year-5 exit multiple, before stock comp: bear / base / bull | 9.5x / 16x / 20x | 9.9x / 14.4x / 17.4x |
| Year-10 exit multiple | 9x / 14x / 16.5x | 9.1x / 12.3x / 14.6x |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | Exit multiple applied to EBITDA before stock comp, while peers are quoted after it | Right | Multiples are now set after stock comp and converted. Base is 15.2x after, 14.4x before |
| 2 | "Needs 12% growth a year" is the harshest reading | Right | Memo now leads with the return a buyer earns if the base case happens (6% to 7% a year), then a range of about 10% to 11% growth. New PriceTest tab shows each method |
| 3 | Joint venture profit valued at 16x | Right | 9.5x in the base exit, 8x bear, 10x bull, and a separate line in SumOfParts. Anchor: Amentum at 9.4x |
| 4 | Discount rate too high for the evidence given | Right | 8.5%, now with a stated beta. I measured beta from the price files: 0.78 over five years, 1.06 over three. I use 0.85 with a 4.62% equity premium. Memo shows 8% and 9% too |
| 5 | $83 buy price not credible for a mature company | Partly right | Rule kept: it is the same for every company. Memo now says it implies about 18% a year, and that 15% a year needs about $94. I do not adopt $95 to $105 |
| 6 | 0% convertible deducted at face value | Right | Now $998M in the cash flow bridge (6%, 3.9 years). The exit price still repays $1,250M. Adds about $2.80 to every cash flow value |
| 7 | Bear value too low | Half right | Terminal margin raised from 9.5% to 10.5% to match the bear's own final year. Exit multiple of 11x to 12x rejected: see below |
| 8 | Memo does not say what meeting the plan is worth | Right, but the figure is too high | Added. $134 to $150, not $155 to $163: see below |
| 9 | Weighted returns leave out dividends | Right | Fixed in the engine. Weighted five-year return on the old inputs went from 7.7% to 8.3% |
| 10 | Strongest facts for a miss were missing | Right | Added all four: guidance cuts, Kinectrics help in 2025, purchases inside the 2030 target, the Competition Bureau probe. Confirmed at source: February and August calls, Investor Day transcript, Bureau release of 19 November 2025. I also say that two other segment guides were raised at the same time |
| 11 | Medical cash can be narrowed | Right | $600M kept. Memo cites the Fitch summary and says "supported, not confirmed". The possible extra $50M still has no value in the model (at most about $0.50 a share) |
| 12 | Peer comparison on an unlike basis; two medical EBITDA figures | Right | Comps now use reported EBITDA for BWXT: 24.8x against 22.2x before. Medical EBITDA is 25 everywhere |
| 13 | 16x exit rich for a capital-heavy business | Right | Settled with item 4. 14.4x equals 18.6x operating profit, in line with General Dynamics and Lockheed. The gap between the two methods falls from $50 to $26 |
| 14 | Naval driver is one number split by an assumption, and at the low end | Fair | Memo states the 4% to 6% guide and my 4.2%. Input kept: see below. My own run gives +$4.70 for one point a year, not +$7 |
| 15 | "I agree with guidance" for 2027 is loose | Right | Memo says EBITDA is just below the middle and earnings just above the top, because of the later buyback |

## Where I kept my view

- **Bear exit multiple (7).** At 9.9x the bear price in 2031 is $55, which is already 23 times bear earnings, because interest on the refinanced notes takes a large bite. A company with flat orders and a stopped plant would not earn a higher multiple. Moving to 12x would add $2.70 to the bear and $0.70 to the weighted value.
- **Plan value (8).** The reviewer read a value between my base and bull cases. That also brings in part of the bull's growth after 2030, its margin and its higher multiple. I ran the plan through the full model instead. Plan met, then base growth and multiples: $134. Plan met, then growth and multiples between base and bull: $150. So today's price already pays for the plan.
- **Naval growth (14).** Yards deliver about 1.2 Virginia submarines a year against two bought. I see no reason to pay for the middle of the range until that changes.
- **Buy price (5).** One rule for every company keeps the list comparable. The memo gives the softer figure beside it.

**Strongest argument against my verdict, which I accept as unresolved:** management has met its guidance for two years, and the customer cannot go elsewhere. If the 2030 plan is met and growth carries on, a buyer at today's price earns about 10% to 12% a year. That is a decent result for a business this safe.

## 26 December 2026: sale multiples by one rule

The project now sets every company's sale multiples with one formula, fitted on past prices, times an industry ratio (`shared/MODEL_GUIDE.md`). The inputs were written in `data/processed/multiple_inputs.json` before the run. The tables above keep the older numbers.

| | Before (price $141.30) | After (price $141.05) |
|---|---|---|
| Sale in 2031, times sales: bear / base / bull | 1.49 / 3.00 / 3.99 (9.9, 14.4 and 17.4 times EBITDA) | 1.61 / 2.77 / 3.31 |
| Value: bear / base / bull | $34 / $113 / $208 | $36 / $109 / $190 |
| Weighted value | $112.43 | $106.65 |
| Start buying | $97 to $131 | $89 to $119 |
| Buy more | $73 to $97 | $70 to $89 |
| Word | Watch | Watch |
| Stricter test (`strict_test.py`) | not run | $88 to $118, Watch |

- **Industry ratio.** Ten defense and nuclear peers sell at 1.16 times their own formula value, which lifts all multiples 5%. Without it the top would be $113: still Watch.
- **Shares.** No change. The model has the count at 0.98 to 1.01 times today's in 2031. Its own record is 0.99 times over five years (92.2M to 91.6M, cover pages).
- **Bear.** Its price in five years is 43% of today's, against 64% for past earners at these odds. Harsher than the record. Bear revenue still grows. The harm comes from a 9.5% margin and from a start at 30 times earnings. I leave it.
- **Plan met.** Run again: $129 (was $134), or $140 with stronger growth after 2030 (was $150).
- **Test with my own peers' multiples:** weighted $112.47, range $97 to $131. Watch.

**Is the rule fair here?** Yes, I think. The base equals 17 times operating profit, a little under the big defense builders. One point against it: the margin includes joint venture profit, which has no sales behind it and is re-bid. Without that the multiples would be 4% lower and the top $114.
