# DUG: the last two runs, and the skeptic review before them

## The last run: the price of new shares, 26 December 2026

The guide now says at what price a case sells shares. Sales that fund a need in the case's own cash plan go at the market path less 13%. Shares added only to match the record, and stock pay, go at no more than the case's own worth. I wrote the inputs down in `data/processed/final_inputs.json`, ran once and kept it. **The word stays Start buying, now by seven cents. The evidence still cannot separate it from Watch.**

| Per share, A$ | Run before | Now |
|---|---|---|
| Bear / base / bull value | 0.19 / 1.25 / 3.45 | 0.30 / 1.24 / 3.44 |
| Weighted value | 1.32 | 1.35 |
| Start buying | 1.11 to 1.72 | 1.15 to 1.77 |
| Buy more | 0.84 to 1.11 | 0.86 to 1.15 |
| Stricter test: value, start range, word | 1.18, 0.99 to 1.56, Watch | 1.20, 1.01 to 1.58, Watch |
| Return a year, 5 years: on the average price / average of the three | 12% / 3% | 13% / 6% |
| Chance of losing half | 20%, by hand | 20%, from half.py: 26% from my cases, 10% from past companies that earn money |

- **Which sales fund a need.** I took every planned sale out. The bear's cash falls to A$0.1M in FY27 and minus 11 in FY28, so both its sales fund a need. Base never falls below 13.4 and bull never below 18.9, so theirs only match the record. Counting their first sale as a need would add one cent.
- **The bear's path.** Its hand-made early drop is gone. The price now falls in even yearly steps to A$0.65. Its sales go at A$1.22 and A$1.01, and its shares grow 1.5 times. It keeps 38% of today's price; the record gives 46%.
- **What the change was worth:** +0.03 on the value, +0.05 on the top, all from the bear. Stock pay at own worth takes about half a cent off base.
- **If the bear sold at its own worth** the top would be 1.67 and the word Watch.
- **Under the old rule for sale prices** (square root with the oil peers) the value would be 1.25, the top 1.60 and the word Watch. That rule change still decides the word.

---

## The run before: three fixes and the industry ratio, 26 December 2026

Four changes, written down in `data/processed/final_inputs.json` and `industry_peers.csv` before the run, made together, one run, nothing changed after. **The word stays Start buying, by two cents. The evidence cannot separate it from Watch.**

| Per share, A$ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.35 / 1.27 / 3.08 | 0.19 / 1.25 / 3.45 |
| Weighted value | 1.31 | 1.32 |
| Start buying | 1.10 to 1.73 | 1.11 to 1.72 |
| Buy more | 0.83 to 1.10 | 0.84 to 1.11 |
| Stricter test: value, start range, word | 1.19, 0.99 to 1.59, Watch | 1.18, 0.99 to 1.56, Watch |
| Return a year, 5 years: on the average price / average of the three | 11% / 6% | 12% / 3% |
| Chance of losing half | 20% | 20% (from the record, not from the model) |

Sizes are measured by taking each change back out of the final model.

| Change | What I did | Value / top |
|---|---|---|
| 1. Fresh lookup | The formula now uses the lines the model really has for 2031: 2.89 in base, 4.33 in bull, before the industry ratio | +0.04 / +0.06 |
| 2. Outside owners in Malaysia | Counted once. The US$0.82M of FY26 came after Malaysian sales had risen 2.5 times, so doubling it counts the rise twice. But it is net of losses in Brazil, where outsiders held 20% until DUG bought them out. Their balance in Malaysia alone went from US$0.47M to US$1.17M in two years. So their FY26 share was between 0.82 and 1.21. I take 1.02, times ten in base | -0.01 / -0.01 |
| 3a. Share count | DUG's own record: 99.47 million in June 2021, 135.51 million in June 2026, 1.36 times. Base and bull now do the same and reach 184.6 million in 2031. The FY28 sale keeps its weight (60% in all); the FY30 sale makes up the rest | -0.05 / -0.12 |
| 3b. Price of new shares | Never above the case's own worth, in all three cases. Exception from the brief: the bear's first sale is months away and follows the market | -0.07 / -0.09, of which the bear -0.04 / -0.05 |
| 4. Industry ratio in place of the square root | Eight oil-service names at 0.66 of the formula, five computing hosts at 0.75, weighted 75 to 25 by my 2031 sales: 0.68. To the power one third, times 0.88. Multiples 1.72, 2.65 and 3.85 (were 1.92, 2.44 and 2.97) | +0.11 / +0.17 |

**The rule change carries the word.** With changes 1 to 3 alone the value would be 1.21, the top 1.55 and the word Watch.

Points a reader should know:

- **The bear was then darker than the record** (settled in the last run). It kept 23% of today's price in five years; the record gives 46%. Its second sale, A$35M at its own worth of 21 cents, takes the count to 2.5 times. If the bear sold at the market path, the bear would be 0.31, the value 1.36 and the top 1.77. If its first sale were also held to its own worth, the top would be 1.68, Watch.
- **The bear priced as a loss-maker** (0.5 times the formula) is a judgment and stays out: value 1.27, top 1.66, Watch.
- **The bull sells A$161M of shares in FY30**, more than it needs. It is there only to repeat the count. With 1.2 times in the bull the top is 1.77. With the guide's 1.3 in base and 1.2 in bull it is 1.78.
- **Peers' margins are as published.** TGS, Pulse and the computing hosts leave wear on machines or surveys out of cost of sales, which makes their ratio look lower. The source does not split out capitalized development for OVHcloud and IONOS. Pulse has no forecast, so I took flat sales next year.
- **CoreWeave and DigitalOcean lease most of their halls**, so taking leases off moves them a lot.

What turns the word is in the memo, on the first page and in "What flips the word".

---

## Skeptic review of DUG and what changed then (two runs back)

A fresh reader attacked the draft in both directions. Full text: `data/skeptic_raw.md`. They found the leases, the unpaid machines, the tax rule and the costs sound. They raised nine points. I checked each at source, wrote every input down in `data/processed/revision_inputs.json`, and then ran once. **The word goes from Watch to Start buying, by three cents.** I kept it as it came. The reader's own word is Watch, by four cents.

| Per share, A$ | Before | After | The reader's |
|---|---|---|---|
| Bear / base / bull value | 0.24 / 1.15 / 2.89 | 0.35 / 1.27 / 3.08 | 0.30 / 1.25 / 3.06 |
| Weighted value | 1.18 | 1.31 | 1.28 |
| Start buying | 0.99 to 1.55 | 1.10 to 1.73 | 1.09 to 1.66 |
| Buy more | 0.74 to 0.99 | 0.83 to 1.10 | 0.82 to 1.09 |
| Stricter test: value, start range, word | 1.05, 0.87 to 1.41, Watch | 1.19, 0.99 to 1.59, Watch | |
| Return a year, 5 years: on the average price / average of the three | 9% / 2% | 11% / 6% | |
| Chance of losing half | 8% or 29% | 20% | about 18% |

Sizes below are measured by taking each change back out of the final model.

| # | Point | Verdict | What I did | Value / top of start range |
|---|---|---|---|---|
| 1 | The 2031 sale multiple decides the word, and the evidence pulls both ways | Right | Kept 2.50x and 3.03x. Added a second leg: each line priced on its own peers gives 2.5x to 2.7x. I opened the five computing hosts' pages. The memo shows both other readings: peers adjusted for growth, top 1.92, Start buying; peers' 14.1 times operating profit, top 1.47, Watch | 0 / 0 |
| 2 | Survey spending is close to a double count | Right | The FY26 report has no survey asset and US$0.7M of intangibles. My cash costs follow the July to October pace, staff included. Up-front spending is 15% of survey sales in base and bull (was 30% and 25%), and half of before in the bear. At 0%: 1.41 and top 1.83. At 30%: 1.21 and top 1.63 | +0.09 / +0.09 |
| 3 | The bear leans on a wrong sentence about the research credit | Right, my error | The credit sits in income and again in the tax charge. Without it, profit before tax is US$4.3M, tax US$1.6M and profit still US$2.6M. DUG earned in FY26. It lost money in 4 of 7 years, so I weight the small loss-maker row 4/7 and the earner row 3/7: 46% of today's price, or A$0.78. My bear had A$0.43, so I moved it: a third of PETRONAS stays, fixed costs are 12% lower from FY29. It came out at A$0.76, not tuned. One chance of losing half: 20% | +0.03 / +0.05 |
| 4 | Two methods far apart | Right | No change to the weights. The memo now shows 22 times operating profit against 14 for the peers | 0 / 0 |
| 5 | The big idea was cut after a run | Right | Stays at zero. The memo says it was cut after a run in which it alone made the word Start buying. Its size and value stand apart. At 2% it would add 0.08 and lift the top to 1.80. It does not decide the word today | 0 / 0 |
| 6 | Share sales are certain in the model but 60% in the memo | Right | 60% in all means certain in the bear and 38.5% in base and bull. Planned sales count at 38.5%. The base sale in FY31, the year it is priced, moves to FY30. Prices are in the memo. Averaging full runs with and without the sale gives the same values within a cent | +0.03 / +0.06 |
| 7 | The market excuse for falling imaging is out of date | Right, my omission | Added Viridien's 3% growth in the latest quarter, and that TGS's 65% is counted as if its merger had always been in place. The base share of 6.6% stays: it comes from the orders of July to 12 November, so the 22% fall is in it. At FY26's 5.2%: 1.11, top 1.51, Watch | 0 / 0 |
| 8 | Money that is not DUG's | Right in part | Cegal's sales (2.4% of base, 2.0% of bull, 2.3% of bear) no longer get a multiple. The memo says about US$8M of the US$103.4M is Cegal's. I left the outside owners' claim in Malaysia as it was | -0.02 / -0.03 |
| 9 | The first pages mislead | Right | The cash sum starts from US$20.9M of operating cash. Both returns are shown. The history of the word moved to the back | 0 / 0 |

The bear's multiple is a lookup from its own growth and margins. These changed with the costs, so I read them off, looked up 1.92x (was 1.83x), and only then read a value.

### Found after that run, all settled in the last run except the fourth

| Finding | Size: value / top | Direction |
|---|---|---|
| Lower survey wear lifts the margins that go into the formula. A fresh lookup gives 2.50x and 3.02x on all sales, not 2.44x and 2.97x | +0.02 / +0.02 | Up |
| The outside owners in Malaysia may be owed twice as much, because that unit's sales rose 2.5 times | -0.04 / -0.04 | Down, to Watch by one cent |
| Base and bull shares now grow 1.12 and 1.11 times in five years, under the 1.2 the project's rule asks for. If the sales were certain | -0.03 / -0.07 | Down, to Watch |
| The record places DUG between two rows. If its bear were priced as a loss-maker (0.5 times the formula) | -0.05 / -0.06 | Down, to Watch |

Three of the four point down, and each of those alone turns the word to Watch. Start buying by three cents is not a firm call.

**Not confirmed.** What shared surveys cost, and how the outside owners' share will grow.

**Strongest argument against my word, which I accept as unresolved:** on profit and not sales, buyers of oil-service companies pay enough for A$1.14 a share, not A$1.31.
