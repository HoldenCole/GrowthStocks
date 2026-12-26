# QuantumScape (QS): rough sum

26 December 2026. Price $2.58 (close of 24 December). Money in millions unless it says per share. Every input is in [rough_sum.py](processed/rough_sum.py), the yearly path in [rough_sum.csv](processed/rough_sum.csv). Facts and links are in [research.md](research.md).

## Answer

- **Start-buying range: $0.94 to $1.57. Fair value $1.19. Buy more: $0.70 to $1.17.** The price is 64% above the top.
- **The word would be Avoid.** Watch needs a price within about 25% of the top ($1.96), or one dated event that lifts the range to the price. The February report lifts the top only to about $2.08.
- **One event would do it, but it has no date:** a signed PowerCo license. If the company gives a date for it within three years, the word becomes Watch.
- **Do not build the full model now.** The key inputs (royalty, yield, cost, PowerCo's new terms) are not public. Detail would add guesses.
- **Place on the list of 100: no, over a middling frontier name with sales.** Keep it on a reserve list and look again after the February report.
- **This is a harsh sum, and I tested that.** Softer bad cases, set by what past companies did, give a fair value of $1.39 to $1.54 and a top of $1.82 to $2.02. The price is still above.

## The cases

One thing links them: whether a car maker signs a license, and when its plant runs.

| | A1. Fades | A2. Small niche | B. One license works | C. Several licenses |
|---|---|---|---|---|
| **Odds** | **40%** | **28%** | **21%** | **11%** |
| License and $130 advance | Never | Half, in 2030 | 2029 | 2028 |
| Licensed GWh, 2031 | 0 | 0.3 | 1 | 8 |
| Licensed GWh, 2036 | | | 45 | 165 |
| Royalty per kWh | | $5 | $6 | $8 |
| Own cells, GWh, last year shown | 0 | 0.08 | 0.80 | 2.0 |
| Total sales 2031 | | 58 | 103 | 255 |
| Total sales 2036 | | | 534 | 1,930 |
| Shares sold to 2031 | 0 | 187 | 295 | 813 |
| Shares, last year of case | 753M | 1,013M | 1,765M | 852M |
| Share worth, last year of case | $0.44 (2029) | $0.58 (2031) | $1.63 (2036) | $21.20 (2036) |
| **Worth today at 13% a year** | **$0.30** | **$0.32** | **$0.48** | **$6.24** |

As three cases: bad is A1 and A2 (68%), middle is B (21%), good is C (11%). Sales here include development billings, which the company books to equity.

**Weighted sales: 66 in 2031 and 324 in 2036.** 2031 is too early to judge a license that starts about 2030. So B and C are valued on 2036 sales and brought back ten years.

**Why these odds.** They are my judgment, set between two counts.
- Of 12 power and battery companies listed before sales (list from companies/HYLN), nine did badly on sales, one was middling and two did well: 75%, 8% and 17%. None made money for holders.
- Of 384 loss-making companies of this size, 22% at least doubled in five years and 3% rose five-fold or more. My good case is 4.5 times by the end of 2031, so 11% is not mean.
- PowerCo's paused payments keep the middle and good cases at 32% together.

**The big idea, 1.5% odds.** The ceramic separator becomes a standard part of premium cells.

## Inputs and reasons

The numbers were set in the program before the first run. Some were changed later: see "What I changed". The reasons below were written up after the runs.

| Input | Value | Reason |
|---|---|---|
| Opening cash | 750.8 | 819.8 less a quarter of cash use (57) and plant (12). PowerCo pays nothing |
| Opening shares | 666.3M | All classes, stock units, net options, late awards |
| Discount rate | 13% | Treasury 5% plus 8. No sales, as for HYLN |
| Royalty | $5 to $8 | Between $3.25 (the advance over 40 GWh) and about $7 (CATL and Ford, estimate). Good case a little above |
| Price of own cells | $400, falling to $280 | AMPX data: floor $350, small specialty cells |
| Margin on own cells | below 0 at first, then 10% to 25% | AMPX earns about 27%. Small lines earn less |
| Running cost before stock pay | 250 to 265 in 2027 | 2026 target of 250 to 275 |
| Plant spending 2028 | 80 to 90 in A2, B and C | 100 MWh line, tools under $100M |
| Stock pay 2027 | 50 to 60 | 16.3 in the last quarter |
| Lowest cash held | 200; 400 in the good case | About a year of cost |
| New shares | Sold on the path to each case's 2031 price, less 10% | Project rule |
| Industry ratio | 0.50, used at 0.79 | Eleven battery makers, reused from AMPX |

## Each step

1. **A1.** The company cuts back from 2027 and is sold or closed at the end of 2029. Patents and tools bring 120. Cash 288, less 60 of closing cost and part of the lease. Over 753M shares: $0.44, or $0.30 today.
2. **A2.** The small line runs, but no car plant follows. Costs fall to 90 by 2031. A buyer pays 400, plus 200 of cash. Over 1,013M shares: $0.58, or $0.32 today.
3. **B, sales in 2036.** 45 GWh × $6 = 270 of royalties. 0.80 GWh × $280 = 224 of own cells. 40 of development. Total 534.
4. **B, value.** The formula gives 4.68 times sales, or 2,502. Plus 377 of cash = 2,879. Over 1,765M shares: $1.63 in 2036. Divided by 1.13 ten times: $0.48.
5. **Why B is so low.** It must sell 641 of shares over seven years at about $1. The technology works and holders still lose. The price moved from $2.58 toward $0.89 in 2031 on this path.
6. **C, sales in 2036.** 165 GWh × $8 = 1,320, plus 560 and 50 = 1,930.
7. **C, value.** 7.93 times sales is 15,303. Plus 2,755 of cash = 18,058. Over 852M shares: $21.20. Today: $6.24.
8. **Weights.** 0.40 × 0.30 + 0.28 × 0.32 + 0.21 × 0.48 + 0.11 × 6.24 = $1.00.
9. **Big idea in 2036.** 400 GWh × $8 = 3,200, plus 1,000 of other sales. A 55% margin and 18 times profit, plus 1,000 cash, over 900M shares: about $47, or $13.94 today.
10. **Fair value.** 0.985 × 1.00 + 0.015 × 13.94 = **$1.19**.
11. **Range.** Year-end values at 0.75 times: $0.94. At 1.5 times: $1.71. The 7% a year test is lower, at **$1.57**, so it sets the top.

**Holders' ownership.** Middle case shares rise 2.6 times in ten years. The charter allows 1,000M Class A shares, so B needs a vote of holders.

## After news

| | Bottom | Fair value | Top |
|---|---|---|---|
| Today | $0.94 | $1.19 | $1.57 |
| **Good February report, in that day's money** | **$1.23** | **$1.58** | **$2.08** |
| **Weak February report** | **$0.71** | **$0.89** | **$1.17** |
| 2027 goals met, money of end 2027 | $1.95 | $2.50 | $3.29 |
| 2027 goals missed | $0.76 | $0.95 | $1.25 |
| License signed, today's money | $2.15 | $2.78 | $3.65 |
| License signed, money of end 2028 | $2.74 | $3.55 | $4.66 |

- **Good February:** new PowerCo scope with payments, and the line paid mostly by others. Odds move to 28%, 27%, 29% and 16%, big idea 2%.
- **Weak February:** no scope, or the line comes from own cash. Odds move to 50%, 28%, 15% and 7%, big idea 1%.
- **2027 goals met:** road tests with a named car maker, larger cell delivered, line on time. Odds 15%, 25%, 35% and 25%, big idea 3%. This is a full year of work, so it does not count for Watch.
- **License signed:** odds 2%, 4%, 62% and 32%, big idea 4%.
- All odds after news are judgment. These are values, not price forecasts.

## Tests

| Change | Bottom | Fair value | Top |
|---|---|---|---|
| Royalty, or licensed GWh, 50% higher | $1.42 | $1.80 | $2.37 |
| Royalty, or licensed GWh, a third lower | $0.69 | $0.85 | $1.11 |
| Costs 15% lower | $1.07 | $1.34 | $1.76 |
| Costs 15% higher | $0.83 | $1.06 | $1.40 |
| Own cells three times as many | $1.17 | $1.49 | $1.95 |
| No $130 advance | $0.93 | $1.18 | $1.55 |
| Stock pay 50% higher | $0.86 | $1.10 | $1.45 |
| 10% rate | $1.23 | $1.56 | $1.79 |
| 15% rate | $0.79 | $1.00 | $1.44 |
| No industry ratio | $1.11 | $1.43 | $1.88 |
| Good case 20%, taken from the bad | $1.32 | $1.72 | $2.26 |
| Good case 5% | $0.68 | $0.84 | $1.10 |
| No big idea | $0.74 | $1.00 | $1.31 |
| Big idea 5% | $1.40 | $1.64 | $2.14 |
| Bad cases set by 11 battery stocks, 2022 to 2026 | | $1.39 | $1.82 |
| Bad cases set by the worst 70% of loss-making companies | | $1.54 | $2.02 |

**No single test here brings the top to the price.** The nearest is royalties 50% higher, at $2.37.

## What the price needs

- **35% odds of the good case** for fair value to equal $2.58, against my 11%. For the top of the range to reach the price: 24%.
- Or 12% odds of the big idea, against my 1.5%.
- **Ten times today's price is $25.80.** By the end of 2036 that takes about 198 GWh of licensed output at $8 and 2,200 of sales. That is over a quarter of all solid cells forecast for 2035, and more than twice the batteries in all electric cars that BMW, Audi, Mercedes and Porsche sold in 2025.
- The older quick range was $1.97 to $2.31. It came before this work, and I did not trace each difference.

## What I changed after the first run

The first run gave a fair value of $1.14 and a range of $0.90 to $1.50 ([first run](processed/rough_sum_first_run.txt)). I had seen that result when I made these changes. They are changes of input, not only fixes of logic.

1. **Costs in A2 from 2028, and stock pay there.** The small-niche case came out below the failing case ($0.21 against $0.30), which makes no sense. A company with no car license would cut. A2 went to $0.32.
2. **Costs in B from 2028.** Cut by 10 to 45 a year for the same reason. B went from $0.31 to $0.48.
3. **Lowest cash in C raised from 200 to 400.** A growing company holds more. C went from $6.40 to $6.24.
4. **Odds after weak news made less harsh.** Weak February was 55%, 28%, 13%, 4%. Goals missed was 65%, 25%, 8%, 2%. The first set fell further than good news rose. No effect on today's range.
5. **License-signed row added.**

Today's odds, royalties, GWh, prices and the rate were not changed. The two tests with softer bad cases were added last. The [second run](processed/rough_sum_second_run.txt) is the final one; those two rows were worked out from it separately.

## When to act

1. **February report, about 10 February 2027.** Look for PowerCo's new scope, who pays for the 100 MWh line, and 2027 cash use. Update the odds, not the whole sum.
2. **A dated or signed license.** Then build the full model: the range would reach today's price.
3. **Price:** about $1.60 or lower with no worse news.
4. **Drop it** if PowerCo's talks end with nothing, or if the company sells a large block of shares below $3 to fund the line itself.
