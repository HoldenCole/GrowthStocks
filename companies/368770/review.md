# Skeptic review of Fiberpro and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader nearly signed the start range but not the word Watch. I checked each point at source. The value moved little. The word moves from Watch to **Avoid**.

| Per share, ₩ | Before | After |
|---|---|---|
| Bear / base / bull value | 1,352 / 4,428 / 12,318 | 1,382 / 4,984 / 13,007 |
| Odds | 25 / 47 / 28 | 25 / 50 / 25 |
| Weighted value | 5,868 | 6,089 |
| Weighted value, with my 3% odds of the big idea | 6,668 | 6,846 |
| Start buying | 5,971 to 7,962 | 6,138 to 8,184 |
| Buy more | 4,516 to 5,971 | 4,633 to 6,138 |
| Start buying without the big idea | 5,201 to 7,202 | 5,399 to 7,468 |
| Yearly return, 5 years: bear / base / bull / weighted | -28% / -8% / +14% / -2% | -27% / -6% / +15% / -2% |
| Weighted return a year, 10 years | +3% | +3% |
| Signal | Too dear on price, Watch from one report | Too dear, Avoid |

Every input was settled with its reason in `data/spot_check.md`, Part 6, before the new run. Effects are on the weighted value, one step after the other.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The big idea decides the word | Right, my error | The event is read without the idea. `event.json` and `strict.json` are gone | Top after a good half without the idea: 11,927 in the draft, under the price |
| 2 | The noise of 38% uses the half that came after | Right | I no longer use it for the word. Both readings are shown | See the end of this page |
| 3 | A good second year does not point to the bull | Right | Recounted on the corrected list. The best ten ended as 2 bears, 6 bases and 2 bulls. The reader had 2, 5 and 3 | Bull odds after a good half: 66% to 20% |
| 4 | The line of ₩11.6B is easy to reach | Half right | It is 3% above my base for the second half of 2026, but 30% above my base for the first half of 2027 | None |
| 5 | Three wrong rows in the count | Right, my error | Sequenom (two rows) and Birchtech are out. Rocket Lab counts for the big idea only | 32 rows to 28. -241 |
| 6 | Strong years at a high margin mostly ended badly | Right, not used | 6 bears, 4 bases and 1 bull of 11. Shown in the memo and WhatIf. The rule had no margin test, and I do not add one after seeing it | With those odds: 3,748 |
| 7 | Staff cost in the 2025 report is a misprint | Right | Checked against the half-year and yearly reports. Cost rose about 31%, not 73%. The margin gain came from size. Plant staff is about 8.6B a year, not 6.4B, and other cost per unit is lower | Long-run margin 20.5% to 22% in the base, 26% to 27% in the bull. +258 |
| 8 | Home orders too low | Half right | My own reason added to ₩18.5B a year. The base now has 17.0 to 20.5B. I stop short of 21.5B, because large signings fell to 6.3B a year | +74 |
| 9 | Test gear comes back faster | Right | Santec grew every year while its orders here fell. Back at the 2026 level by 2031. The reader had 2030 | +114 |
| 10 | Bear exit of 1.5 times sales is too low | Right on the direction | The bear takes the lower quarter of peers alone: 1.8 times. The reader wanted 2.1. A buyer pays no less than the market | Bear 1,252 to 1,382. +33 |
| 11 | Two profitable Korean peers left out | Right, my error | MNC Solution (8.3) and Duksan Navcours (39.5) are in | Lower quarter 16.6 to 15.0. -31 |
| 12 | The big idea needs more capital | Right | 37M shares and no net cash. Odds stay at 3%: one of 21 companies | Top of the start range -36 |
| 13 | Halcon had bought before | Right | The notice of July 2026 says so. It supports my 73% for a third order | Text only |
| 14 | Free cash since 2021 includes a one-off site | Right | Stated: ₩5.65B of the minus ₩6.6B | Text only |
| 15 | Secret contracts are inside short orders | Right | The memo no longer says they may add to sales | Text only |
| 16 | The bull passes the growth test only narrowly | Right | Stated. Bull sales are unchanged | 16.3% a year from 2026 to 2031 |
| 17 | The second calculation reused the workbook | Right | New `second_calc.py`, from the typed drivers only | 6,036 against 6,089 |
| 18 | One fall in test gear counted twice | Right | Taken out | Middle fall 56% to 44%. No change in value |

**What moved the value most.** Staff cost and margins (+258), case odds (-241), test gear (+114).

**Changed after a first result.** No input. Only the exit multiples and the share price path were filled in from the case cash flows, by the rule.

**What I rejected.** Bull odds of 38% after a good half, halfway between the count and my method: the corrected count shows no lift at all. Home sales of ₩21.5B and a bear exit of 2.1 times sales, for the reasons above.

**Checked by me, because the reader had not opened them.** The listing document (business, risk and price pages). The notice of June 2026 that moves the ₩17.9B order to February 2029: the buyer revised its order, and no other reason is given. The holder's sales of 700,000 shares in February 2026 at ₩18,818 and ₩19,125.

**The brief's list of drafts that ran too harsh.** No case sells shares, fails a trial or shuts down, so four of the five points do not apply. On the fourth: by the letter of my record, a good half would lower the range a little. That is chance in ten cases, and I would not lower it.

**Not confirmed.** Who customers A, B and C are. Santec's yearly sales and the profits of the two Korean peers come from data sites. No net cash is published for Duksan Navcours. My split of plant staff is an estimate.

**Strongest argument against my verdict.** The word turns on how a good half is read. By my first method, without the big idea, the range after a good half ends at ₩11,394 with noise of 50%, and at ₩12,292 with 38%, against a price of ₩12,240. With the low noise this would be a Watch. I take the record because it is plainer. And if all sales in the 2027 half come in like my bull case, the shares will not wait for me.
