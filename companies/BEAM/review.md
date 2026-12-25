# Correction of 25 December 2026: new alpha-1 patients

**The word goes from Watch to Avoid.** One input was wrong. The review of 24 December below stands as it was written, but its Watch no longer holds.

**What was wrong.** The model took 500 / 800 / 1,500 new US alpha-1 patients a year (bear / base / bull). No source supported it. The reason given ("Medicare users have been flat") argued against it. It was used as net growth of the group, while nobody died. Work on Wave found this. I opened the main sources again and added one Wave did not have: the largest US test program found 0.4% severe cases in 515,480 tests, or about 400 a year at its 2017 pace. I agree with 150 / 300 / 600 a year net of deaths. Wave uses the same. See `data/new_patients.md`.

**Does a much better drug make doctors find more patients?** Not shown, so there is no step in the value. The rule, the findings and the what-ifs were written before any new value was seen. See `data/testing_step_up.md`. Wave should use the same rule and what-ifs.

| | Before, 23 Dec price | New price only | Corrected |
|---|---|---|---|
| Price | $26.23 | $26.08 (24 Dec) | $26.08 |
| New patients a year | 500 / 800 / 1,500 | same | 150 / 300 / 600 |
| Bear / base / bull value | $1.62 / $7.19 / $65.67 | $1.62 / $7.19 / $65.69 | $1.62 / $3.83 / $50.03 |
| Weighted value | $17.21 | $17.22 | $12.41 |
| With 2% odds of the big idea | $18.74 | $18.75 | $13.87 |
| Start buying | $16.28 to $21.70 | $16.28 to $21.70 | $11.74 to $15.65 |
| Buy more | $12.27 to $16.28 | $12.27 to $16.28 | $9.32 to $11.74 |
| Price above the top of the range | 21% | 20% | 67% |
| Same, without the big idea | | 29% | 83% |
| Stricter test: weighted value, start buying | $10.25, $10.34 to $13.79 | $10.25, $10.34 to $13.79 | $7.89, $8.03 to $10.70 |
| Average of the three five-year returns | -12% | -12% | -18% |
| Value if the BEAM-302 data hold / if approved | $20.19 / $30.49 | $20.19 / $30.50 | $14.30 / $20.52 |
| Word | WATCH | WATCH | AVOID |

**What followed from the correction.**

- **Base now sells BEAM-302.** The model picks the better of keeping or selling each lead drug. With 300 new patients, keeping it is worth $3.22 a share and selling it after good data $3.83. If Beam keeps it anyway, the weighted value is $12.10 and the top of the range $15.53. The word is the same.
- **The path of the share price** used for future share sales follows each case's own prices again.
- **The big idea sits on the bull.** The bull has less cash by 2041, so the cash in the idea falls from $14.6B to $8.9B. That takes about $0.17 off the top of the range.
- **The Tests tab now remakes the choice to keep or sell in every row.** Before, it held that choice fixed in some rows, which gives odd answers when base is so close to the line. Fed with the old inputs, the new tab gives the old published value, and the other rows come within about 4%.
- **The two approval rows on GoStop** now assume Beam still owns the drug in base. Otherwise a sold drug could not be approved.
- **The table on ReverseRNPV** goes to six times base sales, so that a $4B peak still fits in it.
- **New tab NewPatients** holds the other paths. Taking 3% deaths off year by year, not as one fixed number, adds one cent.

**How firm is Avoid?**

| At $26.08 | Weighted value | Top of start range | Word |
|---|---|---|---|
| 150 in every case | $10.86 | $13.84 | Avoid |
| 600 in every case | $13.29 | $16.92 | Avoid |
| Finds a quarter higher after launch | $13.03 | $16.66 | Avoid |
| Finds double after launch | $15.82 | $20.00 | Avoid (30% above) |
| Finds 2.9 times after launch | $19.18 | $24.04 | Watch |
| 750 in base and 1,410 in bull | $16.70 | $20.94 | Watch, just |
| Bull odds 25%, base 45% | $14.72 | $18.27 | Avoid |
| Bull odds 30%, base 40% | $17.03 | $20.88 | Watch, just |
| BEAM-302 price 25% higher in every case | $15.80 | $19.74 | Avoid |
| BEAM-302 price 50% higher in every case | $19.49 | $23.96 | Watch |

**Event test.** The guide allows Watch if a dated event could lift the range to the price. None does, so there is no `event.json`. The ranges below count the big idea.

| Good news | Chance | Range after it |
|---|---|---|
| BEAM-302 data hold, 1H28 | 82% | $14.04 to $17.80 |
| Risto-cel approved by the end of 2027, generous reading | 65% | $16.82 to $21.77 |
| Both of these | 57% | $18.16 to $23.53 |
| BEAM-302 approved, about 2029 | 51% | $19.48 to $25.25 |
| Both drugs approved | 48% | $20.10 to $26.12 |

The last row reaches the price by four cents. It needs two approvals, has no fixed date and falls short without the big idea ($24.91). All values are in today's money. Values also grow by about 11% a year with time. That is not news, so I do not count it.

**The stricter test** is reported above. `strict.json` is removed, because the brief keeps that file only for Watch or closer.

**Case odds stay at 30 / 50 / 20.** They rest on judgment and never rested on the patient count. I decided that before I saw the new value. They have no list of similar companies behind them, which the brief now asks for.

**Other points found, not changed in the model.**

1. The case odds have no list. Five points from base to bull are worth $2.31.
2. The $127M price for BEAM-302 is Wave's market value when I built this model, and Wave's share price has moved since. It now matters more, because base uses it. At zero, base keeps the drug and the weighted value is $11.90. At half of what the drug is worth in each case it is $14.29. Neither changes the word.
3. Base still plans a $350M share sale in 2028, after it has sold BEAM-302. It has no effect on today's value and a small one on the five-year price.
4. My CRISPR Therapeutics model has its own alpha-1 drug and a fixed 12,000 known patients, with no line for new ones. Small there.
5. One wording error in the memo is fixed: at UBS the analyst said 1,000 patients, 10% of those treated, at $1M each. He did not say "a year". No effect on value.

**Checks.** 0 formula errors, 150 of 150 checks pass. The separate script in `shared/strict` matches the three values to the cent and 3,000 random mixes within a tenth of a cent. Numbers typed in the memo (not live): $9.55, $425M, $1.3B, $1.9B, 79%, $21 for the buyer, the tops of range in the testing table, 83%, 750, 1,410 and the stricter test.

---

# Skeptic review of BEAM and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the value from the Inputs tab, matched all three cases to the cent, then raised 15 objections. I checked each one in the model, reopened the CMS data, the UBS transcript and the Canadian drug agency's review, and matched the method to the corrected CRSP model. The verdict moves from Avoid to Watch, and it sits close to the line.

| | Before | After |
|---|---|---|
| Bear / base / bull value | $0.50 / $5.16 / $68.45 | $1.62 / $7.19 / $65.67 |
| Weighted value | $16.42 | $17.21 |
| Weighted value with 2% odds of the big idea | $17.23 | $18.74 |
| Start buying | $14.97 to $20.03 | $16.28 to $21.70 |
| Buy more | $11.22 to $14.97 | $12.27 to $16.28 |
| Price of $26.23 against the top of the start range | 31% above | 21% above |
| Five-year return on the weighted price | 3% | 3% |
| Average of the three five-year returns | -15% | -12% |
| Value if BEAM-302 is approved | $19.62 (wrong) | $30.49 |
| Big idea, worth today / odds the price needs | $57 / 24% | $94 / 12% |
| Verdict | AVOID | WATCH |

Sizes below are changes in the weighted value, each on its own. They do not add up exactly.

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | "Certain approval" kept 30% weight on a bear in which Beam stops the drug | Right | New GoStop tab, section B. Each piece of news now reweights the cases by how likely it is in each one. Approval: $30.49. Data that hold in 1H28: $20.19. No approval: $3.22. Risto-cel approved on time: $18.18 if bear survives, $24.65 if it is ruled out. I show both, because one approval says little about the other drug. Point 5 of the memo is rewritten |
| 2 | The go-or-stop test ignored company costs, so good news lowered value | Right | The decision now compares four choices (each lead drug on or off) with company cost, tax, losses and working capital rebuilt for each. The 20% cost cut tied to risto-cel is gone, and the whole 90% now follows BEAM-302. That adds about $0.22 against the reader's version. Risto-cel already pays for its own plant, launch team and centres. If it needed 20% more of today's company to go on alone, the value would be $16.49 (Tests tab). Live checks in all three cases: better odds or a 25% higher price for either drug never lowers the value. A separate script moved odds and prices in 99 steps and found no drop |
| 3 | Working capital never released, late loss years kept | Right | Receivables and stock now shrink with sales and are collected by 2050 (+$0.41). The company closes when it loses money after 2036 (+$0.13). As in CRSP, payables and accruals now follow cash costs and are paid down (+$0.09, but bear loses $0.31) |
| 4 | Unvested awards counted twice | Right | **Same treatment as CRSP.** The 3.83m unvested units stay in the share count, because those shares will be issued. Their $81.6M of unbooked cost comes out of future stock pay, spread over 2.7 years, and out of the shares issued later. It can never exceed the stock pay charged that year. New awards are charged in full. The $85.0M for options stays charged (+$0.65) |
| 5 | The odds shown are not the odds in the value | Right | New column: chance Beam sells it, all cases. BEAM-302 51%, risto-cel 65%. "I sit above them" is gone |
| 6 | Company costs not handled as in CRSP, and the memo did not say so | Right to ask. Link kept | The link fits Beam: BEAM-302 is 84% of what its drugs are worth in base. CRSP already sells a drug and has seven others. The memo explains it and shows the price of being wrong: $15.58 if Beam cuts only half, $14.15 with no cut. Either gives Avoid. The tax limit stays at 80% (US law). CRSP uses 100% (Swiss law) |
| 7 | Bull pays itself $1,578M for unnamed research | Right | Now 1.15 times cost, about $900M, the CRSP bull figure, because both rest on the same two takeovers (-$1.07). Base stays at 1.0 times cost. At CRSP's $250M it would be about $1.22 lower. The memo says so |
| 8 | Large-buyer value not comparable with CRSP | Right | Same test in both: half of the company costs removed. $26.23, so even a sure sale only matches the price. The "84% odds of a sale" line is gone |
| 9 | BEAM-302 price decides the verdict and may be low | Price kept, tests added | I confirmed 198 grams per Medicare user in 2024, against 234 for a full year at 75 kg. Pricing on a full year gives $20.88. A 50% higher price gives about $27. I also confirmed the Canadian finding of a 93% price cut. With no sales abroad the value is $12.16. The two errors point opposite ways, so $0.96M stays |
| 10 | Bear too harsh at the end | Accepted in part | A stopped BEAM-302 is now sold for $127M, what the market pays for all of Wave, times the chance that the data hold (+$0.21). I did not use the reader's $200M to $400M: GSK gave Wave's drug back, and this bear has a drug that FDA has just delayed by three years |
| 11 | Base below net cash even when both drugs succeed | Right | New memo section. Base with both approved is $9.50 against net cash of $8.64. It says that this assumes nobody bids |
| 12 | Big idea smaller than the bull | Right | It now sits on top of the bull: $14.6B of cash and value from the existing drugs by 2041, after $6B for trials and launch (my judgment). A live check ties it to the bull. My odds stay at 2%. This adds about $0.70 to the start range |
| 13 | The verdict is a view on the bull's 20% | Right | Said plainly in the memo. No number changed |
| 14 | The two AATD forecasts nearly collide | Right | One sentence in the rivals bullet. Nothing changed in the numbers |
| 15 | Labels, and the chief executive's opposite view on patients | Right | 2033 dollars and 2026 dollars are labelled. The "conservative" remark is in the memo |

**Also tested and not adopted.** Medicare's price per unit rose 4.9% a year from 2020 to 2024. I kept 2% for every drug, as in CRSP. The reader puts the effect at +$1.74 if 4.9% ran to 2029.

**How firm is Watch?** Not very. Three things hold it up, and losing any one gives Avoid: the 2% odds on the big idea, now stacked on the bull; the 90% cost cut if BEAM-302 fails; and a price under about $27. I made each change for a reason that would hold either way. The cut to the bull's research value lowered the weighted value by more than a dollar. The action is the same under both names: do not buy at $26.23.

**Checks.** 0 formula errors, 149 of 149 checks pass. My separate script matched the three new values within two cents before the payables change, which it does not cover.

**Strongest argument against my verdict, which I accept as unresolved:** the market is paying for BEAM-302 to work. If FDA approves it, my own model says about $30. The drug has human proof and data due in 1H28, and someone who waits for $21.70 may never get it. My answer is that failure is worth about $3, and I put the odds at about even.
