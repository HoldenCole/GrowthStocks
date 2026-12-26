# Skeptic review of IPX and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They traced the shares, cash, refunds, study and price to the sources, and these match. They signed the word Avoid but not the range, which they found too low. They raised 15 objections. I checked each one at source and settled every input in `data/spot_check.md`, part 5, before one rerun. The word stays Avoid. The range moves up by less than they asked, because some errors ran the other way.

| Per ADS, US$ | Before | After | Reviewer |
|---|---|---|---|
| Bear / base / bull value | 0.35 / 0.78 / 9.36 | 0.59 / 1.38 / 9.79 | 1.05 / 1.80 / 11.20 |
| Odds | 50% / 37% / 13% | 50% / 39% / 11% | 50% / 36% / 14% |
| Weighted value | 1.68 | 1.91 | 2.74 |
| Weighted value, with the big idea at 3% | 2.05 | 2.44 | 3.42 |
| Start buying | 1.81 to 2.51 | 2.20 to 2.93 | 3.05 to 4.10 |
| Buy more | 1.36 to 1.81 | 1.65 to 2.20 | 2.30 to 3.05 |
| Start buying, without the big idea | 1.44 to 2.16 | 1.66 to 2.41 | 2.40 to 3.43 |
| Weighted return a year, 5 years / 10 years | -24% / -9% | -21% / -9% | |

| # | Objection | Verdict | What I did | Effect on weighted value |
|---|---|---|---|---|
| 1 | Share sales start too late, at a collapsed price | Right | A sale of 3.4M ADS at $10.48 net in the first half of 2027, the same in every case. Size and price cut come from its own eight sales. 70% odds that buyers are there, so $24.9M counts, not $40M | +0.25. With no sale 1.66, with a sure sale 2.01 |
| 2 | The board stops at the wrong moment | Half right | One date was wrong, but so is the best date in hindsight. Two of eleven failed companies stopped with money left. So 25% at the end of 2027, 75% in June 2029, the same formula in all cases | -0.38 |
| 3 | The bear price feeds on itself | Right, my error | New shares in bear sell at what a stop in June 2027 would pay, less 10% | About +0.03, with Titan sold in a stop |
| 4 | Titan is too low against what buyers pay | Right in kind | 3%, 10% and 22% of the study value with yttrium at its past average ($436M). I added Thunderbird, Kasiya, Coburn and Fingerboards to their list. The average of eight is 8% | +0.35. Titan from 3 / 8 / 63 to 13 / 44 / 96 |
| 5 | The big idea is smaller than the company's own plan | Right | 10,000 t of parts at $150 in 2036, about six years late: $19.78 today, not $13.95. Lower than their $25: 20% margin, not 22%, and more time to wait. The $71 was the whole plan on time | None. Range +0.5 |
| 6 | Army money is counted as profit | Right, and worse than they said | The base order buys only machines, which the US owns. A fifth of it and half of the work options count: 2.5 / 5.2 / 15.3, not 12.5 / 16.5 / 45.0 | -0.13 |
| 7 | Margins jump after 2036 | Right, my error | A formula now takes the margin of FY36: 7% in base, 18% in bull | -0.07 |
| 8 | The bull starts slowly | Half right | 75, 260, 600 and 1,050 t in FY28 to FY31. FY28 sales now pass the lowest broker figure. Their 300 and 700 need a full order book on opening day | +0.07. Theirs would add 0.17 more |
| 9 | The cash-flow half of base has little meaning | Accepted | The memo says that a stop pays more than carrying on, and that the 2031 price holds base up | None |
| 10 | Odds a touch kind, halfway is 53 / 36 / 11 | Right on the slip | 11% for bull. Three points go from bear to base for two failures that still exist. I did not take 14%: the US building money is already in the case as cash | -0.17 |
| 11 | A bulk Army order at 16% is too kind | Right | 8%, labeled judgment, with CPS and Ceradyne named | None. After the order: 5.48 to 8.12 |
| 12 | Two wrong reasons in the late changes | Right | Base is no longer called close to break-even: its EBITDA is -17% of sales in FY31 | None |
| 13 | Amaero and Titomic left out of the multiples | Right | The memo says why. 5 and 6 stand | None |
| 14 | Money already spent on the next step is charged again | Right | $8.7M of refunds bought equipment for it: that much less in bull, half in base | +0.04 |
| 15 | Small text points | Right, one rejected | AP&C at 5.4 times sales holds: C$35M for C$6.5M of 2013 sales. Better source added. Metalysis is marked as press | None |

**Second calculation.** It now stands on its own for all three cases, the price path and Titan. It gives 0.60 / 1.38 / 9.48, or 1.88 weighted.

**Found in my own second look.** Building money for this year was too low against the September quarter: 8 to 12, or -0.06. Errors in both directions are listed in part 5.

**What I changed after seeing a result.** Nothing. The late stop in bear includes one small share sale in FY29. Without it the weighted value would be about 0.06 higher.

**What I rejected.** A certain $40M sale. The best stop date in hindsight. 14% of the full study value for Titan in bull, because it holds yttrium at 95 times its past price. Bull odds of 14%. With their figures for sale, Titan, tonnes and odds my model gives 2.63, near their 2.74, and still Avoid.

**The three open figures.** Customer receipts of $63,480 are in the company's annual report; the SEC copy is cut before that table. FY28 broker sales of $84M fit the growth figures that the page still shows. Past oxide prices are in the study itself.

**Not confirmed.** The price paid for Coburn, and the first Toliara study value, come from the press. The 70% for a share sale is judgment.

**Strongest argument against my verdict, which I accept as unresolved:** brokers expect sales near $84M in FY28. If that comes true with bull costs, the shares are worth about $36 today. A 30% chance of it would make the price fair.

## 26 December 2026: the year-five sale multiple

A study of 1,864 past prices (`screen/frontier/multiples.md`, section 8) gave one formula for what buyers pay. It now holds for every company outside drugs that sells on growth and margins. I wrote the inputs down before the run (`data/processed/multiple_inputs.json`) and kept what came out. Later the same day the project added one step, an industry ratio. Both runs are shown.

| Per ADS, US$ | Before today | Formula alone | Formula and industry ratio: now |
|---|---|---|---|
| Sale multiple FY31, times sales: base / bull | 5.00 / 6.00 | 4.94 / 5.59 | 6.17 / 6.98 |
| Same, FY36 | 2.00 / 3.30 | 2.68 / 3.97 | 3.34 / 4.95 |
| Bear / base / bull value | 0.59 / 1.38 / 9.79 | 0.59 / 1.36 / 9.20 | 0.59 / 1.87 / 11.17 |
| Weighted value | 1.91 | 1.83 | 2.25 |
| With the big idea | 2.44 | 2.40 | 2.80 |
| Start buying | 2.20 to 2.93 | 2.14 to 2.85 | 2.49 to 3.43 |
| Buy more | 1.65 to 2.20 | 1.63 to 2.14 | 1.87 to 2.49 |
| Signal at $12.33 | Avoid, too dear | Avoid, too dear | Avoid, too dear |

**With my own named peers the word is Avoid:** 1.91 weighted, 2.22 to 2.96.

**May the formula judge this company?** The metal plant, yes. The Titan mine, no. Twelve makers of titanium and similar metal went through the formula before the run. Their prices spread 1.8 times around the middle of price over formula, and 2.8 times around the middle of value over plant. Without Tekna, which shows little plant, it is 1.9 and 2.1. That is a narrow win. Four slow makers (Osaka, Toho, Baoji, Oerlikon) sit close together at 2.8 to 4.4 times plant. IperionX still grows fast in FY31 in both cases, so it does not look like them. The list with sources is in `multiple_inputs.json`. Titan is not in sales, and it keeps 3%, 10% and 22% of a study value of $436M.

**The industry ratio is 1.95, so the factor is 1.25.** I took all eleven metal makers in the model's peer table and left none out. I had already seen most of their ratios when the step was added. The factor adds 0.42 to the weighted value, and it rests on a price level that may not last until 2031.

**The band is at its widest.** The base loses money in FY31 and the bull earns 4% of sales. The quarter marks of past companies give 1.49 to 3.50. The word is Avoid at both ends.

**A kind margin counts twice.** Gross margin is on full cost: metal, power, plant staff, the idle plant and four fifths of depreciation. Base 12.8%. Bull 38.9%, above every full maker on the list. At Carpenter's 31% the bull multiple would be 6.2, the bull 10.09 and the weighted value 2.13. I did not change it.

**The bear keeps its value,** because it is a stop. **Chance of losing half: about 50%,** the whole bear, because the stock has almost no sales. My base also ends below half of today's price.

**Shares.** Base 1.96 and bull 1.38 times today's count in FY31, over the rule of 1.3 and 1.2. They were 2.29 and 1.43. New shares sell at a higher price now. The own record is 2.58 times in four and a half years.

**What follows.** The big idea uses the bull's FY36 count plus 14M ADS. That count fell from 56M to 53M, so the idea now has 67M ADS, not 70M. This adds 0.03 to the value with the idea.

**The second calculation** still ties: 0.60, 1.86, 10.85 and 2.22 weighted, against 0.59, 1.87, 11.17 and 2.25.

**The strongest argument against my verdict is stronger now.** If broker sales come true with bull costs, the shares are worth $52, not $36. A 20% chance of it would make the price fair, not 30%. With the bull multiple held at 6.98 it is $40 and 27%.

**A slip in the memo, fixed.** It said large makers trade at 2.3 to 10.6 times sales. Oerlikon, in the model's own table, trades at 1.5. No value moves.
