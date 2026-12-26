# Skeptic review of JOBY and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The project lead turned the review into eight decisions. I checked each at its source, applied them together in one run, and kept the word that came out. **The word moved from Avoid to Watch, narrowly, for one dated event.**

| | Before | After |
|---|---|---|
| Bear / base / bull value | $0.21 / $0.46 / $4.89 | $0.23 / $0.60 / $4.89 |
| Case odds | 56% / 26% / 18% | 52% / 30% / 18% |
| Weighted value | $1.12 | $1.18 |
| Start buying | $1.10 to $1.49 | $1.40 to $1.87 |
| Buy more | $0.82 to $1.10 | $1.07 to $1.40 |
| Range after a certificate | $2.22 to $3.19 (today's money, 40%) | $2.96 to $4.18 (money of 31 December 2028, 43%) |
| Range after FAA pilots fly for credit | $1.80 to $2.54 (52%) | $2.44 to $3.30 (53%) |
| Stricter test, start buying | Not run | $1.09 to $1.48 |
| Stricter test, after a certificate | Not run | $2.19 to $3.22 |
| Word | Avoid | Watch |

| # | Objection | Verdict | What I did | Effect |
|---|---|---|---|---|
| 1 | Event ranges were in today's money | Right, my error | Cash, debt and shares are rolled to the event day, and only later cash flows count. The certificate uses my base date | Top after a certificate $3.37 to $4.18. **This turns the word** |
| 2 | Stock pay was divided by the case's own worth | Right, the guide now says so | Divided by the market price path | Base shares in 2031: 3,357M to 2,578M. Base value $0.46 to $0.60 |
| 3 | The big idea missed Tesla and paid less than the bull | Right, my error | One of 25 is 4%, up from 2%. The idea is now worth $11.11 today, a little above the bull carried on. A check in `sensitivity.py` stops it from falling below | Adds $0.40 to the value. The word is Watch without it too |
| 4 | List 2 looked at three years for a five-year case | Right, my error | I recounted at five years: 17 makers, 65%, 18% and 18%, average 1.71 times | Odds 52%, 30% and 18% |
| 5 | "If the board stopped today" was too kind | Right, my error | The fourth quarter's cash use and the 54.6M staff awards are counted | $1.40 to $1.14 a share |
| 6 | Three facts were wrong or thin | Right, my error | Eclipse made 161 in 2008. Cirrus delivered 721 in 2006. The first-half 2027 target is training and Joby's own flights | Wording. My mid-2027 start of FAA flights is now called hopeful |
| 7 | The gap to the record was not explained | Right | The memo states it: 0.63 times today's price against 1.31. The certificate explains about a third of the gap and new shares about two thirds | No change in value |
| 8 | Inputs were changed after results | Right | The memo and the run log say so, with the direction: up each time | No change in value |

**What I did not change, and why.** Aircraft numbers stay, as decided. With 20% more aircraft the bull is worth $6.46 and the weighted value is $1.46, and the word is the same. The $0.45 a share in the late-certificate half of the bear stays. The guide's own row for shares at over 20 times sales gives $0.47.

**What I changed after I saw the result.** One thing, in the ranges if an event does not come. They used one cent for the bear in 2031, and now use $0.37, the bear's own figure. The word did not move. Details are in `data/spot_check.md`, part 6.

**Why the word is weak.** It rests on one test. It falls to Avoid with $1M more cost per aircraft, a third fewer aircraft, a 14% discount rate, my own named peers, or a year's delay. The stricter test does not reach today's price even after a certificate.

**Strongest argument the other way, unresolved.** Cash is 57% of market value, and 43 past loss-makers that rich in cash averaged 1.9 times their price after five years. If my cases did as well as the record of all 293, the word would be Start buying.
