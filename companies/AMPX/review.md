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
