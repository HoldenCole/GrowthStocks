# 504A Innovacell: skeptic review, 24 December 2026

Tests marked "my run" come from a scratch copy of `independent_check.py` with one change each. It reproduces 33 / 109 / 625, weighted 185.
Originals opened: Phase 2 paper (UCL), annual report S100XUN8 p.80, the 23 July EVERSANA notice, the 17 December forecast cut, the 11 November briefing transcript (logmi), EU trial register, Axonics 10-K, Takeda/TiGenix 2016 release, D. Western warrant notice, J-TEC report, Q3 results.

**Inputs tie.** Price 420, shares 45,152,144, cash 10,014.4M, borrowings 1,660M, EIB cap EUR 37.5M and 16.25%, guidance -3,000/-3,100M, J-TEC 721,978/1,627,773, D. Western 90% and 67.85%, Axonics 55,000 implants and US$22,000 to 28,000, Phase 2 table values. I found no wrong filing number.

## Objections, most serious first

1. **ERROR. Partner terms do nothing in the model, but the memo says they matter.** Moving the share of sales up 10 points leaves all three cases unchanged (WhatIf row "Partners leave 10 points more": 33/109/625). My run: cutting every share to 10% and removing all European and US fees also changes nothing. Only at 20 points more does the bull move (weighted ¥200). "Selling alone in the US" is also exactly ¥185. After a win no case takes the go-alone route (Val tabs, row a against b and c). Yet the memo says of the Japan contract "The share of sales matters more" and lists "more than 60% of sales kept" as something that would change its mind. *Effect:* none on value; it misdirects the reader. *Fix:* say so, drop both claims, shorten "Who gets the money?", and show the inputs that do drive value (item 2).

2. **JUDGMENT. The input that decides the bull is hidden.** After a win holders get 50% of what a stronger owner would gain (`b_sh`, "Judgment. Half each"). The bull is 67% of value and nearly all of it is this route. My run: 30% / 50% / 70% / 85% / 100% gives the weighted value below. It is in neither the flip table nor "What I could not verify". At about 91% the signal becomes Watch. *Direction:* probably too low, since a seller with an approvable product and rival bidders usually keeps more than half, but there is no evidence either way in the folder. *Fix:* add it to the flip table and support it with deal evidence.
   - 30%: ¥153. 50%: ¥185. 70%: ¥228. 85%: ¥262. 100%: ¥297.

3. **ERROR (missing fact). The trial evidence is stronger than the memo says.** The memo says the strong result "rests on 41 people". The paper reports a wider group: everyone with leakage of ten years or less, 76% of the trial. At 12 months the high dose beat placebo there with p < .015 and effect 0.52 (51 against 63 people), and the low dose also won (p = .043, effect 0.39). Neither memo nor research.md mentions it. Fidelia uses that ten-year limit. It is still picked afterwards. Put through the memo's own shrinking formula it gives 73%, not 43% to 56%. The field record (3 of 9) also counts leg-nerve devices and leaves out Innovacell's own Phase 2 win. *Effect:* odds of 55% to 58% look fairer than 48%. That gives ¥203 to ¥211 (+18 to +26). Too low. *Fix:* add the row to the Phase 2 table and rerun.

4. **ERROR. "¥42B makes today's price fair" is wrong.** That figure is where ¥420 touches the TOP of the start range (10% discount rate). At ¥42B the weighted value is ¥355, or ¥376 with the big idea. Fair value reaches ¥420 at about ¥52B (my run). It appears in the memo ("A buyer could pay up") and catalysts.md. Makes the stock look better than it is. *Fix:* use ¥52B, or say "brings the price to the top of my start range".

5. **JUDGMENT. A certain win is too harsh in bear and base.** In the bear, a certain win with approval in all three regions is worth ¥42, against ¥222 of cash a share today: the company closes and gives away approved rights in three regions 90% of the time. After a win the base market value is ¥12.2B, ¥7.2B above cash; the bear is ¥1.1B BELOW cash. Compare TiGenix on the day its cell trial won in 2015: about EUR 116M, roughly ¥20B, up 22% to 24% (Labiotech and BioCentury, search only). *Effect:* if the bear always found its own ¥12B buyer, certain full success is ¥425, not ¥373, and today's value ¥205. If holders keep 70% instead of 50% (item 2), certain full success is ¥484. So the claim "still below the price" rests on two judgments. *Fix:* do not headline ¥373 as a ceiling.

6. **JUDGMENT. Buyers' prices contradict each case's own worth.** In base the product is worth ¥2.9B to a strong owner, yet an early buyer pays ¥30B. In the bear it is worth zero and a buyer pays ¥12B. In the bull it is worth ¥110B and the buyer pays ¥60B. The early price also ignores patients, prices and approvals, so the bear reads ¥33 on seven lines of the flip table. *Effect:* capping base and bear at worth gives ¥167 (too high by 18); the bull errs the other way. *Fix:* tie the price to case worth, or explain overpaying as history (Oceana, TiGenix).

7. **ERROR. EVERSANA "takes no risk on the product".** The 23 July notice says part of its fees is deferred without interest and recovered according to results, and calls it a model that shares risk and return. The transcript says deferred fees are repaid out of sales cash. The size is not given. *Effect:* none on value today (item 1). *Fix:* "takes some risk through deferred fees; the amount is not published".

8. **ERROR (missing facts). Partner plans differ from the model.** The company said on 11 November that the Europe deal will be close in form to the US one, where Innovacell keeps the rights and pays for services. The model books a licence with a 2029 fee of ¥1.5B (base) and ¥4.3B (bull). Japan is a co-promotion in which Innovacell keeps the licence. The 17 December notice says economic terms are already agreed, with one party, after a new bidder joined in 2026. The memo gives only a slipped fee. *Effect:* near zero on value, but it raises confidence in the 2027 fee and removes one in Europe.

9. **JUDGMENT. Spending is high and buys nothing.** Base research rises to ¥2.9B and ¥3.0B in 2027 and 2028, from about ¥2.2B in 2026, though enrolment ends in January 2027 and costs ran under budget. The reason given includes the urine product, which base values at zero; the buyer is also charged ¥6.6B of research for 2029 to 2031. *Effect:* 2026-like spending gives ¥209 (+24) and leaves ¥4.2B at the end of 2028 with no share sale, against ¥2.5B; half the buyer's research gives ¥192 (+7). Too low.

10. **JUDGMENT. The 2027 share sale helps value.** Bear and base sell at ¥142 and ¥202 net, above their own worth of ¥33 and ¥109. The guide allows a near sale at market, and the memo admits it. If sold near each case's worth, value is ¥172 (-13). Also the bear's ¥142 trips the memo's own sell trigger of ¥150; base does not.

11. **JUDGMENT. Bull odds of 20% lean on a device.** "Two of eight became large" counts Axonics, a stimulator that joined a market Medtronic built. Among cells and gels it is one of seven. At 15% (5 points to base) the value is ¥159; at 25% (from bear) ¥215. Bull patients in Japan are ten times today's implants. Slightly too high.

12. **PRESENTATION. "I found no count for Europe" can be filled in part.** A French national study counts 5,656 test electrodes in 2018 to 2022, about 1,100 a year, with 13.7% of the 2,722 patients studied treated for bowel or gut reasons (https://www.ics.org/2026/abstract/5). So base Europe (1,000 a year) already asks for a multiple of today's bowel implants. Supports the memo's patient numbers.

13. **PRESENTATION. Prices are not like for like.** Stimulator figures cover device AND procedures. ICEF15's price is for the cells only; biopsy, stimulation and injection come on top. So the payer's bill at base is higher than the table suggests. Mildly too high in base; the bull more so.

14. **ERROR. The bull holds no value for ICES13.** The memo says "I count a small value for ICES13 in the bull case", and the Frontier tab says the same. The ¥4.0B sits only in the go-alone route, which the bull never takes. My run: setting it to zero leaves the bull at ¥625. Too low if meant to count. *Fix:* add it to the sale route, or correct the sentence.

## Checked and accepted
- **6% EIB royalty:** a guess, but at zero or double the value is 188 or 184. It does not matter.
- **Big idea at 1%:** adds ¥23 and does not repeat bull value, because urine leakage adds nothing to the bull (item 14). Without the idea the start range tops at ¥208.
- **Cost per dose (¥1.24M):** in line with J-TEC. At 50% more the value is ¥170.
- **Published odds:** I found no published Phase 3 rate for a patient's own unaltered cells either.
- **Discount rate, buying range and signal** follow the project rule.

## Does the verdict hold?
With odds up 5 points, holders keeping 70%, 2026-like spending and half the buyer's research (all of items 2, 3 and 9 going the bull's way), value is ¥280 and the start range tops at ¥339. That just touches Watch (¥336), not Start buying. Each fix alone stays Avoid. The strongest argument against the verdict: a win could re-rate the shares far above ¥420 before anyone tests the business, and this model prices that at only 10% to 30%.

**Would I sign it: yes, as Avoid with low confidence, if items 1, 3, 4, 7, 8 and 14 are corrected and the 50% share (item 2) goes into the flip table.** "Medium confidence on the verdict" is a little strong, because one unsupported input can move it to Watch.
