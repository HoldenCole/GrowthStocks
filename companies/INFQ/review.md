# Skeptic review of INFQ and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. It raised 13 objections. I reopened the IonQ and D-Wave filings, the Commerce release and the base-rate table, and reran the model for each point that has a number. The verdict stays Avoid.

| | Before | After |
|---|---|---|
| Verdict at $9.11 | Avoid | Avoid |
| Odds bear / base / bull | 40 / 40 / 20 | 40 / 42 / 18 |
| Bear / base / bull value | $0.54 / $0.91 / $4.30 | $0.72 / $1.11 / $4.30 |
| Weighted value | $1.44 | $1.53 |
| My odds of the big idea | 4% | 2% |
| Fair value, counting the big idea | $2.16 | $1.88 |
| Start buying | $1.90 to $2.53 | $1.63 to $2.18 |
| Buy more | $1.48 to $1.90 | $1.30 to $1.63 |
| Base: cash flow value and year-five value | $0.10 and $1.72 | $0.37 and $1.34 |
| Five-year return on the weighted price | -18% | -20% (a sale is left out) |
| Enterprise value at today's price | 39.7 times sales | 40.4 times sales |

Effects below are changes in weighted value a share, each measured by undoing that one change in the new model. They overlap, so they do not add up exactly.

| # | Objection | Verdict | What I did | Effect |
|---|---|---|---|---|
| 1 | No case has a sale, and only the cheapest deal was shown | Right | Deal values confirmed in the filings: Oxford Ionics $1,589.7M, Quantum Circuits $538.5M ($256.0M in cash), Lightsynq $306.2M. All four deals are on the new Sale tab, in `research.md` and in `facts.csv`. Base and bear now carry a 25% chance of a sale at the end of 2028. That is close to the record: about 5% of US listed companies are bought in a typical year, or 23% over five years. The buyer pays $300M (base) or $150M (bear) for the business, plus the cash left on that day, less $60M for closing costs and losses until closing. The reader used $300M in both. I use less in the bear case, because a company that has lost NASA and the clock race is worth about what Vector Atomic was. In the bear case sale and break-up are separate outcomes with their own odds, and a check on the Checks tab proves the weights add up | +$0.18 |
| 2 | Big-idea odds of 4% are thin | Right | Now 2%. The idea needs 5% of computing and 10% of sensing at the top market figure. It needs 57% growth a year, and 2.1% of small companies beat 45%. The memo shows fair value at 4% ($2.24) and 10% as well | None on weighted value; -$0.36 on fair value |
| 3 | Bull odds and big-idea odds overlap | Right | The two points for the big idea now come out of the bull case: 18%, not 20%. Together they make 20% again. The reader suggested 16%, which matched the old 4% | -$0.06 |
| 4 | Base cash flow and exit values differ 18 times, and the memo hid it | Right | Both are now side by side in the memo with the reason. The base 2031 multiple falls from 5.2 to 3.8 times sales. At 5.2 a buyer would have earned about 1% a year to 2036. At 3.8 it is about 5%. The gap is now 3.6 times. I did not go to 2.3 times, the figure that gives a buyer 12%, because Teledyne, Mercury Systems and nLIGHT sell for about 5 to 7 times today, though all three have positive EBITDA. This is a judgment that favours the company | -$0.05 |
| 5 | The sell trigger fires in my own base case | Right, my error | The memo now states the forecast for the fourth quarter: about -4% as reported and 12% before stock pay. The trigger is now below 5% before stock pay. `catalysts.md` matches | None |
| 6 | Enterprise value leaves out $28.3M of tax owed | Right | Fixed in `model.py` without touching the engine: the tax comes off cash on ReverseDCF, Comps and BuyZone, and options are recounted at each BuyZone price. Growth the price needs rises by under one point | None |
| 7 | Commerce money is not all paid up front | Right. The release says part comes up front and the rest on milestones, with all shares issued on the award date | $40M in 2027 and $20M a year to 2030. The split is my assumption, because the release gives none. The engine issues shares with the cash, so base has about 21M new shares and not 12.9M. The change takes $0.04 off the base value | -$0.01 |
| 8 | Base never earns a profit, then earns 15% | Accepted in part | Base now has a cost review after the 2028 qubit goal: computing research 30% lower, administration 15% lower and a quarter fewer computers sold. I kept the 15% final margin and disclose the step. At 8% the base cash flow value is $0.06 and the weighted value $1.48 | +$0.03 |
| 9 | Stock pay is heavy and partly counted twice | Accepted in part | Base stock pay after 2028 is about 28% lower, because the 2026 awards are expensed by then and there are fewer staff. The rest of the double count, about $0.10 a share, stays and is now in the memo. I did not cut 40%: when shares fall, companies often have to replace stock with cash | +$0.03 |
| 10 | "About 5 times sales" for Vector Atomic is weak | Right | Memo and SumOfParts now show 5 times on one quarter's sales and about 15 times on average federal contracts. The high case uses 15 times | None on value; high sum of parts $7.03 to $7.10 |
| 11 | About $15M of signed work is unexplained | Right | A reconciliation on the Contracts tab ends in a line marked unknown: $15.0M. The memo lists it as not verified. Only $4.2M of all signed work is due after 2027, so it does not fill the 2028 gap | None |
| 12 | The bear case is closed in 2030 yet shows a ten-year return | Right | The memo shows "n/a, closed by 2030". The workbook still calculates it, and the weighted ten-year figure still includes it | None |
| 13 | Say what the buying range means | Right | The memo says the range is about net cash per share, gives base cash per share for 2028 and 2031, and says to reset the range after each report | None |

**Where I end up against the reader.** The reader expected fair value of $2.0 to $2.4. I get $1.88. The gap is mostly the big idea: at 4% odds I would get $2.24. The reader named 2% as one of two fixes, and I think it is the better one.

**New sensitivity.** With no sale at all the weighted value is $1.35. With a 50% chance it is $1.71. Everything kind together now includes a 50% chance of a sale at twice the price, and gives $5.48.

**Still not verified.** Revenue by business, clock volumes and how much NASA work is left are my estimates. The up-front share of the Commerce money, the Rydberg price and the $15M of signed work have no source. The takeover rate comes from the summary of a paper, not its tables, and it covers all listed companies, not quantum companies.

**Strongest argument against my verdict, which I accept as unresolved:** a sector buyer paying in expensive shares could bid above $9.11 at any time. That is a reason not to short the stock. It is not a reason to own it.

## 26 December 2026: the year-five sale multiple

A study of 1,864 past prices (`screen/frontier/multiples.md`, section 8) gave one formula for what buyers pay. It now holds for every company outside drugs. I wrote the inputs down before the run (`data/processed/multiple_inputs.json`) and kept what came out. Later the same day the project added one step, an industry ratio. Both runs are shown.

| Per share, US$ | Before today | Formula alone | Formula and industry ratio: now |
|---|---|---|---|
| Sale multiple 2031, times sales: bear / base / bull | 1.20 / 3.80 / 7.90 | 0.95 / 3.72 / 6.05 | 1.20 / 4.69 / 7.62 |
| Same, 2036 | 1.00 / 3.00 / 4.50 | 0.88 / 2.82 / 4.47 | 1.11 / 3.55 / 5.63 |
| Bear / base / bull value | 0.72 / 1.11 / 4.30 | 0.71 / 1.10 / 3.68 | 0.72 / 1.19 / 4.21 |
| Weighted value | 1.53 | 1.41 | 1.55 |
| Fair value, counting the big idea | 1.88 | 1.77 | 1.91 |
| Start buying | 1.63 to 2.18 | 1.50 to 2.01 | 1.66 to 2.21 |
| Buy more | 1.30 to 1.63 | 1.24 to 1.50 | 1.32 to 1.66 |
| Signal | Avoid, too dear | Avoid, too dear | Avoid, too dear |

**With my own named peers the word is also Avoid:** 1.53 weighted, top of 2.18. The blend by business stays on SumOfParts as that test.

**The industry ratio is 4.1, held to 2, so the factor is 1.26.** I took all eleven names in the peer table of this model and left none out. I had already seen most of their ratios when the step was added. The five makers of clocks, lasers and sensors alone give 1.97, almost the same factor. **I doubt this step here.** Quantum shares are priced on hope, and it lifts the value by $0.13. The rule asks for it, so it stays.

**The band is at its widest.** All three cases lose money in 2031. The quarter marks of past companies give a weighted value of 1.31 to 1.94.

**Bear factor 0.5,** because Infleqtion loses money on sales of $44M. The sale and the break-up in the bear keep their values. My bear ends at 9% of today's price. The record for companies above 20 times sales is 16%, and for small loss-makers 31%.

**Chance of losing half: about 40%,** the whole bear, because the stock sells above 20 times sales.

**Shares.** Base and bull already grew 1.36 and 1.28 times. The bear now grows 1.5 times. The extra shares are sold in 2031 at that year's price, so they change no value.

**Also moved: the price.** The last build used the close of 23 December, $9.11. The shared price file now holds 24 December, $9.36. Effect on the weighted value: less than 0.01.

**Seen and not changed.** The Commerce shares for 2028 to 2030 are sold at a market path that stays above what the case is worth. That adds about $0.03 to the weighted value.
