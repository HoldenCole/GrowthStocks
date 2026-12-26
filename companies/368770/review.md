# Skeptic review of Fiberpro and what changed

**Where it stands: Avoid.** The price of ₩12,240 (24 December 2026) is 62% above the top of my start-buying range. With my own named peers it is Avoid too. The newest change is first. The older section stands as it was written then.

# Year-five sale multiples, 26 December 2026

One formula now sets the sale multiples of every company outside drugs: the middle of what past companies sold for, by growth, gross margin and operating margin (`screen/frontier/multiples.md`, section 8). I wrote the inputs in `data/processed/multiple_inputs.json` first, then ran. **It lowers my weighted value by ₩277. The word stays Avoid.**

| ₩ per share, price 12,240 | Before | After | Test: my own peers |
|---|---|---|---|
| Sale multiple in 2031, times sales: bear / base / bull | 1.8 / 3.5 / 5.4 | 1.8 / 3.5 / 4.9 | 1.8 / 4.6 / 7.3 |
| Bear / base / bull value | 1,382 / 4,984 / 13,007 | 1,355 / 4,882 / 12,131 | 1,354 / 5,452 / 14,504 |
| Weighted value / with the idea | 6,089 / 6,846 | 5,812 / 6,486 | 6,691 |
| Start buying / buy more | 6,138 to 8,184 / 4,633 to 6,138 | 5,666 to 7,554 / 4,464 to 5,666 | 6,591 to 8,832 |
| Shares in five years, all cases | 1.01 to 1.02 times | 1.20 times | 1.20 times |
| Signal | Avoid | **Avoid** | **Avoid** |

| Formula inputs, 2031 | Bear | Base | Bull |
|---|---|---|---|
| Sales growth, 2031 / 2032 | 5.6% / 0.4% | 8.1% / 4.3% | 15.7% / 9.0% |
| Gross margin / operating margin after all research | 34% / 10% | 43% / 22% | 50% / 28% |
| Lower quartile / middle / upper quartile, industry included | 1.6 / 2.3 / 3.2 | 2.6 / 3.5 / 4.9 | 3.6 / 4.9 / 6.8 |

**Margins checked, because the formula counts them again.** Gross margin holds plant staff, materials and write-offs. The base operating margin of 23% is the level of 2025 and below the record of 2026. It is above the average of about 20% since 2020.

**Research on the balance sheet.** The formula rests on US accounts. So the research Fiberpro capitalizes that year comes off the margin first: 1.5B won in the base. The write-off of older research, 0.9B, goes back on, because US accounts show neither. The two lower the multiple by 0% to 2%.

**Industry ratio: 0.85, so 5% off.** Fourteen of the sixteen companies on the Comps tab sell at 0.42 (Anritsu) to 1.68 times (Satrec Initiative) the formula (`data/processed/industry_peers.csv`). Without this step the weighted value is ₩5,936 and the range ends at ₩7,733. The word was Avoid before and is Avoid after. The evidence behind the ratio is thin.

**Shares.** Fiberpro's count grew 1.21 times in five years, all through the listing by merger in March 2022. Since then it grew 1.02 times. My cases had 1.02. They now sell shares in 2028 to 2030, at the lower of the price path and what the case is worth (NewShares tab). That takes off ₩112. The big idea goes from 37M to 41M shares, to stay above the bull. That takes about ₩90 off the start range's middle.

**The old rule is gone.** Base and bull took half of their multiple from my own later cash flows. The shared rule does not allow that. The ExitTest tab stays as a test.

**The bear against the record.** My bear keeps 19% of today's price in five years. The record's worst quarter of earners kept 64%. Bear sales in 2031 are 0.57 times today's, because test gear stays low and Hanwha makes the part itself. That is much harsher than the record. I leave it and say so. If the bear were worth the record's 64% in five years, the weighted value would rise by about ₩870 and the word would still be Avoid.

**The chance of losing half** comes from `shared/scripts/half.py`, the same sum for every company: about 25%. My own cases say 38%, past companies that earn money say 10%.

**Does the rule give a wrong answer here?** I see no sign of it. The word is Avoid at the lower quartile, the middle and the upper quartile.

# First review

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
