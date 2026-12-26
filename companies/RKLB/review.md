# Skeptic review of RKLB and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base-case DCF and five-year return independently and matched the workbook, then raised 15 objections. Value moved from $17.65 to $14.70 (weighted) and the buy price from $13.24 to $11.02.

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | 22x exit multiple also applied to slow-growing Iridium | Right | Exit multiples are now blended: Iridium 8x to 11x, the rest 22x to 28x. Bear uses 8x. Both methods are shown in the memo |
| 2 | Debt tags missed by the data script, hidden in other liabilities | Right, serious for other companies | Tags added, and a warning prints if any reported debt is larger than model debt. RKLB history now includes the converts |
| 3 | "A year behind plan" was not true by 2029 | Right | Flights now run a full year behind (1 in 2028, 3, 5, 8 ...) |
| 4 | 13 Neutron flights in 2031 was too many | Right | Now 8 |
| 5 | No case reaches today's price; bear DCF not disclosed | Partly right | Memo shows what a 5% chance of a $150 outcome does, and says the bear cash flow value is about zero. I did not add a fourth case |
| 6 | Buy price below a low sum of the parts | Fair | Memo gives both: about $14 at low peer multiples, $11 with a full margin of safety |
| 7 | Fade years discounted at year end while forecast years are mid-year; terminal inputs too harsh | Right | Engine now uses mid-year timing throughout; base terminal margin 22%, return on new capital 28% |
| 8 | Reverse DCF assumed twice the capital need of the base case | Right | Now matches the base case. Required growth falls from 36% to 31% a year |
| 9 | 2027 EBITDA gap with consensus not stated | Right | Stated in the memo and in the Guidance tab |
| 10 | Capped calls left out | Right | About $155M added to other claims |
| 11 | Shares issued at prices the case contradicts | Right | Price path now follows each case's own year-5 and year-10 prices |
| 12 | Acquired intangibles treated as tax deductible | Right | New input; 10% deductible for RKLB |
| 13 | Space Systems growth drops from 43% to 5.5% without a reason | Right | Bookings smoothed; growth is now 44%, 19%, 14% |
| 14 | Iridium EBITDA and network timing stated too firmly | Right | Forecast labelled, trailing figure added, open question noted |
| 15 | Pre-mortem and a multiple did not match the model | Right | Both rewritten from model numbers |

**Strongest argument against my verdict, which I accept as unresolved:** almost everything depends on margins after year ten and a launch rate nobody can know. Buyers are paying for an outcome I give no weight to.

## 26 December 2026: sale multiples by one rule

The project now sets every company's sale multiples with one formula, fitted on past prices, times an industry ratio (`shared/MODEL_GUIDE.md`). The inputs were written in `data/processed/multiple_inputs.json` before the run. The table above keeps the older numbers.

| | Before (price $57.40) | After (price $56.44) |
|---|---|---|
| Sale in 2031, times sales: bear / base / bull | 1.92 / 4.26 / 8.03 (8, 15 and 22 times EBITDA) | 1.66 / 3.37 / 6.06 |
| Value: bear / base / bull | $2.86 / $12.67 / $39.97 | $1.96 / $10.88 / $34.18 |
| Weighted, and with 5% odds of a second SpaceX | $14.70, $18.88 | $12.42, $15.65 |
| Start buying | $16.96 to $22.62 | $13.45 to $17.93 |
| Buy more | $12.76 to $16.96 | $10.85 to $13.45 |
| Shares in 2031 against today: bear / base / bull | 1.09 / 1.03 / 1.02 | 1.57 / 1.30 / 1.20 |
| Word | Avoid | Avoid |

- **Industry ratio.** Thirteen space, satellite and defense firms sell at 1.17 times their own formula value. That adds 5%.
- **New shares** are priced at the lower of the market path and the case's own worth. In base and bull they take about $0.10 off the weighted value.
- **Bear.** Stock pay and share sales now fetch about $2 a share, so the count rises 1.57 times. That takes $0.25 off the weighted value. The bear's price in five years is 4% of today's, against 8% for past stocks that started above 20 times sales. A little harsh. I leave it.
- **Big idea.** Its share count follows the base case plus 15%, as before: 1,150M, not 900M. It is now worth $77 a share today, not $98.
- **Test with my own peers' multiples:** weighted $14.16, or $17.30 with the big idea; range $15.29 to $20.39. Avoid.

**A doubt I did not act on.** Iridium's network must be replaced after 2031, and the formula cannot see that bill. Valuing Iridium at 8 times EBITDA would not change the word.
