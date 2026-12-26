# ClearPoint Neuro (CLPT): rough sum

26 December 2026. Price $7.01 (close of 24 December). Money in millions unless it says per share. Every input is in [rough_sum.py](processed/rough_sum.py); the yearly path is in [rough_sum.csv](processed/rough_sum.csv). Facts and links are in [research.md](research.md).

## Answer

- **Start-buying range: $3.25 to $5.76. Fair value $4.58. Buy more: $2.44 to $4.32.** The price is above it.
- **The word would be Watch.** The price is 22% above the top (the guide allows about 25%), and one dated decision can move the range up to the price: the FDA date of **1 May 2027** for uniQure's Huntington drug.
- **Do not build a full model now. Wait for 1 May 2027.** Fair value is about $6.89 after an approval and $0.97 after a refusal. No model work today narrows that gap.
- **The quick sum said $5.13 to $8.19.** Mine is lower because growth without purchases is about 5%, not 33%, and because I use a 12% rate and lower odds for the good case. With the quick sum's odds and 10% rate, my cash flows give $4.24 to $6.81, still under the price.

## The three cases

All three share one history: 2026 sales of 48.8 (company forecast 48 to 50), cash of 46.2 at 30 September, about 5.5 used in the fourth quarter.

| | Bad | Middle | Good |
|---|---|---|---|
| Odds (my judgment) | 40% | 42% | 18% |
| Huntington drug | Refused, or approved with almost no use | Approved, slow start: 600 patients in 2031 | Approved, 1,500 patients in 2031 |
| Other new brain therapies in 2031 | None | None | 1,500 patients |
| Growth of today's business | 7% to 8% a year | 12%, easing to 10% | 15% to 16%, easing to 14% |
| Sales 2027 | 52.7 | 55.3 | 57.1 |
| Sales 2031 | 69.7 | 95.0 | 151.5 |
| Gross margin 2031 | 60% | 63% | 67% |
| Operating margin 2031, after stock pay | -14% | -9% | 9% |
| Cash raised by selling shares to fund losses | 34 | 33 | 15 |
| Shares 2031 (33.9 full today) | 54.6 | 44.6 | 40.6 |
| Company value / sales, 2031 | 1.39 | 3.30 | 6.50 |
| Share price 2031 | $1.07 | $6.16 | $24.88 |
| Against today | 0.15 times | 0.88 times | 3.55 times |
| **Worth today at 12% a year** | **$0.61** | **$3.50** | **$14.12** |

**Why these odds.** The cases are linked by one event. I put approval at 60%. All drugs filed from 1988 to 2023 were approved 91% of the time, and rare-disease gene therapies 12 times out of 12. I go far lower because the FDA has changed its mind twice, plans outside advisers, and the four-year result missed its statistical mark. After an approval I give 5 points of the 60 to the bad case, 37 to the middle and 18 to the good. After a refusal I give 35 of the 40 to the bad case and 5 to the middle.

## Each step

1. **Sales of today's business.** 48.8 grown at each case's rates. Middle: 12%, 12%, 11%, 11%, 10%. Management spoke of the mid-teens for 2027. The record without purchases is 14% in 2025 and 5% in the first nine months of 2026.
2. **Fees from new therapies.** Huntington patients × $20,000, the middle of the $15,000 to $25,000 per case management gave for uniQure. Other therapies × $15,000. Middle, 2031: 600 × $20,000 = 12.0. Good, 2031: 1,500 × $20,000 + 1,500 × $15,000 = 52.5.
3. **Cash flow.** Gross profit, less spending without stock pay, equipment, working capital at 15% of added sales, 4.3 of interest and 0.26 of the lender's share of sales, plus 3% on cash.
4. **New shares.** When cash falls under 15, the case sells shares on an even path from $7.01 to its own 2031 price, less 10%. Stock pay adds shares at the path price. The share count grows at least 1.5, 1.3 and 1.2 times.
5. **Multiple.** `fair_multiple.py` with each case's own growth and margins. The 36 device peers sell at 0.61 times the formula, which counts as 0.85 times. The bad case takes half of the middle figure, as the guide asks for small loss-makers.
6. **Debt.** The notes grow to about 53 by 2031. I add 0.7 to lift the lender to its promised 9.5% return and deduct 53.9.
7. **Per share.** Middle: 3.30 × 95.0 = 314. Plus 15 of cash, less 53.9, is 275. Over 44.6 shares, $6.16. Over 1.12 to the fifth power, $3.50.
8. **Weights.** 0.40 × 0.61 + 0.42 × 3.50 + 0.18 × 14.12 = $4.25.
9. **The big idea, 3% odds.** Management's own goal: 200 from today's lines and 300 from 20,000 cell and gene cases a year. I put it in 2036 with a 25% margin, 5.89 times sales and 62 million shares: $47.50 a share, or $15.29 today. 0.97 × 4.25 + 0.03 × 15.29 = **$4.58**.
10. **Range.** Bottom: multiples × 0.75, $3.25. Top: multiples × 1.5 give $7.30, but the 7% a year test gives $5.76, so the top is **$5.76**.

**Even management's full goal is not ten times.** $47.50 in 2036 is 6.8 times today's price.

## What the next dated events would do

| Event | Bottom | Fair value | Top |
|---|---|---|---|
| Today | $3.25 | $4.58 | $5.76 |
| 1 May 2027: approved | $4.95 | $6.89 | $8.65 |
| The same in money of that day | $5.15 | $7.16 | $9.00 |
| 1 May 2027: refused | $0.58 | $0.97 | $1.22 |
| The same in money of that day | $0.61 | $1.01 | $1.26 |
| January forecast: 2027 growth 5 points higher | $3.51 | $4.91 | $6.17 |
| January forecast: 2027 growth 7 points lower | $2.92 | $4.14 | $5.20 |

- After an approval I raise the big idea to 5%. After a refusal I set it to zero. So the two results do not average exactly to today's value.
- These are my values, not price forecasts. After an approval the share would probably jump, perhaps past $9.00. **Waiting has a cost, and the gain may be gone on the day.**
- At 40% odds of approval, fair value is $3.33. At 80%, $5.70. **Even a certain approval gives $6.89, just under the price.** Only the upper part of the range passes it.
- The January forecast alone cannot move the range up to the price.

## Tests

| Change | Bottom | Fair value | Top |
|---|---|---|---|
| Fee of $25,000 per Huntington case | $3.55 | $4.97 | $6.25 |
| Fee of $40,000 | $4.49 | $6.16 | $7.74 |
| Cash use 30% higher | $3.12 | $4.41 | $5.55 |
| Good case 28%, bad case 30% | $4.23 | $5.89 | $7.41 |
| Quick sum's odds (30/47/23) | $3.84 | $5.38 | $6.76 |
| Quick sum's odds and 10% rate | $4.24 | $5.93 | $6.81 |
| No big idea | $3.00 | $4.25 | $5.34 |
| Big idea at 6% | $3.51 | $4.92 | $6.18 |
| 10% rate | $3.60 | $5.06 | $5.81 |

**Two of these reach the price:** a $40,000 fee, and ten points moved from the bad case to the good one. So the word leans on judgments that I cannot prove.

- **The bad case is harsher than the record.** It ends at 0.15 times. In the project's record, the worst 35% of small loss-makers at 4 to 8 times sales ended at 0.18 (all years together) or 0.34 (mean of start years). Lifting mine to 0.26, the middle of the two, adds $0.17 to fair value. I kept 0.15 because lenders with a claim on all assets are owed about 53 in 2031, ahead of shareholders.
- **Chance of losing half in five years: about 50%.** My cases give 49% and the record 52%.
- **A buyer is not counted.** With the notes repaid at 125%, a sale would bring $6.29 a share at 4.7 times 2026 sales (Paragon 28), $8.02 at 5.9 times (Silk Road) and $13.93 at 10 times (Nalu). At IRRAS's 2.5 times it would bring $3.12. Those targets grew faster or were larger. A full model should add this.

## When to come back

1. **1 May 2027**, or the advisory committee if one is dated earlier. Build the full model after an approval if the price is then under about $9.00.
2. **Sooner, if the price falls into $3.25 to $5.76.** The range holds only while the application is alive.
3. **Drop it after a refusal** unless the price is near $1.
