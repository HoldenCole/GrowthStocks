# York Space Systems (YSS): rough sum

26 December 2026. Price $4.14 (24 December close). $ millions unless it says per share. Inputs with reasons, written before the first run: [inputs_chosen_before.md](processed/inputs_chosen_before.md). Code: [rough_sum.py](processed/rough_sum.py). Facts and links: [research.md](research.md).

## Answer

- **Start-buying range: $3.95 to $6.60. Fair value $5.25.** Buy more: $2.96 to $4.95.
- **By the rule the word is Buy more.** With the good odds halved it is Start buying.
- **Build the full model now.** The price holds up in most tests, and the coming loan problem was not in the old notes. Give it one of the nine free places if the model agrees.
- **I would not buy before the Q4 report.** York will very likely miss its lender's sales test on 31 March 2027. The rule does not see dates.
- **It all rests on the multiple.** The cases value York at 1.5 to 3.2 times sales in 2031. It sells at 1.03 times today. At 1.5 times in every case the word is Watch, at 1 time Avoid.
- The quick range was $3.91 to $6.18. Mine is almost the same.

## The three cases

All start from 2026 sales of 390, the middle of the company's forecast.

| | Bad | Middle | Good |
|---|---|---|---|
| Odds (my judgment) | 45% | 40% | 15% |
| What happens | The network goes to SpaceX. Small awards only | A share of follow-on work, fewer satellites than hoped | York becomes the second maker for the network |
| Sales 2027 | 350 | 410 | 470 |
| Sales 2028, 2029, 2030 | 300, 285, 295 | 450, 510, 575 | 640, 840, 1,040 |
| Sales 2031 | 310 | 635 | 1,250 |
| Growth the year after | 4% | 9% | 17% |
| Gross margin 2031 (20% now) | 21% | 25% | 29% |
| Other costs 2031 (239 now) | 120 | 185 | 260 |
| Operating margin 2031 | -21% | -7% | 5% |
| Bank loan | repaid 2027 | repaid 2027 | kept |
| Shares sold when cash runs low | 78 | 106 | 0 |
| Shares 2031, millions (138.0 today) | 180.4 | 179.4 | 165.6 |
| Value over sales, 2031 | 1.48 | 2.22 | 3.19 |
| Share price 2031 | 2.88 | 8.52 | 26.54 |
| Against today | 0.7 times | 2.1 times | 6.4 times |
| **Worth today at 12% a year** | **1.63** | **4.83** | **15.06** |

**Why these odds**
- **Bad, 45%.** The main program line has no new money, and SpaceX holds the first contract. Of 13 like stocks that fell 80%, 8 had lost half or more three years later.
- **Middle, 40%.** Sales grow 10% a year. Analysts expect more: 882 in 2030, against my 575. I went lower because York cut its first forecast by a third.
- **Good, 15%.** Needs a large network award in 2027 or 2028. My 2030 sales are 18% above the analysts' average.

## Which multiple

1. The guide's formula, with each case's own growth and margins in 2031.
2. Eleven like companies sell at 1.19 of the formula in the middle. That counts to the power 1/3, so times 1.06. I had seen most of these ratios before.
3. The bad case gets 0.8 of the formula. York loses money, but on sales well above $100M.
4. Lockheed paid about 3.3 times sales for Terran Orbital in 2024.

**A doubt.** The formula counts any loss as zero. The middle case still loses 44 in 2031, after 62 of wear and tear and write-offs that cost no cash. A buyer may pay less. With a fifth off the middle multiple, fair value is $4.87.

## Each step

1. **Sales.** Middle: about 40 satellites at 12 in 2031, plus 155 of other sales, is 635.
2. **Operating result.** 635 × 25% = 159, less 185 of costs and 18 of stock pay, is -44.
3. **Cash.** Add back stock pay and 62 of wear and tear and write-offs. Take off 13 of equipment and 10% of added sales.
4. **New shares.** Sold whenever cash falls under 75 (60 in the bad case). The price runs evenly from $4.14 to the case's own 2031 price, less 10%. Stock pay becomes shares on the same path.
5. **Per share.** Middle: 2.22 × 635 = 1,412, plus 117 of cash is 1,528. Over 179.4M shares, $8.52. Over 1.12 to the fifth power, $4.83.
6. **Weights.** 0.45 × 1.63 + 0.40 × 4.83 + 0.15 × 15.06 = 4.93.
7. **The big idea, 3%.** York becomes the second mass maker of military satellites: sales of 4,000 in 2036, a 12% margin, 3.19 times sales, 260M shares. That is $49.1 a share, or $15.81 today. 0.97 × 4.93 + 0.03 × 15.81 = **5.25**.
8. **Range.** Bottom: multiples × 0.75. Top: multiples × 1.5 give $7.87, but the 7% a year test gives $6.60.

## Cash by quarter

| Cash at the end of | Bad | Middle | Good |
|---|---|---|---|
| Q3 2026 (reported) | 309 | 309 | 309 |
| Q4 2026 | 259 | 259 | 259 |
| Q1 2027 | 235 | 238 | 237 |
| **Q2 2027, loan of 147 repaid** | 66 | 75 | 217 (kept) |
| Q3 2027 | 60 | 75 | 200 |
| Q4 2027 | 60 | 75 | 185 |
| Q4 2028 | 60 | 75 | 134 |
| New money raised by then | 49 | 69 | 0 |
| New shares by then | 14M | 15M | 0 |

[All quarters](processed/MODEL_OUTPUT_rough_sum_cash_by_quarter.csv). The split into quarters was made after the first run and does not change the value.

- **This may be too kind.** Q3 used 66. My cases use only 21 to 24 in Q1 2027, because customers pay for work already done and costs fall. If 60 more is used in 2027, fair value is $5.00.
- **At the Q3 pace cash lasts 14 months from September, or 7 if the loan is repaid.**
- **A real sale would likely be one deal** of $75M to $100M at $3.50 to $4.00: 19M to 29M shares, 14% to 21% more.

## Ten times from here

$41.40 a share. At 3 times sales it needs about 2,500 of sales in 2031 or 3,600 in 2036. At 2 times, 3,700 or 5,400. That is six to fourteen times today's sales. The good case gives 6.4 times by 2031. Only the big idea passes ten, with 11.9 times by 2036.

## What news would do

- **Good report:** a signed waiver or a new loan, Q4 sales of $100M or more, 2027 sales of $450M or more, contracts above $600M, cash of $260M or more.
- **Weak report:** no deal with the lender, Q4 sales under $87M, a 2027 forecast under $400M, or a share sale under $4.

| | Odds | Bottom | Fair value | Top | Word at $4.14 |
|---|---|---|---|---|---|
| Today | 45/40/15 | 3.95 | 5.25 | 6.60 | Buy more |
| Good report | 30/45/25 | 5.05 | 6.71 | 8.43 | Buy more |
| Weak report | 60/32/8 | 3.08 | 4.09 | 5.14 | Start buying |
| Network win of $500M or more | 20/45/35 | 6.03 | 8.01 | 10.07 | Buy more |
| Network lost | 70/27/3 | 2.47 | 3.29 | 4.13 | Watch, by a cent |

These ranges change the odds only. A price that jumps or falls on the news changes the word too.

## Tests

| Change | Bottom | Fair value | Top | Word |
|---|---|---|---|---|
| **Good odds halved (52.5/40/7.5)** | 3.21 | 4.28 | 5.37 | Start buying |
| Good odds halved, no big idea* | 2.95 | 3.92 | 4.93 | Start buying |
| **Good odds halved, sales 5 points slower*** | 2.08 | 2.79 | 3.51 | Watch |
| Good case never (55/45/0)* | 2.59 | 3.46 | 4.34 | Start buying |
| Odds 35/45/20 | 4.55 | 6.06 | 7.61 | Buy more |
| Odds 55/35/10 | 3.34 | 4.45 | 5.59 | Buy more |
| Formula without peers | 3.73 | 4.96 | 6.23 | Buy more |
| **1 time sales, about today** | 1.61 | 2.10 | 2.64 | Avoid |
| **1.5 times sales** | 2.35 | 3.11 | 3.91 | Watch |
| 2 times sales | 3.11 | 4.14 | 5.20 | Start buying |
| 3 times sales | 4.65 | 6.20 | 7.79 | Buy more |
| Middle multiple a fifth lower* | 3.66 | 4.87 | 6.12 | Buy more |
| No big idea | 3.70 | 4.93 | 6.19 | Buy more |
| Big idea at 5% | 4.11 | 5.47 | 6.87 | Buy more |
| New shares 30% under the price | 3.87 | 5.16 | 6.49 | Buy more |
| Q4 uses 30 more cash | 3.84 | 5.12 | 6.44 | Buy more |
| 60 more cash used in 2027* | 3.74 | 5.00 | 6.28 | Buy more |
| Loan repaid in every case* | 3.94 | 5.24 | 6.58 | Buy more |
| 30 paid for lawsuits | 3.84 | 5.14 | 6.46 | Buy more |
| Sales grow 5 points a year faster | 6.05 | 7.98 | 10.02 | Buy more |
| Sales grow 5 points a year slower | 2.50 | 3.36 | 4.22 | Start buying |
| Gross margin 5 points higher | 4.79 | 6.27 | 7.87 | Buy more |
| Gross margin 5 points lower | 3.20 | 4.34 | 5.45 | Start buying |
| Other costs 10% lower | 4.33 | 5.68 | 7.13 | Buy more |
| Other costs 10% higher | 3.58 | 4.82 | 6.06 | Buy more |
| 10% a year | 4.36 | 5.80 | 6.66 | Buy more |
| 15% a year | 3.42 | 4.55 | 6.53 | Buy more |

\* Added after the first run.

- **Fixed multiples** use the same number for the middle, good and big cases. The bad case gets 0.8 of it.
- **Chance of losing half in five years: about 20%.** My cases give 20%, the project's record 21%. The bad case is 0.7 times today's price. The record's worst third for cheap loss-makers of this size is 0.54 to 0.80.

## Is the market right?

**The fall was mostly fair. The price now may go a little too far.** At $34 the market paid for a program line that then lost its money. The forecast was cut by a third, the finance chief left, and cash fell by 347 in six months. At $4.14 the market pays about one year of sales for a working plant and 581 of contracts. It is right to fear the loan.

## Changed after the first run

- **No input was changed.** There was one run of the first script.
- One reason for the odds was too narrow and is corrected at the foot of the inputs file. The full count was kinder to York. I left the odds alone.
- Six tests and the cash by quarter were added in [rough_sum_quarters.py](processed/rough_sum_quarters.py). Five of the tests make things worse and one is a check that changes little.
