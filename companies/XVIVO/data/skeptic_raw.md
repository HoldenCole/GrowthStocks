# XVIVO: skeptic's objections, 24 December 2026

Reruns were made in a scratch copy with the project's own evaluator (`sensitivity.py`, `shared/strict/strict.py`). SEK per share, weighted value unless stated. The published case values, ranges and `strict.json` (172.14, 161.56 to 215.41) all reproduce. No failed checks and no formula errors in the workbook.
Opened myself: Q3 2026 report (PDF), FDA performance report (PDF), Q2 and Q3 2026 call transcripts (secondary), US trial record on ClinicalTrials.gov. Read through a page-reading tool, so transcript quotes should be checked once by eye. Not opened: Business Wire and Council of Europe (403), Nasdaq (503), SB1 note (404).

1. **ERROR (value too low or too high, depending on the row): "approval SEK 230, refusal SEK 84" is not the effect of the FDA decision.** `sensitivity.py` keeps the three cases whole and reweights them: a refusal lifts bear odds from 30% to 68%. Bear also contains the customer gone by 2028, lower lung prices and closed services. An FDA letter causes none of these. Inside the base case, certain approval is worth 189 and certain refusal 175.
   Redone with only the heart group reweighted, and lungs and livers left at their own odds: approval **185** (range 175 to 233, Start buying, not Buy more), refusal **146** (range 135 to 180, Watch, not Avoid). A write-down in base and a lower multiple after a refusal would take the second figure down somewhat, but not to 84.
   Fix: show both methods in the memo, flip table and `catalysts.md`, and correct "How exact is this?". The headline event is much smaller than the memo says; lungs, hearts outside the US and the multiple matter more.

2. **JUDGMENT (verdict too firm): the signal follows the rule, but the margin is thin once two tests are combined.** `MODEL_GUIDE.md` allows both the idea in fair value and the 0.75x to 1.5x range, so this is not a rule breach. Top of the start range against a price of 191.20:

   | Test | Weighted | Top | Multiple cut that gives Watch |
   |---|---|---|---|
   | Published | 182 | 232 | 22% |
   | No idea | 182 | 210 | 10% |
   | Strict | 172 | 215 | 14% |
   | Strict, no idea | 172 | 192.8 | about 1% |

   The 2% idea adds 19 to fair value and 22 to the top. Cash flow alone gives 158. The memo's flip table shows only the single changes and says 22%. Fix: print this table in the verdict section.

3. **ERROR (value slightly too low): FDA acceptance.** The memo says in bold "I could not confirm that it has accepted it for review", repeats it under "could not verify", and the HeartUS tab says the same. The Q3 call, which the model cites as its source, has the chief executive saying: "The submission has been accepted by the FDA in September and the review process is now ongoing." The 28 September release and the Q3 report say only "receipt". So: accepted according to management on the call, not confirmed by the FDA or in a written release. Fix memo, HeartUS tab, research.md. Almost no direct effect on value.

4. **JUDGMENT (too high by about 6 to 11): hearts outside the US need more than the memo shows.** Base has 16.3% of 6,900 hearts in FY31, about 1,125 a year, against roughly 280 now. A search extract of the Council of Europe newsletter gives 2,815 hearts in its member states in 2024 (page refused, check it). If Australia, New Zealand and Canada supply about 160 (my guess), Europe must supply about 965, or 28% of its hearts. XVIVO's 41 centres are "almost 40%" of European clinics. So about 70% of all hearts at those centres must travel in the box, or many more countries must pay. The chief executive said centres would use it for "half of my hearts or all of my hearts". Share 25% lower: 176 (base only), 171 (all cases). Fix: add this test to MarketShare and lower base to about 12% to 13%, or defend it.

5. **ERROR of omission (value possibly too low): price outside the US.** The memo says no price is known and holds the US trial fee flat. In the Q2 call, also cited, the finance chief said heart sales are "still at pre-launch pricing". That points to a higher price after launch. It was missed in research.md. Price 25% higher: 193. A third lower (about SEK 200,000): 168, range 160 to 213, still Start buying. Fix: quote it, show both rows.

6. **JUDGMENT (too high by about 9): two newly approved lung rivals cost the base case nothing in price.** Base raises the price of a tested lung 1.5% a year, holds cost at 12.5% and doubles the share from 7% to 14%, while TorEx (approved July 2026) and LungFX centres arrive. Only bear has price cuts. Base price falling 2% a year from 2027: 173. The customer's exit itself is fairly treated: base loses more (143 to about 49) than SB1's 4% to 6% of sales, a fact the memo should give. A year earlier in base changes value by under 1. Gone after 2027 in all cases: 173.

7. **JUDGMENT (too high by up to 10): bull at 20% does not follow from its own reason.** The memo gets about one in three for approval on time, then needs wide European pay, routine US testing and the customer staying for years. 20% means a 60% chance of all that together. At 30/55/15 the value is 172, strict 162, range 153 to 204. Still Start buying.

8. **ERROR of method (tiny effect): base approval odds raised from 75% to 80% "to keep the weighted odds near two thirds".** That is setting an input to hit a target, not evidence. `MODELER_BRIEF.md` allows a change only for a reason that would hold either way. Undoing it moves value by 0.4 (181.5). The other changes after the first run (bull margin 43%, bull odds) cut value from 209 to 182 and rest on evidence, so I see no steering toward Start buying. Fix: give a real reason or go back to 75%.

9. **JUDGMENT (slightly too low): 67% approval is defensible, if anything cautious.** The 76% checks out (31 of 130 not a yes). The same report gives 5 of 62 not a yes for FY2025 files (easy ones finish first) and, for the cardiovascular office, 5 of 36 for FY2023 and FY2024: 86% yes. I did not establish which office reviews this file. Files sent to an outside panel are left out of the base rate; say so. Timing is also cautious: 80% of all such files ended within about 455 days, and TorEx took 373, against 512 used. Base launch a year earlier adds 1.5; a year later in base and bull takes 4.6.

10. **ERROR of omission (thesis looks weaker than the evidence): the trials.** The memo says the US trial "had no control group" but not that it **met both pre-specified main goals** (30-day success, one-year survival; Q3 report). It gives the European p = 0.059 but not that the same measure at one year was 33% against 47%. Say also that the size of the US goals was not found, and that one-arm goals are a lower bar.

11. **ERROR: the sell trigger already fires as worded.** "Development spending passes 200M a year while sales grow less than 10%": total development was 285M in 2025 with sales down 1%, and in base it is about 370M in 2033 with sales up 9%. The memo says this does not happen in base. True only for the part put on the balance sheet (168M in 2033). Fix the words in memo and `catalysts.md`.

12. **JUDGMENT (roughly fair): the exit multiple.** Putting 18.5 times on EBITDA after stock pay and all development handles the capitalised development correctly. The peers belong, and leaving out the three dearest is cautious (the middle of all eleven is 23). But base sells at about 28 times FY31 reported earnings, and above its own cash flow value (179 against 159). State both.

13. **JUDGMENT (about right): bear at 38.** It is an 80% loss with named events. The exit at 1.7 times sales is about 13 times EBITDA after development, so the multiple is not harsh. A board could sell instead: at LifePort's 2.2 times sales the bear is 44 and the weighted value 184. Leave it. Bear profit in 2027 to 2029 does the damage, and that is believable if the customer goes.

14. **PRESENTATION: 2027 profit a third under consensus with a Start buying.** Not a contradiction, since value sits in 2030 and later, but the memo should say so: on its numbers the buyer pays 54 times 2027 earnings and probably sees estimates cut first. "Analysts may count less of both" is a guess; label it. Short interest gets one line. Say that it is about 27 days of trading, that no published short report was found, and that the likely case is items 2, 4 and 6 plus negative profit after development.

15. **PRESENTATION: takeover odds.** 12%, 22% and 30% add 11.5 (170 without). The premium is paid on a price that already comes from peers' market multiples, so part may be counted twice. Without any buyer the range is 170 to 231 and the signal holds.

**Strongest argument against buying:** with each product line on its own odds and no lottery ticket, the price is at the very top of the range, and the company still loses money after all development.

**Would I sign it: yes, if** items 1, 3, 5, 10 and 11 are corrected, the table in item 2 goes into the verdict box, and the position stays small. The rule gives Start buying, and it held in the strict test and in every single change I tried except lower multiples, a refusal and a 13% discount rate (12% still holds). I would not add before the price is under about SEK 162 (strict range) or heart orders from the new centres are visible. If items 4 (base only), 6 and 7 are all accepted, the linked value is 155 with a top of 200, still Start buying. The strict value is about 143 with a top of about 185, which is Watch (approximate: overhead still follows the old sales path). A heart price 25% higher (item 5) lifts the linked value back to 164. So settle items 4 to 7 on evidence and rerun before any money moves.
