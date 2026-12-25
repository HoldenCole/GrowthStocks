# Skeptic review of 304360 and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader raised 15 objections, most of them about odds and about what a buyer would pay. I checked each one at source. The verdict stays Avoid. The day after a BlueRock win remains a close call.

| Per share, won | Before | After |
|---|---|---|
| Bear / base / bull value | 274 / 1,517 / 13,979 | 183 / 963 / 13,080 |
| The same, if TED-A9 reaches the market | 906 / 4,337 / 39,671 | never does / 2,851 / 36,328 |
| The same, if it does not | not shown | 183 / 811 / 3,594 |
| Weighted value | 3,263 | 3,152 |
| Weighted value if TED-A9 reaches the market | 9,325, wrongly averaged | 23,233 |
| Chance it does, as the value uses it | 7.2%, while the memo showed 12.1% | 9.5% |
| Weighted value, with my odds of the big idea | 3,952 | 3,832 |
| Start buying | 3,234 to 4,675 | 2,986 to 4,584 |
| Buy more | 2,426 to 3,234 | 2,240 to 2,986 |
| Start range the day after a BlueRock win | 13,772 to 19,200 | 11,853 to 17,819 |
| Weighted return a year, 5 years / 10 years | -23% / -8% | -24% / -8% |

The price is ₩20,100, the close of 23 December and the last one in the price file. The dossier quotes ₩20,350 for the 24th. Every signal here is the same at that price. All inputs and their evidence were written into `data/spot_check.md` before the first revised run and changed together.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | "If approval were certain, ₩9,325" is wrongly averaged | Right, my error | Wins are averaged by each case's own chance, with money counted. Bear drops out. Win, failure and weighted value tie in every column, and the workbook tests it. The old headline is gone | 9,325 to 23,233. Certain approval now makes today's price a buy |
| 2 | The buyer ignores what the drug is worth | Right, my error | The buyer works out the worth on that case's patients, prices, margin and odds, less the rest of the trial. Buyer and holders halve the gain | Buyer pays US$236M / 405M / 950M to none / about 0 / 509M. Twice the patients now moves base |
| 3 | The memo shows 12.1% and the value uses 7.2% | Right, my error | Money is a step of its own. Published rates already hold drugs dropped for commercial reasons, so I take those out of the trial steps. A typical nerve drug run through the chain gives back 12.3% | Before money 12.1% to 14.2%. With money 7.2% to 9.5% |
| 4 | The dated-event call hangs on a hair | Right | I applied the clause as written to the new numbers. The top of that day's range stops 11% short of the price, so no Watch. The memo prints 11 variations, and three of them cross the line | Top 19,200 to 17,819 |
| 5 | Sizes of the earlier cuts were not given | Right | See "From the first draft" below | Growth: 1,226 off. Selling cost: 253 off |
| 6 | The yardstick for patients is ten years old | Right | 5,100 stimulator operations in 2019, not 3,700. Patients now follow one rule: Japan's forecast by people with the disease, the broker's early number, and the middle by ratio | US patients in 2036: 340 / 640 / 2,400 to 520 / 1,020 / 2,000 |
| 7 | New shares are sold far above what the case is worth | Half right | Kept, with a source, and shown beside the worth. Bull no longer sells at 1.45 times today | Bull sale price: 29,145 to 20,100. At own worth: 2,546 |
| 8 | No sourced case of what a leader's win does to a follower | Right | Six followers. Three were bought, two of them by a partner that held shares | Chance of a buyer 5 / 10 / 20% to 10 / 20 / 30% |
| 9 | The buyer list has no losers, and "none since 2022" is too broad | Right | Five that found no buyer are listed. EsoBiotec and Capstan are shown as a different field and not used | Wording and Deals tab |
| 10 | "Brain surgery" is too broad | Right | Now "cells, genes or proteins". The ultrasound trial is named | Wording |
| 11 | "Look again when a partner pays" cannot change the signal | Right | Removed. The triggers left are a BlueRock win, the price, and far more patients. The memo says partner terms matter only in base | Certain partner: 3,254 |
| 12 | The same facts set the odds and the case weights | Right, my error | The weights now stand for demand, price and who pays | 40 / 42 / 18 to 30 / 50 / 20 |
| 13 | How much leans on BlueRock | Right | Stated in the memo | 1,997 at 25%, 3,187 at 50%, 808 after a sure miss |
| 14 | Terms of the bond and the preferred are incomplete | Right | Read again at DART. The formula for cheap share sales is in the model. The company's right to buy back 30% is only mentioned | 7 off the weighted value |
| 15 | The sell trigger sits under the bear case | Right, my error | An issue price below ₩10,000. Base gets 13,668 and bear 7,538 | 7,500 to 10,000 |

**From the first draft.** It gave ₩4,721. Lower growth after 2036 took off 1,226. Higher selling cost took off 253. Interest counted twice, dates and working capital added 21. That made 3,263. This did decide the dated-event clause: with the first draft's growth and costs in today's model, the day's top is 25,325, above the price. So I set both again on evidence. Eight real launches grew 12% a year in the middle in later years, which is my base, and the second best grew 18%, which is my bull. Five sellers spend 38% to 76% of sales on overhead, and my bull has 40%. The first draft had 26%.

**What moved the value most.** Each step is added to the one before, so the order matters a little.

| Step | Change in weighted value |
|---|---|
| Buyer price follows what the drug is worth | -824 |
| Later growth, on eight real launches | +648 |
| Case weights | +321 |
| Bull's 2027 share price, 1.45 to 1.00 times today | -299 |
| One chain of odds | +110 |
| Patients | -106 |
| Chance of a buyer | +45 |
| Price formula in the bond and the preferred | -7 |

**What I changed after seeing a first result.** No main input moved. The big-idea odds (1.3% to 1.1%) and shares (30M to 26M) followed a rule I had written down beforehand. That took 15 off the top of the start range. I also fixed a fault in the new code: in bear a buyer came for a drug worth nothing. That took 1 off the weighted value.

**Also new.** `event.json` holds the BlueRock date, my 27% and both ranges. The growth test is stated both ways. All sales grow 11% a year in bull over five years and 23% over ten. TED-A9 alone grows 32% a year over its first ten full years.

**What I rejected.** The call to sell the 2027 shares at each case's own value (7). Korean rules price a sale off the market, and professional buyers paid ₩28,266 in April 2026. Selling at own worth would take 606 off, so keeping the market price helps my result. I did not simply set my chance to the published 12.3% (3). The model shows that nobody pays in bear and only half the time in base, so I argue for 9.5%. I did not take ViaCyte's US$320M as every buyer's price (8). It would be more than the drug is worth in bear and base. It is a line in the tables.

**Not confirmed.** Whether Prothena, Acumen or Sernova ever had an offer: I found none. The Capstan and EsoBiotec terms were read in news and search extracts. The share-sale rules were read in Korean broker and press extracts, not in the regulation. The trial's cost, control group and dose cost are still not published by the company.

**Strongest argument against my verdict, which I accept as unresolved:** the call depends on inputs nobody can pin down. If TED-A9's own trial odds are 1.3 times mine, or patients are twice mine, the range after a BlueRock win passes today's price and the signal would be Watch. And if BlueRock wins and a buyer is then certain to pay US$319M, about what ViaCyte fetched, today's price is fair.
