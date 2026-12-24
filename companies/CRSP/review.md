# Skeptic review of CRSP and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the value from the Inputs tab, matched all three cases, then raised 15 objections. Value moved from $14.39 to $15.95 (weighted) and the buy price from $10.80 to $11.96. The verdict stays AVOID at $39.97.

| Value per share | Bear | Base | Bull | Weighted | Buy below | Buy below, with the frontier odds |
|---|---|---|---|---|---|---|
| Before | $3.17 | $7.31 | $49.98 | $14.39 | $10.80 | not given |
| After | $2.74 | $7.56 | $57.96 | $15.95 | $11.96 | $14.72 (3% odds) |

Sizes below are changes in the weighted value with everything else as it now stands, unless stated. They do not add up exactly.

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | The $21 top of the range was wrong, and "my cases leave out a clean sweep" was false | Right | Range is now $10.19 to $25, and both ends come from tested runs. The clean sweep claim is gone. The rNPV tab shows that the bull already counts it at 1.5% |
| 2 | The bear used a contract right that the filing does not show | Right | Removed from every case. I opened the 2021 contract: either side may leave a product "after [***]", and the trigger and all royalty rates are blacked out. If the right exists and is used only where it helps, it adds $1.77. The reader's $0.23 bear was the old model without it. The new bear is $2.74 because of items 6 and 7 |
| 3 | Casgevy cost split does not fit seven quarters of data | Right in direction | Variable cost is now 45% / 40% / 33% of sales (was 34% / 32% / 28%), with a lower fixed cost to match. The fit gives 55%, give or take 16 points, but sales and time are 92% correlated, so it also picks up the factory build-out. Similar products aim for 30%. Weighing the two gives about 40%. Effect with fixed cost: -$0.91. At 55% everywhere the value is $11.34. The fit is in the rNPV tab and the memo |
| 4 | Casgevy volume too kind, price too harsh | Right on price; volume kept | Price now rises 2% a year in base and bull, like every pipeline drug, and is flat in bear (+$1.82). I kept my patient numbers: new ages, the Gulf and Europe are opening, and more than 500 people have started but not been infused. Starts stuck at 450 a year give $12.55. 50% more patients give $24.76. Both are in the memo, with management's "multi-billion dollar" claim |
| 5 | The CTX310 late-stage trial contradicts its source | Right | I re-read the source: "the trial we have to do is against acute pancreatitis". Base cost goes from $240M to $380M and launch from 2032 to 2033. Bull starts in 2027, as management plans (-$0.39). Memo, research file and catalysts corrected |
| 6 | Company costs are not tied to success | Accepted in bear, rejected in base and bull | In bear no late-stage trial starts, so the staff who would run them now leave by 2031 (+$0.39). In base I kept the costs. The reader's own two tests cancel: linking costs to approvals adds up to $1.51, and not cutting research costs $1.30 ($1.26 in the new model) |
| 7 | The model funds drugs that lose money | Right | At the start of each late-stage trial the model now stops a drug that would lose money from there. This stops all seven in bear, three in base (CTX611, CTX340, CTX321) and one in bull (CTX321). +$1.27 bear, +$0.31 base, +$0.59 weighted. I did not also use the wind-up value as a floor |
| 8 | The bull is not a full bull | Right | Bull fixed cost for Casgevy falls to $620M (was $845M) and the programme margin reaches about 50%. Its variable cost went up under item 3, so the net gain is small. Cash flows after 2050 now count in every case (+$2.74 bull, +$0.68 weighted). Bull goes from $49.98 to $57.96 |
| 9 | Tax ignores company costs | Right | Total tax can no longer exceed the rate on the company's own result (+$1.16 bull, +$0.22 base, +$0.33 weighted). I also apply it in years when the company as a whole loses money |
| 10 | Notes deducted at face value | Partly rejected | I kept face value. It is what the company must pay, and I give no credit for cheap debt in a case where the shares fall. The memo shows the other view: $17.24 at an 8% rate. The bull wording is fixed: the notes are debt today and turn into shares in 2031 |
| 11 | $250M early platform is a guess that carries weight | Right on presentation | Number kept. The memo now says part of the $771M research charge pays for the same work, so the net may be about zero. Tests: $12.84 at zero, $17.54 at $600M |
| 12 | Peer check mixes definitions of debt | Right | Leases of $192.9M are now taken off: $33.28 at Beam's value (was about $35) and $24.65 at Intellia's (was about $27) |
| 13 | Removing every company cost is not achievable | Right | The memo now shows half removed: $23.09. The full figure stays in the workbook, labelled as not achievable |
| 14 | "My odds are not harsh" used a picked example | Right | The memo now also gives zugo-cel, which is below its industry rate. With every drug at the rate nearest its stage the value is $13.23 |
| 15 | Pipeline peak sales are in 2040s dollars | Right | The memo table shows 2026 dollars, Casgevy included |

**Also added.** The frontier test: one infusion that ends high cholesterol for life, as big as Lipitor at its peak. It would be worth $139 a share today. The price needs a 20% chance of it. I give it 3%. All workbook checks pass, and a separate script matches the new values to the cent.

**Strongest argument against my verdict, and my answer.** My value sits just below net cash of $16.94 while the market pays well above cash for Beam and Intellia. The same yardstick gives CRSP $25 to $33, still under $39.97. Editas, another gene editor, trades at only about $80M more than its cash, so the market does not pay for all of them. My low figure rests on the company going on spending. A sale could beat it, and I cannot rule one out. I trust "worth less than $40" far more than "worth less than its cash".

# Second round: faults found in the Beam model, checked here

Beam and CRSP share a method, so a review of Beam (`companies/BEAM/data/skeptic_raw.md`) was used as a checklist.

| | Before | After |
|---|---|---|
| Bear | $2.74 | $3.19 |
| Base | $7.56 | $8.31 |
| Bull | $57.96 | $59.87 |
| Weighted value | $15.95 | $16.83 |
| Weighted value with 3% odds of the big idea | $19.63 | $20.49 |
| Start buying | $16.84 to $22.45 | $17.48 to $23.31 |
| Buy more | $13.15 to $16.84 | $13.79 to $17.48 |
| Verdict | AVOID | AVOID |

The price of $39.97 is still 71% above the top of the start-buying range. The rule for Watch is about 25%.

Effects are for each change on its own, added to the old model. They do not add up exactly.

| # | Fault | Found here? | What I did | Weighted |
|---|---|---|---|---|
| 1 | Unvested awards counted twice | Yes | The 1.98m unvested units stay in the share count, because those shares will be issued. Their $74.0M of unbooked cost comes out of future stock pay, spread over 2.4 years, and out of the shares issued later. Awards not yet made are charged in full. The $56.1M for options stays: they are under water at the bear and base values, so the count gives them no cost. In bull they are in the count too, a small overlap I left in | +$0.67 |
| 2a | Working capital never released | Yes, both ways | Receivables and stock now shrink with sales and are collected. But payables were also held at $90M for ever, even in a shrinking bear. They now follow cash costs and are paid down. This cuts bear and base and helps bull | -$0.19 |
| 2b | Loss-making late years kept | In bear only | From 2036 the company closes when carrying on is worth less than collecting its working capital. Bear closes at the end of 2036. Base and bull never lose money after 2036. Before 2036 I still make no early wind-up, as in item 7 above | +$0.03, or +$0.14 on top of all the other changes |
| 3 | Tax-loss limit | Yes: 50% was wrong, and 80% would be too | The 80% cap is US federal law. CRSP has no US federal losses. Its $2,017.4M is Swiss, with no percentage cap, and losses from 2020 on last ten years under a law in force from 2028. Now 100% and ten years, oldest first. The 50% was my rough cut for averaging. A simulation of 20,000 outcomes shows averaging is worth only $0.09 a share in base. 80% is right for Beam's US losses | +$0.64 |
| 4a | Cash flows after 2050 | Yes | Bull let Casgevy shrink 2% a year for ever, which would treat about 54,000 of 60,000 eligible people. After 2050 the whole company now fades like every other drug, 25% a year | -$0.38 |
| 4b | Better news lowers value | Yes, in bear | The go-or-stop test left out working capital and the overhead a small drug keeps alive after 2036. A bear CTX310 at three times the price cut the value by $0.16. Now each drug must pay for its working capital, and together they must beat the overhead that Casgevy does not cover. I raised each drug's odds, price and patients, and Casgevy sales, step by step in all cases: no step lowers the value. No decision changed at today's inputs. CTX611 now needs 52% odds of success, not 49% | $0.00 |
| 5 | Big idea smaller than the bull | No | $139 a share today against $60 for the bull, and $13.0B of sales against $2.9B. It leaves out cash and all other drugs, so it is on the low side. No change | none |

All workbook checks pass. A separate script reproduces both the old and the new values to the cent.

**Not changed, but worth knowing.** Beam ties company costs to whether a drug fails. CRSP sets one cost path for each case. The Beam review calls the Beam way more sensible. I did not change it, so that difference is still open.
