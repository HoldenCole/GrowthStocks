# Skeptic review: IMCR, 25 December 2026

Price $29.08. Draft: Start buying, $24.57 to $32.76, weighted value $28.45. All reruns use the company's own `independent_check.py` on a copy, with changed inputs. Nothing in the model was edited. Dollar effects are on weighted value per share unless I say otherwise. They do not add up exactly.

**My answer: I would sign the word, with fixes. My weighted value is $28.33 and my start range is $24.33 to $32.44.** The errors I found go both ways and nearly cancel. That is luck, not proof. On the stricter test my numbers give Watch, not Start buying.

## Objections, most serious first

1. **JUDGMENT. Too high. The pills take too little in base.** Base loses 13% of patients (12% after the approval odds) and keeps 14 months on the drug. But Kimmtrak's cancer control lasts about 3.4 months, so much of the 14 months is use after the cancer has grown. That is when a doctor can switch to pills. In 15 people who had Kimmtrak first, 36% responded to the pills. In 13 untreated people with Kimmtrak's tissue type, survival was 27.1 months, but the range starts at 8.9. The memo quotes the 27.1 without that range. The filing asks for all patients. Fix: base 18% all in, bull 6%. **-$0.87.** At 20% and 8% it is -$1.31. This is the input that decides the word (see "What would change my mind").

2. **JUDGMENT. Too low. The bear is not a real place.** After a failure the bear values the business at slightly less than zero. The worst of the nine companies on the Boards tab was 0.1 times sales. The bottom third average about 0.7, which is about $13 a share. The bear also says that a proven survival win is worth nothing in 30% of the world. A board could sell the right or launch small. The memo admits the first point and changes nothing. Fix: about $11.50 after a failure and $14 after a win. **+$1.60.** This is my largest upward change, and I set it by hand from the record.

3. **ERROR. Too high. Chargebacks are dollars, not volume.** The memo says "volume rose about 9%" and "hospital volume still grows 6%". The 10-Q figure is a dollar amount: $33.0M in nine months of 2026 against $30.2M a year before. It includes a list price rise of about 5%. So volume grew at most about 4% in nine months and about 1% in the third quarter. This was the reason for upward change 4 (more eye patients). The reason is wrong, so the change should go. **-$0.36.** The other side of the same mistake: if volume grew less, net price grew more. Base price growth of 2.0% instead of 1.5% gives **+$0.37**. Net effect: about zero. The text must change in three places (price paragraph, change list, inputs note).

4. **JUDGMENT. Too high. Costs after a failure fall faster than the record, and two planned trials are missing.** The company plans DUET-UVEAL, a randomized phase 2/3 trial with survival as a goal, and a randomized ovarian trial. Both are in `research.md`. Neither is in the memo, the inputs or the date list. Base research falls 26% in two years and 47% in four. In the filings of 13 companies, by my reading, the usual fall was about 14% in two years and 20% to 30% in four. Fix: $15M a year more from 2028 to 2032 in base and bull. **-$0.24.** At $30M it is -$0.48. The draft's own flip point is 29% more.

5. **ERROR. Too low. The tax losses are the company's own figure.** The memo calls $887M "a later summary" and uses $599M. The company's own report for 30 September 2026 states UK $773.7M and US $113.6M, or $887.3M. It is newer and it is primary. **+$0.14.** Remove it from "What I could not verify".

6. **ERROR (missing fact). No direction. The company did say what the control group gets.** The memo lists this as something it could not verify. At the Cantor conference in September 2026 management said: the control group should live "somewhere between 10 and 11 months"; up to 40% get chemotherapy, about a third get another checkpoint drug, 20% to 25% have a BRAF mutation; the goal is "at least a 25%-30% improvement"; there is no early look. It also said that if both arms win it would put the combination first. Jefferies called the trial about a coin flip in March 2026, so analyst odds are public too.

7. **PRESENTATION. The word fails the stricter test on my inputs.** The draft's strict range tops at $30.47. Fixing only the errors would leave that about where it is. With my judgments too, it tops at $28.66 to $28.75, just under today's price. The memo should say "the strict test is close", not only that the value falls from $28 to $27.

8. **ERROR (missing fact). Slightly too high. The new Medicare price model is not in the memo.** The GLOBE rule was final around 30 September 2026. It is mandatory for about a quarter of Medicare Part B patients from April 2027 to March 2032. It ties rebates to prices abroad. It leaves out drugs with only rare-disease uses, so Kimmtrak looks safe today. **A TEBE-AM win could end that shelter**, because skin melanoma is not a rare disease use. My rough cost is $12M to $17M a year after a win: **-$0.10** weighted. The larger risk is a wider rule: Kimmtrak nets about $812,000 a year in the US and $257,000 in Europe. The memo has one vague line on Medicare.

9. **JUDGMENT. Too low. A win is charged for extra research and credited with nothing.** After a win, research staff cost more than after a failure in every later year. No product comes from it. Fix: half of the gap. **+$0.27.**

10. **JUDGMENT. Too low. Approval after a survival win is more likely than 92%.** That is the rate for all cancer filings. A second use of an approved drug, with proof of longer life, does better. I use 95%. **+$0.29.**

11. **JUDGMENT. Slightly too high. TEBE-AM at 47%.** I get about 45%, with a fair span of 35% to 55%. **-$0.18.** See test 2. 47% is acceptable.

12. **PRESENTATION. The second calculation is not independent.** It reads the same `inputs.py`, has the same author and uses the same formulas. It proves the arithmetic and nothing else. The memo should say that.

13. **JUDGMENT. Slightly kind. The bull odds come from soft lists.** The 4 of 9 counts drugs that already had an approved second use. The 4 of 8 rivals include drugs from very large companies and drugs whose labels grew (Jakafi, Blincyto). I use 18%, and 52% for base. **-$0.69** on my numbers. Each point of bull odds is worth about 35 cents.

14. **PRESENTATION. The setback list leaves out ADC Therapeutics** (October 2023, about 1 times sales). The middle goes from 2.0 to about 1.95. No effect on value.

15. **PRESENTATION. The growth test passes by a hair.** The dashboard rule asks for 15% a year in the bull case. The draft has 16.0%. With TEBE-AM odds at 40% it is 14.97% and the company leaves the list. A small change in one guess moves it on or off.

## The 15 tests

**1. The six upward changes.** Each line is the value if that change alone is undone.

| Change | Undone | Effect | Right? | Would it have been made if it lowered value? | Mine |
|---|---|---|---|---|---|
| Bear costs | $27.10 | -$1.36 | Yes. Only Clovis spent to the end | Probably. The bear is still too harsh | Accept |
| Fewer new trials after a win | $28.13 | -$0.33 | Fair. Trials that report too late bring no sales | Not sure | Accept |
| Sales multiples | $28.07 | -$0.38 | Fair. The win multiple was cut and the failure one raised | Yes, it had both signs | Accept |
| Eye patients | $28.09 | -$0.36 | **No.** The evidence is dollars, not volume | No | **Reject** |
| Early drugs after 2045 | $28.24 | -$0.21 | Yes, small | Not sure | Accept |
| Tax on interest | $28.05 | -$0.40 | Yes. It was a real mismatch | Yes | Accept |

With only the accepted changes: **$28.09, range $24.28 to $32.37. Same word.** (My own value below also puts back the new-trials cost, to be careful.) Six of six going up is a warning sign, so I searched for points the other way. I found items 1, 3, 4, 8, 11 and 13. I also found points that made the value too low: items 2, 5, 9 and 10.

**2. TEBE-AM at 47%.** I simulated the trial: 540 people, three arms, about 250 to 300 deaths in each comparison, error rate split between two arms. An observed ratio of about 0.75 to 0.77 or better wins.

| True effect on the death rate | Chance that at least one arm wins |
|---|---|
| 15% lower | 28% to 33% |
| 20% lower | 48% to 55% |
| 25% lower | 69% to 77% |
| 30% lower | 87% to 92% |

Mixing over what is likely gives 24% to 27% for a doubter, 38% to 41% in the middle and 51% to 55% for a friend. I end at 45% because both arms share the same drug and the drug type has a good record. The delay fits a working drug and it fits better care in the control group. It gets no step, and that is right. One help for the bear side: in the early trial, 34% of all patients were alive at two years, but 22% to 23% of those who had failed a PD-1 drug, per the company's November slides. **The second quarter of 2027 is guidance, not a firm date.** It depends on deaths and has slipped four times. The registry still says March 2028.

**3. Value after the news.** The sum ties: 0.47 x $33.25 + 0.53 x $24.20 = $28.45. After a win 3.1 times sales is at the low end, but the skin market is small, so I accept it. The middle of 11.8 is from drugs with far larger markets. After a failure, 2.0 times sales gives about $23. Slow growers at 1.45 times give about $19. My weighted value after a failure is $23.80, and $33.86 after a win.

**4. Kimmtrak today.** All sales figures match the 10-Q. About 345 US patient-years at about $812,000 gives the current US rate. The company says 70% or more of eligible people get it (75% to 80% in Europe) and about 14 months on the drug. At today's price the ceiling is about $554M a year, so about a quarter is left. The $176.6M of rebates is real: $172.9M rebates, $2.8M chargebacks, $1.0M returns. About $120M is paid this quarter. The draft handles it well.

**5. The pills.** My most likely figure is 18%, with 10% to 30% fair. On the draft's numbers Watch starts above 24% in every case. On mine it starts at about 26%.

**6. Skin share of 30%.** Fair for a drug off the shelf with proof of longer life. Amtagvi took about 9% but needs surgery and a hospital stay. Its US sales grew 77% to about $102M in the third quarter, so the market is getting harder. A third fewer patients costs about $2 and keeps the word.

**7. Spending after a failure.** See item 4. Leaving out the $38 closing value is right: 0 of 9 boards did it. It belongs in the bear as a floor, which is item 2. Cost growth after a win ($156M to $206M for selling in two years) is enough.

**8. Early drugs.** Odds of 5% to 10% are fair for this stage. Together they bring about $1.02 and cost about twice that. Hepatitis B has gone quiet and is worth nothing here, which is right. I would change nothing.

**9. Balance sheet.** Cash $901.3M, notes $402.5M at face, options 10.7M at $30.99 all match. The option strikes are spread out (7.9M exercisable at $29.40), so using one average hides about $0.10 of dilution. UK research credits are small (about $5.3M) and are in the draft. I found no royalty debt and no royalty owed that the draft misses.

**10. Protection.** Matches the 10-K: US 2035, Europe and Australia second quarter 2035, Canada second quarter 2032, the rest 2030, brenetafusp US 2038. The memo says "2035 in the US and Europe" and leaves out Canada and 2030 elsewhere. That is under 5% of sales.

**11. Case odds.** Trial risk is counted once. The odds are the same in all three cases, and the cases hold only size, price and cost. I use 30/52/18.

**12. "Loses half in 30%, or 12% on the strict test."** Honest, and allowed by the rule. It holds on my numbers too, because my bear is $11.50 to $14. It must stay next to the word. "Low confidence" and "small position" must not be cut.

**13. Second calculation.** I reran it in 9 seconds. The output is byte for byte the same. To test the logic I wrote a short cash flow of my own for base, with my own cost path and price growth of 1% to 2%, but the draft's figures for PRISM, ATOM and the early drugs. It gives $23 to $25 after a failure (draft $25.17) and $29 to $34 after a win (draft $30.71). The base case holds up.

**14. Growth.** Base: 5.4% a year to 2031 (9% after a win, 1% after a failure). Bull for the list: **16.0% a year over five years and 11.6% over ten** (23% and 14% after a win). On my inputs 15.6% and 11.4%. The five-year rule applies, since it has a drug on sale. **It passes narrowly.** It fits the theme, because T-cell proteins for tumors and HIV are new science. The value today is a mature niche drug plus one trial. It belongs on the list only while TEBE-AM is open. After a failure bull growth is 8%, and it should come off.

**15. Country.** Right. It is run from Oxfordshire in the UK. "About two thirds from the US" is 63%. "Roughly breaks even" is fair: a $2.1M loss in nine months.

## Numbers I checked at the source

Q = 10-Q for 30 September 2026. K = 10-K for 2025. All in US$ millions unless noted.

| # | Item | Draft | Source | Match |
|---|---|---|---|---|
| 1 | Share price, 24 December | $29.08 | $29.08, price file | Yes |
| 2 | Sales, Q3 2026 | 102.2 | 102.222, Q | Yes |
| 3 | US sales, Q3 | 62.2 | 62.224, Q | Yes |
| 4 | Europe, Q3 | 34.9 | 34.923, Q | Yes |
| 5 | Other countries, Q3 | 5.1 | 5.075, Q | Yes |
| 6 | US sales, Q3 2025 | 67.3 | 67.300, Q | Yes |
| 7 | Sales, nine months | 324.8 | 324.826, Q (up from 295.538) | Yes |
| 8 | Research, Q3 | 74.7 | 74.703, Q | Yes |
| 9 | Selling and overhead, Q3 | 40.5 | 40.5, Q | Yes |
| 10 | Cash and securities | 901.3 | 901.298, Q | Yes |
| 11 | Notes: face, book | 402.5, 394.75 | same, Q. Market value 363.6 | Yes |
| 12 | Notes: 2.5%, $94.70, 1 February 2030 | same | 2024 pricing release: 10.5601 shares per $1,000 | Yes |
| 13 | Rebates and returns owed | 176.6 | 176.626, Q | Yes |
| 14 | Part paid in Q4 2026 | about 120 | about 120.0, Q | Yes |
| 15 | Options | 10.713M at $30.99 | 10,713,054 at $30.99, Q | Yes |
| 16 | Options that can be used now | not shown | 7,858,731 at $29.40, Q | Missing |
| 17 | Stock pay, nine months | about 25 | 8.303 + 17.133 = 25.4, Q | Yes |
| 18 | Receivables | 88.0 | 88.0, Q | Yes |
| 19 | Tax losses | 599.1 | **887.3, Q** (599.1 is K, December 2025) | **Old figure** |
| 20 | Chargebacks as volume | up 6% and 9% | **dollars, not units**, Q | **Misread** |
| 21 | US list price a dose | $22,050 | $22,050 (from $20,990 in July 2025) | Yes |
| 22 | US patents | 2035 | 2035, K | Yes |
| 23 | TEBE-AM size and date | 540, Q2 2027 | same, Q and November slides | Yes |
| 24 | TEBE-AM on the registry | March 2028 | March 2028, NCT05549297 | Yes |
| 25 | Pills: FDA date | 30 May 2027 | 30 May 2027, IDEAYA release 30 November 2026 | Yes |
| 26 | Pills: months without growth | 6.9 against 3.1 | same, ratio 0.42 | Yes |
| 27 | Pills in Kimmtrak's tissue type | 13 people, 27.1 months | same, range 8.9 to not reached | Range missing |
| 28 | Control group in TEBE-AM | "could not verify" | **10 to 11 months**, Cantor transcript | **Missing** |
| 29 | T-cell drugs, 3 of 3 wins | includes tarlatamab | DeLLphi-305: ratio 0.42, 21.1 against 12.7 months | Yes |
| 30 | Cell therapy against ipilimumab | no proof of longer life | ratio 0.83 (0.54 to 1.27) | Yes |
| 31 | Amtagvi, US, Q3 2026 | $102M | about $102M, up 77% (press summaries) | Yes |
| 32 | Eligible skin patients | 4,000 | "up to 4,000", US and five European countries, slides | Yes |
| 33 | Setback multiples (Karyopharm, Novocure, Akebia, Travere, Acadia, Corcept) | 2.0, 1.9, 0.1, 5.8, 7.3, 5.0 | agree with market values on those dates | Yes |

Main pages: sec.gov filings 0001671927-26-000035 (Q) and 0001671927-26-000005 (K); stockanalysis.com IMCR transcript of the Cantor conference; Covington and Sidley notes on GLOBE, October 2026; clinicaltrials.gov NCT05549297. The Federal Register page sent me to an access page and healthaffairs.org refused. I left both alone, so GLOBE rests on law firm summaries.

## My own value, step by step

| Step | Weighted value | Change |
|---|---|---|
| Draft | $28.45 | |
| Put back the first-run cost of new trials after a win (a cautious choice, though I accept the reason) | $28.13 | -$0.33 |
| Reject the extra eye patients | $27.76 | -$0.36 |
| US net price up 2.0% a year, not 1.5% | $28.12 | +$0.36 |
| Tax losses $887M | $28.26 | +$0.14 |
| Approval after a win 95% | $28.55 | +$0.29 |
| TEBE-AM 45% | $28.37 | -$0.18 |
| Pills and shorter use: 18% base, 6% bull | $27.50 | -$0.87 |
| Half of the extra research staff after a win | $27.77 | +$0.27 |
| Planned trials, $15M a year after a failure | $27.51 | -$0.26 |
| GLOBE after a win | $27.42 | -$0.10 |
| Bear raised to the record | $29.01 | +$1.60 |
| Odds 30/52/18 | **$28.33** | -$0.69 |

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Odds | 30% | 52% | 18% | |
| Value | $12.62 | $26.25 | $60.51 | **$28.33** |
| After a win | $14.00 | $29.74 | $78.89 | $33.86 |
| After a failure | $11.50 | $23.40 | $45.46 | $23.80 |

| My ranges, with 1% for the big idea | Bottom | Middle | Top |
|---|---|---|---|
| **Start buying** | **$24.33** | **$28.93** | **$32.44** |
| **Buy more** | **$20.37** | **$21.70** | **$24.33** |

Without my hand-set bear lift: $26.73, range $23.15 to $30.86, still Start buying. On the strict test with my inputs: $24.96 to $25.15, range tops at $28.66 to $28.75, which is **Watch**.

## What would change my mind

**One fact: the pills reach about a quarter of Kimmtrak's patients.** An FDA label for all patients by 30 May 2027, followed by a treatment guideline that puts the pills level with Kimmtrak in its own tissue type, would do it. At 26% in every case my range tops at $29.18. At 28% it tops at $28.48 and the word is Watch. A certain TEBE-AM failure also gives Watch ($20.11 to $26.81). A certain win gives Buy more at today's price.

## Would I sign it

**Yes, if** items 3, 5, 6 and 8 are corrected in the text and the model is rerun, the strict test is called close, and "small position, low confidence" stays beside the word. I would sign the range too: mine is within 35 cents at both ends. I would not sign a claim that the shares are cheap. They are fairly priced, with a coin flip due around the middle of 2027.
