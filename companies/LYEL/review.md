# Skeptic review of LYEL and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They raised 14 points. I checked them at source. The word changes from Watch to **Avoid: too dear**. The value changes little, because the points pull in both directions.

| Per share, US$ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.72 / 2.96 / 26.15 | 0.94 / 3.28 / 24.09 |
| Case weights | 35 / 40 / 25% | the same |
| Weighted value | 7.98 | 7.66 |
| Start buying | 6.64 to 9.30 | 6.39 to 8.86 |
| Buy more | 4.98 to 6.64 | 4.80 to 6.39 |
| Start range after an FDA yes in 2028 | 10.42 to 13.89 | 10.25 to 13.66 |
| Stricter test, weighted | 3.97 | 3.75 |
| Chance of losing half in five years | 65% | 65% |

All inputs were settled and written down first (`data/spot_check.md`, section 9). Then I ran the model once.

| # | Objection | Verdict | What I did | Effect |
|---|---|---|---|---|
| 1 | The event is more than three years away, so Watch is wrong. The date range omits the bear case | Right, my error | The word is Avoid. The named event is now the FDA answer in 2028. The memo says the trial result comes between the end of 2029 and the end of 2031 | Watch to Avoid |
| 2 | An FDA yes misses the price by little, and small changes close it | Right | Said in the verdict box, with the size of each change that would close it. A yes gives a top of 13.66 against a price of 14.84. Closing it takes 4 points on the trial odds, 4% more patients, 4% more price, or a bull weight of 27% | Wording |
| 3 | The class grows faster than I assumed | Right | Eight quarters of US sales, split into price and doses with Medicare's own price files. Doses grew 10.6% in the last four quarters. Second line now grows 8 / 13 / 17% a year, was 5 / 10 / 13%. Third line stays at -5 / -2 / 0%. All cells: 2.3 / 6.6 / 9.8% | +1.16 |
| 4 | The share after a win is too kind | Mostly right | 22 / 38 / 52%, was 22 / 40 / 60%. The reviewer's 20 / 35 / 50% goes a little further than the evidence | -1.38 |
| 5 | Selling costs are too kind | Mostly right | 115 before the result, was 90. After a win 160 / 170 / 190, was 140 / 150 / 170. After a loss 70, was 65. I did not take 130, because Autolus pays for three regions | -0.71 |
| 6 | Third line alone is slightly harsh | Half right | Base share 30%, was 25%, so first sales match Autolus. Bear and bull stay. The memo gives the break-even shares: 39% after a loss, 47% before the result | +0.15 |
| 7 | Head-to-head odds are about right. The 63% against 63% table needs a note | Right | Odds unchanged. The memo says from when each trial counts, and names two losers and one winner | Wording |
| 8 | The buyer odds are about right. Name Juno | Right | Named, with its $9B | Wording |
| 9a | Second-line sales could start one year after the result | Refused | See below | none (it would add 1.42) |
| 9b | Income from abroad is too low | Right | 2 / 6 / 11% of US sales, was 0 / 4 / 8% | +0.35 |
| 10a | The price of the 2027 shares is too kind | Right | 1.07 times today, was 1.18 | -0.15 |
| 10b | A refused company cannot sell $300M of shares | Right, my error of logic | It would be worth about $156M. Holders now get what refused companies traded at | -0.21 |
| 11 | FDA odds about right. A bull weight of 27 to 33% could be defended | Refused | See below | none (27% would add 0.54) |
| 12 | Eight months is the follow-up of people in complete response only | Right, my error | The filing says 12 months for growth-free time and eight for complete responders. Both are in the memo | Wording |
| 13 | The launch loss mixes the base and the bear case | Right, my error | Base case only: about $200M in 2029 and $156M in 2030 | Wording |
| 14 | The $11.00 in `catalysts.md` also drops the plant risk | Right, my error | Plant risk stays in. The top is then 10.00 | 11.00 to 10.00 |

Each effect is the final model against the same model with that one input put back.

**Also changed.** Net price is 480 / 510 / 530 thousand, was 470 / 500 / 520, because Medicare's January 2027 file is higher (+0.31). The memo mentions the loan's cash covenant, whose size is not given. In the statements a case that sells the drug now repays the loan in that year. That moves no value.

**What moved the value most.** Faster growth of the class adds 1.16. The smaller share after a win takes 1.38 away, and selling costs take 0.71.

**What I changed after seeing a first result.** No input. The statement fix above came after the run.

## What I refused, and why

- **Second-line sales a year sooner.** Yescarta's own second-line trial read out on 28 June 2021 and the FDA cleared the use on 1 April 2022, nine months later. My results come at the end of a year. A yes then falls in the last quarter of the next year, and the first full year is the one after. If I am wrong, the value is 9.08 and an FDA yes gives a top of 16.49. The word would then be Watch.
- **A higher bull weight.** The list of later drugs says 33%. All four winners had a large owner or partner, and three had already won a randomized trial. I count that trial apart. Raising the weight would count it twice. This is judgment. At 27% an FDA yes gives a top of 14.72, still short by 12 cents. At 28% the word would be Watch.
- **The fastest growth (18 and 22%).** It needs all cells to grow faster than they do today, for five more years, with antibodies and cells made in the body on the way. It would give 9.78.

**Not confirmed.** No company splits sales by use or by line of treatment. So the growth of second line alone is my inference. Infusions in 2022 come from a secondary source. How many of the Breyanzi doses go to other blood cancers is my estimate (400 a year of both drugs).

**Strongest argument against my verdict, which I accept as unresolved:** the word hangs on $1.18. The FDA answer falls inside three years, has a 63% chance, and lifts the top of my range to 92% of the price. Four points on odds that nobody can know would make it Watch. Against that, the stricter test gives a top of only 5.91 after a yes, and most of what a yes is worth still depends on a trial that ends years later. Avoid at this price is right by the rule. It is not a strong statement about the company.
