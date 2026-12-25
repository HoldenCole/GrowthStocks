# Skeptic review of PYC and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They traced the cash, payments, trial facts and rivals to the sources, and they match. They raised ten objections. I checked each at source, wrote every new input with its reason in `data/spot_check.md`, changed all of them together and ran the model once. The signal stays Watch, for the same event. The opening claim of my first memo was wrong and is gone.

| Per share, A$ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.37 / 0.52 / 1.98 | 0.33 / 0.49 / 2.28 |
| The same, if PYC-003 is approved | 0.41 / 0.94 / 5.26 | 0.40 / 0.87 / 6.93 |
| The same, if it is not | 0.37 / 0.50 / 1.27 | 0.33 / 0.43 / 0.58 |
| Weighted value if approved | 1.62, wrong weights (2.49 with the right ones) | 3.02 |
| Weighted value if not approved | 0.61, wrong weights | 0.41 |
| Weighted value | 0.76 | 0.78 |
| Weighted value with the big idea | 0.88, at 1.5% odds | 0.92, at 1.0% odds |
| Chance of approval, mine / what the price needs | 12% / 91% | 14% / 43% |
| Start buying | 0.69 to 0.91 | 0.75 to 1.00 |
| Buy more | 0.58 to 0.69 | 0.61 to 0.75 |
| Stricter test: start buying | 0.54 to 0.71 | 0.52 to 0.70 |
| Start range after good data, Q4 2027 | 1.89 to 2.52 | 2.11 to 2.84 |
| Start range after bad data, Q4 2027 | 0.32 to 0.43 | 0.27 to 0.37 |

The failure rows are not like for like. Before, "fails" meant only that Phase 2/3 fails for certain. Now it means every future without approval.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | "Even certain approval barely pays" uses the wrong weights | Right, my error | Each case counts by its own odds of approval: 16%, 48% and 37%. Win and failure now tie to the weighted value, and the workbook tests it. The opening line, the flip table and `scorecard.json` are redone | Value if approved: 1.62 to 3.02. Of that, the weights alone give 2.49. Chance needed: 91% to 43% |
| 2 | All cases use 42,000 patients | Right | 42,000 from insurance claims, 67,800 from the Mayo Clinic's scan classes, 54,900 halfway. Each is cut by the share treated in practice, checked against tolvaptan in the US (5% to 6% of those diagnosed) and Japan (5% to 28%) | With 42,000 in every case the value would be 0.63, not 0.78 |
| 3 | The bear board stops early even after good data | Right, my error | The enrolled patients run on to Q4 2027 in every case, also after bad first data. A small chance of a good result after bad first data is new. I lowered the chance after mixed data so that the total stays at the published 30% in base | The tree and the event now both say 28%. Stopping after bad data would be worth 0.41 instead of 0.33 in bear |
| 4 | The Watch leans on the big idea | Right | The memo shows both tests with and without it. The big idea is new, larger, and taken from the bull's 20% | After good Q4 data the top is 2.84 with it and 2.23 without. On the stricter test, 1.68 and 1.03 |
| 5 | Licence terms are thin and not shown | Right | Four deals instead of one. Fee US$75M, 112.5M and 280M, payment at approval, royalty of 8%, 12% and 15%. Terms are printed in the memo and on the Deals tab | With the old terms: 0.77 |
| 6 | Statements follow a route base does not take | Right | Statements now follow each case's route: a licence in bear and base, alone in bull. The other route stands beside it. The licence fee also costs that year's tax refund, which I had missed | Base FY36 income: A$660M to A$103M. Base new shares: A$598M to none |
| 7 | Regulus's forecast may already be cut for risk | Right, cannot be settled | The filing lists the chance of approval among its assumptions and does not say how it was used. I take halfway between no cut and a full cut, so buyers pay 0.7 times my old share. The memo no longer uses the forecast to support class sales | Buyer in base: US$465M to US$311M. With no cut: 0.80 |
| 8 | A 32% share assumes equal promotion | Right | I read the paper. At the promotion PYC can pay for, it gives 22% to 28%. Three real cases: Tegsedi 20%, Wainua 8%, Izervay about 40%. Shares are now 15%, 24% and 40% | With the old shares: 0.89 |
| 9 | The eye drug is forced to run at a loss | Right, my error | It stops in June 2027 in bear and base. In bull its sales are worth more than its cost, so it goes on | Running it to the end: 0.75 |
| 10 | Even odds on the refund are generous | Right | 85% that interest counts. The tax office says the refund follows the small-business turnover rules, and its list for those includes bank interest. I have both from search extracts only | With even odds: 0.80 |

**Also changed.** After a licence the company stays open with a small team. Before, it might have closed while owed a royalty. The old big idea (A$6.0B of sales) was worth 1.7 times an approved bull. After the changes to the bull it would have been worth only about 1.3 times. The new one is the kidney drug as the standard, with A$11.4B of sales. It is worth 2.2 times an approved bull today.

**What moved the value most.** Each step is undone alone from the final model. More patients in base and bull add 0.15. The lower share takes away 0.11. Stopping the eye trial adds 0.03. The refund and the buyers' prices take away 0.02 each. So the total hardly moves, but the spread between a win and a failure is much wider than I first showed.

**What I changed after seeing a first result.** No input. I ran the new inputs once and kept them. Later edits are to words, tables and charts only.

**What I rejected.** No objection as a whole. I did not take three of the suggested figures. The reviewer's combined fix raises patients only in the bull. I raise them in base too, because the claims count misses patients there as well. I let the buyers' share fall by three tenths, not by half, because the filing does not say that a cut was made. And I set a licence fee per case, not US$150M in all, because the deals run from 75 to 280.

**Not confirmed.** The 60.5% of Mayo Clinic patients: I have it from a search extract, not from the paper. The tax office pages refused me. The split of later licence payments between approval and sales is not public, so counting a quarter is my judgment. Whether the Regulus forecast was cut stays open.

**Strongest argument against my verdict, which I accept.** If the drug works, the shares are worth about twice the price. All of that comes from the bull case, where an approved drug gives A$6.93. In base it gives only A$0.87, because PYC licenses the drug early. An owner who trusts the board to hold out for a better deal, or who thinks approval is likelier than 43%, should buy. And on the stricter test without the big idea, even good Q4 2027 data would not make today's price fair.
