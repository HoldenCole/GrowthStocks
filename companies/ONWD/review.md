# Skeptic review of ONWD and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader traced the price, shares, debt and filed figures to the sources and they match. They then raised 15 objections, most of them about the logic of what happens after the trial. I checked each one at source. The verdict stays Avoid, but it is a closer call than before.

| Per share, € | Before | After |
|---|---|---|
| Bear / base / bull value | 0.03 / 0.26 / 1.60 | 0.10 / 0.59 / 2.34 |
| The same, if the implant wins | 0.03 / 0.45 / 2.45 | 0.16 / 1.11 / 3.59 |
| The same, if it fails | 0.04 / 0.11 / 0.27 | 0.07 / 0.18 / 0.37 |
| Weighted value | 0.45 | 0.77 |
| Weighted value, with my 3% odds of the big idea | 0.55 | 0.84 |
| Start buying | 0.46 to 0.67 | 0.65 to 0.94 |
| Buy more | 0.34 to 0.46 | 0.49 to 0.65 |
| Weighted return a year, 5 years / 10 years | -17% / -10% | -10% / -1% |

Values, odds and prices below were written down with their evidence before the first full run. Three were changed after it, and I say so at the end.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The buyer pays less than the market price in the same case | Right, my error | Each case now has one share price path. A buyer pays the deal price or what the shares are worth alone, whichever is higher | Buyer per share in 2028: 0.02 / 1.08 / 5.37 to 0.58 / 3.75 / 7.41 |
| 2 | New shares after a win are sold far above the case's own value | Right, my error | After the trial result, new shares are sold at the case's own value. Bear and base cannot pay for a launch that way, so they are sold or closed. Bull can. The 2027 sale still follows the market price, because it is months away | Going alone in bear and base: assumed before, not possible now. If the 2027 sale also had to be at own value: 0.55 weighted |
| 3 | No real precedents for a sale at approval | Right | New Deals tab: four deals near approval, six later ones, and seven companies with no early buyer. Chance of a buyer 15% / 30% / 50%, from 4 of 14. Price €85M / €388M / €747M: the lowest up-front price, the middle and the highest | Base buyer: €116M to €388M. A certain buyer must pay €608M to reach €2.00, or €437M at 61% odds |
| 4 | After a failure the company sells shares for years | Right, my error | It closes: three times in four at once, otherwise a year later. Closing cost raised from about €9M to €14M (five months of pay, trial follow-up, leases). The loan and unpaid bills come first. Holders are paid in September 2028 or June 2029 | New money after a failure: 76 in bear and 61 in base, to none |
| 5 | In bear a win is worth less than a failure | Right, my error | A win is floored at the failure value. I also tested eleven inputs step by step: better odds, sales or prices never lower any case | Bear win against failure: 0.03 against 0.04, to 0.16 against 0.07 |
| 6 | CVRx is missing and Axonics is dropped from the average | Right | Both are in. My base sales stay below the new middle, because the pool of patients is small. Costs are now set beside CVRx, NeuroPace and Inspire | Middle launch in year 5: $22M to $40M. Launch team 50% dearer: 0.77 to 0.74 |
| 7 | The odds are explained badly | Right | Goals stated as in the registry: two for effect and one safety measure with no pass mark. The claim that the bar rose is gone: the company's call and the registry use different score names. Second base rate added and checked | No change in value |
| 8 | The pool is too big and its label is wrong | Right, my error | Multiplied by 78% and renamed "already being treated" | Pool 58,449 to 45,590. Share by 2036: 3% / 8% / 21% to 3% / 10% / 27% |
| 9 | The implant price is above what Medicare pays | Right | I opened the CMS file: $31,526, of which $25,552 is for the device. The price is now that device part, plus the odds (35% / 65% / 100%) of the extra payment CVRx won | Price €33,000 / 40,000 / 47,000 to €27,000 / 29,600 / 32,700. Cost: 0.03 weighted |
| 10 | The bull case is not a real bull | Right | A buyer comes half the time at approval, at the top price. If not, a buyer comes half the time in 2031 at nine times sales. The value if it wins now stands in the first table | Bull 1.60 to 2.34, above today's price |
| 11 | The fourth quarter hurdle is wrong | Right, my error | 101 units and €2.4M of product sales, in the memo and in `catalysts.md` | 94 to 101 units |
| 12 | Money raised "after a win" counts money raised before it | Right, my error | Counts from 2028 only | €356M and 2.6 times the market value, to €340M and 2.4 times |
| 13 | The sell trigger fires in my own base case | Right, my error | An issue price below €1.20, before costs | 1.50 to 1.20 |
| 14 | Two house rules on method are not followed | Half right | The two values of 2036 are shown and explained (€34M and €140M). I keep multiples for the range and say why | At 14% and 10% the value is 0.73 and 0.80 |
| 15 | The loan could be explained more simply | Right | The memo says the lender may convert on the day of a win, and that the half counts once | Wording only |

**Also changed.** Ottobock, a device maker, holds 9.67% of the company. My first draft of the new Deals tab said no device maker held a stake. I caught that in my own check. The memo now names Ottobock, and the odds of a buyer rose (see below). The big idea now assumes 225M shares, not 190M, in line with the new way of raising money. The memo also tests the trial date: on the day of a win my start-buying range would be about €1.26 to €1.79.

**What moved the value most.** Each step is taken alone from the final model. Real deal prices for a buyer add most: with my old buyer prices the new tree gives 0.53, and with my old odds as well, 0.46. The share price path cuts the other way: the bear and base cases can no longer go on alone. Closing after a failure lifts the failure value from 0.12 to 0.18.

**What I changed after seeing a first result.** Three things, each for a reason that holds either way. A buyer who pays cash in 2031 is no longer averaged with holding to 2036 (0.57 to 0.63). Money paid out early is carried forward at 7% in the test of a 7% return, which does not move the value. And the odds of a buyer rose from 10% / 20% / 35% once I saw that Ottobock already holds a stake, as the four buyers did (0.63 to 0.77).

**What I rejected.** The discount-rate range (14): most of the value is one sale price in 2028, so that range would be only a few cents wide and look far too exact. The price of €250M to €400M for the base buyer (3) I did not take as given, but the deals led me to €388M. I kept the odds of approval (7): both base rates run high, and the reader finds that they do not decide anything.

**Not confirmed.** The price of Relievant, and Respicardia's approval date. The loan's conversion price is still not published.

**Strongest argument against my verdict, which I accept as unresolved:** the shares are a bet on December 2027. If a trial win takes them back to January's high of €4.79, that bet is worth €2.22 today, more than the price. And a buyer who is certain to come at about €608M, less than Edwards paid for Endotronix, makes today's price fair. My Avoid is a view that such a buyer is unlikely.
