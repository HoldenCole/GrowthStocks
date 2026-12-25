# Skeptic review of NB and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They checked the cash, shares, options and debt against the filing and they match. They raised 12 objections, some that the value was too kind and some that it was too harsh. I checked the claims at source where I could. The new inputs and their reasons were written in `data/spot_check.md`, sections 13 to 20, before the new version ran.

| Per share, US$ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.56 / 0.56 / 5.49 | 0.97 / 1.00 / 2.25 |
| Case odds | 35% / 45% / 20% | 37.5% / 37.5% / 25% |
| Weighted value | 1.54 | 1.30 |
| Start buying | 1.16 to 1.90 | 1.04 to 1.41 |
| Buy more | 0.87 to 1.16 | 0.78 to 1.04 |
| Weighted return a year, 5 years / 10 years | 2% / 5% | -3% / 1% |
| Worth on the day of a yes / start range that day | 3.17 / 2.22 to 3.89 | 2.05 / 1.39 to 2.32 |
| Start range if there is no yes by the end of 2027 | 0.84 to 1.12 | 0.83 to 1.10 |
| Chance the mine is built / built as planned | 31% / 14% | 11% / 3% |
| Worth on the day of a refusal, end of 2027, share of the cash (bear / base / bull) | 43% / 61% / 81% | 70% / 75% / 80% |
| Signal | Watch, on the loan decision only | **Avoid** |

Both versions, with and without the link between a yes and a good market:

| | Weighted | Start range | Range after a yes |
|---|---|---|---|
| My method, with the link | 1.30 | 1.04 to 1.41 | 1.39 to 2.32 |
| My method, no link | 1.18 | 0.92 to 1.22 | 1.28 to 1.76 |
| Stricter test, loan follows scandium | 1.07 | 0.81 to 1.08 | 1.07 to 1.43 |
| Stricter test, no link | 1.04 | 0.77 to 1.03 | 0.94 to 1.26 |

No version reaches the price of $2.47. So `event.json` and `strict.json` are gone, by the rule.

In the last column, "without it" is the final model with only that change taken back.

| # | Objection | Verdict | What I did | Effect on 1.30 |
|---|---|---|---|---|
| 1 | 43% of the mines that get built are bull mines. The record allows 25% | Right, my error | The cases are now markets only. How the building goes is drawn inside each case with one set of odds: 25% as planned, 58% at 25% over, 17% at 62% over. Those odds give back both records, 25% on plan and 25% of average overrun. Case odds come from a count of five independent views on scandium | If every mine went as planned: 1.81. With the old case odds: 1.24 |
| 2 | A refusal costs half the cash in one day | Right, my error | The cash is followed quarter by quarter: closing costs, a small head office, interest. Three routes with odds counted from seven companies. No cut on the day, and the Treasury rate from the pay-out back to the refusal | With half the cash lost that day: 1.05. With all of it kept: 1.67 |
| 3 | Two worlds are mixed | Right, my error | One world: everybody sees the market, nobody sees the overrun. One price for all new shares in each market. ioneer is the example: a closed US loan, and a partner who left over prices | The other world, one price for all markets: 1.00 |
| 4 | Bear and base should not be equal, and a mine nobody wants would be stopped | Right, my error | If the mine is worth less than the cash to those who must pay, it stops. That happens in bear and base. They are close again (0.97 and 1.00), now for a reason: both hold the cash | Part of 3 |
| 5 | The link between a yes and a good mine is assumed. The stricter test is too harsh | Half right | The consultant in the technical report says neither Traxys nor Lockheed is willing to sign a contract a bank would lend against. So a yes means such contracts were found. That supports a link, not its size, so I show both. The stricter test now lets the loan follow scandium | No link: 1.18. Half: 1.24 |
| 6 | Dysprosium and terbium carry the bull and are not shown | Right, my error | Prices fade in a straight line from today's US level: to China's price by 2031, to the reserve price by 2033, halfway by 2036. They are in the price table | Today's US price for ever: 1.43. Reserve price in bull: 1.17 |
| 6b | The bull sells scandium at $2,900 with no fall from its own supply | Kept, shown | It is the low end of the one good forecast, and the case has its own odds now | $2,500: 1.17. 75% sold: 1.12 |
| 7 | 33% for the loan is a guess with a formula on top | Right | The memo says the honest range is 18% to 50% | No loan ever: 1.33. A certain loan that closes: 1.82 |
| 8 | Watch was the right word on the draft's inputs, and fails when 1 is fixed | Right | The rule is applied as written. A yes ends the range at 2.32, below the price | Signal only |
| 9 | No base rate for studies that get built | Right | I searched and found none. The memo says so in the text and in the list of missing facts | None |
| 10 | The memo hides changes after the first run | Right | One paragraph in the memo | None |
| 11 | Workbook pages of zeros | Right | Sensitivity and ReverseDCF carry one line and the rest is folded. Valuation and Metrics have a line on top. Summary explains "Too dear" and the event rule beside the word | None |
| 12 | Does it belong on the list? | Agreed | The memo calls it a dated bet on one mine, not a frontier company | None |

**What moved the value most.**

1. Building results drawn from the record, not one perfect bull. It takes about 0.51 off.
2. The refusal value. It adds about 0.25.
3. Dysprosium and terbium that fade. It takes about 0.13 off.

The stop rule matters as much, but it cannot be taken back alone, because the refusal value stands in its place. The first and the second work against each other, as the reader said they would.

**What I rejected or did not take over.**

- "With 75% of cash the value rises by 0.22" is not an input I copied. My own sum of spending and routes came to 74% on average, so we agree by different ways.
- Berkeley alone cannot set the refusal value. It is one of seven companies. Its cash is confirmed in both reports.
- The four that returned money count half. Their cash was the price of the project itself, which is easier to return than money raised for a mine.
- Bull odds of 10% to 15% (their fix for 1). That was right for a bull that had to be on plan. Now a good market and a good building are separate, and both together get 6%.

**Changed after seeing a result.** No input changed after the first run of the new version. Before that run I fixed one slip in the new code: a new plan could not count as spent more than the cash there was.

**How close it is.** Watch would come back if a yes were sure to close (range to 3.16), with a good market at 30% instead of 25% (2.49), at a discount rate of 10% (3.32), or at a price of $2.32 or less. I had named approval by the end of 2027 as the event in the first draft and kept it. A closing has no date that anyone has set.

**Not confirmed.** From search summaries only: Intrepid's buy-back, Leo Lithium's last payments, Winshear, Montero, Gabriel's cash, Thacker Pass's first draw, and the reason ioneer's partner left. I opened Berkeley's two reports, Leo Lithium's 2024 annual report, Intrepid's letter of November 2015 and an article on ioneer.

**Strongest argument against my verdict, which I accept as unresolved:** the shares cost 92% of cash with no debt, Berkeley traded at or above its cash after its refusal, and Perpetua is worth $2.09B with a loan approved but not closed. A board that stops spending tomorrow makes the shares cheap.
