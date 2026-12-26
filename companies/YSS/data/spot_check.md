# York Space Systems: inputs, rules and checks

## Part 1. Written before the first run, 26 December 2026

I knew two rough sums by others for this company: a weighted value of $3.95 to $6.60, and word results of Watch at 1.5 times sales and Avoid at 1.0. So the choices below are not blind. Every input with its reason is in `model.py` and is saved as it stood before the first run in `data/processed/inputs_model_first.csv`.

**What each case means.** Bear: a share is worth half of today or less in five years. Base: more than half and under three times. Bull: three times or more.

**Odds, counted first.** List 1: 412 loss-makers worth $300M to $1.2B, five years on: 38%, 50%, 12%. List 2: 13 US space and drone stocks that had fallen 80%, three years on: 62%, 15%, 23%. The plain average is 50%, 33%, 18%. I use 50%, 34%, 16%. Two of the 16 points are lent to the big idea.

- Not lower for the bear: one customer brought 84% of sales, that customer has no new money for York's main program, and York cut its first forecast by a third.
- Not higher for the bear: York is far larger than nearly all of list 2, had $309M of cash, and its satellites fly.
- Bull two points under the count: SpaceX already has the main contract.

**Sales.** Signed work of 581 is split by program (my estimate) and used up by quarter. New work is satellites ordered times price. An order is done over four years: 15%, 35%, 30%, 20%. Base orders are 10 satellites in 2027 and 28 in 2028, a tenth of the network money in the Senate bill. This gives a hole in 2028. Analysts see none. I keep the hole.

**Loan.** All cases miss the test of March 2027. Bear: repaid. Base: waiver, about half paid back, about 1.5 points more interest. Bull: waiver with new tests. Reason: studies find that lenders act on 5% to 25% of breaches, and York has more cash than debt. The miss is large, so a free waiver is not my base.

**Shares.** Market path in even yearly steps from today to the case's own 2031 price. Cash sales 10% under it. Stock pay at the path. The count must grow at least 1.3 times in base and 1.2 times in bear and bull. If it does not, I raise the planned sales.

**Old owners.** $260.6M is due at a sale. No case counts a sale. Payments in normal times are 85% of tax saved, so the model counts only the 15% that York keeps.

**Multiples.** Project formula with the peer ratio, 0.8 of it in the bear. Test with real satellite makers: 0.8, 1.5, 3.3.

**Weights.** Base and bull: half cash flow model, half 2031 price. Bear: 2031 price only.

**Event, set before any event range was run.** The fourth-quarter report, by 31 March 2027. Good: York forecasts 2027 sales with a midpoint of $430M or more. Chance: bear 5%, base 30%, bull 75%, idea 80%. If the report says little about 2031: 15%, 27%, 45%. I choose the report over the loan, because a waiver only says that the bank feels safe. The forecast says if new work is coming.

**Big idea.** 2%. If it alone decides the word, it leaves the range.

**What I would change after a run.** Only errors, broken checks, or a number that breaks a guide rule. Each change goes in Part 2 with the word before and after.

## Part 2. What I changed after the first run

The first build used placeholder multiples and share prices. Run 1 is the first with the solved values. The inputs as they stood are in `data/processed/inputs_model_first.csv`.

| Run | Bear | Base | Bull | Weighted | Start range | Word |
|---|---|---|---|---|---|---|
| 1 | $0.82 | $3.84 | $13.84 | $3.73 | $3.09 to $4.92 | Start buying |
| 2, change 1 | $0.82 | $3.84 | $13.72 | $3.71 | $3.08 to $4.89 | Start buying |
| 3, change 2 | $1.10 | $3.84 | $13.72 | $3.86 | $3.19 to $5.09 | Start buying |
| 4, change 3, and change 1 finished | $1.10 | $3.83 | $13.69 | $3.85 | $3.18 to $5.08 | Start buying |
| 5, change 4, kept | $1.10 | $3.83 | $13.69 | $3.85 | $3.50 to $5.39 | Start buying |

1. **Bull share sales in 2028: from $70M to $130M.** The bull's share count grew only 1.17 times. The guide asks for 1.2. I first tried $120M, which fell just short. This lowers the bull.
2. **Deeper cuts in the bear from 2028.** In run 1 the bear lost money and sold shares every year to 2036. The brief says a board does not do that. Factory cost in 2031 goes from $37M to $27M, office from $53M to $38M, research from $8M to $5M. This raises the bear by $0.28.
3. **Labor and factory cost in the fourth quarter of 2026: from $16.8M to $18.3M, all cases.** York guides to a loss a little larger than in the third quarter. Run 1 had a smaller one. This lowers all cases by up to $0.01.
4. **The size of the big idea: an error of mine.** The model multiplies operating profit, and I had typed a multiple of sales (3.2). The right figure for the same 3.19 times sales at a 12% margin is 26.6 times operating profit. The idea's worth today goes from $2.15 to $17.87. This lifts the top of the range by $0.31.

**Net effect: up.** The weighted value rises by $0.12 and the top of the range by $0.47. The word was Start buying in every run. I saw the results before I made changes 1 to 4. Each one fixes a broken rule or an error, but a reader should know that the two large ones both raise the range.

**What I left alone, though it looks kind.** The three cases average 2.2 times today's price in 2031, against 1.5 in the record. The bull ends at 7.6 times, against 6.1 for the winners in the record. The base gets 2.6 times sales while it still shows a loss after write-offs.

**Test of the big idea.** Its two points back in the bull: $3.37 to $5.39, same word. With the multiples of real makers and no idea, the top is $4.21, same word. At a flat 1.5 times sales it does decide: Watch with it, Avoid without it, by one cent.

## Part 3. Inputs checked against filings, 26 December 2026

The filing is the 10-Q for 30 September 2026, 0001628280-26-073533, read from the SEC data file. $M unless stated.

| Input | In the model | In the filing | Match |
|---|---|---|---|
| Sales, third quarter | 84.171 | 84.171 | Yes |
| Cost of sales, third quarter | 68.652 | 68.652 | Yes |
| Selling and office, without stock pay | 50.276 | 50.276 | Yes |
| Research, third quarter | 9.521 | 9.521 | Yes |
| Net loss, third quarter | -807.398 | -807.398 | Yes |
| Cash from operations, nine months | -248.397 | -248.397 | Yes |
| Equipment, nine months | 7.620 | 7.620 | Yes |
| Goodwill | 322.499 | 322.499 | Yes |
| Stock | 50.903 | 50.903 | Yes |
| Total assets | 1,426.111 | 1,426.111 | Yes |
| Equity | 1,080.898 | 1,080.898 | Yes |

Read on the filing's own pages, not in the data file: cash 308.939, unpaid bills 29.816 and work not yet billed 150.967, advances 41.210, loan 147.188 owed (146.215 on the books), 135,212,148 shares, 1,776,030 restricted shares, 1,026,977 stock units, and the bank's test of 426.90 for March 2027. All match the model.

**Not checked at the source:** the yearly accounts for 2023 to 2025. The SEC data file holds only quarterly reports, so I took the yearly lines from a data service. The fourth quarter of 2025 is the year less nine months. York moved $10.0M of deal cost between lines in that year, so that quarter shows minus $10.0M in other operating items.

**My own estimates, not in any filing:** the split of signed work by program, the split of overhead from wear and write-offs, all sales of the bought companies, and the government share of the first and second quarters of each year.

## Part 4. After two outside readers: inputs written before the last run, 26 December 2026

| Input | Before | Now | Evidence |
|---|---|---|---|
| Price of a new satellite, all cases | $11.0M, $12.0M and $12.5M | $10.9M, up 2% a year | York's Tranche 2: 62 Alpha at $9.95M and 10 Gamma at $17.0M. Gamma is a dearer type, with four laser links and a tactical payload. It is 14% of the 72. The mix is $10.93M. All five York awards give $10.8M a satellite. Up 2% a year: $9.4M in 2020 to $9.95M in 2023 |
| Base overhead | Cut by a quarter by 2028 | No cut: fourth-quarter pace, then up 3% a year | York announced none. It says that the cost of the bought companies should fall a little in 2027, with no figure |
| Base labor and factory | $67M in 2027, $65M in 2028 | $73M in both, then rising with sales | Fourth-quarter pace |
| Bull overhead | $134M office, $34M research in 2027 | The same | Kept. York says that office and research cost of the bought companies falls as they turn stock into sales. That happens in this case |
| Bear orders | 3, 6, then 8 satellites a year | 4, 8, then 12 | The guide's row for a cheap, larger loss-maker is 0.54 to 0.80 of today's price. The bear stood at 0.47. The guide says to look at sales first. York shipped about 21 a year. Secret work (five or more) and 12 to 13 translator satellites shared by five firms are open to it |
| Bear, other orders and overhead | $40M; $38M office in 2031 | $55M; $45M office | Goes with the higher sales. The first reader called $38M severe |
| Cost in the fourth quarter of 2026 | Loss of $27.2M in the base, $22.9M in the bull | About $28.5M in base and bull. The bear stays at $33M | York: slightly larger than $27.6M. In the bear York misses its own forecast |
| Real makers test | 0.8, 1.5 and 3.3 | The middle of six deals in every case: 1.7 | I add Lanteris (1.27) and Blue Canyon (3.9). Ball Aerospace (2.5) is left out, because it is also a maker of sensors and weapons parts. With it the middle is 2.2 |
| Chance of a good forecast by case | 5%, 30%, 75%, idea 80% | 15%, 30%, 65%, idea 70% | York's last first forecast was a third too high |
| Odds of the cases, orders in base and bull, multiples rule, weights, discount rate | | No change | |

**Results.** Weighted value $3.85 to $3.05. Start range $3.50 to $5.39, now $2.79 to $4.45. Word: Start buying both times. The stricter test goes from Start buying to Watch.

| Decision, undone alone in the new model | Weighted value moves back by |
|---|---|
| Satellite price | +$0.43 |
| Overhead and factory cut in the base | +$0.43 |
| Bear nearer to the record | -$0.17 |
| Fourth-quarter cost | +$0.01 |
| Together, with their overlap | +$0.80 |

I made one run, then set the fourth-quarter cost, which was already in the table above. It moved the value by $0.01. I changed nothing after that.

**One conflict I leave open.** The brief says that a board does not sell shares for years to stay alive. With no cut, the base does so until 2033. I follow the evidence that no cut is announced, and show the cut as a test ($3.16 to $4.99).

**Where a reader was wrong**

1. Both use $11.5M as SpaceX's price for a rival satellite. The [source](https://www.quiltyspace.com/post/welcome-to-the-space-x-data-network) gives it for small relay satellites for missile tracking, sold off a running line, and gets about $25M for the later ones. It is no price for York's kind. My first version made the same mistake.
2. Reader 2 counts $0.80B a year as satellites to buy. The same source says that this line pays for development by new makers, and shows no path to production.
3. Reader 1 asks for the base at $11.0M to $11.5M. York's own mix gives $10.9M, so I went lower.
4. Reader 1 takes 1.5 as the middle of the deals. With Lanteris and Blue Canyon, which reader 2 found, it is 1.7.

**Corrected facts.** The [annual report](https://www.sec.gov/Archives/edgar/data/2086587/000162828026019923/yorkspacesystemsinc10-k.htm) shows operating losses of $46.142M (2023), $91.966M (2024) and $70.664M (2025). The fourth quarter of 2025 is $17.1M. The model, `research.md`, `facts.csv` and `quarters.csv` now agree. The statement in Part 3 that $10.0M of deal cost moved between lines was wrong: York shows it on its own line.
