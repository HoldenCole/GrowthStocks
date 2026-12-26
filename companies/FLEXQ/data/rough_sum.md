# FlexQube (FLEXQ): rough sum

26 December 2026. Price SEK 31.70 (close of 23 December). Money in SEK million unless it says per share. Every input is in [rough_sum.py](processed/rough_sum.py), and the yearly path in [rough_sum.csv](processed/rough_sum.csv). Facts and links are in [research.md](research.md).

## Answer

- **Start-buying range: SEK 33.43 to 54.67. Fair value 43.51.** Buy more: 25.07 to 41.00. The price is in the buy-more range.
- **Low confidence.** Two-thirds of the fair value comes from the good case and the big idea, which I give odds of about one in five together. In the most likely single case you lose over 80%.
- **A full model is worth building now.** The price stays in the range or below it after each of the four outcomes below. After a "no" on the full order it would be above fair value, though.
- **Keep any position small.** On a middle day SEK 477,000 to 600,000 trades.
- **The quick sum said 44.92 to 62.42.** Mine is lower because I ask 12% a year and give the bad case better odds. With its odds and 10%, my cases give 41.19 to 61.51.

## The three cases

Years end on 30 September, so the first year is "the next four quarters". All start from twelve-month sales of 352: about 228 from the large customer and 125 from the rest.

| | Bad | Middle | Good |
|---|---|---|---|
| Odds (my judgment) | 48% | 35% | 17% |
| What happens | The next phase stays small. Service only after that | The next phase is signed. Two or three more sites follow | It rolls out to many sites, and a second large buyer comes |
| Large customer, five years in all | 195 | 1,160 | 2,890 |
| The same in full sites at USD 20M | 1 | 5 to 6 | about 14 |
| Other sales, 2031 (125 today) | 129 | 204 | 460 |
| Sales 2027 | 215 | 335 | 450 |
| Sales 2031 | 149 | 454 | 1,280 |
| Operating margin 2031 | -14% | 7.5% | 13% |
| New money to cover losses | 67 | 0 | 0 |
| Shares 2031, million (17.3 today) | 25.9 | 22.5 | 20.7 |
| Company value over sales, 2031 | 0.97 | 2.40 | 3.16 |
| Share price 2031 | 5.36 | 64.73 | 230.64 |
| Against today | 0.17 times | 2.0 times | 7.3 times |
| **Worth today at 12% a year** | **3.04** | **36.73** | **130.87** |

**Why these odds.**
- **Bad, 48%.** Of 57 US makers whose sales jumped like this, 34 (60%) were smaller or gone five years later. Four other suppliers with large Amazon orders did badly. I go below 60% because the customer has already come back once, with the 12 December order.
- **Middle, 35%.** 1.3 times today's sales. In the count, 10 of 57 landed at one to two times. I go above that for the signed order and the second and third projects.
- **Good, 17%.** 3.6 times. In the count, 12 of 57 (21%) passed three times.

**Is it possible?** The middle case needs two to three sites beyond the three now known. The customer says it has "several". The good case needs capacity of almost twice today's 700.

## Each step

1. **Sales.** Large customer plus the rest. Middle, 2027: 200 + 135 = 335. Signed work is about 163 today.
2. **Costs that move with sales.** Materials 48%, 50% and 52%, as a large buyer pays less. Freight, consultants and the like 12%. So the full gross margin is 40%, 38% and 36%. FlexQube reports materials only.
3. **Fixed costs.** 104 a year at the pace of Q3 2026. Middle: up 7% a year. Good: 290 by 2031. Bad: cut to 76 by 2029.
4. **Operating result.** Middle, 2031: 454 × 38% = 172.5. Less 136.3 of fixed cost and 2 of development is 34.2, or 7.5%.
5. **Cash.** Less 6 to 8 of interest, tax of 21% once 167 of old losses are used, and working capital of 20% of added sales. When cash falls under 20, the case sells shares on an even path from 31.70 to its own 2031 price, less 10%.
6. **Shares** grow at least 1.5, 1.3 and 1.2 times. FlexQube's own five-year record is 2.3 times.
7. **Multiple.** `fair_multiple.py` with each case's growth and margins. Seven listed peers sell at 0.64 times the formula, which counts as 0.86 times. I named the peers [before I saw their ratios](processed/peers_chosen_first.txt). The bad case takes half, as the guide asks for small loss-makers.
8. **Per share.** Middle: 2.40 × 454 = 1,089. Plus cash of 399 (250 from the extra shares), less 35 of debt, is 1,453. Over 22.45 shares, 64.73. Over 1.12 to the fifth power, 36.73.
9. **Weights.** 0.48 × 3.04 + 0.35 × 36.73 + 0.17 × 130.87 = 36.57.
10. **The big idea, 4% odds.** The Navigator becomes a standard way to move carts. Sales of 6,000 in 2036, a little more than Geekplus sells today (about 5,300), a 15% margin, 3.26 times sales and 30 million shares give 653 a share, or 210 today. 0.96 × 36.57 + 0.04 × 210.21 = **43.51**.
11. **Range.** Bottom: multiples × 0.75, 33.43. Top: multiples × 1.5 give 63.72, but the 7% a year test gives **54.67**.

## What the next dated events would do

| Event | Bottom | Fair value | Top |
|---|---|---|---|
| Today | 33.43 | 43.51 | 54.67 |
| 10 Feb 2027 report, strong: Q4 sales over 90 and cash up | 34.90 | 45.38 | 57.03 |
| 10 Feb 2027 report, weak: Q4 sales under 60 and cash down | 30.51 | 39.76 | 49.96 |
| **Full order of about USD 30M signed by spring 2027** | 39.97 | 51.91 | 65.23 |
| **No full order by summer 2027** | 20.36 | 26.71 | 33.56 |

- I put the full order at two in three. Then the odds become 36/42/22. Without it, 72/21/7. The two average back to today's.
- **The February report matters less than the order.** Sales will fall from the third quarter whatever happens. Look at cash, customer bills paid, and any word on the order.
- **After a "no", 31.70 would be near the top of the range and above the fair value of 26.71.** The price would also fall that day: it rose 38% on the first USD 4M.

## Tests

| Change | Bottom | Fair value | Top |
|---|---|---|---|
| Large customer buys 25% more | 40.03 | 51.78 | 65.06 |
| Large customer buys 25% less | 26.80 | 35.23 | 44.27 |
| Gross margin 3 points higher | 36.94 | 47.85 | 60.13 |
| Gross margin 3 points lower | 30.12 | 39.44 | 49.56 |
| No big idea | 28.26 | 36.57 | 45.94 |
| **Good case at half the odds (57/35/8)** | **25.39** | **33.08** | **41.57** |
| **The same, and no big idea** | **19.88** | **25.70** | **32.29** |
| Quick sum's odds (42/38/20) | 37.05 | 48.16 | 60.52 |
| 10% a year | 37.24 | 48.48 | 55.67 |
| 14% a year | 30.11 | 39.17 | 53.78 |
| More new shares: 1.6 and 1.4 times | 31.88 | 41.25 | 51.83 |
| Middle case at Geekplus, 1.55 times sales | 30.98 | 40.24 | 50.56 |
| Middle case at the peers' own 2.04 times | 32.40 | 42.13 | 52.93 |
| No discount for the industry | 37.24 | 48.60 | 61.06 |
| Bad case at 0.8 of the multiple | 34.24 | 44.63 | 56.08 |

- **What the price needs.** Fair value falls to 31.70 when the bad case has odds of about 68%. The top of the range falls to it at about 78%.
- **Chance of losing half in five years: about 50%.** My cases give 48%, and the project's record for small loss-makers 52%.
- **My bad case is harsh.** It ends at 0.17 times. The record for the worst 40% of small loss-makers is 0.31. Using that would add about 1.2 to fair value.
- **A buyer is not counted.** No deal since 2023 shows a price over sales.

## What I changed after the first run

I wrote the inputs [before the run](processed/rough_sum_inputs_first.txt) and changed none. I then added two tests (the good case at half the odds) and the two lines on what the price needs. One slip in that file: it says 11 companies landed at one to two times, and the count is 10.

## Build a model now?

**Yes, a small one, and update it on the order news.** It would add:
1. Sites as the unit: first half, second half, service for each site.
2. Cash by quarter, with advances, early-payment deals and the overdraft.
3. The rest of the business on its own, with its own multiple.
4. A case where the customer uses its own robot instead.

**What would end the case:** no full order by summer 2027, a new share sale under SEK 20, or the customer's own cart robot at the sites FlexQube serves.
