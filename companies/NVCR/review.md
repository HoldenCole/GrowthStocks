# Skeptic review of NVCR and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader matched the price, shares, cash and filed figures to the sources and found no mismatch. They raised 15 points. I checked them at source. The word moves from Start buying to **Watch for the February guide**. Without that dated event it would be Avoid.

| US dollars a share | Before | After |
|---|---|---|
| Bear / base / bull | 2.38 / 8.27 / 31.87 | 3.40 / 5.28 / 20.79 |
| Weighted value | 11.52 | 8.31 |
| Start buying | 9.97 to 13.29 | 7.15 to 9.53 |
| Buy more | 7.98 to 9.97 | 5.77 to 7.15 |
| Stricter test, start buying | 7.90 to 10.54 | 5.71 to 7.61 |
| After a good guide / a weak one | 19.37 / 5.29 | 11.89 / 6.07 |
| My chance of a good guide | 44% | 39% |
| Brain business alone | 12.07 | 10.40 |
| Weighted return a year, 5 years | 7.5% | 1.8% |
| Sales growth a year to 2031, bear / base / bull | -1.7% / 5.9% / 14.0% | -1.5% / 4.7% / 12.4% |
| One-change tests: Start / Watch / Avoid | 16 / 21 / 6 of 43 | 1 / 9 / 41 of 51 |

I wrote every new input and its reason in `data/spot_check.md`, part 14, before I saw a value. Then I ran once. No input changed after that. Effects below are the weighted value now, against the value if that one old input came back. They do not add up to the total, because they work on each other.

| # | Objection | Verdict | What I did | Effect |
|---|---|---|---|---|
| 1 | US patients were flat for years and the memo did not say so | Right, my error | Six years are on page one and in a table. Months stay near the 6.8 to 7.2 on record. Base patients grow 2.0% a year, halfway between the pace since 2020 and since 2023. An earlier start with radiation is no reason: that trial failed | -1.45 |
| 2 | 10% is the rate for profitable companies | Right, my error | 11%, as for PROCEPT here: no steady profit, one method, payer risk. I went past the reader's 10.5%, because Caris and BillionToOne make a profit. Multiples follow their rule | -0.85 |
| 3 | The bull margin of 21% beats every company on the list | Right | One cost rule from the list's own growers. It gives 16.6%, between the best margin reached (13%) and what their cost share would give Novocure (19%). The odds stay on growth alone | At the old margin: -1.10 |
| 4 | A second maker is in no case | Right | 20% chance from 2032 in base and bull. The old yearly price fall from 2032 goes, or it would count twice | -0.21 |
| 5 | Pancreas recovers without a precedent | Right | One rule from Novocure's own lung launch: it held its average after the peak. Base 1,600 starts in 2031, before 2,200. Only two device launches in the SEC files fell by a fifth in a quarter, and none halved | -0.65 |
| 6 | The bear board spends too much | Partly right | Trials end, and the rest falls 16% after LUNAR-2, from Novocure's plan of 2023 and four stalled makers. Costs then follow sales down. I stop at 390, not 339: no one on record cut that deep | +0.15 |
| 7 | Late money fades to zero | Right, my error | A floor for ever: 12 / 17 / 26. The base is the lowest of five years, the bull the middle one. The catch-up inside the third quarter is explained | +0.72 |
| 8 | Case odds | Not changed | I ran the rule again and got the same names. Three sets of lines already deal with NuVasive. Lines fitted to my new cases give 38 / 30 / 32, and a count above my bull's own growth gives 21% for the bull. They point in opposite directions. Novocure's own record is used in the patient numbers, not twice | 0 |
| 9 | The guide rests on one year | Right | Four years of first outlooks, and the first-year growth of the 14 list members. Chances 20 / 40 / 70, before 15 / 50 / 90. The memo says nobody should buy before it and nobody should chase after it | Gap between the two answers: 14.08 to 5.82 |
| 10 | The error search looked one way only | Right | A search for errors that made the value too high is in part 14. It found one more: lung patients in 2031, 470 to 380 | -0.47 |
| 11 | A buyer's premium on a full price | Kept | 31% of the list was bought, at a middle premium of 29%. Every device maker in this project is treated the same. Without it: 7.82 | 0 |
| 12 | The brain-only bear loses money for ever | Right, my error | The owner stops when it loses money | Bear alone 1.39 to 3.45 |
| 13 | "Fell 3%" against "rose about 1%" | Right | `spot_check.md` corrected | None |
| 14 | Bull growth misses the 15% floor | Agreed | It is now 12.4%. Not bent | None |

**What I found myself, too low.** The first version took all late money out of each quarter. Part of it was for care given earlier in the same year and belongs in the price. The US price is now 13,850 a month and flat, before 13,700. Together with the same fix for Germany: +0.28. Base own costs by the new rule: +0.14.

**What moved the value most.** US patients, the discount rate and pancreas. The multiples also fell, because they follow each case's own later cash flows.

**What I rejected.** The reader's 10.5%, 17% margin, 339 of bear cost and their odds of 47 / 31 / 22. The reader's own answer was 9.10 with a range of 7.80 to 10.40. Mine is lower, mostly for the discount rate and for multiples that follow the rule.

**Not confirmed.** That starts and not months rose in 2026: the company stopped publishing starts. When a second maker could enter. How lung splits by country before mid-2026. In base and bear, share pay buys 9M to 12M units a year at falling prices. A real board might pay less. With 2 points of sales less the value is 9.14.

**Strongest argument against my word.** The rule says Watch because a good guide lifts the range to 10.27 to 13.69, which just holds today's price. The stricter test ends at 9.77 even then. So a careful reader can call this Avoid, and I would not argue hard. From the other side: if the board stopped all trials and launches, the value would be 12.95.

## Correction of 26 December 2026: the shared rule for sale multiples

Every company on the list now takes its 2031 sale multiple from one formula (`shared/MODEL_GUIDE.md`). The inputs were written down before any run (`data/processed/multiple_inputs.json`). The model was then run once. The later passes only settle the share price path, which must agree with itself.

| Per share, US$ | Before | After |
|---|---|---|
| Sale multiples 2031, times sales, bear / base / bull | 0.94 / 1.08 / 2.91 | 2.83 / 3.73 / 5.45 |
| Sale multiples 2036 | 0.92 / 1.21 / 3.03 | 2.71 / 3.65 / 4.78 |
| Share count 2031 over today | 1.46 / 1.36 / 1.18 | 1.30 / 1.22 / 1.14 |
| Bear / base / bull value | 3.40 / 5.28 / 20.79 | 6.89 / 12.27 / 30.89 |
| Weighted value | 8.31 | 14.50 |
| Start buying | 7.15 to 9.53 | 12.97 to 17.57 |
| Buy more | 5.77 to 7.15 | 9.73 to 12.97 |
| Strict test, start buying | 5.71 to 7.61: Avoid | 11.69 to 16.01: Start buying |
| Word at $13.05 | Watch, for the guide | Start buying |
| After a good / weak February guide, start buying | 10.27 to 13.69 / 5.20 to 6.93 | 17.44 to 23.55 / 10.17 to 13.83 |

- **What moved it.** The multiples add $6.3. Share pay now counts at the lower of the price path and what the case is worth, which takes $0.15 off with the old multiples. A buyer in 2029 still pays a premium on the full share price.
- **Industry ratio.** 15 device makers, listed before I saw a ratio. Middle 0.87, so times 0.955. Without it: $15.03, Buy more.
- **Own peers.** 1.44 / 1.64 / 3.58 times sales: $9.69, start $8.50 to $11.33, Watch. That differs from the rule, so the memo says it first.
- **Shares.** No case sells shares. Share pay alone takes the count above its own record of 1.13 times in five years (103.82M to 116.92M) in base and bull, and above 1.20 in bear. The counts are lower than before, because share pay buys fewer shares at a higher price.
- **Bear against the record.** The bear ends 2031 at 1.16 times today's price. The worst 40% to 45% of past loss-makers with sales above $100M kept 67% to 75% on average. So this bear is too kind. I looked at its sales first, as the guide asks: they fall 7% in five years, which fits the flat years 2020 to 2024. The multiple does it: 2.83 times sales, when the shares sell at 1.7 times today. With a bear at 0.75 of today's price the value is $13.46 and the word stays.
- **Margins.** Gross margin is full cost. Operating margin is after share pay: 7.8% / 6.0% / 16.7%, against -16% over the last twelve months. Past companies alike had 8% in base and 13% in bull in the middle, and -8% in bear. The bear margin is kind, because that board cuts costs.
- **The big idea.** It is still not counted. Its 2036 price now uses the bull multiple of sales, 4.78, not 11.6 times EBITDA.

**Where the rule may be wrong here.** It looks too kind, by $1 to $2.5 a share. Novocure sells at 1.73 times sales today, and the formula gives 4.19 for its growth and margins today. If it keeps that gap (0.41, not the 0.87 of its peers), the value is $12.08. Base and bear earn little and hardly grow. Past companies with a margin under 5% and growth under 5% sold at about 0.7 times the formula, and base sits just outside that group. With 0.7 in base the value is $13.58. Each of these alone still gives Start buying. Base and bear both at today's multiple give $11.89.

Older tables above show the numbers of their own day.

## Second reader, 26 December 2026

A second reader valued Novocure blind and then opened our model (`data/skeptic2_raw.md`). They got $12.0 blind and $11.0 after seeing our evidence, start $9.6 to $13.8, Start buying by $0.75. They are 45% sure and would wait for the February guide. I settled each point on evidence and ran the model once.

| Per share, US$ | Before today | After the shared rule | After the second reader |
|---|---|---|---|
| Sale multiples 2031, bear / base / bull | 0.94 / 1.08 / 2.91 | 2.83 / 3.73 / 5.45 | 1.87 / 3.39 / 4.95 |
| Bear / base / bull value | 3.40 / 5.28 / 20.79 | 6.89 / 12.27 / 30.89 | 4.57 / 10.36 / 26.97 |
| Weighted value | 8.31 | 14.50 | 11.91 |
| Start buying | 7.15 to 9.53 | 12.97 to 17.57 | 10.62 to 14.47 |
| Buy more | 5.77 to 7.15 | 9.73 to 12.97 | 7.97 to 10.62 |
| Strict test, start buying | 5.71 to 7.61: Avoid | 11.69 to 16.01: Start buying | 9.57 to 13.23: Start buying, by $0.18 |
| Word at $13.05 | Watch, for the guide | Start buying | **Start buying, small position only** |
| After a good / weak February guide, start buying | 10.27 to 13.69 / 5.20 to 6.93 | 17.44 to 23.55 / 10.17 to 13.83 | 14.49 to 19.74 / 7.81 to 10.65 |

| Point | Verdict | What I did | Effect |
|---|---|---|---|
| A buyer pays 29% on top of a full price | Right | No premium, in all four companies I corrected today. The odds of a sale stay at 20% | -$0.97 |
| No cancer-device maker in the peer list | Right | Accuray, Elekta, IBA, AngioDynamics, RaySearch and Sensus are in. Middle 0.65, not 0.87, so times 0.867 | -$0.71 |
| Penumbra is under a bid | Right | Out | None |
| The bear was too kind | Right | It ends 2031 at 0.77 of today's price, not 1.16 | About -$0.90 |
| Base is sold at 62 times its 2031 profit | Right | 56 times at the new multiple. The memo says so near the top | Text |
| February guide: line at $770M | Right | 42% chance. A weak guide gives Watch | None today |
| Half of today's gap to the formula should last | Not in the value | The guide's exception needs a named fact and three companies like it. The memo gives the value: $10.08, Watch. If all lasts: $8.24, Avoid | -$1.80 |
| Base margin 9% and sales near $1 billion | Refused | The 9% rests on sales I cannot find in the filings: US lung fell all year and Japan is near its peak. My cash costs already rise only 4% from 2026 to 2031 | +$0.65 |
| Odds 42 / 36 / 22 | Refused | No count behind them | -$0.33 |

**Where the rule may be wrong here.** It fits this company poorly. A high gross margin lifts the multiple, but Novocure spends that margin on trials, selling and share pay. Of 67 tests with one change each, 21 take the word down.
