# XVIVO spot check, 24 December 2026

Each figure was read again in the company report or FDA file and compared with the model input. SEK unless stated. Links are in `data/raw/pdf_manifest.csv` and `data/research.md`.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Sales, Q3 2026 / Q3 2025 | 252.563M / 189.138M | 252,563K / 189,138K | Yes | Q3 2026 report, net sales table |
| 2 | Gross profit, Q3 2026 | 177.691M | 177,691K | Yes | Same |
| 3 | Operating profit, Q3 2026; year 2025 | 27.968M; 88.377M | 27,968K; 88,377K | Yes | Same |
| 4 | Development put on the balance sheet, Q3 2026; nine months | 37.1M; 131.8M (43.0 + 51.7 + 37.1) | 37.1M; 131.7M | Yes, rounding | Q3 2026 report, development section |
| 5 | Write-off of development, Q3 2026 | 8.6M | 8.6M (5.0M) | Yes | Same |
| 6 | European heart write-off | 39M a year for ten years | "amortized over 10 years with SEK 39 million per year" | Yes | Same |
| 7 | Capitalised development; plant and equipment | 919.888M; 214.251M | 919,888K; 214,251K | Yes | Q3 2026 balance sheet |
| 8 | Cash; interest-bearing debt | 313.240M; 120.610M | 313,240K; 108,765K + 11,845K | Yes | Same |
| 9 | Inventory; receivables; short-term debts without interest | 227.915M; 187.075M; 174.185M | 227,915K; 187,075K; 174,185K | Yes | Same |
| 10 | Equity; total assets | 2,265.671M; 2,588.692M | 2,265,671K; 2,588,692K | Yes | Same |
| 11 | Cash from operations, nine months | 181.846M | 181,846K | Yes | Q3 2026 cash flow |
| 12 | One-off help in Q3 2026 | 8.5M + 10M | "SEK 8.5 million from the initial recognition of finance lease arrangements"; "approximately SEK 10.0 million"; "approximately SEK 19 million" in the letter | Yes | Q3 2026 report |
| 13 | Largest customer, 2025 / 2024 | 132M / 131M | "customer totaled SEK 132 million (131)", in the Thoracic segment | Yes | 2025 annual report, segment note |
| 14 | Shares; staff rights | 31.49947M; 241,500 | 31 499 470; 241,500 | Yes | Q3 2026 report |
| 15 | Credit line | EUR 20M to January 2028, about EUR 8M drawn | EUR 20M, "unused portion ... approximately EUR 12 million", "runs until January 2028" | Yes | Same |
| 16 | FDA files of this type decided in FY2023 and FY2024 | 130, of which 31 were not a yes | Decided 68 and 62; not approvable 13 and 8; withdrawn 3 and 2; deleted 1 and 4 (Tables 1.7 and 1.9). Six more files went to an outside panel, one of them refused; adding them leaves the rate at 76% | Yes | FDA MDUFA report, media/192669 |
| 17 | 510(k) files accepted; cleared | 3,684 and 3,462; 3,108 and 2,883 | Same | Yes | Same, FY2023 and FY2024 columns |
| 18 | Review time, middle of seven | 512 days | 351, 373, 455, 512, 630, 693, 982 | Yes | `data/raw/fda_pma_review_times.csv`, FDA pages |

**History.** The three statements were rebuilt from the model for 2023 to 2025 and for the eight quarters to September 2026. Operating profit, net income, change in cash, total assets and total funding differ from the reports by 0.00. The only plug is "other investing", within 0.3M except in Q3 2026 (-3.3M), which matches the reported other item.

**Not checked again:** transplant counts, rivals' heart prices, deal prices and brokers' targets. These come from the dossier. The split of lung sales into testing and cold storage is my estimate, not a reported figure.

---

# Revision after the review: inputs settled before the run, 25 December 2026

Every row was written down before any new value was seen. All go in together. The verdict rule then applies as written.

| # | Input | Old | New | Evidence and reason |
|---|---|---|---|---|
| 1 | Chance of US heart approval, all cases together | 67%, a guess below the base rate | **76%, the base rate itself** | One base rate: files of this type sent in FDA years 2023 and 2024, all device offices, with those that went to an outside panel. 136 decided, 32 refused, withdrawn or deleted, so 104 were not (76%). "Not refused" can include "approvable", which is not yet a yes. Check on that: the FDA's own database shows 104 approvals of this type in the same two years (52 and 52), so the rate holds for real approvals. The heart office alone does better: 34 of 40 (85%). For XVIVO: both US goals met, breakthrough status, acceptance reported by the chief executive. Against: one arm, sizes of the US goals not found, the European goal missed. I have no number for either side, so I use the base rate unchanged |
| 2 | The same by case | 25 / 80 / 97% | 55 / 86 / 97% | Bull needs a yes. Bear is now a slow-growth world, not only a refusal. Base is what makes the three add up to 76% |
| 3 | Case odds | 30 / 50 / 20 | **39.6 / 40.6 / 19.8** | New count from SEC data: 197 US companies with sales of US$60M to 150M that had grown 15% to 35% a year for three years (XVIVO: 25% a year from 2022 to 2025) and still reported five years later. 78 then grew less than 6.4% a year, 80 grew 6.4% to 20.3%, 39 grew faster. The cuts are halfway between my cases' five-year growth at fixed currency (-1.4%, 14.2%, 26.3%). 92 more companies stopped reporting, bought or failed, and are not counted. File `processed/base_rates.csv` |
| 4 | Heart price outside the US, SEK 000 at 2026 rates | 300 flat, called the trial fee | base 400, -1% a year from 2029; bull 500; bear 400 falling to 245 | The finance chief says heart sales are "still at pre-launch pricing" (Q2 call). Three checks say today's sales per heart are above 300. (a) "More than 500" hearts by October 2025 and "approximately 600" by July 2026, with SEK 58.5M of heart sales between: about 585, or 390 if 150 hearts were done. (b) Australia, Q3 2025: SEK 8M on 40% of 105 hearts a year, about 760. (c) Australia and New Zealand, Q3 2026: SEK 9M on 52% of 122 a year, about 570. These include some machines and spare kits. TransMedics' UK set was GBP 30,000, about 384. So base takes the low end, bull stays under the middle, and bear goes toward cold boxes |
| 5 | US heart price, US$000 | base 32 to 29, bull 32 to 38 | base 40, -2% a year from 2029; bull 50; bear unchanged (32 to 22) | US$32,000 is cost recovery in a trial, not a sale price. The finance chief said in April that the US price is "not yet decided", the chief executive that lung and heart can use a global price list. 40 is my price abroad in dollars. Rivals: Paragonix US$10,000 to 20,000 for any of its single-use boxes, TransMedics US$65,000 a heart. TransMedics plans a second, cold box "at different price points" and gives no price |
| 6 | Share of hearts outside the US | FY31: 9.0 / 16.3 / 19.8% | FY31: 5.1 / 11.7 / 17.1%. FY36: 6.9 / 17.9 / 24.0% | Built from hearts in reach: Europe 2,899, Australia and New Zealand 122, Canada 184 (2023), rest of the world 2,446. Europe is share of centres served times share of their hearts. Base: 25% of centres in 2027, 60% in 2031, 75% in 2036, with 22%, 30% and 37.5% of their hearts. That is 18% of Europe's hearts in 2031 and 28% in 2036. Fastest earlier example: the SherpaPak heart box reached 27% of US hearts four years after its 2018 clearance, at a third of the price (company figure, seen only in search extracts, both pages refused me). US pumped livers went from 0.3% in 2016 to 15.5% in 2023. Tested US lungs: 3% (2015 to 2018), 6.3% (2018 to 2022), 9% (2023 to 2025). Australia's 30, 40, 52% is used only for Australia |
| 7 | US heart share if approved | FY31 14.5 / 22.5% (base, bull) | 13.0 / 21.0%; FY36 18.5 / 27.0% | A higher price should cost some share. No case goes above the 27% that the cheaper cold box reached |
| 8 | Lung testing outside the largest customer, share | FY31: 8.2 / 14.2 / 18.9% | 6.5 / 10.7 / 17.6%; FY36 7.2 / 12.8 / 22.5% | What happened when a second machine came: OCS Lung arrived in 2018. From 2018 to 2022 tested lungs went from about 3% to 6.3% of US transplants and the older machine kept 51% of them (607 cases). So the field doubled and the first mover's own part stood still. TorEx is a closer copy: the FDA calls its fluid "identical in composition and key characteristics" to STEEN. Base: the field goes from 7% to 16% by 2031 and 22% by 2036, helped by the 92% jump in 2026, and XVIVO keeps two thirds, then 58%. Bear: it keeps half. Bull: 80%, then 75% |
| 9 | Price per tested lung | base +1.5% a year, bull +2.5% | base flat after 2027, bull +1.5%, bear unchanged (falls 14%) | No example of a price cut was found. XVIVO raised US prices about 5% in November 2025 with OCS in the market. OrganOx's gross margin rose from 78.5% to 82.9% in 2024 while it competed with TransMedics in US livers (its accounts). But an identical fluid is new, so base gets no rise |
| 10 | Kidney share | FY27 8.9%, about 30% growth | FY27 8.55%, about 25% growth, later years 2% to 4% lower | The call says "probably around 30%", the report says growth stays "temporarily moderated", and Q3 grew 19%. Halfway |
| 11 | Selling cost that does not move with sales | 380 in FY31 (base) | Moves by 17 kronor for each 100 of changed sales | Keeps the share of added sales that goes to selling near 30%, as from 2023 to today |
| 12 | Heart write-down in bear, 2028 | 180 | 81 | 180 is the cost if refused. Bear now has a 45% chance of that |
| 13 | Starting margin in the reverse test | 12.7% | 11.9% | The first-time lease entry added 8.5M of sales and, by note 5, 8.5M of operating profit. It is booked as a receivable of 9.2M, not cash, and will not repeat. (121.7 - 8.5) / (958.7 - 8.5) |
| 14 | Credit line and leases | 89.8 / 30.8 | 85.3 / 35.3 | Parent balance sheet. Total unchanged |
| 15 | OrganOx sales | US$69.1M from a news page | GBP 55.226M, about US$70.6M, 21.2 times | Its own 2024 accounts at Companies House. The news source is no longer used |

**Follows by rule, not by choice.** Share price path: through each case's own year-5 and year-10 prices. Exit multiples: the same peer multiples as before (18.5 and 22 times in 2031, 15 and 17 in 2036), turned into the engine's basis. Terminal margin: 1.5 points under the case's own 2036 margin in base, 0.7 in bear, at most 30% in bull.

**Kept, with the reason.** Largest customer: base falls from 143 to 48, a bigger loss than SB1's 4% to 6% of group sales. Launch dates: base early 2028. Discount rate, peer set, takeover odds and the 2% idea are unchanged; the review found them fair.

**An event moves only its own odds.** Approval and refusal are now worked out by moving the heart group alone. Lungs, livers and overhead keep their own odds.

**Source notes.** Acceptance by the FDA is from the chief executive on the Q3 call ("The submission has been accepted by the FDA in September"), read in a transcript. The release and the Q3 report say only that receipt was confirmed.

## What happened when it ran

- **First run of all 15 rows: weighted value 161.1, start buying 156.3 to 208.4.** The follow-by-rule items were still the old ones.
- **Follow-by-rule items brought up to date: 156.1, and 152.4 to 203.1.** Share price path, exit multiples (base 13.0 to 12.2 in 2031 and 12.0 to 11.5 in 2036, bull 17.0 to 17.4 and 14.5 to 14.6) and long-run margin (9.0 / 24.5 / 30% to 5.4 / 21.4 / 30%). These rules were written above before the run.
- **No input was changed after that.** One test was redefined: the case odds that count companies that stopped reporting (`odds3`, `odds4`). It is not an input and moves no published value.
- Row 3 was corrected before the run. The first draft had 79 and 40 where the count gives 80 and 39.
- Going back to every old input in the new workbook gives the old 181.9 and 232.0 exactly, so the change is all inputs and no engine.

# Second revision, 25 December 2026: rules written before any count or run

A second fresh reader raised 14 points (`data/skeptic_raw_2.md`). I wrote these rules first, then counted, then filled in the table below, then ran once.

1. **Odds of the big idea.** Take the group I already use for the case odds: US companies with sales of US$60M to 150M that had grown 15% to 35% a year for three years. Start years with ten years of data after them: 2010 to 2015. Count those whose sales then grew as fast as the idea needs for ten years. Divide by all companies at the start, so the ones that vanished count as a no. Then price the catch: two companies have pig organs in human trials, and one of them is the customer that is leaving, so multiply by one half. Round down to one decimal.
2. **Size of the big idea.** Sales per organ: the base-case prices for 2036 in this workbook, at the exchange rates of the forecast, weighted by the world's organs in 2024. Organs without a price here (pancreas, bowel) count as zero. Round down.
3. **Case odds.** Count the companies that dropped out too, by yearly growth up to their last report. Those that never reported again are left out. Cuts halfway between my cases, as before, worked out from sales alone.
4. **Approval odds.** Files sent in fiscal 2023 and 2024 and decided, against what the FDA's own database shows as approved since.
5. **Heart price.** Take the US trial hearts and their sales out of the check. Base stays at the low end of what is left, because the sums include some machines and spare kits.
6. **Lung testing in 2027.** Start from the last four quarters without the lease entry and the stock build. Take the largest customer out. Let the rest grow at its own two-year pace.
7. **Bear.** A company that has stopped growing does not spend a larger share of sales on development than the base case does.

**A correction to rule 1, made after the count and before any run.** As written, rule 1 counts growth in sales. Seven of 258 companies pass, which gives 1.3%. When I looked at the seven, five had multiplied their share count: BRC Group from 1.5 to 29.3 million, Golden Ocean from 10.5 to 200, Agree Realty from 18 to 111, Plug Power from 159 to 1,147, MaxLinear from 33 to 81. The value of the idea assumes 34 million XVIVO shares, so it needs sales per share to grow that fast, not sales. I now count sales per share. One of 258 passes. I had not run the model with either figure. Because I changed a rule after seeing a count, the memo shows the signal at 1.3% too.

## The inputs, settled before the run

| # | Input | Old | New | Evidence and reason |
|---|---|---|---|---|
| 1 | Odds of the big idea | 2% | **0.1%** | 1 of 258 is 0.39%. Half of that is 0.19%. Rounded down: 0.1%. The one is Immersion (sales per share up 37% a year from 2015 to 2025). Axon came next with 23.3%, against 24.6% needed. SEC sales and share data; `processed/base_rate_companies.csv` for the five-year group |
| 2 | Size of the big idea: sales | SEK 14,000M at SEK 100,000 an organ | **SEK 9,300M at SEK 67,000** | Base prices for 2036 in SEK 000: kidney 11, liver 87, lung 306, heart abroad 369, US heart 325, others zero. Weighted by 173,727 organs in 2024: 63.5, and 67 at the forecast's exchange rates. Times 347,454 organs times 40%. The doubling and the 40% stay my assumptions, with no source |
| 3 | Case odds: bear, base, bull | 39.6 / 40.6 / 19.8% | **40.1 / 35.9 / 24.0%** | 70 dropouts added: 267 of the 289 companies reported again. 107 grew less than 6.1% a year, 96 between, 64 grew 19.4% or more. The cuts moved from 6.4% and 20.3% because my sales paths moved (row 6). This one helps the value |
| 4 | Chance of US heart approval: bear, base, bull | 55 / 86 / 97%, 76% together | **66 / 90 / 98%, 82% together** | Of 136 files decided, 111 were approved by 31 March 2026, some after a first refusal: 82%. By now 114 of 139: also 82%. The reader's 84% divides 114 by 136 decided earlier. My 104 counted approvals by the day of the decision, not by the day the file came in, and was wrong. The chance of a refusal falls by a quarter in each case. This one helps |
| 5 | Write-down in bear, 2028 | 81 | 61 | 34% chance of a refusal times 180 |
| 6 | Lung testing outside the largest customer, share | 2027: 7.1 / 8.8 / 9.6%. 2031: 6.5 / 10.7 / 17.6%. 2036: 7.2 / 12.8 / 22.5% | **2027: 6.7 / 7.0 / 7.4%. 2031: 6.1 / 8.5 / 13.6%. 2036: 6.8 / 10.2 / 17.3%** | Lung testing sold 72.6, 86.3, 80.8 and 86.0 in the last four quarters. Without the lease entry (8.5) and stock build (10) the last is 67.5 and the year 307. Less about 133 from the largest customer leaves 174. That part was about 121 in 2024 at 2026 rates, so it grew 20% a year. Base repeats that once: 219 in 2027. Bear grows half as fast, bull half as fast again. After 2027 each case keeps its old yearly growth |
| 7 | Heart price abroad, base | SEK 400,000 | **unchanged** | Without US trial hearts and sales, 39.5M was sold on about 52 hearts (100 done in all) to 102 (150 done): SEK 390,000 to 760,000. Australia: 570,000 to 760,000. 400,000 still sits at the low end |
| 8 | Development in bear, from 2029 | 21.8% of sales in 2029, 18.5% in 2036 | **20.3%, then 14.9%** | The same share of sales as in base. Yearly write-offs fall with it. This one helps |
| 9 | Selling cost that does not move with sales | | Moves by 17 kronor for each 100 of changed sales | Same rule as last time |

**Unchanged:** exits, buyer odds, largest customer, hearts in reach, share count, cash, discount rate, margin (33%) and multiple (22 times) of the idea.

**Follows by rule:** share price path, exit multiples on the engine's basis, long-run margin (base 1.5 points under its own 2036 margin, bear 0.7, bull at most 30%).

## What happened when it ran, second revision

- **First run of all nine rows: weighted value 158.6, start buying 139.5 to 186.1, Watch.**
- **Follow-by-rule items brought up to date: 154.2, and 136.3 to 181.7, Watch.** Exit multiples: base 12.2 to 11.8 in 2031 and 11.5 to 11.3 in 2036, bull 17.4 to 17.1 and 14.6 to 14.5. Long-run margin: 5.4 / 21.4 / 30% to 7.5 / 20.1 / 30%. Share price path redrawn.
- **No input was changed after that.** The size of the idea still ties to the prices in the workbook (9,312 against 9,300).
- **The odds row holds two effects.** The dropouts alone would add about 3. The cuts moved down with my lower sales, and that adds about 7, because more companies then count as bull. The rule asks for that, but it means lower sales in my cases partly pay for themselves.
- **The word does not depend on the correction to rule 1.** At 1.3% the top is 188.7, still Watch. It takes 1.8%.
- Every old input put back into the new workbook gives the old 156.1 again.

# Third revision, 25 December 2026: one donor path with the TransMedics file

The TransMedics file (`companies/TMDX`) starts US organs from donors. Mine grew 2% a year from too high a start. This is not a review of XVIVO's own products. I settled every row below before the run.

**Source checks.** The US network (UNOS) release says 16,550 deceased donors in 2025, down 2.5%; 12,344 livers, 709 of them from living donors. I opened it. "Down 6% in the third quarter" is from two company calls, read in transcripts.

| # | Input | Old, base 2027 / 2031 / 2036 | New | Evidence and reason |
|---|---|---|---|---|
| 1 | US deceased donors | No path | **15,750 / 16,227 / 17,055.** Bear 15,500 falling to 14,850. Bull 16,050 rising 2% a year to 19,181 | Taken from the TransMedics file, case by case. Its source is better: a national count, then the 2026 fall |
| 2 | US hearts | 4,720 / 5,109 / 5,641 | **4,520 / 4,722 / 5,048.** Bear 4,418 / 4,232 / 4,232. Bull 4,622 / 5,212 / 5,946 | Donors times hearts per donor (0.287 to 0.296 in base). 4,646 hearts in 2025 is 0.281. That count is from a company call; mine was a search summary |
| 3 | US livers | 12,900 / 14,239 / 16,110 in all cases | **12,680 / 13,560 / 14,690.** Bear 12,260 / 11,880 / 11,990. Bull 13,040 / 14,950 / 17,240 | Donors times livers per donor, plus 709 from living donors, held flat. My share is a share of all livers, so living donors belong in the count. The bull goes up: the same donors rule cuts both ways |
| 4 | World lungs | 8,940 / 10,460 / 12,720 | **8,474 / 9,511 / 11,183.** Bear 8,312 / 8,601 / 9,179. Bull 8,616 / 10,296 / 12,913 | My path did lean on the US: 41% of the world's lungs in 2024 (3,404 of 8,236). That part now follows donors (0.205 to 0.218 lungs each in base). The other 59% keeps my old path |
| 5 | Lung testing outside the largest customer, share | 7.0 / 8.5 / 10.2% | **7.4 / 9.0 / 10.8%.** Bear and bull move by 5.3% and 5.0% too | 2027 is set by rule from real sales in four quarters (219M, second revision), and those quarters already had fewer donors. So the 2027 sales stay and the share is restated on fewer lungs. After 2027 the share grows as before and the lungs grow slower. This counts the donor change once |
| 6 | Sales per cold lung, from 2027 | SEK 29,700 in 2027 | **30,830.** Bear and bull up 3.7% too | This figure is defined as 2026 sales over 2026 lungs. The sales are known. The lungs were about 8,285, not 8,596. Growth from there is unchanged. This also counts the change once |
| 7 | Case odds | 40.1 / 35.9 / 24.0% | **39.0 / 36.3 / 24.7%** | Standing rule: the cuts lie halfway between my cases and are recounted when they move by half a point. They move from 6.1% and 19.4% to 5.5% and 18.9%. 104, 97 and 66 of 267 companies. This helps the value, and only because my own sales are lower. The review shows the value without it |
| 8 | Selling cost, bear development | | Selling cost moves by 17 kronor for each 100 of changed sales. Bear development keeps base's share of sales from 2029 | Standing rules |
| 9 | TransMedics' heart price in the table | US$65,000, newspaper | US$69,200 for the set, about 120,000 with flights and surgeons | Its filed product sales over its cases. My own US$40,000 stays: it is XVIVO's price, not TransMedics' |
| 10 | US livers on a machine, 2023 | 15.5%, all machines | 17% on TransMedics alone | The company's figure. A study that finds 15.5% for all machines must miss some. Text only |

**Kept.** US share of hearts and livers in each case: the shares do not depend on how many there are. The fourth quarter of 2026: my lungs and hearts were already within 3% of the donor count. Hearts and livers abroad: other donors. World kidneys: not in the table, and US deceased donors gave 19% of them (21,052 of 110,467); I leave the path and say so.

**Both good cases cannot come true.** In 2036 TransMedics' bull has 56% of US hearts if its trial wins, mine has 27%, and Paragonix has 27% today. That is 110%.

**Follows by rule:** share price path, exit multiples, long-run margin, as before.

## What happened when it ran, third revision

- **First run of all rows: weighted value 152.6, start buying 134.7 to 179.7, Watch.**
- **Follow-by-rule items brought up to date: 149.5, and 132.3 to 176.3, Watch.** Exit multiples: base 11.8 to 11.5 in 2031 and 11.3 to 11.0 in 2036, bull 17.1 to 17.0 and 14.5 to 14.4. Long-run margin: 7.5 / 20.1 / 30% to 5.5 / 18.8 / 30%. Share price path redrawn.
- **No input was changed after that.** One edit to the stricter test: US livers now differ by case, so they joined the liver group. The test refuses to run without it.
- Every old input put back gives the old 154.2 again.
