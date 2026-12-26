# Integrum (INTEG B): rough sum

26 December 2026. Price SEK 12.50 (close of 23 December). Money in SEK million unless it says per share. Every input is in [rough_sum.py](processed/rough_sum.py), and the yearly path in [rough_sum.csv](processed/rough_sum.csv). Facts and links are in [research.md](research.md).

## Answer

- **Start-buying range: SEK 10.09 to 16.62. Fair value 13.23.** The price is inside. Buy more: 7.57 to 12.47, just under the price.
- **The word would be Start buying, with low confidence.** If operations grow five points a year slower than I assume, the top falls to 11.01 and the price is outside.
- **A full model is worth building now, if you accept a company of about US$35M.** The price is in the range, and neither outcome of the next report takes it out. No later date is worth waiting for.
- **Keep any position small.** SEK 273,000 trades on a normal day.
- **The quick sum said 15.08 to 22.83.** Mine is lower. With its odds and its 10% rate, my cases give 12.04 to 18.12.

## The three cases

All start from the same twelve months to October 2026: sales 108.2, 127 first operations in the US and 68 elsewhere, cash 31.0. Years end in October.

| | Bad | Middle | Good |
|---|---|---|---|
| Odds (my judgment) | 43% | 40% | 17% |
| What happens | The strong half-year was a blip. No new payment rules | More from today's hospitals, a few new ones | Insurers follow Anthem, and Germany and Ukraine grow |
| US operations, growth a year | 5%, then 2% | 14%, easing to 9% | 25%, easing to 18% |
| US operations in 2031 (127 today) | 144 | 216 | 340 |
| Other operations in 2031 (68 today) | 86 | 125 | 199 |
| Study income | Ends in 2027 | Ends in 2029 | Ends in 2030 |
| Sales 2027 | 111 | 124 | 136 |
| Sales 2031 | 125 | 190 | 308 |
| Operating margin 2031, all development as cost | -9% | 7% | 16% |
| New money to cover losses | 56 | 9 | 0 |
| Shares 2031 (29.4 today) | 44.0 | 38.2 | 35.2 |
| Company value / sales, 2031 | 1.42 | 3.72 | 5.34 |
| Share price 2031 | 5.01 | 22.82 | 54.30 |
| Against today | 0.40 times | 1.8 times | 4.3 times |
| **Worth today at 12% a year** | **2.84** | **12.95** | **30.81** |

**Why these odds.**
- **Bad, 43%.** US operations grew only 5% over twelve months. In my count, companies growing 10% to 20% had a middle of 1.4 times their sales after five years, and 7 of the 19 still filing had shrunk.
- **Middle, 40%.** 1.8 times sales. It asks for the last half-year to hold in part: operations were up 24% over those six months.
- **Good, 17%.** 2.8 times sales. In the same group, about a quarter of those still filing grew 2.5 times or more.

**Is it possible with the patients there are?** The middle case needs 901 US first operations in five years, about 12% of the backlog and new patients with socket trouble (6,500 + 5 × 217). The good case needs 1,224, or 16%. In 2031 the good case does 340, over half of all 603 new candidates. That is a stretch while rivals grow.

## Each step

1. **Income per first operation.** US: (85.1 - 6.2 of study income) / 127 = 0.622. Other: 23.1 / 68 = 0.340. Both cover later parts. They rise 1% to 2% a year.
2. **Sales.** Middle, 2031: 215.8 × 0.622 plus 124.9 × 0.340 = 176.6. Five years of 1.5% makes 190.2.
3. **Costs that move with sales:** 17% product and 13% commissions, freight and storage.
4. **Other costs:** 86 a year at the pace of the last two quarters, growing 6% a year in the middle case. Plus 4.7 of bought-in development and 1.0 of wear on tools.
5. **Operating result.** Middle, 2031: 190.2 × 70% = 133.1. Less 115.1, 4.7 and 1.0 is 12.4, or 6.5%.
6. **Cash and new shares.** Working capital takes 25% of added sales. When cash falls under 12, the case sells shares on an even path from 12.50 to its own 2031 price, less 10%. Shares grow at least 1.5, 1.3 and 1.2 times.
7. **Multiple.** `fair_multiple.py` with each case's own growth and margins. The 14 orthopedic and limb peers sell at 0.52 times the formula, which counts as 0.81 times. The bad case takes half, as the guide asks for small loss-makers.
8. **Per share.** Middle: 3.72 × 190.2 = 708. Plus 165 of cash (145 from the extra shares), less 2, is 871. Over 38.2 shares, 22.82. Over 1.12 to the fifth power, 12.95.
9. **Weights.** 0.43 × 2.84 + 0.40 × 12.95 + 0.17 × 30.81 = 11.64.
10. **The big idea, 3% odds.** The FDA widens the label to below the knee, most insurers pay, and e-OPRA is on sale. 2,000 first operations in 2036 at 0.70 each = 1,400 of sales, a 25% margin, 6.01 times sales, 42 million shares: 200 a share, or 64.48 today. 0.97 × 11.64 + 0.03 × 64.48 = **13.23**.
11. **Range.** Bottom: multiples × 0.75, 10.09. Top: multiples × 1.5 give 19.52, but the 7% a year test gives 16.62, so the top is **16.62**.

**The big idea is 16 times today's price.** It also adds 1.59, or 12%, to fair value on odds I cannot test.

## What the next dated events would do

The report of 11 February 2027 covers only November and December. **Strong** means 38 or more first operations in the two months and little cash used. That is the pace of the record quarter. **Weak** means 28 or fewer. I put strong at 63%.

| Event | Bottom | Fair value | Top |
|---|---|---|---|
| Today | 10.09 | 13.23 | 16.62 |
| 11 February 2027: strong | 11.15 | 14.61 | 18.35 |
| The same in money of that day | 11.32 | 14.82 | 18.62 |
| 11 February 2027: weak | 8.29 | 10.89 | 13.68 |
| The same in money of that day | 8.41 | 11.05 | 13.89 |
| No date: own billing code or a Medicare rule | 15.28 | 20.02 | 25.15 |

- After a strong report the odds become 36/43/21. After a weak one, 55/35/10.
- **At 12.50 the price stays in the range either way.** After a weak report the price would probably fall too.
- 13 May 2027 is the better test: a full quarter, probably with less study income.
- A billing code would matter most, but nobody has announced one.

## Tests

| Change | Bottom | Fair value | Top |
|---|---|---|---|
| Operations grow 5 points a year faster | 15.65 | 20.32 | 25.54 |
| **Operations grow 5 points a year slower** | **6.53** | **8.76** | **11.01** |
| No big idea | 8.91 | 11.64 | 14.63 |
| Big idea at 6% | 11.28 | 14.81 | 18.61 |
| 10% a year | 11.19 | 14.67 | 16.85 |
| 14% a year | 9.12 | 11.96 | 16.41 |
| Quick sum's odds (38/42/20) | 10.87 | 14.24 | 17.89 |
| Quick sum's odds and 10% | 12.04 | 15.78 | 18.12 |
| No discount for the industry | 12.02 | 15.80 | 19.85 |
| Middle case at the peers' own 2.18 times sales | 8.82 | 11.54 | 14.50 |

- **The case turns on one number: how fast operations grow.** Nothing else in this table puts the price above the range.
- **Chance of losing half in five years: about 40%.** My cases give 33%, and the project's record for small loss-makers 52%.
- **The bad case ends at 0.40 times.** The project's record for the worst 40% of small loss-makers is 0.31, so mine is a little mild.

**A buyer is not counted.** With today's sales and cash, a sale would bring per share:

| Price over sales | Like | SEK a share |
|---|---|---|
| 2.75 | Blatchford Norway | 11.1 |
| 4.7 | Paragon 28 | 18.3 |
| 5.9 | Silk Road | 22.7 |
| 9.9 | The failed bid of 2025 | 37.5 |

If I gave a buyer at SEK 25 within three years a 20% chance, fair value would be 14.57. The bid shows that a trade buyer once saw much more in it than the market did.

## Build a model now?

**Yes, if the US$35M size is allowed.** It would add:
1. Quarterly operations by region, with study income on its own line.
2. The backlog of patients, so growth cannot outrun the people there are.
3. A line for a buyer.
4. A cash plan by quarter to the end of 2027.

**Is it a frontier company?** Partly. The nerve link is real science, but it is not on sale and may be shared with outside investors. What you buy today is a small implant business that may at last be growing.

**What would end the case:** a quarter with fewer than 45 first operations, study income gone and cash falling by more than 8 a quarter, or an FDA approval for a press-fit rival.
