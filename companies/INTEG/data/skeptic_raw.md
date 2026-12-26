# Integrum (INTEG B): skeptical portfolio manager, raw notes

26 December 2026. Part 1 was written before opening the model, the memo, the build scripts, the spot check, the rough sum or any file with values. I had read only research.md, the fact tables, the guide, and my own fresh downloads.

## Part 1. Blind valuation

### What I checked myself first
- October quarter report (fresh download): 56 first operations against 43; sales 32,753 against 22,332; 43.5% at fixed rates; study income 3.0M; gross margin 83.3%; operating loss 1,012; cash 30,996; 29,334,701 shares at the period end. All match the dossier.
- "Changes in customer advance payments" are named as the reason working capital fell by 6.4M in six months. So part of the study income was paid for earlier and brought no new cash.
- Securities Council statement 2025:45 (read in Swedish): 14,809,139 shares, 69.4%, **without** the founder's 28.21%, whose forms carried wrong account numbers. With them, over 90%. The bidder broke the rules and earned "serious criticism". So holders said yes almost to a person. The bidder walked away from a deal it could have had, which says as much about the bidder as about the price.
- 44 kronor was for 21.33M shares, or 939M. The same money spread over 29.33M shares is **32 kronor**.
- Veterans Affairs page: covered for the FDA group; Medicare has no determination. Anthem: covered, narrow. Aetna: unproven. **Humana has a policy that covers OPRA** (Kentucky Medicaid plan, HUM-2194-001, effective 7 October 2025, ages 22 to 65). The dossier does not list Humana.
- Candidate pool paper (abstract): 603 thigh and 142 arm civilians a year, ages 22 to 65. Correct.

### Growth, my reading
- Twelve months: first operations +13%, US +5%. US sales in dollars +15%, and about +6% without study income.
- The dollar is 10.51 kronor against about 9.44 on average over the twelve months. The same US sales at today's rate are **11% higher (85.1M becomes 94.5M)**. This is real for the next year if the rate holds.
- True yearly growth: 10% to 13%, not 47%.

### Cases (value at the end of 2031, brought back at 13% a year)
| | Bear | Base | Bull |
|---|---|---|---|
| Sales 2027, SEK million | 105 | 125 | 135 |
| Sales 2031 | 115 | 188 | 300 |
| Operating margin 2031 | loss | about 8% | about 20% |
| Value over sales (guide formula, times 0.81 for the industry) | 1.4 | 3.8 | 5.3 |
| Shares, million | 47 | 36.7 | 36 |
| Share price 2031 | 3.6 | 20.0 | 45.8 |
| Worth today | 2.0 | 10.9 | 24.9 |
| Odds | 33% | 47% | 20% |

- A sale of the company in the base: 20% within three years at about 21 a share. It adds about 0.7 to the base.
- Weighted: about **11 to 11.5**. The big idea at 3% would add about 1.
- **Start-buying range now: 8.5 to 14.** At 12.50 the price is inside, in the upper half.
- After a strong report on 11 February 2027 (36 or more first operations in two months): 9.5 to 16.
- After a weak one (28 or fewer): 7 to 11.5.
- Even pace for two months is 195 / 6 = 32.5. Holidays fall in it, and the same season gave 38 in a quarter last year and 44 the year before. My odds of 32 or more: **45% to 50%**.
- Confidence low. The multiple alone moves the answer by half.

## Part 2. After opening the model and the memo

### Side by side
| | Mine, blind | Model |
|---|---|---|
| Bear / base / bull today, SEK | 2.0 / 10.9 (11.6 with a buyer) / 24.9 | 2.57 / 9.08 / 27.47 |
| Odds | 33 / 47 / 20 | 45 / 35 / 20 |
| Weighted | 11 to 11.5 | 9.83 |
| Start buying | 8.5 to 14 | 8.83 to 11.82 |
| Sales 2031, base | 188 | 193 |
| Operating margin 2031, base, old write-offs added back | 8% | 1.3% |
| Sale multiple 2031 | 1.4 / 3.8 / 5.3 | 1.42 / 3.42 / 5.12 |
| Good / weak report, start range | 9.5 to 16 / 7 to 11.5 | 12.11 to 16.25 / 6.51 to 8.70 |
| Odds of 32 or more | 45% to 50% | 44% |

The gap is three judgments: I used no cash-flow half, lighter costs, and softer bear odds. The model's odds rest on a counted list with a rule written first. Mine did not, so I give way there. The cash-flow half is the project's normal practice, and calibration work found no reason to change it, so I give way there too.

### Recomputed
- By hand from the Base sheet: year-five price (3.42 x 193 + 113 - 2) / 38.1 = 20.2, today 11.64. Buyer 17.11 x 1.3 = 22.2, today 16.09. Cash flows 3.43. Weights 41 / 41 / 18 give 9.08. Weighted 9.83. All tie.
- The local evaluator workaround (a seed column for a model with no part-year) gives the workbook's three values to the cent. No formula errors, all checks pass.
- The 21 sums that do not tie: small audit changes and misprints. None moves a value.

### Objections, most serious first

1. **ERROR, wording (memo flatters itself as strict). What the buyer pays.** The memo says a buyer pays "the case's own worth plus 30%". The Bid tab pays the market price path in October 2029 plus 30%: 10.47 in the bear, 3.2 times sales of a shrinking company. The case's own worth then is about 2 to 3.5. The path is the right choice under the project's one-path rule, so fix the sentence, not the model. Done the memo's way, the weighted value would be about 0.8 lower (9.06, my sum). Direction: the text hides a kind step.
2. **ERROR, omission (too harsh). OPRA against press-fit.** The memo says "OPRA breaks more than its rivals", 68% against 19%. The same table of the same paper (PMC13473266) gives **any infection: 30% with OPRA, 51% with press-fit**, and a range of 34% to 90% around the 68%. Infection is what patients and surgeons fear most. The authors blame part of both gaps on reporting and follow-up time. Say both. No number in the model changes.
3. **OMISSION (too harsh). A payer is missing.** Humana's Kentucky Medicaid policy HUM-2194-001 (effective 7 October 2025) makes OPRA eligible under the FDA criteria, ages 22 to 65, and rules out the arm. I opened it. Add it to the payer table. It covers one state plan; I did not confirm Humana's other plans. Also say that Anthem covers the shin and arm. The memo leaves that out, although the workbook has it.
4. **OMISSION (too kind). The billing code is further off than "no date".** The agendas and action lists of the US code panel for September 2025, February, May and September 2026, and the proposed agenda for February 2027, hold no request for limb implants. The surgeons' survey asks for data only. So a permanent code before 2029 is unlikely (inference). The test "most insurers pay in base, 12.49" should carry that date.
5. **JUDGMENT (too harsh). Buyer odds of 18%.** The count is fair for an unknown company. This one had an agreed cash bid 17 months ago, the founder had signed, and 97.6% would have sold. The bar on the old bidder ended in September 2026. Against that: 15 months of silence, a bidder who walked away on a formality, and a founder who can block. I would use 25%. Value 10.41, start range 9.18 to 12.24. **Still Watch.**
6. **JUDGMENT. Base running costs.** They grow 7% a year, so base earns nothing until 2032. Running costs without commissions were about 88 in 2023/24 and run at 88.5 now. Seven percent is defensible for a sales push. But 5% lower costs from 2028 give 9.59 to 12.79, **Start buying**. The memo shows only the harsh side (costs 10% higher). Show both.
7. **PRESENTATION (too harsh). Tiny-company prices in the verdict box.** "Up to 3.70" gives 0.73 times sales to every case, the bull with 18% growth included. The middle of that list has falling sales and deep losses, and the three Nordic names sell at 1.9 to 3.6. The project's test (screen/frontier/multiples.md, section 8) found that company size adds nothing to the formula, though only above US$100M. So a small-company cut is taste, and the model is right not to use one. Keep the test in the table and take it out of the first lines.
8. **PRESENTATION (too harsh). Twelve-month growth of 12% hides the dollar.** US sales in dollars grew 15%. At fixed rates the whole company grew about 17%, or about 11% without study income. Say so beside the 12%.
9. **PRESENTATION. Cash flows say 3.43 and the sale price says 11.64 in the base.** That is 3.4 times apart. The guide asks for the reason when the gap passes two. The memo gives none. Reason: after 2036 the cash-flow method values the company at about 0.8 times sales, the formula at 3.8 times.
10. **PRESENTATION. "Study income, which will end."** The company does not say so. It is an inference.
11. **JUDGMENT, small.** The bear's new money was cut to what it needs, but base still raises 25 when about 12 covers it to 2030. Same rule, not applied. With 12 the base is 9.10 and the weighted value stays 9.83: no effect.

### Points tested and found right
- First operations by region, counted once at the first stage. The last three reports, which I opened, tie, half-years and full year included. Base adds about 16 US operations a year against 6 over the last twelve months and 11 in the last six. That is a stretch, not a fantasy.
- The last quarter: 3.0M of study income, 3 points of currency, the rest real.
- Kronor and dollars: the correction from US$59,000 to US$66,000 is right. Today's rate of 10.51 is used for sales and for 40% of running costs. At the old rate of 9.46 the value is 8.36, so **SEK 1.5 of the value rests on the dollar staying here**.
- The bid: 69.4% without the founder's 28.2%, wrong account numbers, and serious criticism of the bidder. All right. The twelve-month bar is rule II.24.
- Shares: 29,334,701, A and B together. Issue at 8.60: 22.9M before costs, 21.15M after.
- Trading: said plainly, near the top.
- The patent: the company says 2044, 2037 is the safer date. I could not open the patent.
- Event: the odds of 25 / 53 / 70 by case follow from the two-month pace. The good and weak ranges average back to today's value.

### The changes after the first run
- **The bear's raise:** a repair. The guide says only shares sold for a need fetch the market path. Undone, the value is 9.88 and the top 11.87. The word does not move.
- **The big idea:** a repair, not tuning. MODELER_BRIEF says "The big idea must not decide the word" and "its odds and its size each need a source". Here the 2,000 operations have no source, the 3% is a third of a count, and it alone turns Watch into Start buying (top 13.73, or 13.10 if its 3% comes out of the bull). KURN met the same case (3%, no source, it alone lifted the word) and took it out. ONWD counts 3% in its range, where it changes nothing. XVIVO counts a sourced 0.1% and shows the table without it. So INTEG is treated like its closest match. One caution: the range of INTEG leaves the idea out while those of ONWD and MOBI include it, so the ranges are not on the same footing. The memo shows both, which is enough.

### Final word
**Watch, by a hair.** Start buying 9.2 to 12.2, buy more 6.9 to 9.2, value about 10.4, with buyer odds at 25%. The price is 2% above the top. On 11 February 2027, in money of that day: good 12.5 to 16.7 (Start buying), weak 6.9 to 9.1 (Avoid).

The word is not firm in either direction. A dollar 10% higher, costs 5% lower or a lighter cash-flow half give Start buying. Growth 5 points slower, a rival or the stricter test give Avoid.

**Would I sign it: yes, if** objections 1 to 4 are fixed in the text, and the first lines say how close the call is on both sides, not only which tests are less kind.

### Not checked
Medicare's payment rates (license), the patent record, how often a failed target is bought later (the study refused me), who pays the study income, and Humana's other plans.
