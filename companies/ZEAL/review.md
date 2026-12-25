# Skeptic review of ZEAL and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The arithmetic and the filed figures matched. The reader then raised 14 objections and would not sign "start buying" for real money. I agree with most of them. **The signal goes from Start buying to Watch, and it is a close call against Avoid.** The company also fails the growth rule over five years and over ten, so it leaves the list whatever its signal says.

| Per share, DKK | Before | After |
|---|---|---|
| Bear / base / bull value | 74 / 216 / 832 | 52 / 171 / 816 |
| Odds of the three cases | 35% / 45% / 20% | 11% / 86% / 3% |
| The same values, if petrelintide is approved | 67 / 222 / 939 | 49 / 177 / 920 |
| The same values, if it fails | 67 / 180 / 405 | 49 / 149 / 379 |
| Weighted value if approved / if it fails | 361 / 151 | 194 / 137 |
| Weighted value | 289 | 177 |
| Weighted value, with my 1.5% odds of the big idea | 305 | 194 |
| Start buying | 228 to 304 | 143 to 191 |
| Buy more | 211 to 228 | 138 to 143 |
| Stricter test: weighted, start buying, buy more | 210, 152 to 202, 114 to 152 | 162, 129 to 172, 129 |
| Weighted return a year, 5 years / 10 years | 11% / 10% | 1% / 5% |
| Growth a year in the bull, 5 years / 10 years | -11% / 12% | -12% / 11.6% |
| Signal at 231.50 | Start buying | Watch |

I wrote every changed input and its reason in `data/spot_check.md` before the run.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The 2027 gap with consensus is not one payment | Right, my error | I rebuilt costs from the guide and the named trials. A new Consensus tab goes line by line. Analysts hold about 77% of the milestone and about DKK 0.4B more other costs than I do. Nobody has published why | Costs in 2027: 2.9B to 3.3B. In 2028: 3.5B. Sell trigger 3.8B to 4.0B. Weighted -8 |
| 2 | The bull is a stack, and 20% is generous | Right | One rule now sets the odds of all three cases: seven groups that nothing ties together, 25% / 50% / 25% in each, and every mix counts for the nearest case. The memo shows what each step adds | Bull 20% to 3%. Weighted 258 to 177 |
| 3 | Roche pays more than the drug is worth to it | Right, my error of logic | Roche pays only when its own share of the drug is worth more than what it still has to pay | Base chance after a good result: 85% to 21%. Chance it is ever paid: 14% weighted. Weighted -12 |
| 4 | Cash of 2028 is set against today's price | Right, my error | Cash is discounted to today | Drugs cost DKK 95 a share before, 130 now, or US$1.3B |
| 5 | Win, failure and weighted value do not tie | Right, my error | Each case counts at its own odds of approval. The workbook now checks that the three tie | No approval odds reach the price, not even 100%. The bull needs 11% |
| 6 | The base case sits on a cliff | Right | A chance of launch replaces the switch | A 5% smaller share: -18 to -21 before, -9 now |
| 7 | The stricter test says Watch | Right | Rerun with the reviewer's grouping. The hand-set buy-more range is gone | 210 (Watch) to 162 (Avoid) |
| 8 | The memo misdescribes its ranges | Right, my error | It now says that the top is the price that returns 7% a year, and the bottom is 25% lower | Text only |
| 9 | A bidder ignores worth | Right, my error | A bidder pays the value of the case plus half of what it can save. The Metsera example is discounted | Bids add 6 before, 4 now. Metsera example 49 to 47 |
| 10 | The late bear fix came after seeing the result | Right | The special bear cut is gone. One rule holds everywhere: research never costs more than the cash can pay to 2036. The old fix had added 3.4 to the weighted value | Bear keeps 14% of its research after a failure |
| 11 | Two reruns fail the cash check | Right, my error | Solved by the rule in 10 | Every rerun passes every check |
| 12 | Near-certain costs are discounted at 11% | Right | Money that leaves before the end of 2028 is valued at 2.1%, what the cash earns. Later costs can still be cut, so they stay at 11%, and the memo gives that figure too | Weighted -6. Another -12 if 2029 and 2030 counted |
| 13 | Three things are too harsh | Left as they were | See "What I rejected" | None |
| 14 | Facts that hurt are missing | Right | The memo now has the falls of 17 to 19 November, no insider buying, short positions, the bull's US$10B of sales beside the brokers, the Jefferies cut, and one place that explains why the shares halved | Text only |

**Also changed.** The base chance of approval for survodutide in liver disease goes from 60% to the industry record of 56% (weighted -1). Trial spending by year follows how the annual report says contracts are booked.

**What moved the value most.** First, the odds of the cases: -81. Second, Roche paying only for worth: about -12. Third, higher costs: about -8. The last two are taken alone from the final model.

**The weak side of my rule for the odds.** The rule was set before I saw its result, and I kept it. It has a flaw. It counts good but not great outcomes as the base case, and the base value sits low among them. The plain average of all the mixes is DKK 214, not 177. On that average I would start buying at 172 to 230, still Watch, but by only DKK 2. At the reviewer's own odds (38 / 47 / 15%) the weighted value is 222 and the signal is Start buying. On the other side, with the bull at 2% instead of 3% it is Avoid. So the signal is a rule's answer, not a firm finding.

**What I changed after seeing a first result.** Two faults in how I had built the new rules, both found before I ran the odds. The cap on research now also holds after an approval (base 163 to 167, weighted +2 at the old odds). And Roche's worth is now tested the way the written rule says (base 167 to 171, weighted +1). Both raised the value. No input changed after I knew the signal.

**What I rejected.** All three points of objection 13. A higher market total: Goldman's US$95B dates from 2025, Morgan Stanley's patient count fits my number, and the reviewer would not double mine either. A bigger big idea: DKK 1,303 is clearly above the bull after success (920), and the odds are a guess, so a larger number would only look exact. Higher approval odds: the industry record of 57% pulls the other way, and I end at 64%. I also did not take the reviewer's 15% for the bull. It had no rule behind it.

**Not confirmed.** The trial budget, which the company refuses to give. DKK 150M a year of costs in 2027 and 2028 that I cannot tie to a named project. The study of forecast errors behind the chance of a launch, which I read only through a quotation. A date for Phase 3b. The reason for the falls in November.

**Strongest argument against my verdict.** The lowest of 16 analyst targets is 250, above the price. If the bull deserves about 9% and not 3%, this is a buy today. The drug is clean, and one good trial could make the shares worth several times more. My Watch says that approval alone does not do that. People must also choose a gentle drug, at a price that holds.
