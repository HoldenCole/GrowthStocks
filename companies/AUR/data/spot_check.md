# Aurora: inputs, rules and checks

## Part 1. Written before the first run, 26 December 2026

**What each case means.** Bear: a share is worth half of today or less in five years. Base: more than half and under three times. Bull: three times or more.

**Odds.** Two lists are counted with the rule above (`similar.py`). List 1 is 24 like companies: 87.5% bear, 12.5% base, 0% bull. List 2 is 114 loss-makers worth $4B to $12B: 37%, 48%, 15%. The plain average is 62%, 30%, 8%. I move four points from bear to base and leave the bull alone. The big idea gets 1%, taken out of the bull.

- Why move at all: Aurora already runs on highways with nobody inside for pay, can sell shares on any day, and list 1 starts near a market peak.
- Why not more: of nine goals set more than a year ahead, six were missed or already cut, one was beaten and two are open. (Wording corrected after the run; the odds did not change.)
- The rough sum's 8% bull happens to match the count. I had no reason to go above it.

**Inputs.** Every input with its reason sits in the config and is saved as it stood before the first run in `data/processed/inputs_model_first.csv`.

**Share sales.** Market path in even yearly steps from today to the case's own 2031 price. Cash sales 10% under it. Stock pay at the path itself, bringing in no cash. Solved by `path.py`.

**Weights.** Base and bull: half on 2031, half on 2036. Bear: 2031 only, not under the 8% that failed like companies were worth on average.

**Multiples.** Project formula with the peer ratio. Half of it in the bear. One test with my own named peers: Mobileye, WeRide, Ouster.

**What I would change after a run.** Only errors, broken checks, or a number that breaks a guide rule. Each change goes in part 2 with the word before and after.

**February event, set before its ranges were run.** Good: the report says over 200 trucks by 28 February, or clearly on the way at about 20 a week, and keeps the goal of about 1,000 by the end of 2027. Chance of that: bear 30%, base 45%, bull and big idea 75%, or 39% in all. Reasons: one of four goals due within a year was met on the date then given. My base has 160 trucks at the end of March, so good news is a surprise in the base too.

## Part 2. What I changed after the first run

| Run | Bear | Base | Bull | Weighted | Range | Word |
|---|---|---|---|---|---|---|
| 1 | $0.16 | $3.21 | $16.66 | $2.35 | $2.25 to $3.00, with the idea at 1% | Watch on price |
| 2 | $0.16 | $3.21 | $16.05 | $2.31 | $2.21 to $2.94, with the idea at 1% | Watch on price |
| 3, kept | $0.16 | $3.21 | $16.05 | $2.31 | $2.04 to $2.72, without the idea | Avoid on price, Watch for the February report |

1. **Bull share sales, 2027 and 2028: from $700M and $500M to $1,400M and $1,700M.** The bull's share count grew only 1.13 times. The guide asks for about 1.2 even in the best cases. This lowers the bull.
2. **The big idea is out of the range.** Its 1% alone turned Avoid into Watch. The guide says to leave it out then. This lowers the range.
3. **Words only.** I first wrote that no goal set over a year ahead was met. The list shows six missed or cut, one beaten and two open. I also took out a truck sales figure, a miles-per-driver figure and a claim about the 24 like companies that I had no source for. No number in the model changed.
4. **The February odds** were set after run 2 and before any event range was run. The rough sum had 54% for good news. Mine are 38%.

A row key was renamed before the first run finished, because two rows shared a name. The first build used placeholder multiples and share prices. Run 1 is the first one with the solved values.

**What I left alone.** The bull ends 2031 at 8.5 times today's price. The best of the 114 past loss-makers made 7.0 times. I saw this after the first run and did not change the case. Held at 7.0 the weighted value is $2.12 and the word stays Watch for the report.

## Part 3. Inputs checked against filings, 26 December 2026

The 10-Q is 0001828108-26-000094, for 30 September 2026. $M unless stated.

| Input | In the model | In the filing | Match |
|---|---|---|---|
| Cash and short-term investments | 1,034 | 141 + 893 | Yes. The project's reader missed the 893, so I fixed it in model.py |
| Loans | 0 | None | Yes |
| Class A shares, 21 October 2026 | 1,730.329M | 1,730.329M | Yes |
| Class B shares | 290.118M | 290.118M | Yes |
| Options | 77M at $2.26 | 77M at $2.26 | Yes |
| Sales, third quarter | 3 | 3 | Yes |
| Cost of revenue, third quarter | 8 | 8 | Yes |
| Research, third quarter | 203 | 203 | Yes |
| Selling and overhead, third quarter | 49 | 49 | Yes |
| Operating loss, nine months | 767 | 767 | Yes |
| Stock pay, nine months | 160 | 160 | Yes |
| Tax paid on staff shares, nine months | 67, or 42% of stock pay | 67 | Yes |
| Cash used in operations, nine months | 554 | 554 | Yes |
| Capital spending, nine months | 92 | 92 | Yes |
| Plant and equipment | 189 | 189 | Yes |
| Total assets | 2,007 | 2,007 | Yes |
| Equity | 1,796 | 1,796 | Yes |

**Not in the share count:** 109M unvested stock units. The forecast counts stock pay in full, as a cost and as new shares.
**My split, not in the filing:** $95M of the plant is trucks and kits.

## Part 4. Fourth run, after the outside review (written before the run)

The reader's values were known to me when I wrote this, so the choices are not blind. The run is done once and the word stays as it comes.

1. **Odds: bear 58%, base 34%, bull 8%.** This corrects a slip. Part 1 gave the bull 8%, with 1% of it lent to the big idea. When the idea left the range, the point did not go back. The exact count is 7.46%, so the range at 7.5% is shown too.
2. **February test: one number.** Good means 150 or more trucks working with nobody inside, as reported with or by the February results or the statement on the 28 February deadline, whichever comes last, and no later than 15 March 2027. No count by then is weak. Ranges are in the money of 15 March 2027.
3. **February odds: bear 20%, base 35%, bull 70%, or about 29%.** On a straight line between quarter ends, my base has about 121 trucks on 28 February, the bear about 79 and the bull about 151. So 150 would be a surprise in the base. Against that, Aurora reset one near date before, April 2025, and kept it within a day. The earlier 38% rested on a softer test. **If one count tells little:** 25%, 33% and 42%, with about the same total chance.
4. **Inflation.** Prices, claims, roadside help, network and research are typed year by year in dollars of that year, so inflation is inside them. The discount rate (12%, built on a Treasury yield) and terminal growth (3%) also include it. **One line did not: the yearly cost of a remote seat stayed at $450,000 to 2036.** It now rises 3% a year after 2026.
5. **Kept:** price a mile, the 8% share of truck makers, the bear floor of $0.29, the peer cut in 2036. Each is in the test table.

**Result of the fourth run, kept:** bear $0.16, base $3.01, bull $15.84, weighted $2.39, range $2.12 to $2.88. Watch on price. At a bull of 7.5% the range is $2.06 to $2.79 and Avoid on price by one cent. After a good count $3.94 to $5.49, after a weak one $1.40 to $1.87. Undoing one change at a time: odds back to 59, 34 and 7 gives $2.23; staff pay flat gives $2.47.

**Corrections to parts 1 and 2:** of nine goals set more than a year ahead, five were missed or cut, one was delayed, one asking price was raised and two are open. Of five goals due within a year, one was met.
