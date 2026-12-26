# Myomo (MYO): rough sum

26 December 2026. Price $0.84 (24 December close). $ millions unless it says per share. Every input is in [rough_sum.py](processed/rough_sum.py), the yearly path in [rough_sum.csv](processed/rough_sum.csv). Facts and links are in [research.md](research.md).

## Answer

- **Start-buying range: $1.19 to $2.00. Fair value $1.59.** Buy more: $0.89 to $1.50. The price is under both.
- **By the guide's rule the word is Buy more, with low confidence.** I see it as a small bet: a 47% chance that you lose about 40% or more over five years.
- **The gap is settled.** The quick sum's $1.93 to $2.50 used 4.7 times sales in its middle case. I find 2.7 fair. Today's 0.85 gives $0.47 to $0.76.
- **The price is right only if buyers pay about 1 times sales in 2031, or if the funnel does not recover.** Either is possible. Both together give $0.50 to $0.86, about where it trades.
- **A full model is worth building now.** Neither a strong nor a weak Q4 report moves the range down to the price. But put cash and the exchange rule at its center.

## The three cases

All start from 2026 sales of 46.5: nine months reported, plus the middle of the Q4 guide.

| | Bad | Middle | Good |
|---|---|---|---|
| Odds (my judgment) | 47% | 36% | 17% |
| What happens | Ads stop working, insurers and audits tighten, clinics refer too few | Referrals replace part of the ads; people added recover to about 800 a quarter | Clinics, Germany and the hand-only device all grow |
| Sales growth by year | -8%, -8%, -4%, 0%, 2% | 10%, 12%, 12%, 11%, 10% | 18%, 22%, 21%, 19%, 17% |
| Sales 2027 | 43 | 51 | 55 |
| Sales 2031 | 39 | 78 | 113 |
| Gross margin 2031 | 66% | 73% | 75% |
| Other costs 2031 (42 in 2026) | 29 | 54.5 | 68 |
| Operating margin 2031 | -9% | 3.5% | 15% |
| Shares sold for new money | 21 | 6 | 6 |
| Shares 2031, millions (45.6 today) | 101 | 64 | 61 |
| Value over sales, 2031 | 1.15 | 2.67 | 3.18 |
| Share price 2031 | 0.48 | 3.47 | 6.68 |
| Against today | 0.57 times | 4.1 times | 8.0 times |
| **Worth today at 12% a year** | **0.27** | **1.97** | **3.79** |

**Why these odds**
- **Bad, 47%.** In the project's record 52% of small loss-makers lost half in five years. This one also has thin equity and a loan to repay.
- **Middle, 36%.** Sales reach 1.7 times. Of 8 past device companies that grew 15% to 25% and still had sales on file, the middle one reached 1.55 times.
- **Good, 17%.** Sales reach 2.4 times. Three of those 8 did better, but three of the first 11 have no sales on file. The company's own aim was $100M by 2028; this case gets there in 2031.

## Which multiple is fair

Decided and [written down](multiple_decision.md) before any value was worked out.

1. **The formula runs far too high for tiny device companies.** Nine US companies worth under $150M and growing 10% to 35% sell at 0.26 of it.
2. **What Myomo is:** a company that bills Medicare and insurers itself. Five others of that kind sold at 1.63 times sales in the middle of 30 readings since 2020.
3. **So I use the guide's exception:** the square root of 1.63 times the formula. The middle case gets √(1.63 × 4.36) = 2.67. The bad case gets half.
4. **Is 2.67 too kind?** Electromed, which earns 19% on sales, sells at 2.5. Tactile, which earns 9%, sells at 1.7. So 2.67 is on the high side for a 3.5% margin. The tests below show 1.41.

## Each step

1. **Sales.** Middle, 2031: 46.55 × 1.10 × 1.12 × 1.12 × 1.11 × 1.10 = 78.4.
2. **Operating result.** 78.4 × 73% = 57.2, less 54.5 of other costs, is 2.7.
3. **Cash.** Add stock pay and 1.4 of wear and tear. Take off 1.0 of equipment and 15% of added sales. Then loan interest at 12% (my assumption) and 24 equal repayments from June 2027. The final fee is in the loan sum.
4. **New shares.** Every case sells $6M in 2027, because equity is $2.75M and the exchange asks for $6M. More is sold whenever cash falls under $4M. The price runs evenly from $0.84 to the case's own 2031 price, less 25%.
5. **Loan into shares.** In the middle and good cases, $3.0M of the loan becomes 2.6M shares at $1.15.
6. **Per share.** Middle: 2.67 × 78.4 = 209, plus 13.8 of cash is 223. Over 64.2M shares, $3.47. Over 1.12 to the fifth power, $1.97.
7. **Weights.** 0.47 × 0.27 + 0.36 × 1.97 + 0.17 × 3.79 = 1.48.
8. **The big idea, 3% odds.** The brace becomes normal care after a stroke: sales of 400 in 2036, a 20% margin, 3.2 times sales, 80M shares. That is $16.10 a share, or $5.18 today. 0.97 × 1.48 + 0.03 × 5.18 = **1.59**.
9. **Range.** Bottom: multiples × 0.75, 1.19. Top: multiples × 1.5 give 2.43, but the 7% a year test gives 2.00.

## What the next report would do

About 9 March 2027 (my guess).
- **Strong:** 780 or more people added, Q4 sales over $12.6M, and a 2027 forecast with a middle of $52M or more.
- **Weak:** 650 or fewer added, or a forecast under $49M.

I put strong at 45%.

| | Bottom | Fair value | Top |
|---|---|---|---|
| Today | 1.19 | 1.59 | 2.00 |
| Strong (odds 36/42/22) | 1.39 | 1.86 | 2.34 |
| Weak (odds 56/31/13) | 1.02 | 1.37 | 1.73 |

The price stays under the range either way. After a weak report it would probably fall too, and new shares would then cost more.

## Tests

| Change | Bottom | Fair value | Top |
|---|---|---|---|
| Sales grow 5 points a year faster | 1.91 | 2.50 | 3.14 |
| **Sales grow 5 points a year slower** | **0.69** | **0.96** | **1.20** |
| 2027 as the funnel says today (-15%, 0%, +10%) | 0.92 | 1.26 | 1.58 |
| Middle case at 5% growth a year | 0.88 | 1.21 | 1.52 |
| **The billers' own 1.41 of today** | **0.67** | **0.88** | **1.10** |
| **Weak 2027 and 1.41 together** | **0.50** | **0.69** | **0.86** |
| Tiny companies' 0.26 of the formula | 0.65 | 0.86 | 1.08 |
| Today's 0.85 times sales | 0.47 | 0.60 | 0.76 |
| Usual route: formula with the industry ratio | 1.61 | 2.17 | 2.73 |
| Formula alone, as in the quick sum | 2.02 | 2.73 | 3.43 |
| $15M of shares sold in 2027 | 1.07 | 1.44 | 1.81 |
| Bad case ends worthless | 1.10 | 1.47 | 1.85 |
| Bad case at 60% | 0.96 | 1.29 | 1.62 |
| No big idea | 1.11 | 1.48 | 1.86 |
| 10% a year | 1.31 | 1.76 | 2.02 |
| 15% a year | 1.03 | 1.38 | 1.98 |

- **With the peers' own multiple the word is Start buying, not Buy more.** At today's multiple it is Watch: the price is 11% above the top.
- **My middle case is kinder than the funnel.** It needs $51M in 2027. Today's pace points to $43M to $49M. If you believe the funnel, use $0.92 to $1.58.
- **Chance of losing half in five years: about 35%.** My cases give 23%, the record 52%.
- **The bad case ends at 0.57 times.** The project's rows for the worst third of cheap small loss-makers are 0.29 and 0.65, so mine sits toward the mild end.
- **How long cash lasts with no new money:** the middle case has 5 left at the end of 2027 and breaks the lender's $2.5M limit in the first half of 2028. The bad case has 2.0 at the end of 2027, already under it.

**A sale today**, not counted in the range:

| Price over sales | Like | Per share |
|---|---|---|
| 0.6 | Nevro, 2025 | $0.60 |
| 1.1 | Hanger, 2022 | $1.08 |
| 2.5 | IRRAS, 2025 | $2.48 |

## What I changed after the first run

- **One input:** the discount on new shares, from 10% to 25%. The two past sales under $1 were 31% and 20% below the last price, and the guide says to use the company's own record. Fair value went from 1.63 to 1.59.
- **Five tests were added.** Nothing else moved.
- **I worked out the funnel's 2027 sales after the first run.** It is weaker than my middle case. I left the case alone and show the effect as a test.

## Build a model now?

**Yes, as a small and risky name.** About $245,000 trades on a normal day. The model should have:
1. A funnel by quarter: people added from ads and from referrals, each with its own conversion.
2. Cash by quarter to the end of 2028, with the lender's limits and the exchange's equity rule.
3. Germany in two steps, trial and final sale.
4. A new-share plan at 20% to 30% below the market.

**What would end the case:** two more quarters under 650 people added, a share sale of over $15M under $0.70, a notice from the exchange with no plan, or a Medicare policy against the device.

**What would raise it:** 800 or more added a quarter with ads flat, a good result from the Utah or Veterans trial, or a written Medicare policy in its favor.
