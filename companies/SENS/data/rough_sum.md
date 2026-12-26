# Sensirion (SENS): rough sum

26 December 2026. Price CHF 84.20 (close of 23 December). Money in CHF million unless it says per share. Every input is in [rough_sum.py](processed/rough_sum.py), the yearly path in [rough_sum.csv](processed/rough_sum.csv) and all tests in [rough_sum_tests.csv](processed/rough_sum_tests.csv). Facts and links are in [research.md](research.md).

## Answer

- **Start-buying range: CHF 55.82 to 83.03. Fair value 72.31.** Buy more: 41.87 to 62.27.
- **The price is 1% above the top.** From 84.20 my cases return about 6.7% a year, against the 10% I ask.
- **Watch it. Do not build a full model yet.** Wait for the report of 16 March 2027.
- **Medium confidence.** The accounts are clean. The franc cannot be forecast, and leak-sensor sales are not published.
- **The dollar could settle it.** If it stays at today's 0.865 francs, I get a range of 63.45 to 94.13, and the price is inside.
- **No frontier use.** The big idea adds only 2.21 a share.
- **Trading is no problem.** CHF 500,000 takes 1.6 to 3.1 days at a fifth to a tenth of the trading.
- **The quick sum said 77.46 to 114.90, fair value 100.07.** Mine is lower, mostly because my 2031 sales are lower. With its sales and my margins I get 63.27 to 94.48.

## The three cases

| | Bad | Middle | Good |
|---|---|---|---|
| Odds (my judgment) | 35% | 47% | 18% |
| What happens | Rivals take leak-sensor share. Customers cut stocks as in 2023. New uses stay small | Steady growth, below the company's plan | The plan is met at its middle |
| Sales 2026 | 357 | 357 | 357 |
| Sales 2027 | 330 | 392 | 405 |
| Sales 2031 | 375 | 534 | 672 |
| Growth a year in francs | 1.0% | 8.4% | 13.5% |
| Gross margin 2031 | 48% | 51.5% | 53% |
| Operating margin 2031 | 5% | 12.5% | 17% |
| Net cash 2031 | 56 | 198 | 261 |
| Shares 2031, million (15.62 today) | 16.56 | 16.09 | 16.09 |
| Company value over sales, 2031 | 2.14 | 3.46 | 4.28 |
| Share price 2031 | 51.77 | 126.99 | 194.99 |
| Against today | 0.61 times | 1.51 times | 2.32 times |
| **Worth today at 10% a year** | **32.14** | **78.85** | **121.08** |

**Why these odds.** Of 519 past five-year periods of companies that earned money, 36% ended below the start, 40% at one to two times and 25% above two times. My 35/47/18 leans to the middle, because the price already holds much of the plan. Sensirion has also met or beaten its first sales forecast in only four of seven years.

**Is it possible?** Core sales grew 6.5% a year in francs from 2021 to 2025, and 12.3% a year from 2019. The middle case sits between the two.

## Each step

1. **Sales.** 2027 in the middle case is the brokers' 391. After that 8% a year: about 10% before currency, less 2 points for a stronger franc.
2. **Margin.** After share pay and depreciation, and after taking off development cost put on the balance sheet (0.6% of sales, net). The middle case keeps the 2025 level, as the company's plan holds no gain.
3. **Cash each year.** Operating profit, less 16% tax, less 8.5% of sales for machines and development, plus 6.5% of write-offs, less a quarter of added sales for stock and bills. Also less 23 for the clean room after 2026 and 5 a year for Lumiphase. Middle, 2031: 33.8.
4. **Shares.** Up 3%, or 6% in the bad case. The count has been flat since 2021, so I do not use the guide's 20%.
5. **Multiple.** `fair_multiple.py` with each case's own growth and margins. Seven sensor makers sell at 0.80 times the formula, so I multiply by 0.93. I [named them before I saw their ratios](processed/peers_chosen_first.txt); two Chinese ones fell out for lack of a forecast. The bad case takes 0.8 of its multiple.
6. **Per share, middle.** 3.46 × 534 = 1,846. Plus cash of 198 is 2,043. Over 16.09 shares, 126.99. Over 1.1 to the fifth power, 78.85.
7. **Weights.** 0.35 × 32.14 + 0.47 × 78.85 + 0.18 × 121.08 = 70.10.
8. **The big idea, 3% odds.** Gas and leak sensors become standard in air conditioners, electric cars, breathing machines and oil fields. Sales of 1,300 in 2036, a 20% margin and 4.27 times sales give 372.53 a share, or 143.62 today. 0.97 × 70.10 + 0.03 × 143.62 = **72.31**.
9. **Range.** Bottom: multiples × 0.75, **55.82**. Top: multiples × 1.5 give 105.28, but the test of 7% a year gives **83.03**, which is lower and counts.

## What the next report would do

| 16 March 2027 | Odds | Bottom | Fair value | Top |
|---|---|---|---|---|
| Today | | 55.82 | 72.31 | 83.03 |
| **Strong:** 2026 sales of 360 or more, EBITDA of 18.5% or more, 2027 middle of 395 or more | 30% | 59.86 | 77.53 | 89.02 |
| **Neutral** | 50% | near today's | near today's | near today's |
| **Weak:** 2026 under 347, 2027 middle under 370, or margin under 16% | 20% | 49.71 | 64.42 | 73.97 |

After a strong report, 84.20 would be inside the range. The share would probably rise that day too. After a weak one, the range tops out at 73.97.

## Tests

| Change | Bottom | Fair value | Top |
|---|---|---|---|
| **Franc 10% stronger, half won back** (sales -9.5%, margin -3 points) | 45.50 | 59.20 | 67.98 |
| Franc 10% stronger, nothing won back (margin -5.7 points) | 40.66 | 53.32 | 61.23 |
| Franc 10% weaker, half given away | 67.83 | 87.52 | 100.50 |
| Dollar stays at 0.865 francs (sales +6%, margin +2 points) | 63.45 | 81.97 | 94.13 |
| Margin 2 points higher | 60.30 | 77.82 | 89.36 |
| Margin 2 points lower | 51.54 | 67.05 | 76.99 |
| **Good case at half the odds (39.5/51.5/9)** | 51.42 | 66.58 | 76.46 |
| No big idea | 54.11 | 70.10 | 80.50 |
| The quick sum's odds | 56.30 | 72.92 | 83.73 |
| The quick sum's 2031 sales (430, 600, 780) | 63.27 | 82.28 | 94.48 |
| 9% a year | 58.60 | 75.90 | 83.26 |
| 12% a year | 50.75 | 65.74 | 82.60 |
| 20% more shares, no money in | 48.60 | 62.95 | 72.28 |
| Middle and good case at the peers' own 2.93 times | 47.53 | 61.26 | 70.34 |
| No discount for the industry | 59.54 | 77.26 | 88.72 |

- **What the price needs.** The top reaches 84.20 if the bad case has odds of 33%. Fair value reaches it at 14%.
- **Chance of losing half in five years: about 16%.** My cases give 17%, and the project's record for companies that lost money within three years 15%.
- **The dollar and franc tests use my guess** of 95% foreign sales and mostly Swiss staff. The company does not publish the split.
- **My bad case is kinder than the record.** It ends at 0.61 times. The worst 35% of earning companies ended at 0.52 on average.

## What I changed after the first run

I wrote the inputs [before the run](processed/rough_sum_inputs_first.txt) and changed none. I then added two tests (the dollar at today's rate, and the quick sum's sales) and the lines on what the price needs.

**One thing I would now do differently:** the broker figure for 2027 dates from August, when the dollar was near 0.81. The dollar test shows the effect. I left the base case alone, because a rate can turn back in weeks.

## Build a model now?

**No. Wait for 16 March 2027.** The price is at the edge of the range, no part of the case is a frontier use, and that report brings the three things a model lacks: the 2027 forecast at the new dollar rate, a first look at the two new units, and leak-sensor sales after the stocking.

**Build it then if** the 2027 middle is 395 or more, or if the share falls below about 72 without bad news. A model should then have the franc as its first input, four markets, and leak sensors on their own line.

**Drop it if** 2027 is guided under 370, or Sensirion loses one of its large US leak-sensor customers.
