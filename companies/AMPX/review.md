# Skeptic review of AMPX and what changed

**The word stays Avoid. The start-buying range moves from $1.16 to $1.55 up to $1.31 to $1.79.** A fresh reader with no stake in the model reproduced my values to the cent. They sign Avoid but called my range a third too low, at $1.80 to $2.45. They were right on most errors. I settled every input first (`data/spot_check.md` part 5) and then ran the model. Full review: `data/skeptic_raw.md`.

| Per share, US$ | Before | After | Reviewer |
|---|---|---|---|
| Bear / base / bull value | 0.51 / 1.76 / 7.50 | 0.46 / 2.17 / 7.77 | 0.59 / 2.40 / 8.59 |
| Odds | 65 / 29 / 6 | 64 / 29 / 7 | 55 / 35 / 10 |
| Weighted value | 1.29 | 1.47 | 2.02 |
| Start buying | 1.16 to 1.55 | 1.31 to 1.79 | 1.80 to 2.45 |
| Buy more | 0.87 to 1.16 | 0.98 to 1.31 | 1.35 to 1.80 |
| Weighted return a year, 5 years | -19% | -17% | |
| After a strong March guide | 3.74 to 5.45 (12% chance) | 4.00 to 5.84 (9% chance) | 4.55 to 6.63 (12%) |
| Signal | Avoid | Avoid | Avoid |

| # | Objection | Verdict | What I did | Effect on 1.29 |
|---|---|---|---|---|
| 1 | A price gap was used as a cost gap for clean US cells | Right | Found a real cost gap: a Stanford cost model gives Korea 8% and the US 17% above China. I use 12% in every case, not 20% to 30%. No price rise is added | +0.14 |
| 2 | The bull rule files Tesla and Pure Storage as base, Plug as bear | Right on the first two, half on Plug | One rule: growth sets the case, a loss moves it down one. Main list 9, 4, 1. Wide list 104, 41, 12. No company added by hand. Plug stays a bear because it lost money | +0.07 |
| 3 | The March hurdle ignores how the company guides | Right | Hurdle $200M, with chances of 1%, 15% and 60%. `catalysts.md` now warns below $150M, not $200M. No `event.json`: a good guide does not reach the price | none |
| 4 | Peace, rivals and erosion cut the same price three times | Right | The extra price cut at a ceasefire is gone. Volume still falls | +0.07 |
| 5 | The sales multiple hides the margin | Right | The multiple now is 19 times EBITDA after stock pay of each case: 1.77 and 3.17 times sales. The memo shows five points of margin both ways: 1.22 to 1.74 on sales, 0.96 to 2.04 on EBITDA | +0.03 |
| 6 | Base gross margin ends below today's | Right | 30% in 2031, not 27%. It follows from points 1 and 4. I checked Enovix: 30.1% in the quarter, 22.3% for nine months | in 1 and 4 |
| 7 | Base sales slightly low | Kept | No new evidence. The memo says it is below the lowest broker, and why. Without the price cut, sales still rise to $394M in 2031 | none |
| 8 | A 50% sale in the bear has no source | Right | 22%, the share of the wide list. I found no source for a board that hands back cash | -0.11 |
| 9 | The list of changes does not add up | Right | The memo now has a table that does | none |
| 10 | Fremont's $13M is missing from a sale | Right | Added | +0.02 |
| 11, 12, 15 | Cash flow against exit, share sale and awards, big idea | Agreed as they are | Nothing | none |
| 13 | Working capital a little too kind | Half | A flat 36% would mean ever slower payers. I hold 108 days, the average of three quarters. Flat 36% would give 1.40 | -0.04 |
| 14 | The grant at nothing | Agreed | Nothing | none |

**My own changes in this round.** Freight now creeps up as a share of sales when prices fall, because it is paid by weight (-0.03). Makers absorb the same 77% of a price cut in every case (0.00). The base's operating margin after year 10 is 10%, the last year of the case (+0.03); I had written 9%, and corrected it after a run (+0.01 of that).

**What I did not take.** The reviewer's odds of 10% for the bull: the lists give 7% and 8%. Their slower erosion of the premium: SES AI triples and Enovix doubles its line by mid-2027, and I found nothing new against it. With their odds my cases give 1.79 and a top of 2.20.

**Where the gap to the reviewer lies.** A little over half is odds (1.47 becomes 1.79 with theirs). The rest is slower erosion, faster US volume and a slightly higher bull multiple.

## 26 December 2026: the year-five sale multiple

A study of 1,864 past prices (`screen/frontier/multiples.md`, section 8) gave one formula for what buyers pay. It now holds for every company outside drugs. I wrote the inputs down before the run (`data/processed/multiple_inputs.json`) and kept what came out. Later the same day the project added one step, an industry ratio. I ran the model once more with only that added.

| Per share, US$ | Before today | Formula alone | Formula and industry ratio: now |
|---|---|---|---|
| Sale multiple 2031, times sales: bear / base / bull | 0.60 / 1.77 / 3.17 | 1.22 / 2.64 / 3.80 | 0.97 / 2.10 / 3.02 |
| Same, 2036 | 0.60 / 1.30 / 2.00 | 1.37 / 2.36 / 2.80 | 1.09 / 1.87 / 2.22 |
| Bear / base / bull value | 0.46 / 2.17 / 7.77 | 0.56 / 2.75 / 8.76 | 0.52 / 2.37 / 7.57 |
| Weighted value | 1.47 | 1.77 | 1.55 |
| Start buying | 1.31 to 1.79 | 1.56 to 2.18 | 1.39 to 1.88 |
| Buy more | 0.98 to 1.31 | 1.17 to 1.56 | 1.04 to 1.39 |
| Signal | Avoid, too dear | Avoid, too dear | Avoid, too dear |

**With my own named peers the word is also Avoid:** 1.47, and 1.32 to 1.76.

**The industry ratio is 0.50, so the factor is 0.79.** I took all eleven battery makers this model had named before today and left none out. I had already seen most of their ratios when the step was added, so the fixed list is the safeguard, not my ignorance. CBAK, KULR and Ultralife have no forecast, so their last twelve months stand for both years.

**Bear factor 0.8.** Amprius loses money, on sales of $127M, over the $100M line.

**Bear against the record.** My bear ends at 14% of today's price. The record's worst 40% of larger loss-makers ended at 67%, and of companies above 20 times sales at 16%. Amprius sells at 9 times. Bear sales in 2031 are 0.89 times today's, against 1.4 times in the record's worst third. I left them, because Ukraine is a large part of sales and the bear ends that.

**Chance of losing half: about 31%.** That is 48% of the bear's 64%, from the record.

**Shares.** The count was to grow 1.21 times in the base and 1.12 in the bull. It now grows 1.3 and 1.2 times. Its own record is 1.74 times in four years. Shares are sold in 2028 to 2031 at the price of the case, and the money stays as cash. Effect -0.02.

**Fixed apart from the rule.** The buyer in 2028 paid less than the market price of the bull case at that date. A board would not accept that. The buyer now pays at least the share price of the case. Effect +0.04.
