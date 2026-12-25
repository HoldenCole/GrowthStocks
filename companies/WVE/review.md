# Skeptic review of WVE and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They signed Watch for the 2027 fat data only, and said the ranges were too low by about 35 cents. I checked each point at source. **The word stays Watch, on the dated event only.** On price alone it stays too dear, but closer: the price was 2.1 times the top of my start range and is now 1.4 times.

## Second round: patient numbers and the growth line

The coordinator asked for two things after the review. **The word did not change.**

**1. New patients.** I had used 500 / 800 / 1,500 a year. I searched the plasma makers, Medicare, Medicaid, private Medicare plans, veterans' hospitals, test labs and Beam's own calls. No source supports 800. Three readings give 150, 210 and 570. I now use **150 / 300 / 600**, net of deaths. Everything is in `data/new_patients.md`, written before the new run. The case odds moved by the same launch rule, from 51 / 35 / 14 to 42 / 42 / 16, because my own sales fell.

**2. Growth line.** The new row `x_rev_ok` shows Wave's own income if WVE-006 is approved. The bull goes from $55M to $181M in ten years, 12.6% a year. Without the $35.9M booked once in 2026 the start is $19.3M and the pace 25%. In my model a partner or buyer always comes after a good look, so this row holds no direct sales. A second row, `x_rev_own`, has Wave sell the drug itself whenever no partner comes in 2027. That gives $602M, 27% a year. I chose which row is which before I saw either number.

| Per share, $ | First draft | After the review | Now |
|---|---|---|---|
| Bear / base / bull value | 0.67 / 1.07 / 2.07 | 1.09 / 1.80 / 3.69 | 0.92 / 1.49 / 2.74 |
| Case odds | 33 / 47.5 / 19.5 | 51 / 35 / 14 | 42 / 42 / 16 |
| Weighted value | 1.13 | 1.70 | 1.45 |
| Start buying | 0.92 to 1.23 | 1.40 to 1.87 | 1.19 to 1.59 |
| Buy more | 0.80 to 0.92 | 1.11 to 1.40 | 1.00 to 1.19 |
| Stricter test: weighted, start | 1.04, 0.80 to 1.07 | 1.20, 0.93 to 1.24 | 1.24, 0.96 to 1.28 |
| Range after good data | 2.66 to 3.54 | 2.87 to 3.82 | 2.67 to 3.56 |
| Range after bad data | 0.61 to 0.82 | 1.03 to 1.37 | 0.79 to 1.06 |
| WVE-006 approved for certain | 2.05 | 3.73 | 2.77 |
| Both drugs work, bull | 7.98 | 12.13 | 9.08 |
| Closing down today | 1.16 | 1.38 | 1.40 |

With the odds of the review round held, the new patient numbers alone would have given 1.32. The new odds add 0.13. The stricter test rose a little: 1.17 with the odds held, 1.24 with the new ones.

**The numbers below are those of the first round.** I left them as they were, so you can follow each step.

## First round: the skeptic

| Per share, $ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.67 / 1.07 / 2.07 | 1.09 / 1.80 / 3.69 |
| Case odds | 33 / 47.5 / 19.5 | 51 / 35 / 14 |
| Weighted value | 1.13 | 1.70 |
| If the fat drug works / fails, today's money | 3.11 / 0.69 | 3.36 / 1.21 |
| WVE-006 approved for certain | 2.05 | 3.73 |
| Both drugs work, bear / base / bull | 2.34 / 3.66 / 7.98 | 3.33 / 5.59 / 12.13 |
| Start buying | 0.92 to 1.23 | 1.40 to 1.87 |
| Buy more | 0.80 to 0.92 | 1.11 to 1.40 |
| Stricter test: weighted, start | 1.04, 0.80 to 1.07 | 1.20, 0.93 to 1.24 |
| Chance of good fat data | 18% | 23% |
| Range after good data | 2.66 to 3.54 | 2.87 to 3.82 |
| Range after bad data | 0.61 to 0.82 | 1.03 to 1.37 |
| Weighted return a year, 5 / 10 years | -8% / -1% | 0% / 4% |

Every new input was written down with its reason in `data/spot_check.md`, section 0, before the new run. All changes went in together.

| # | Objection | Verdict | What I did | Effect on the weighted value |
|---|---|---|---|---|
| 1 | No new patients, from a misread Medicare table | Right, my error | I redid the sum: 47.8 to 58.3 users per million, 4% a year, though flat since 2023. New patients now follow the Beam model: 500 / 800 / 1,500 a year | Without them: 1.36. At the Medicare pace: 1.43. Case odds are redone each time, because lower sales of my own make fewer launches fall below them. With the odds held, as in the memo: 1.21 and 1.36 |
| 2 | Viltepso counted as nothing | Right, my error | $112.2M, from page 7 of the maker's results deck. Rivfloza has no figure, so it is left out | In the case odds |
| 3 | Missed doses charged twice | Right, my error | Bear and base pay in full. The bull's list price still loses 10% | About -0.02, because more list products then fall below my cases |
| 4 | Beam charged twice | Right, my error | Gene fixes take patients out. Wave's share is of those left: 14 / 29 / 38% | +0.04 |
| 5 | "Certain approval is worth less than the price" | Right | Line dropped. It is worth 3.73, and the memo now says so | None |
| 6 | Fat odds and deals | Half right | A list of seven add-on tests gives 20% + 3%. Nine licences by a written rule give 100 / 185 / 350 up front. Zealand is in. CSPC (eight drugs) and Versanis (a purchase, up-front part not published) are shown but fall outside the rule | Odds +0.09, money +0.05 |
| 7 | Fat data on the last day of 2027 | Right | Middle of the window, 30 June 2027. After a failure $30M of 2027 cost is saved | +0.13 |
| 8 | "Good" cannot be checked | Right | A test with dose, group (type 2 diabetes), comparison, number, statistics and muscle. It says what happens if the two parts report on different days | None |
| 9 | New shares and the trial priced kindly | Half right | Discount 15% to 25%: Wave's own last four sales, fees, and two sales with warrants at another firm. The trial stays at $90M: published costs do not ask for more | Discount -0.03. At twice the trial cost: 1.49 |
| 10 | Share awards taken from the trial's cash | Right, my error | They no longer add to the money raised. With point 7 the raise falls | $98M to $43M, 165M new shares to 37M |
| 11 | Closing now left out the GSK rights | Right, my error | 1.16 of cash plus 0.23 | 1.16 to 1.38 |
| 12 | The bull looks smaller than it is | Right | Both drugs working now stands beside the bull | None |
| 13 | Odds of approval 32% | Agreed | Kept. No new evidence | None |

**What moved the value most.** New patients added most. The case odds took the most away: with the draft's odds the value would be 2.25. My own sales went up, so more real launches now fall below them.

**The sentence on closing down has changed.** The draft said closing today was worth slightly more than going on. That is no longer true: 1.38 against 1.70. But holders end up with 1.21 if the fat drug fails, which is the likely result. So going on is a bet on that one test.

**What I changed after seeing a result.** No input after I saw a value. One thing after I saw only the case odds: whole counts with my old split of the plasma brands gave 61 / 27 / 12, or about 1.59. Four products sat just under one border. I now split each product between two cases and use Medicare's own share for Glassia.

**One product more or less.** Without Amvuttra the value is 1.21. With one more later drug that sold nothing it is 1.59. All 17 products give 1.90, the eight later ones 1.51.

**What I rejected.** The reviewer's bull money of $450M (6): the rule gives $350M, and the one richer deal was for a drug that had shown 8.6%. Their 1.4 times trial cost (9). Their case odds of 28 / 58 / 14: my sales inputs differ, so the same list gives other odds.

**Where I end above the reviewer** (1.70 against 1.48). Mostly new patients: they used 3% growth, I use the Beam model's 800 a year, about 6%. If the Medicare pace is right, both models are too kind.

**Not confirmed.** What buyers had seen in six of the nine fat deals. Enobosarm's total weight figure. Size, start and cost of the WVE-006 trial.

**Strongest argument against my verdict, which I accept as unresolved.** At 23% the event will most likely take about half off the shares, and good data would lift the price past my range before anyone could buy. The house rule still gives Watch, because a dated event could bring the range up to the price.
