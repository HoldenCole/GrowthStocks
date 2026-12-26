# Skeptic review of HYLN and what changed

A fresh reader attacked the model. Full text: `data/skeptic_raw.md`. The reader signed the word Avoid and found the range too low. I checked the claims at source. Most hold, and some changes cut the other way. The word stays Avoid.

| Per share, $ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.12 / 0.23 / 0.67 | 0.15 / 0.17 / 1.26 |
| Odds | 75% / 15% / 10% | 77% / 11% / 12% |
| Weighted value | 0.19 | 0.28 |
| Weighted value, with my 2% odds of the big idea | 0.28 | 0.37 |
| Start buying | 0.24 to 0.32 | 0.32 to 0.42 |
| Start buying, big idea left out | 0.17 to 0.23 | 0.25 to 0.34 |
| Buy more | 0.20 to 0.24 | 0.26 to 0.32 |
| Bull cash flows, without the $0.01 floor | -0.81 | 0.75 |
| Weighted return a year, 5 years | -24% | -21% |

| # | Objection | Verdict | What I did | Effect |
|---|---|---|---|---|
| 1 | The bull loses money on growth, and the floor hides it | Right, my error | New price, learning, plant cost and late margin, each on evidence. The memo shows the figures without the floor | Bull cash flows -0.81 to 0.75. The base stays below zero, at -0.59 |
| 2 | The bull price is below the base, plant and learning too harsh | Right | Price $2,750 per kW in both, from two calls. Learning 23% in the bull. Plant $1.0M per MW by 2033. Volume kept | Price +0.06 weighted, learning +0.03, plant +0.01 |
| 3 | Two share prices in one case | Right, my error | The 2031 price of the case, discounted at 13%, with a 3% fee | Bull +0.04, weighted less than 0.01 |
| 4 | The bear counts the burn twice | Right, my error | Debts come off first. 0.58 of cash, not 0.45 | Bear 0.12 to 0.15 |
| 5 | The big idea has fewer shares than the bull | Right, my error | 435M shares, against 334M in the bull of 2036 | Idea today 4.71 to 4.55 |
| 6 | Sales are a poor sign of holder value | Half right | The rule stays. Odds are now the middle of my two lists, because the rule turns on whether bought size counts | +0.02 weighted |
| 7 | An outside check is missing | Right | Redone and added to the memo: 0.33 on average since the end of 2022 | About 0.42 today. Sets nothing |
| 8 | The magnet test leaves out the harm | Right, my error | A stop in 2027 or 2028 sets the launch back a year | -0.05 weighted. A certain stop: 0.17 |
| 9 | The four reversals were not sound | Right, my error | Judged on evidence: base price in, at 2,750. Cheaper bull plant in. Cheaper first units and lower bull overhead out, no source | In row 2 |
| 10 | The base goes on when stopping is better | Right | 50% at the end of 2028, from four of seven companies below their cash. Half a sale, half a stop | Base with no stop 0.06, now 0.17. It was 0.23, when every ending was a full-price sale |
| 11 | "Even at 100%" depends on a thin bull | Right | Rewritten. A certain bull is a Watch. A certain bull with 160 MW in 2031 is a buy | Wording |
| 12 | A quote that is not in the filing | Right, my error | Fixed everywhere. Two more quotes corrected: the company's words on the lawsuit, and one paraphrase in quote marks | None |
| 13 | Management's statement on cash is missing | Right | Both halves are in the memo | None. The $40M sale stays |

**What moved the value most.** The price per kW (+0.06), the magnet delay (-0.05) and the bull's fall in cost (+0.03).

**What I changed after seeing a first result.** One input: the bull no longer gives 5% to a sale below its own share price (+0.003 weighted). I also tried taking the base off its cash flows (+0.003). I took that back, because the reason was the answer. See `data/spot_check.md`, Part 7.

**What I rejected.** Lower bear spending in 2027 and 2028: in the year this board closed the truck business it did not cut early ($82.2M of research against $81.6M). A base price that falls only 1% a year: Bloom's prices fell faster as it grew. A base plant cost that starts at $1.6M per MW: a late launch does not reach the goal sooner. The reviewer's odds of 73%, 15% and 12%: no count gives them.

**Not confirmed.** What holders of Hyzon got. The cost of a KARNO unit. What AEP pays for the first 190 MW. The Enverus article behind the big idea.

**Strongest argument against my verdict, which I accept as unresolved:** a rival has just sold 190 MW to a utility, buyers are short of power, and one firm order can multiply a small company. If the bull were certain and reached 160 MW in 2031, the shares would be worth $2.62 today. My Avoid says that is unlikely, not impossible.

## 26 December 2026: the year-five sale multiple

A study of 1,864 past prices (`screen/frontier/multiples.md`, section 8) gave one formula for what buyers pay. It now holds for every company outside drugs. I wrote the inputs down before the run (`data/processed/multiple_inputs.json`) and kept what came out. Later the same day the project added one step, an industry ratio. Both runs are shown.

| Per share, US$ | Before today | Formula alone | Formula and industry ratio: now |
|---|---|---|---|
| Sale multiple 2031, times sales: bear / base / bull | 0.80 / 2.10 / 4.00 | 1.01 / 3.88 / 5.86 | 0.97 / 3.73 / 5.64 |
| Same, 2036 | 0.80 / 1.40 / 2.20 | 0.78 / 2.28 / 3.83 | 0.75 / 2.19 / 3.69 |
| Bear / base / bull value | 0.15 / 0.17 / 1.26 | 0.15 / 0.24 / 1.96 | 0.15 / 0.24 / 1.87 |
| Weighted value | 0.28 | 0.38 | 0.37 |
| With the big idea | 0.37 | 0.47 | 0.46 |
| Start buying | 0.32 to 0.42 | 0.42 to 0.58 | 0.42 to 0.56 |
| Buy more | 0.26 to 0.32 | 0.32 to 0.42 | 0.31 to 0.42 |
| Top after a firm order of 5 MW | 1.35 | 2.13 | 2.04 |
| Signal at $2.06 | Avoid, too dear | Avoid by price; a Watch on that one event | Avoid, too dear |

**The word is close to a change.** A firm order of 5 MW or more by the end of 2027 would bring the top to 2.04, two cents under the price. The rule for a Watch asks that an event lifts the range to the price, so the word stays Avoid. A price of 2.04 or less would make it a Watch on that event. I give the order 12%.

**With my own named peers the word is Avoid:** 0.28 weighted, top of 0.44.

**The industry ratio is 0.89, so the factor is 0.96.** I took all thirteen power-gear makers this model had named and left none out. I had already seen their ratios when the step was added.

**The band is at its widest.** All three cases lose money in 2031. The quarter marks of past companies give 0.26 to 0.54. **I think the base multiple is too high.** The base has a gross margin of -4.5% in 2031, and the formula has no such companies. It hardly matters: with the base back at 2.1 times the weighted value is 0.01 lower. Bear sales in 2031 are $12M, under the $20M where the past prices begin.

**Bear factor 0.5,** because Hyliion loses money on sales of $16M. The 75% of the bear in which the board stops or sells keeps its value. My bear ends at 15% of today's price. The record's worst 40% of small loss-makers ended at 31%. Mine is harsher, because bear sales in 2031 are 0.73 times today's.

**Chance of losing half: about 65%,** which is 84% of the bear's 77%, from the record. The data site shows 20.2 times sales, which would put it at 77%. But that figure leaves out the investments that mature later. With all $121M counted the stock sells at 15.7 times.

**Shares.** The bear now grows 1.5 times: $10M of shares sold in 2031 at that year's price. Base and bull were over the rule. They now sell fewer shares, because the price path is higher: 1.87 and 1.45 times today's count in 2031, not 3.12 and 1.73.

**What follows.** The big idea uses the bull's 2036 count plus 100M. That count fell from 334M to 273M, so the idea now has 373M shares and is worth 5.31 today, not 4.55. This adds 0.02 to the value with the idea.

**The second calculation,** rerun with the new multiples, gives 0.16, 0.26, 1.75 and 0.36 weighted, against 0.15, 0.24, 1.87 and 0.37.
