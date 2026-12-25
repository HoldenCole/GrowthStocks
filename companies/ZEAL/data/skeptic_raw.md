# ZEAL: skeptic review, 25 December 2026

Price DKK 231.50. Draft: start buying, weighted DKK 289, stricter test DKK 210 (Watch). I reran the workbook formulas through `shared/strict/evaluator.py` (it reproduced 73.86 / 216.10 / 831.72 and both ranges). "W" is the weighted value a share. Every effect is one change at a time unless stated.

**Bottom line.** The arithmetic is sound and the headline signal follows the project rule. It is not thin on that rule: the price is 24% under the top of the range. It is thin on evidence. The value comes from one stacked bull case, the stricter test says Watch, and the 2027 cost gap with consensus is not explained.

## Objections, most serious first

1. **ERROR (value probably too high). The 2027 gap with consensus is not "the same payment".** The memo explains earnings of 8.33 against -23 by the US$575M alone. The bull case already holds that payment: revenue 4,377 and earnings of DKK 22 a share. Consensus has almost the same revenue (4,170) and only 8.33. The revenue difference explains about 3 of the 14 kroner. The rest, about DKK 0.8 to 0.9B before tax, looks like higher costs: about 3.7 to 3.8B against 2.9B in the model. The model lifts R&D only 3% in 2027 (2,316 to 2,377), the first full year of three Phase 3 trials with 7,000 people. Caveat: revenue and earnings averages may come from different analysts. Effect if analysts are right for 2027 and 2028: W 289 to 270, stricter test 210 to 191. It also puts consensus next to the memo's own sell trigger (costs above 3.8B). Fix: explain the gap, test it in the table, reconsider the trigger.

2. **JUDGMENT (too high). The bull case is a stack, and 20% is generous.** If only the petrelintide inputs take bull values and everything else stays at base, the bull is worth 301, not 832. The other 530 needs higher prices, more patients, the combination, survodutide, rare drugs and research that beats its cost, all together. Two of these pull against each other: the bull has the highest price and the most patients, while the memo says patient numbers grow as prices fall. Bull with base patient numbers: 651. With base prices: 593. At bull odds of 15% (bear 38%, base 47%), W is about 254 before other fixes. The signal turns to Watch at about 11.7% if the odds go to the bear, 10% if they go to the base. The memo's "11%" is only the point where value equals price, with the odds moved to base. Fix: 15% at most, and show both break-even points.

3. **ERROR of logic (too high). Roche pays more than the drug is worth to it in the base case.** Base gives 85% odds that Roche starts Phase 3b after a good result, for a drug with peak sales of US$1.4B. From the workbook's own flows, Roche's half plus its sales elsewhere is worth about US$450M to 650M in mid-2029 (my 50% to 70% margin on sales elsewhere). The chance-weighted combination adds roughly US$250M to 300M. Against that Roche would owe 575M, 75M at launch, about 105M of sales steps and about 200M of trial costs. That is the listed mistake "a buyer who ignores worth". Base odds of 40% after a result: W -3. None after a result: base 204, W 284. Never in the base: base 190, W 278.

4. **ERROR (presentation, flatters). Cash of 2028 is set against today's price.** Point 2 of the memo says the drugs cost DKK 95 a share, or US$0.9B. It subtracts DKK 136 of end-2028 cash, not discounted. The workbook's own next line (CashLeft row 18) gives DKK 110 today. The drugs then cost about DKK 121 a share, or US$1.2B.

5. **ERROR (presentation). Win, failure and weighted value do not tie.** The memo shows 317 with approval, 194 without, 63% odds and 289. Those give 271. Averaged by each case's own odds the values are 361 and 151, which with 6 for a bid give 289. The odds the price needs are then about 35%, not 31%. In the base case 222 and 179 leave out the bid while 216 includes it. The 63% also counts the bear's 50%, though the bear never launches. The chance that petrelintide is launched alone is 45%. Fix: show 361 / 151 / 35% and the 45%.

6. **JUDGMENT (fragile, both ways). The base case sits on a cliff.** Cut petrelintide's share, or the price, by 5% and base no longer launches it: base falls from 216 to about 192, W by 18 to 21. The launch decision also removes the US$575M paid after the result. The memo does not say so. With base inputs halfway to the bull, base would be 389. Three points describe such a curve badly. Fix: state the cliff, or add a middle case.

7. **JUDGMENT (stricter test confirmed). It says Watch, and it is a near thing.** I reproduce 210 and 152 to 202. With my own grouping (trial quality drives approval, class appeal and months on drug; patient numbers and prices apart) I get 212 and 155 to 206. Tying all demand to petrelintide gives 232 and a top of 231.0, 50 ore under the price. With the bull at 15% it is 189 and Avoid. In 68% of the mixes the shares are worth less than the price. The published "buy more" range there (114 to 152) was set by hand because the rule gave its ends in the wrong order (164 to 152).

8. **ERROR (presentation). The memo misdescribes its own ranges.** It says the ends come from rates of 13% and 9%. Neither does. The top (303.6) is the 7% return cap. The bottom (227.7) is 75% of the top. Fair value at 13% is 281. So "top" and "middle" are both 304, and the middle of "buy more" (228.5) is above its top (227.7). A bid chance of 0% or 25% does not move the range at all. No effect on the signal. Fix the text, and cap the middle in the shared engine.

9. **ERROR (small, too high). A bidder ignores worth in the bear.** It pays all the cash plus US$1.0B for drugs worth nothing: about DKK 240 a share today against 67. In the bull there is no bid at all. Dropping the bear bid: W -2.4. All bids: -6.4. The memo's "5% chance of a Metsera price adds 49" is not discounted: about 38 on the model's own bid timing.

10. **JUDGMENT (small). The late bear fix is fair but was made after seeing the result.** The bear now keeps 25% of research after a failure, against 45% in the base. At 45% the bear is 64, not 74, W is 286, and cash is DKK 1.5B short by 2036. A board would cut, so I accept it. The review note must state the +3.4. My rough wind-up value at the end of 2029, after 0 to 15% waste, is 60 to 72, so the bear is a real bear.

11. **PRESENTATION. Two reruns still fail the cash check:** "own research costs 20% more" (bear short by DKK 0.5B by 2036) and "half the leftover cash wasted" (bear short by 0.8B). Neither flips the signal and neither is in the memo table. Mark them on the Tests tab, or let research shrink to fit.

12. **JUDGMENT (small, too high). Discounting near-certain costs at 11%.** I confirm about DKK 8 to the end of 2028. It is about DKK 21 if costs to 2030 count, though those can partly be cut. Certain income is understated by only 0.7. Disclosed already; add the longer figure.

13. **JUDGMENT (too low). Three things are harsh.** (a) My market total for the base, all regions, is about US$49B in 2030, against Goldman's US$95B, the source used for the 7% price fall. The 2027 total of about 40B does look close to today's pace, so I would not simply double it. Price held at 299 gives W 321. (b) The big idea is worth DKK 1,303 today. The model's own engine, with bull sales doubled to US$20B, gives 1,770 (alone approved) to 2,090 (both approved). At 1.5% odds that adds 7 to 12. It does beat the bull after success (938, or 1,083 with everything approved), as it must. (c) Approval odds: a 9-point gain over placebo, and 11.8% for Novo's cagrilintide alone in its Phase 3 trial, support 65% to 75% for a pass. Odds of 60/75/85 give W 297. The 57% record gives 264.

14. **PRESENTATION. Missing facts that hurt.** The unexplained falls of 4.3%, 3.4% and 4.1% on 17 to 19 November, no insider buying, and short positions of 3.67% are in `research.md` but not in the memo. Bull sales of both products together (US$10.0B) are above KBC's 7B and Jefferies' 6B, which cover petrelintide alone. The memo compares only the 5.7B. On the other side, KBC kept a target of DKK 500 with its 7B.

## Answers to the points raised

- **63% approval.** Defensible, if anything a little low. No step is counted twice: 57.1% already covers trial, filing and review, and the combination's 45% is correctly 25% divided by 55.7%.
- **12% on a gentle drug.** Still a guess. At 10% in every case W is 236; at 8% it is 222 and Watch; at 16% it is 298. I found no published share either.
- **US prices.** 255 falling to 143 fits the government deal, the US$299 cash price and Medicare's 245.
- **Roche terms.** 50/50 in the US and Europe, royalty outside, US$1,225M and 2,400M of milestones, and US$175M still owed all agree with the Q3 report.
- **The US$575M.** The model is nearer the truth than consensus. In December 2025 the CFO said the same would "follow in 2027". The CMO said Phase 3b comes once the Phase 3a filing is moving, which I read as 2029. The February 2026 call gave no date, and I found none in the Q3 or December 2026 transcripts. Consensus of 4.17B implies about 80% odds in 2027. The model's three cases imply 15%. Certain in 2027: W 308. Never: 269.
- **Survodutide.** DKK 54 is reasonable. The memo should mention that Jefferies cut its odds from 60% to 40%. With liver odds of 30/40/55, W is 283.
- **Rare drugs.** DKK 18 is fine. The December 2026 release does not mention a priority review voucher, and I found no evidence of one.
- **Why the shares halved.** 10.7% against the 13% to 15% that brokers wanted (-36%), 19% quitting survodutide (-23%), weaker prices, slipped dates. The memo covers these, but scattered.

## Growth rule: is the fail fair?

Yes, but for a different reason than the -11%. That number only shows that 2026 held a US$700M lump. The rule should still fail, because there is nothing to compound inside five years. In the bull, petrelintide adds no revenue by 2031; all repeating income then comes from survodutide and rare drugs (1.4B). Growth of repeating income (+83%) starts from DKK 68M and would pass almost any biotech, so do not use it.

Ten years is the better lens here, and it still does not pass. Bull revenue in 2036 is DKK 13.7B: 11.7% a year from 2026. If petrelintide is certain to work it is about 13.5%. Only if everything is approved does it reach about 15%.

**What it is.** Neither a compounder nor a mature royalty story. It is a cash box with an option on one drug. It could be several times bigger: 3.6 times in the bull, more in the big idea. But that takes one in five odds at best, by the memo's own cases, and two years of waiting. If the list wants growth that builds year by year, leave it out. If it accepts trial options, it belongs in a separate group, and the rule should be "value after success, times odds", not sales growth.

## Checked at source
Q3 2026 report (cash 3,293 + 10,216, receivables 3,792, treasury shares 4,772,905, Roche terms, US$175M due 2026 to 2027), annual report 2025 (US$575M linked to Phase 3a and US$575M to Phase 3b, EIB terms), nine-month release (costs 2.7B to 3.0B), forecast page (4.17B, 8.33, targets 250 to 550), transcripts (December 2025, February, March, Q3 and Citi 2026), dasiglucagon release, cagrilintide registry entry (11 May 2027, 300 people), Swissinfo on KBC. All matched. Goldman and Morgan Stanley pages refused to open, so I could not check them. Transcripts were read through extracts, not in full.

## Would I sign it?

**No, not as "start buying" for real money.** Under the project rule the headline signal survives my main corrections. With costs 0.4B a year higher in 2027 and 2028, Roche at 40% after a result, no bear bid and the bull at 15%, W is 239 and the range 189 to 252. But the stricter test with nearly the same changes gives 179 and Avoid. I would sign it as **Watch, with 25 February 2027 (cost guidance, Phase 3b date) and May 2027 (cagrilintide alone) as the events**. I would sign a small first position only if costs for 2027 come in near 2.9B, objections 1 to 5 are fixed, and the odds of the bull are argued from evidence.

**Strongest argument against me:** the lowest of 16 targets is 250, above the price, the bear still leaves 74, and a single good readout from a clean drug is worth several times that loss.
