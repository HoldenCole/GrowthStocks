# Skeptic review of QNT and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader reran the bull case and matched the workbook, then raised 12 objections. I reopened the prospectus, the BCG page, the 10 December transcript, the McKinsey article and the growth study, and reran the model. I fixed the inputs before I looked at the new range. The verdict stays Avoid at $62.59.

| | Before | After |
|---|---|---|
| Bear / base / bull value | $2.07 / $5.60 / $42.06 | $1.81 / $7.87 / $42.06 |
| Odds, bear / base / bull | 45% / 40% / 15% | 50% / 40% / 10% |
| Weighted value | $9.48 | $8.26 |
| Big idea: value today, and my odds | $147, 6% | $73, 5% |
| Fair value, big idea included | $17.73 | $11.51 |
| Start buying | $15.30 to $20.40 | $10.10 to $13.40 |
| Buy more | $12.30 to $15.30 | $7.90 to $10.10 |
| Odds of the big idea the price needs | 39% | 84% |
| Five-year return on the weighted price | -19% | -23% |
| Average of the three five-year returns | -33% | -36% |
| New stock sold in the base by 2036 | $2.8B | $2.3B |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | The big idea is worth $89, not $147, on the model's own costs | Right | My run gives $90 on the reader's $71B market: $85 on cash flows and $94 on a year-five sale. On the $57B market now used (see 6) it gives $73: $66 and $81. Way there: $2.0B of new stock in 2028 at about $81, and 309M shares in 2036. Frontier now uses this value. The run repeats with `grid.py <scratch dir> idea`. With the old odds and cases, this alone takes fair value from $17.73 to $13.30 |
| 2 | Bull and big idea overlap | Right | One chance in four that vendors sell $57B or more in 2036, times 60% that Quantinuum is one of two or three leaders, makes 15%. Five points are the big idea and ten the bull. The five freed points went to the bear, because of the growth record. Alone: weighted $9.48 to $7.48. If they were split evenly (45% base, 45% bear), the weighted value would now be $8.56, not $8.26 |
| 3 | No growth record | Right. I read the table in the PDF | Of US companies with sales up to $325M, 2.1% grew faster than 45% a year for ten years, counting only those that lasted. The base needs 50%, the bull 76% and the price 68% to 80%. The base is therefore a rare success already. The base stays at 40% because of its cash and signed work, and the memo says this is generous |
| 4 | A change of control triggers the tax payment | Right. The prospectus says "an immediate cash payment equal to the present value of the anticipated future tax benefits", which "could amount to billions of dollars" | New Sale tab. Both sales now pay 15% of the equity price first: $213M in the bear and $712M in the base. Cost: $0.13 of weighted value in the bear and $0.20 in the base. Now in the memo, risks, catalysts and research file |
| 5 | Evidence on dates is incomplete | Right as disclosure, rejected as a number | BCG's dates (2030 to 2040, and after 2040) are in the memo, with who would pay in 2032: governments, labs and early testers. I kept 2032 and 2030. BCG points both ways, and Infleqtion uses "early 2030s" too. The reader's rerun puts a bull that starts in 2031 at $32, and a base that starts in 2034 is now $6.71 |
| 6 | "One in four" is used for two market sizes | Right | $57B in 2036 for both companies. The bull already used this market. The memo says that McKinsey's figure is for 2035 and that the article does not say what it counts |
| 7 | Nobody reacts and nobody buys in the base | Right, and it points up | Two changes. The board trims research by 15% and overheads and stock pay by about 10% from the start of 2030, which lifts the base from $5.60 to $6.66. A 25% chance of a sale at the end of 2028 for $4.0B plus cash lifts it to $7.87 after the tax payment. Together: +$0.91 of weighted value. Infleqtion cuts deeper (30%), but its base is a sensor company that can drop computers. Quantinuum cannot |
| 8 | Prices credited to the wrong person | Right. Nitesh Sharan, finance chief, speaking of "system value" | Memo and Inputs fixed. No change in value |
| 9 | The bear is sold in 2029 yet trades in 2036 | Right | The ten-year bear return now says "n/a, half is sold in 2029". The memo and the failure story say that the other half finds no buyer and carries on |
| 10 | Double count is not $0.60 | Right | Now "about $0.20 to $0.40" |
| 11 | Cambridge Quantum's shares missing | Right. The S-1 of 4 December gives the lock-up end as 2 December | 82.9M shares, about 31% at the listing, now in the memo, risks and catalysts. I found no later count |
| 12 | Say what odds would change the verdict | Right | On the new value, Watch needs about 63% and start buying about 83%. Even at the old $147 they would be about 30% and 40% |

**Differences from Infleqtion that remain.** Market size, market odds, dates, discount rate and chance of a sale now match. Share odds differ: one in five here for 25% of the market, one in twelve there for 5% of it plus 10% of sensing. Year-five multiples differ too: 18x and 24x sales here, 5x and 10x for its computers there. My base grows faster after 2031, but my own cash flows support only about 10x and 12x. At 9x the base would be $6.32 and the weighted value about $7.64.

**Also tested and not adopted.** The reader would show the sale only as a side calculation. I put it in the value, because Infleqtion's base has it and leaving it out would be a harsher rule for one company. Letting the big idea reach a 35% margin gives $78, not $73.

**Other changes.** The ArrivalGrid tables were rerun on the new base costs. The bull tables did not change. Two new checks tie the Sale tab to the base value and the weights.

**Changed before the review.** I replaced the standard cash flow model with the full market curve and matched share sale prices to each case's values. I cut the year-ten sales multiples from 9x and 11x to 6x and 7.5x, because Quantinuum will not earn Nvidia's margins; that lowers only the ten-year returns. I corrected two bull inputs that had been rounded up, which took $0.08 off the weighted value. I tried an 11% discount rate and went back to 12%.

**Still unverified.** The tax payment rate: the filing gives no amount, and the $3.0B at $54 a share is second hand. The price a buyer would pay. What McKinsey's market figure counts.

**Strongest argument against my verdict, which I accept as unresolved:** Quantinuum has the best published error rates, $1.9B of cash and a record of keeping its technical promises. IBM alone talks of $30B a year from quantum. If Sol works in 2027, my one in four could double within a year, and the share price will not wait for revenue. It is also fair to say that my new range is below every price that real investors have paid since late 2025, from $26.77 to $60.

## 26 December 2026: year-five sale prices from outside evidence

The project changed one rule for every company. Year-five prices now come from a formula fitted on 1,864 past prices, moved by a third of the gap at which the industry sells today.

| | Before | After |
|---|---|---|
| Year-five multiple of sales, bear / base / bull | 2 / 18 / 24 | 1.24 / 9.54 / 9.54 |
| Bear / base / bull value | $1.81 / $7.87 / $42.06 | $1.68 / $4.69 / $24.15 |
| Weighted value | $8.26 | $5.13 |
| Big idea: value today | $73 | $53 |
| With my 5% odds of the big idea | $11.51 | $7.53 |
| Start buying | $10.06 to $13.41 | $5.91 to $7.88 |
| Buy more | $7.92 to $10.06 | $5.39 to $5.91 |
| Price in a sale of the company, base | $4.0B | $2.1B |
| Shares in 2031 against today, bear / base / bull | 1.23 / 1.29 / 1.17 | 1.50 / 1.79 / 1.36 |
| Verdict | Avoid | Avoid |

- **Industry step.** Without it the multiples are 0.98, 7.58 and 7.57 and the weighted value $4.90. The verdict is the same before and after this step. The five companies are IonQ, IQM, D-Wave, Rigetti and Infleqtion. IBM, ASML and Nvidia were named here too, but quantum is not their business. D-Wave and Rigetti have only $13M of sales each.
- **The band is very wide.** Quantinuum still loses money in 2031 in both cases. Half of past companies like that sold between 5.8 and 15.6 times sales. That moves the weighted value from about $4.25 to $6.65.
- **What follows from it.** The price in a sale of the company is my own 2031 value taken back three years plus 12%, as before, so it falls too. With $4.0B kept, the weighted value would be about $5.60. The big idea now sells at 12 times sales in year five, the formula's cap.
- **Year-ten multiples** follow the same formula: 1.44, 10.69 and 11.97, from 1.5, 6 and 7.5. They move only the ten-year return. My own cash flows after 2036 support about 4 times.
- **New shares.** In a sale year the price is never above the case's own worth per share. That raises the count most in the base, where $900M is sold in 2029.
- **Test with my own peer multiples of 18 and 24:** weighted value about $8.00, start range $9.79 to $13.06, same verdict.
- **Chance of losing half.** The stock sells above 20 times sales. In the worst third of past cases like that, all lost half. So the record gives 50%, all of my bear odds. In my own cases the base also ends below half of today's price, which makes it 90%.
- **Bear check:** the bear's price in five years is 0.01 of today's, or 0.06 if the company is sold in 2029. The record says 0.08 for the worst 35%. I left it, because half the bear's weight is that sale.
