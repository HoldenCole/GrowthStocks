# Audit of rule 6c (stock pay) and of event-day ranges

26 December 2026. Read-only. No file in the repository was changed. JOBY, SCTX and OUST left out.

## Answer

- **68 models checked.** 51 use the shared engine row "(stock pay + share sales) / one price a year". 17 drug models have their own share lines.
- **Rule A: 22 models break it in most years, and 7 more in part** (sale years, the bear case, or a typed path that is too low). Largest error: VOYG +4.9% of weighted value, ASTS +4.3% (+5.6% and +5.0% with no discount on pay). **No word changes in any of the 29.** 3 more (MP, SLX, NTLA) err the other way in the bear: a price floor above their own path.
- **Rule B: 31 event files checked. 16 hold ranges in today's money, 15 in event-day money.** Largest error: CDXS +13%, BSL +6%. The other 14 are +1% to +3%. **No verdict changes.** One result line flips: TMDX after a weak guide, from Avoid to Watch, by $0.65.
- **A choice for you: does the 10% discount also apply to stock pay?** The brief says yes. The guide's reason ("staff are granted shares at the market price of the day") says no. Both are shown. With the discount, CAI goes from Start buying to Watch and PONY from Buy more to Start buying. Neither breaks the rule today: both already use the market path without the discount. Both prices sit within three cents of the line.

## How it was done

- Engine formula, all 51 models: `sh = sh(last year) + (stock pay x share of it paid in new shares + sales - buybacks) / px`, with `px = price x px_index`. The price index is typed per case and year. One price serves pay and sales, so several files type an average of the two.
- Each workbook was copied and recalculated in Python with the change made. Before any change, value, start range, word and year-ten shares match the saved values in 67 of 68 (NB is the exception; it issues staff shares as a percent a year, so rule A does not touch it).
- Rerun: stock pay at the even-step market path of each case, solved until the path ends at the case's own new 2031 and 2036 prices. Share sales stay at each model's own sale price. Where a model has a floor for pay (3.5% of today's price in ASTS, LUNR and VOYG), it stays.
- Limits: models that add shares to match the 1.3x record would then need a few more record sales, so gains are a little too high. In ASTS the ends of the start range are typed numbers, so they do not move here. By my estimate they would rise by about $0.2 to $0.4.

## Rule A, table 1: pay divided by the case's own worth (22)

| Model | Price | Value now | Value, market path | Same, less 10% | Start now | Start, market path | Same, less 10% | Word now | Word after | Where |
|---|---|---|---|---|---|---|---|---|---|---|
| 237690 | 81,800 | 63,041 | 63,095 (+0.1%) | 63,077 | 55,081 to 78,961 | 55,124 to 79,038 | 55,109 to 79,011 | Watch | Watch | Used price is 0.95 of own worth in base and bull, 2028 to 2032 |
| 7777 | 342 | 377.2 | 377.8 (+0.2%) | 377.6 | 327.6 to 476.5 | 328.1 to 477.4 | 327.9 to 477 | Start buying | Start buying | Inputs!P161 "Stock pay goes at the lower of the path and that worth" |
| 464A | 1,328 | 601.3 | 601.5 (+0.0%) | 601.4 | 611.2 to 815 | 611.5 to 815.3 | 611.3 to 815.1 | Avoid | Avoid | Price reason: base and bull "the lower of two prices" |
| 475040 | 3,090 | 1,334 | 1,357 (+1.7%) | 1,349 | 1,425 to 1,920 | 1,441 to 1,953 | 1,435 to 1,941 | Avoid | Avoid | Inputs!H43, Funding!A42, Checks!A125 "given at the case's own worth" |
| AIRO | 3.46 | 3.817 | 3.852 (+0.9%) | 3.819 | 3.24 to 4.969 | 3.273 to 5.011 | 3.246 to 4.965 | Start buying | Start buying | Inputs!P207, ShareSale!A29 |
| AMBQ | 49.21 | 23.58 | 23.9 (+1.4%) | 23.8 | 22.18 to 29.57 | 22.45 to 29.94 | 22.36 to 29.81 | Avoid | Avoid | Price reason: "never above what the case says a share is worth" |
| AMPX | 8.23 | 1.551 | 1.583 (+2.1%) | 1.578 | 1.387 to 1.88 | 1.415 to 1.92 | 1.41 to 1.912 | Avoid | Avoid | Price reason: own value after 2027 |
| ASTS | 27.83 | 5.183 | 5.442 (+5.0%) | 5.408 | 6.62 to 9.17 | 6.62 to 9.17 | 6.62 to 9.17 | Avoid | Avoid | Inputs!Q74, NewShares!A2 |
| DUG | 1.7 | 1.355 | 1.366 (+0.8%) | 1.362 | 1.148 to 1.768 | 1.157 to 1.784 | 1.154 to 1.778 | Start buying | Start buying | Price reason: stock pay "at no more than the case's own worth" |
| HYLN | 2.06 | 0.3652 | 0.3691 (+1.1%) | 0.3675 | 0.4159 to 0.5602 | 0.4198 to 0.5639 | 0.4185 to 0.5618 | Avoid | Avoid | Own discounted line |
| IPX | 12.33 | 2.249 | 2.289 (+1.8%) | 2.279 | 2.488 to 3.429 | 2.52 to 3.481 | 2.512 to 3.467 | Avoid | Avoid | Own line |
| LASR | 42.23 | 17.59 | 18.01 (+2.4%) | 17.92 | 18.61 to 24.82 | 18.97 to 25.29 | 18.88 to 25.18 | Avoid | Avoid | Price reason: lower of path and worth |
| LUNR | 10.08 | 3.767 | 3.853 (+2.3%) | 3.837 | 4.121 to 5.752 | 4.18 to 5.876 | 4.17 to 5.855 | Avoid | Avoid | Inputs!P194, NewShares!A2 |
| MOBI | 18.66 | 9.491 | 9.655 (+1.7%) | 9.593 | 8.665 to 13.7 | 8.808 to 13.85 | 8.761 to 13.75 | Avoid | Avoid | Price reason: "the case's own worth" (rules.py) |
| NVCR | 13.05 | 11.91 | 12.24 (+2.8%) | 12.09 | 10.62 to 14.47 | 10.91 to 14.89 | 10.79 to 14.71 | Start buying | Start buying | Price reason: "never above what the case itself is worth" |
| PARRO | 9.36 | 6.734 | 6.768 (+0.5%) | 6.754 | 5.589 to 9.024 | 5.615 to 9.075 | 5.604 to 9.054 | Watch | Watch | path.py: "lower of the path and the case's own worth" |
| PODD | 143.9 | 154.9 | 155.4 (+0.4%) | 155 | 136 to 192.6 | 136.5 to 193.4 | 136.1 to 192.8 | Start buying | Start buying | Price reason: "never above ... worth" |
| PRCT | 31 | 19.57 | 20.04 (+2.4%) | 19.83 | 17.5 to 23.7 | 17.91 to 24.29 | 17.73 to 24.03 | Avoid (published Watch, from the event) | Avoid | Price reason: same rule as PODD |
| RKLB | 56.44 | 12.42 | 12.66 (+2.0%) | 12.64 | 13.45 to 17.93 | 13.67 to 18.22 | 13.63 to 18.18 | Avoid | Avoid | Price reason: "the lower of two paths" |
| SEYE | 42.58 | 23.02 | 23.15 (+0.6%) | 23.11 | 19.17 to 31.04 | 19.27 to 31.23 | 19.24 to 31.17 | Avoid | Avoid | Price reason: half way in 2027, then worth less 10% |
| TWST | 122.1 | 43.57 | 44.4 (+1.9%) | 44.22 | 45.98 to 61.31 | 46.8 to 62.4 | 46.63 to 62.17 | Avoid | Avoid | Price reason: lower of two |
| VOYG | 23.05 | 7.914 | 8.354 (+5.6%) | 8.302 | 9.167 to 12.22 | 9.446 to 12.95 | 9.407 to 12.87 | Avoid | Avoid | Inputs!P171, NewShares!A2 |

Evidence is the text beside the price row (Inputs) or the cell named, and the typed prices themselves, which sit on own worth and not on the path. AIRO, LASR, TWST and others say "lower of path and worth": right for shares added to match the record (6b), wrong for pay (6c).

## Rule A, table 2: broken in part (7)

| Model | Price | Value now | Value, market path | Same, less 10% | Start now | Start, market path | Same, less 10% | Word now | Word after | Where |
|---|---|---|---|---|---|---|---|---|---|---|
| QNT | 64.02 | 5.134 | 5.209 (+1.4%) | 5.173 | 5.912 to 7.883 | 6.014 to 8.018 | 5.97 to 7.96 | Avoid | Avoid | Sale years only: one price a year serves both |
| FRVO | 17.28 | 5.815 | 5.835 (+0.3%) | 5.815 | 6.774 to 9.032 | 6.806 to 9.075 | 6.773 to 9.031 | Avoid | Avoid | Sale years only |
| STDN | 7.68 | 2.351 | 2.357 (+0.3%) | 2.351 | 2.674 to 3.566 | 2.68 to 3.574 | 2.675 to 3.567 | Avoid | Avoid | Sale years only |
| TMDX | 98.8 | 89.25 | 89.28 (+0.0%) | 89.04 | 80.2 to 106.9 | 80.22 to 107 | 79.97 to 106.6 | Start buying | Start buying | Bear only |
| KURN | 18.77 | 22.39 | 22.38 (-0.1%) | 22.35 | 19.78 to 26.37 | 19.76 to 26.35 | 19.73 to 26.31 | Buy more | Buy more | Bear only |
| BLLN | 94.37 | 74.91 | 74.85 (-0.1%) | 74.65 | 65.61 to 93.51 | 65.56 to 93.42 | 65.41 to 93.15 | Watch | Watch | Bear only |
| FLY | 19.97 | 6.426 | 6.509 (+1.3%) | 6.469 | 7.203 to 9.603 | 7.28 to 9.707 | 7.24 to 9.653 | Avoid | Avoid | Typed path sits at 0.5 to 0.7 of the even path to 2031, bear and base |

## Rule A, table 3: bear price above its own path (3)

| Model | Price | Value now | Value, market path | Same, less 10% | Start now | Start, market path | Same, less 10% | Word now | Word after | Where |
|---|---|---|---|---|---|---|---|---|---|---|
| MP | 41.56 | 13.02 | 12.79 (-1.8%) | 12.73 | 14.41 to 19.22 | 14.26 to 19.01 | 14.21 to 18.95 | Avoid | Avoid | Bear: typed floor ($3.3) is above its own path (2031 price $0.01), so too FEW shares |
| SLX | 3.19 | 1.22 | 1.22 (+0.0%) | 1.22 | 1.162 to 1.815 | 1.162 to 1.815 | 1.162 to 1.813 | Avoid | Avoid | Bear: floor above own path |
| NTLA | 9.52 | 7.07 | 7.07 (+0.0%) | 7.07 | 6.399 to 9.111 | 6.399 to 9.111 | 6.399 to 9.068 | Watch | Watch | Bear: floor above own path |

## Rule A, table 4: other engine models, on the path within a few percent, or with no staff shares in the value (19)

| Model | Price | Value now | Value, market path | Same, less 10% | Start now | Start, market path | Same, less 10% | Word now | Word after | Where |
|---|---|---|---|---|---|---|---|---|---|---|
| 368770 | 12,240 | 5,812 | 5,811 (-0.0%) | 5,807 | 5,666 to 7,554 | 5,665 to 7,553 | 5,660 to 7,547 | Avoid | Avoid |  |
| 5541 | 2,227 | 2,118 | 2,118 (+0.0%) | 2,118 | 1,411 to 1,882 | 1,411 to 1,882 | 1,411 to 1,882 | Watch | Watch |  |
| BEAM | 26.08 | 12.41 | 12.41 (+0.0%) | 12.41 | 11.74 to 15.65 | 11.74 to 15.65 | 11.74 to 15.65 | Avoid | Avoid |  |
| BSL | 23.55 | 18.93 | 18.93 (+0.0%) | 18.93 | 16.47 to 23.86 | 16.47 to 23.86 | 16.47 to 23.86 | Start buying | Start buying |  |
| BWXT | 141.1 | 106.6 | 106.6 (-0.0%) | 106.5 | 89 to 118.7 | 89 to 118.7 | 88.8 to 118.4 | Watch | Watch |  |
| CAI | 16.93 | 12.44 | 12.45 (+0.0%) | 12.38 | 11.48 to 16.96 | 11.49 to 16.96 | 11.44 to 16.87 | Start buying | Start buying; Watch with the 10% off |  |
| CDXS | 1.12 | 0.6197 | 0.627 (+1.2%) | 0.619 | 0.6906 to 0.9875 | 0.696 to 0.9979 | 0.6899 to 0.9867 | Watch | Watch |  |
| CRSP | 39.97 | 16.83 | 16.83 (+0.0%) | 16.83 | 17.48 to 23.31 | 17.48 to 23.31 | 17.48 to 23.31 | Avoid | Avoid |  |
| DTIL | 7.52 | 5.029 | 5.029 (+0.0%) | 5.029 | 4.092 to 5.517 | 4.092 to 5.517 | 4.092 to 5.517 | Avoid | Avoid |  |
| EOS | 7.52 | 4.482 | 4.483 (+0.0%) | 4.477 | 4.823 to 6.51 | 4.824 to 6.511 | 4.819 to 6.503 | Watch | Watch |  |
| ILMN | 232.8 | 155.7 | 155.7 (-0.0%) | 155.2 | 133.3 to 200.4 | 133.3 to 200.4 | 133 to 199.7 | Watch | Watch |  |
| INFQ | 9.36 | 1.549 | 1.556 (+0.5%) | 1.543 | 1.656 to 2.208 | 1.663 to 2.217 | 1.65 to 2.201 | Avoid | Avoid |  |
| KROS | 11.19 | 11.69 | 11.69 (+0.0%) | 11.69 | 9.861 to 13.15 | 9.861 to 13.15 | 9.861 to 13.15 | Start buying | Start buying |  |
| LPTH | 7.13 | 4.284 | 4.248 (-0.8%) | 4.232 | 4.661 to 6.214 | 4.624 to 6.166 | 4.609 to 6.145 | Watch | Watch |  |
| PL | 12.57 | 4.256 | 4.283 (+0.6%) | 4.256 | 5.185 to 6.913 | 5.209 to 6.945 | 5.182 to 6.91 | Avoid | Avoid |  |
| PONY | 2.94 | 2.8 | 2.801 (+0.0%) | 2.789 | 2.948 to 3.93 | 2.948 to 3.931 | 2.936 to 3.914 | Buy more | Buy more; Start buying with the 10% off |  |
| PRIUA | 558 | 333.9 | 333.9 (-0.0%) | 333.9 | 342.2 to 456.3 | 342.2 to 456.3 | 342.2 to 456.3 | Watch | Watch |  |
| XVIVO | 191.2 | 172.7 | 172.8 (+0.0%) | 172.7 | 154.2 to 205.6 | 154.2 to 205.7 | 154.1 to 205.5 | Start buying | Start buying |  |
| ZEAL | 231.5 | 177.2 | 177.2 (+0.0%) | 177.2 | 143 to 190.7 | 143 to 190.7 | 142.4 to 189.9 | Watch | Watch |  |

DTIL is a published Watch because of its event, not on price. In LPTH and CDXS pay is on the path (CDXS less 15%), and the small moves come from splitting one average price into two. BSL, PRIUA and 5541 have no new shares for pay. In BEAM, CRSP, NTLA and ZEAL pay is a cost in the value, and the share row only feeds the 2031 price.

## Rule A, table 5: models with no "dollars / price" step for staff (17)

| Model | How staff shares are made |
|---|---|
| 304360, PYC | 0.5% a year |
| IMCR, IMTX | 2% a year |
| ONWD, RNAC | 2.5% a year |
| BIOA, CU6, PRTA | 3% a year |
| FDMT, OCS | 3%, then 1.5% a year |
| ALLO, LYEL | 4% a year |
| NB | 1.5% a year |
| WVE | $25M of new awards taken off the value in dollars (Val_Base!C44) |
| KYTX | Share pay charged in dollars: none to mid-2027, half to end 2027, all after (inputs.py line 16) |
| 504A | Share pay counted inside yearly cash costs; no staff share line (inputs.py line 21) |

DTIL (3.5% to 4.5% a year) and KROS (2.5% a year) also value this way, though they carry the engine row.

## Years in which shares grow more than about 30%

**Mostly stock pay, with no matching cash need. These are the real flags.**

| Model, case, year | Growth now | New shares | Of which pay | Pay under the rule | Growth under the rule |
|---|---|---|---|---|---|
| VOYG bear FY27 | +52% | 31.0M | 31.0M (a $25M bill, no sale) | 4.9M | +8% |
| ASTS base FY27 | +76% | 310M | 221M ($215M) | 15M | +25% |
| ASTS base FY28 | +41% | 298M | 216M ($210M) | 25M | +21% |
| ASTS base FY30 | +36% | 451M | 185M ($215M) | 74M | +48% (the forced $564M sale falls on a smaller share count) |
| ASTS bear FY27 | +66% | 270M | 185M ($180M) | 31M | +28% |
| LUNR bear FY28 | +34% | 103M | 53M ($19M) | 6M | +23% |
| VOYG bear FY28 | +34% | 30.3M | 21.6M ($18M) | 14.6M | +36% (from a smaller base) |
| AIRO bear FY27 | +36% | 11.7M | 5.3M ($4M) | 1.4M | +24% |

**Backed by a cash need** (planned sale, or a sale the model forces when cash hits its floor): 475040 base FY27 +30%; ASTS bear FY29 to FY32; CDXS all cases FY27 +35% to +37% ($30M sale); DTIL bear FY30 +39%; EOS bear FY28 +35%; LUNR bear FY30 +53% ($195M forced, 50M of 269M shares are pay); MOBI base FY27 +38% ($100M); MP bear FY30 +34%; NTLA bear FY28 to FY31, up to +272%; PONY bear FY31 to FY36, +43% to +75%; QNT base FY29 +61% ($900M); VOYG bear FY29, FY30 (+2,430%) and FY32, at cents a share.

**Drug models, all backed by sales:** 304360 FY27 +34% to +36%; 504A bear FY30 +38%; BIOA bull FY30 +38%; FDMT base and bull FY27 +43% to +45%; IMTX bear FY29 +128%, base FY27 +48%; KYTX FY27 +89% to +97%; LYEL FY27 +32%; NB bull FY27 +38%; OCS bear and base FY28 +59% to +70%; ONWD all cases up to +105%; RNAC FY27 +37% to +110%. The price of these cash sales was not part of this audit.

## Rule B: the 16 files in today's money

Test: odds of a win x win range + odds of a loss x loss range equals today's start range, with no growth (CDXS: today's range without the big idea; ZEAL and PODD do not tie exactly, see below). The scripts agree: each reruns the model today with new case odds and never moves the date. Corrected with each model's own BuyZone rule on the event day. Value grows at the discount rate, and the top may not pass the price that still returns 7% a year to 2031. Later cash use and new shares are inside the value, so they roll too.

| Model | Event day used | Years off | Win now | Win corrected | Lose now | Lose corrected | Move | Verdict changes? |
|---|---|---|---|---|---|---|---|---|
| 237690 | 2027-02-05 | 0.12 | 59,000 to 84,700 | 59,670 to 85,660 | 51,200 to 73,200 | 51,780 to 74,030 | +1.1% | No |
| 7777 | 2027-03-12 | 0.21 | 365 to 531 | 373.1 to 542.8 | 290 to 422 | 296.5 to 431.4 | +2.2% | No |
| AIRO | 2027-03-31 | 0.27 | 4.94 to 7.64 | 5.103 to 7.892 | 2.14 to 3.23 | 2.211 to 3.337 | +3.3% | No |
| BLLN | 2027-02-25 | 0.17 | 77.7 to 110.9 | 79.05 to 112.8 | 51.2 to 72.9 | 52.09 to 74.17 | +1.7% | No |
| BSL | 2027-08-04 | 0.61 | 22.17 to 32.05 | 23.5 to 33.98 | 13.46 to 19.54 | 14.27 to 20.72 | +6.0% | No |
| CAI | 2027-02-28 | 0.18 | 16.16 to 23.95 | 16.45 to 24.39 | 8.37 to 12.3 | 8.522 to 12.52 | +1.8% | No |
| CDXS | 2027-12-31 | 1.02 | 1.05 to 1.68 | 1.189 to 1.903 | 0.29 to 0.47 | 0.3284 to 0.5323 | +13.3% | No. At $1.12 a deal would then say Buy more, not Start buying |
| DUG | 2027-02-28 | 0.18 | 1.31 to 2.01 | 1.335 to 2.048 | 1.02 to 1.57 | 1.039 to 1.6 | +1.9% | No |
| KURN | 2027-03-15 | 0.22 | 25.9 to 34.53 | 26.46 to 35.28 | 11.66 to 15.55 | 11.91 to 15.89 | +2.2% | No |
| NVCR | 2027-02-28 | 0.18 | 14.49 to 19.74 | 14.77 to 20.12 | 7.81 to 10.65 | 7.959 to 10.85 | +1.9% | No |
| PARRO | 2027-03-30 | 0.26 | 6.76 to 10.74 | 6.948 to 11.04 | 5.1 to 8.31 | 5.242 to 8.541 | +2.8% | No |
| PODD | 2027-02-20 | 0.16 | 203.1 to 288.1 | 206.2 to 292.5 | 90.5 to 127.9 | 91.88 to 129.9 | +1.5% | No |
| PRCT | 2027-02-28 | 0.18 | 24 to 32.7 | 24.46 to 33.32 | 10 to 13.4 | 10.19 to 13.66 | +1.9% | No |
| TMDX | 2027-02-28 | 0.18 | 90.5 to 120.6 | 92.07 to 122.7 | 58.6 to 78.2 | 59.62 to 79.56 | +1.7% | No. After a weak guide the line goes from Avoid to Watch |
| XVIVO | 2027-02-11 | 0.14 | 177.1 to 236.1 | 179.4 to 239.2 | 135.5 to 180.6 | 137.3 to 183 | +1.3% | No |
| ZEAL | 2027-05-31 | 0.43 | 156.5 to 208.7 | about 161 to 215 | 124.6 to 166.1 | about 128 to 171 | about +3% | No. Its catalysts.md and memo.md say "in today's money" |

Even at the last date each file allows ("by"), the near ones move by at most about 4%.

**PODD, a side finding.** Its two ranges at 50% average 8% above today's start range. The case odds after the two results average 43 / 26 / 30, but the model uses 50 / 22 / 28. Odds of about 40% for a good guide would tie. This is not a rule B error and does not change the word.

## Rule B: the 15 files already in event-day money

Ten were rerun from their own scripts and gave the published numbers. Five were read from the workbook or the script.

| Model | Day used | Proof | Win | Lose |
|---|---|---|---|---|
| 304360 | End 2028, news by early 2029 | `after('br')`, "in won of that day". Rerun | 11,853 to 17,819 | 922 to 1,159 |
| 504A | 1 July 2028 | `after(True)`. Rerun | 310 to 413 | 31 to 41 |
| ALLO | Average day of a win, September 2028 | `after('win')`, value x growth to that day. Rerun | 1.74 to 2.32 | 0.00 to 0.16 |
| BIOA | End January 2028 | `after`: `v*g**t`. Rerun | 5.24 to 6.98 | 1.52 to 2.03 |
| DTIL | End 2027 | Odds!48 to 53; script grows value to 2027 | 6.89 to 9.19 | 2.39 to 3.19 |
| FDMT | 16 June 2027 | `zone(day=D1)`. Rerun | 7.42 to 9.89 | 0.89 to 1.18 |
| IMCR | 1 July 2027 | `rng(t0=T(2027,7,1))`; Odds!58 to 61 | 29.52 to 39.36 | 19.70 to 26.26 |
| IMTX | 1 July 2027 | `after(True)`. Rerun | 4.74 to 6.33 | 0.23 to 0.31 |
| KROS | 30 June 2027 | `zz(sel, t1)`; Parts!45 and 48 | 9.23 to 12.30 | 11.68 to 15.57 |
| LYEL | End 2028 | `after('yes')`. Rerun | 10.25 to 13.66 | 4.20 to 5.61 |
| OCS | Mid-May 2028 | `after('Pw')`. Rerun | 7.24 to 9.66 | 0.95 to 1.27 |
| PRTA | Mid-2028 | `early_news(t=1.5)`; WhatIf!92 to 93 | 6.29 to 8.38 | 4.49 to 5.98 |
| PYC | Fourth quarter 2027 | `zone(..., day)`. Rerun | 2.11 to 2.84 | 0.27 to 0.37 |
| RNAC | 31 March 2027 | `after(win)`, x (1 + rate)^TD | 2.21 to 3.47 | 0.43 to 0.58 |
| WVE | 30 June 2027 | `after(good)`. Rerun | 2.67 to 3.56 | 0.79 to 1.06 |

**A small slip in PRTA.** It rolls the low and high ends at 11%, though they were found at 13% and 9%. Done as on its BuyZone tab: win $6.12 to $8.16, lose $4.37 to $5.82. The top still clears $7.49, so Watch stands.

**Thin misses, checked because a rolled range could have flipped them:** LYEL 13.66 against a price of 14.84, 504A 413 against 420, IMTX 6.33 against 6.44. All three are already in event-day money, so Avoid stands on the day each model uses (IMTX: see the last section).

**KROS wording.** Its ranges are for the event day, but its note gives a gap of "$3.20 a share in today's money". Right, but the two sit side by side.

37 of the 68 models have no event.json.

## Not settled

1. Whether the 10% discount applies to stock pay. It decides CAI and PONY.
2. ASTS start range after the fix. Its ends are typed, so its own scripts must be rerun. Even with +$0.4 the price is more than twice the top: Avoid stands.
3. IMTX is on the line. The win top is $6.33 on 1 July 2027 against $6.44. If the result came at the end of September, the last date in its file, the top would be about $6.43 to $6.49, so the word could be Watch. The company says first half of 2027, so I leave it at Avoid.
4. WVE's fat-drug data may come as late as December 2027, while the range is for 30 June. A later day moves it up by about 5%. The word does not change.

