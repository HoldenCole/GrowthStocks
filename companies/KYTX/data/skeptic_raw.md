# KYTX: skeptical review, 25 December 2026

**Would I sign Watch at $5.29? No. I would sign Avoid.** The arithmetic is clean: I reran the second calculation and every published number came back. The Watch rests on one line, a start range after a myasthenia win of $4.51 to $6.26. That line is not a price anyone could act on, and it falls short of $5.29 on most fair variations.

| | The folder | Mine |
|---|---|---|
| Case odds | 45 / 30 / 25 | 42 / 36 / 22 |
| Myasthenia trial win, no safety event | 72% | 68% |
| The same, safety event included | 63% | 59% |
| Approval after a win | 85% | 85% |
| Stiff person approval on time | 60% | 60% |
| Serious safety event | 35 / 26 / 18% | 28% in every case |
| Good buyer | 20% | 25% |
| Value: bear / base / bull | 0.65 / 1.30 / 11.46 | 0.50 / 1.10 / 10.57 |
| Fair value | 3.55 | 2.93 |
| Start buying | 2.82 to 3.95 | 2.33 to 3.23 |
| Buy more | 2.12 to 2.82 | 1.75 to 2.33 |
| Start range after a myasthenia win | 4.51 to 6.26 | 3.83 to 5.29 |

My figures use the folder's own code with objections 3, 4, 7, 8, 10 and 11 changed. On top of that, if nobody knows the case on the FDA day (objection 1), I get fair value 2.41, start 1.91 to 3.12, and 2.61 to 4.33 after a win. My top after a win equals today's price to the cent. That is chance, and it shows how thin the event is.

## Objections, most serious first

**1. JUDGMENT, against a correction already made in this project. The board knows in June 2027 which case it is in. Value too high.**
On the FDA day the bear and base boards sell the company, because they know the drug will sell badly. The bull board goes on, because it knows it will sell well. No patient has been treated commercially by then. `companies/RNAC/review.md`, item 1, calls the same assumption "my error. The largest one". RNAC uses one budget, one share price and one bid until a year of sales is in. KYTX does not, and does not say why two companies in the same disease are treated differently.
- Same model with one budget, one share price and one bid on the FDA day: fair value **2.87, not 3.55**. Start range 2.34 to 3.58. After a win, 3.07 to 4.94.
- In that version the board sells on a clean yes ($286M against $225M for going on), so the myasthenia event mostly never reaches holders.
- If I force the board always to go on after an approval: fair value 2.04, and 2.38 to 5.16 after a win. Short again.
- Fix: use the RNAC rule, or argue in the memo why not.

**2. ERROR of meaning. The range after a win mixes two worlds. It decides the word.**
The folder says only 23% of the paths to a win still have a listed company. In the other 77% holders were paid out in 2027, worth about $1.23 a share by then. In the 23% the case is known to be the bull, and the shares are worth about $20. The average of $1.23 and $20 is $5.62. No one could buy at $4.51 to $6.26 on that day: either there is no share, or it is worth about $20. The house rule asks for a dated event that could move **the range** up to the price. For 77% of the wins there is no range to move.
- Fix: do not write `event.json` from this number. Show the two worlds apart.

**3. ERROR. Factory margins of two of the three peers are wrong. Value too low.**
The memo says Autolus "lost 18%" and Abeona "kept 30%". The plant cost was set to match them.
- Autolus, third quarter 2026, own release: sales $41.2M, cost of sales $17.9M, **gross margin 57%**. `companies/RNAC` uses 57%, so the two folders contradict each other.
- Abeona, own release: sales $13.5M, cost of sales $5.7M, which is **58%**, and 62% over nine months.
- The data site takes research off as well. For Abeona, 13.49 less 5.71 less 3.67 of research is 4.11, exactly the site's "gross profit". Iovance at 60% is right.
- With plant costs of $20M / 22M / 24M a year instead of 32 / 35 / 38, dose cost unchanged: bear 0.65, base 1.43, bull 12.16, fair value **3.76 (+0.21)**, top 4.19, after a win 6.63. With dose and plant both 20% cheaper: 3.85, top 4.29.
- Caution: early margins may be flattered by stock written off before approval. Neither release says.
- Fix the memo's sentence, the research table and `fixc`.

**4. ERROR. The drug is sold at nearly full price on the day the FDA refuses it. Value too high.**
The path "late" already knows on 15 June 2027 that the refusal will be put right. So bear and base sell for the same money after a refusal ($59M and $129M) as after a yes ($59M and $131M). The Deals tab says the opposite: "I give no sale price for the drug after a refusal". This also explains the odd claim that a delay costs almost nothing (3.91 against 3.96).
- With no sale on the day of a refusal: 0.47 / 1.00 / 11.24, fair value **3.32 (-0.23)**, start 2.62 to 3.72, after a win 4.29 to 6.03. Break-even bull weight 21.3%.

**5. JUDGMENT. New shares in the bull at two and a half times today's price. Value too high.**
The bull sells $175M days after the FDA yes at about $13.20 a share after the discount ($16.50 before). The share is $5.29 today, and the last sale after good news was 27% under the market.
- Which obeys the house rule? Its text is met in letter by the folder: one path per case, at the case's own worth. But the same rule says the next sale, months away, can follow today's market price. This sale is six months away, and buyers will not know it is the bull. **The average price fits better.**
- At the average price: fair value **2.96 (-0.59)**, start 2.39 to 3.19, and **3.06 to 4.08 after a win, which is Avoid**. The memo gives the 2.96 but not that the Watch falls with it. At $6.00: 2.98. At $7.50: 3.09.

**6. JUDGMENT. The bull weight, 20% to 25%. The rule is sound, the list is weak, and the rejection of the other list is not even-handed.**
- Lines drawn from the model's own sales are better than lines picked by hand, and the folder is open about the timing. I accept the method.
- The patient-made list (44% bull, 36% needed to start buying) is rejected because six of its seven winners treat cancer. **But three of the five winners on the list that was kept also treat cancer** (Yescarta, Amtagvi, Provenge). A fourth, Zolgensma, is for infants who would die. The fifth, Vyjuvek, is a gel used again and again.
- Take cancer out of both. The kept list gives 2 of 14, **14% bull** (fair value 2.43, top 2.66, after a win 4.11). The patient-made list gives 1 of 6, 17%.
- The other way: Papzimeos is $4M a year short of the line ($292M against $296M) while growing 37% in a quarter. As a bull it makes 30%. RNAC's other list, rare immune, nerve and muscle drugs, gives 10 of 21 at these lines, 48%. The folder drops it because of the chemotherapy. That is a fair reason, but it should be in the memo.
- Five of the nine bears have no sales figure at all.
- The evidence supports anything from 14% to about 35%. I use 22%. One name is 5 points, and the Watch needs 20.2%. **A word that turns on one name is not a signal.**
- The rejection of the 36% to 44% reading is right in outcome, wrong in its reason.

**7. JUDGMENT. The trial odds rest partly on a count with no source. Slightly too high.**
"In myasthenia 11 of 12 did" has no list and no link in the memo, workbook or dossier. RNAC cites 53% for nerve diseases, 60% for rare ones and 65% for immune ones.
- Is 72% against RNAC's 52% fair? Mostly. RNAC faces placebo patients who improve 44% to 52% of the time. Here both groups know what they get, the comparison is usual care, and all seven patients gained a lot. That helps the trial to win. It does not help with the FDA, which has to judge scores patients give themselves.
- But RNAC has a controlled mid-stage trial, and this has seven patients. I use 68%. At 65%: fair value 3.25, after a win 6.13. At RNAC's 52%: 2.70, after a win 5.84.

**8. JUDGMENT. The safety event is least likely in the case that treats the most patients. Value too high.**
18% in the bull (about 90 patients in 2028) against 35% in the bear (5 patients). More patients means more chances of a death. The folder's own sum gives 26% for the next 70 patients. At 26% in every case: fair value 3.36 (-0.19), after a win 5.75. At 40 / 35 / 30%: 3.22, after a win 5.75.
- Otherwise well built. It moves approval, patients, dates and buyers together. The one missing link is the discount on new shares.
- Cabaletta's hold is confirmed in its 8-K of 22 December. The three Novartis deaths are confirmed by several press reports.

**9. JUDGMENT. The stricter test and the headline cannot both be shrugged off.**
The strict test gives 4.38 after a win. With the plant cost corrected it gives 4.79, still short. So the Watch fails on the strict test, on one price for new shares, on an unknown case, on 20% dearer costs, on 20% lower prices, on a quarter fewer myasthenia patients, and on one name fewer. It passes as modelled, with no good buyer, with a kinder list, and with the plant corrected.

**10. JUDGMENT. The base rate for buyers is too low. Value too low.**
4 of 20 counts Krystal, Precigen, Legend, Iovance and others as "found no buyer". The folder does not show that they looked for one. Of the ten that were sold or failed, four got a high price. But three of those four were cancer drugs, and large companies have paid for cells made inside the body or for antibodies in immune disease (Lilly, AbbVie, UCB), not for patient-made cells. I use 25%: +0.12. At 30%: +0.24. "Pays 100% of the worth" is kind, since a buyer wants a profit.

**11. ERROR, small. The Kite debt is counted twice.**
The $24M of bills in a closing is the $25.1M of current liabilities less leases. That includes the $3.75M owed to Kite, which the model also pays in the fourth quarter of 2026. It should be about $20.3M. No effect on value, because closings pay nothing either way.

**12. PRESENTATION.** The lead shows a start range of $2.80 to $3.90. The tables, scorecard and catalysts say $2.82 to $3.95. The folder calls the word "Watch" and the workbook signal "Too dear": say once that they differ because of the event. The spot-check note says "23% still have a listed company", which is right, but it belongs beside the range after a win, not far below it.

## The other questions I was asked

- **May the event count at all?** The date may. The rule asks for a dated event, and other folders use their own dates out to 2029. 2028 is right and the registry's September 2027 is not: enrolment ends in mid-2027 and the main measure is at 24 weeks, so December 2027 is the earliest last visit. The odds may. The range may not (objections 1 and 2).
- **Stiff person approval at 60%.** Fair. I checked all six refusals in the FDA's own letter file. The folder's own count without cancer is 8 of 12, or 67%, before points off for the factory and safety. Ten points either way is worth only 12 cents. No change.
- **Patients.** Fair. Colorado's 2.11 per 100,000, times 59% with the antibody, gives about 3,400. Base 2,800 and bull 4,500 sit on either side. The Danish count rests on 30 patients and tripled in six years, so raising the bear above 1,350 was right. Even 6,000 in every case adds only 30 cents.
- **Price.** The most sensitive input: 20% is worth about $1.50 up and down. No source gives a figure. The company says "a premium to current CAR-T pricing". Base at $0.64M net is at the careful end. $0.53M and $0.67M in bear and base add 3 cents. Leave the bull.
- **Scale of the bull.** A real bull. $400M in 2030 means about 313 stiff person patients in a year, a quarter of the pool on day one. The brokers' $610M rests on two analysts.
- **Bear and base below cash.** Not double counting. Cash is $171M, less a $40M loan, and about $41M a quarter goes until June 2027. That leaves about $31M net of the loan on the FDA day, 46 cents a share, before closing costs. A board with a priority review and a market value of twice its cash will not close in January. The real harshness is elsewhere: after a yes, a buyer is missing 32% of the time in bear and base and holders then get nothing.

## Checked at source

| Number | Result |
|---|---|
| Cash 170.572, loan 24.958, current liabilities 25.136 | Right (10-Q balance sheet) |
| Cash used in nine months 117.3, loss 120.0, third-quarter loss 41.9 | Right (10-Q note, release) |
| Shares 63,221,970 | Right (XBRL file) |
| Kite $3.8M due 31 December, sits in current liabilities | Right, and counted twice |
| FDA date 15 June 2027, priority review | Right (release) |
| 13,333,333 shares at $7.50 against $10.24 | Right (prospectus) |
| 26 patients, no control, 81% responders, no deaths, one grade 4 event | Right (JAMA Neurology) |
| Colorado 2.11 per 100,000, 59 of 273, 59.3% with antibody | Right (PubMed abstract) |
| Denmark 3.94 a million, 0.43 new a million, 48.1 deaths per 1,000 | Right (paper) |
| Trial NCT06193889: September 2027, 66 people, open-label | Right (registry) |
| 11,088 new myasthenia patients in nine months | Right (Veeva table) |
| Yescarta US 747 in 2022 | Right (Gilead) |
| Zolgensma US 413 in 2025, down 5% | Right (Novartis) |
| Papzimeos $72.9M in the quarter, up 37% | Right (Precigen) |
| Amtagvi US about $102M in the quarter, Iovance margin 60% | Right (Iovance) |
| Autolus margin -18% | **Wrong: 57%** |
| Abeona margin 30% | **Wrong: 58%** |
| Arcellx $7.8B | Right (press and Gilead titles). The link in the Deals tab now opens a page about another deal |
| Six FDA refusals and dates | Right (openFDA letters). RP1's later approval of 6 August 2026 confirmed |
| Cabaletta on hold | Right (its 8-K) |
| ElevateBio "haven't been audited by the FDA yet" | Right, about November 2025 |
| Six brokers, $32 average, $25 to $41 | Right (data site) |

**Not checked:** Vyjuvek (site refused), the Healio page on Novartis (refused; other press used), Provenge, Kresladi and UX111 approval dates, the lender's cash floor (blacked out), patient-made drugs of large companies.

## Strongest argument against me

Two real errors made the value too low. With the plant corrected and buyers at 25%, but nothing else changed, the top of the start range is $4.30. Then $5.29 is 23% above it, and plain Watch would be right with no event at all. If the owner thinks the board really will know by June 2027 how the drug will sell, and the bull deserves 25%, Watch is defensible. I do not think so, for the reason this project already accepted for Cartesian.

**Would I sign it: no. Yes as Avoid**, or as Watch only if the folder corrects items 1 to 5 together and the word still holds without the event line.
