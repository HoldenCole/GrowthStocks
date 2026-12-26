# NVCR inputs, rules and checks

Written before the first model run, on 25 December 2026. Changes after the first run are logged at the end.

## 1. Rule for the odds (written before the count)
- Pool: every company in the SEC's yearly sales files (data.sec.gov, XBRL frames) filed under industry codes 3841, 3842, 3844 or 3845 (medical devices). The files keep companies that failed, merged or were bought.
- Start year: the first year from 2009 to 2021 that meets all four tests.
  1. Sales of 400 to 1,200 in 2024 dollars. Novocure will sell about 740 in 2026.
  2. Sales grew 5% to 25% that year. Novocure: about 13% in 2026.
  3. Gross margin of 55% or more. Novocure: about 76%.
  4. Operating margin below 10%. Novocure: about -5% to 0%.
- Result: yearly sales growth over the next five years. Under 5% is bear. 5% to 12% is base. 12% or more is bull.
- Fewer than five years known (bought, merged, stopped): growth over the years known, and a vote of years/5.
- Novocure itself is left out of the count.
- The lines are then moved by one point each way, and the size and margin tests are loosened once, to see how the count moves.
- After the count, the odds are rounded to 5 points. One shift of at most 10 points is allowed, and only for something the list cannot show.
- Known weakness: sales include bought companies, so growth is flattered.

### The count (data/processed/odds_rule.csv, from the SEC company files)
Sixteen companies pass. Fourteen have at least one later year.

| Group | Companies (yearly growth) | Votes |
|---|---|---|
| Under 5% | Integra 4.9%, Nevro 1.9%, Orthofix 1.2%, MiMedx -2.2%, old Wright Medical -3.5% (2 years), Natus -3.7% (3 years) | 5.0 |
| 5% to 12% | Avanos 6.0%, Volcano 7.1% (2 years), LivaNova 7.6% (4 years), Tornier 10.9% (1 year) | 2.4 |
| 12% or more | NuVasive 12.2%, Penumbra 16.9%, Insulet 24.7%, Cynosure 27.7% (1 year) | 3.2 |
| No later year | ZOLL and SonoSite, both bought within months | 0 |

- Count: 47 / 23 / 30. Lines one point lower: 38 / 32 / 30. One point higher: 47 / 32 / 21. Middle of the three: 44 / 29 / 27.
- Looser test (sales 350 to 1,300, growth 3% to 30%, gross margin 50%, operating margin under 13%): 24 companies, 46 / 32 / 22. Same picture.
- **My odds: 45 / 30 / 25.** That is the count, rounded. I make no shift.
- One rule for losses: a company whose operating margin was below -10% in its last year moves down one group. It moves nobody, because Nevro (-23%) is already in the lowest group.
- Middle growth of the groups: -0.5%, 7.3% and 20.8%. The bull group's middle comes from pumps and clot removal, much larger markets. I do not stretch my bull to reach it.
- Bought within five years of the start: 5 of 16, or 31%. Two more merged.
- Takeover premiums I could source: Cynosure 28%, Volcano 57%, Natus 29%, Nevro 17%, Avanos 72%. Middle: 29%.

## 2. How the cases are built
Three stories. In each, the parts that hang together move together.
- **Bear (45%).** Brain starts stay flat and months on the device stop rising. Payers trim the price. Pancreas stalls. The board cuts trials in 2028.
- **Base (30%).** Months rise more slowly and stop near the trial's 8.2 months. New countries add patients. Pancreas gets paid slowly.
- **Bull (25%).** Brain patients keep growing about 7% a year. Pancreas becomes a real second product. Better odds in lung.

### Fit to today (no value used)
- New brain prescriptions are no longer published. I hold US, German and French starts near 2025 and let Japan and the other countries rise. Then I fit months so that patients match September 2026.
- US: 2,324 patients, 3,775 starts a year, so 7.4 months a start. In 2025 it was 6.9 to 7.0.
- Net price for the third quarter of 2026, after taking out lung, pancreas and money for earlier periods. The split of that money by country is mine: 75% US, 18% Germany, 7% France and others. US about $13,600 a month, Germany 10,650, France 12,600, Japan 6,070, others 9,400. They add up to the reported total.

### Inputs and reasons
| Input | Bear / base / bull | Reason and source |
|---|---|---|
| US brain starts, 2031 | 3,700 / 3,955 / 4,400 | 3,778 in 2024 and 3,775 in 2025. The company says 8,200 suit the device, so 46% now. Base 1% a year, near the ageing of the population. Bull reaches about 51% |
| US months per start, 2031 | 7.5 / 8.3 / 8.9 | 6.9 in 2025, 7.4 now. In the EF-14 trial the middle patient used it 8.2 months, and Germany is at 8.8. So the base stops at 8.3 |
| US net price, 2031, $ a month | 12,900 / 13,950 / 14,200 | $13,600 to 13,700 now. Medicare's fee rose 17% from 2020 to 2024. My net price without late money went from $13,470 to $13,630 in the year to September 2026, up 1%. (An earlier version of this line said it fell 3%. That was wrong.) Base: flat. From 2032 base falls 1% a year as patents end |
| France | price cut in March 2028: about 25% / 9% / 3% | The listing ends 15 March 2028. French health economists said the price should fall |
| Japan, others | see model | Patients up 25% in a year in both. Spain drove 2026, Italy comes in steps from 2027. New countries pay less |
| Money for earlier periods | ends 2030 / 2031 / stays at 10 | 17, 36 and 23 in 2023 to 2025. It is old claims, not demand. It gets its own line and fades |
| China | 4 / 11 / 20 in 2031 | Royalty and supply at cost through Zai Lab. Two Chinese makers now have approval. Cost is about 66% of these sales ($12.8M of $19.4M in 2025) |
| Lung today | 290 / 470 / 870 patients in 2031 | 255 now. US patients fell 106, 99, 97 in 2026. Japan is at 110 against an official peak forecast of 142. No US Medicare policy |
| Pancreas starts, 2031 | 760 / 2,200 / 3,600 a year | 169, 418, 238 in the three quarters. The base recovers to the second quarter's pace in 2029. US pool 15,000. More device patients left the trial (13.0% against 4.9%) |
| Pancreas price, 2031 | 7,000 / 10,000 / 11,000 a month | $4,400 now because claims are booked when paid. Management expects cover to take one to two years. A cost study puts the value at $1.0M per good year of life, so I stay below the brain price |
| First-line lung (LUNAR-2) | odds 15% / 35% / 65%, together 34% | Late-stage cancer trials win 47.7% of the time; Novocure 4 of 7. Times 4 of 5 for approval and a haircut: the trial is open label. Results October 2028, first sales 2030. Second-line lung in the US reached about 1% of its pool in two years, so sales after a win stay small |
| Brain trial D58 | odds 10% / 25% / 50%, together 25% | It tests the drug, not the device. Three large trials of this drug class in new or returned brain cancer failed (CheckMate 143, 498, 548). A win lifts all brain sales by up to 20% in the base |
| Cost per patient-month | $2,600 / 2,420 / 2,290 in 2031 | About $2,460 of cash cost in the third quarter of 2026, my sum |
| Research, cash, 2031 | 125 / 180 / 222 | About 208 in 2026. TRIDENT is over (13 in 2025), LUNAR-2 and D58 (40 in 2025) end by 2029. Research has never fallen for long, so the base replaces half |
| Selling, cash, 2031 | 178 / 257 / 308 | About 217 in 2026. Sales rose 45% from 2023 to 2026 with flat selling cost. I still add 3.5% a year in the base: similar companies earned a middle margin of 5% to 6% |
| General cost, cash, 2031 | 111 / 148 / 164 | About 128 in 2026 without share pay |
| Share pay, % of sales, 2031 | 7.5% / 7.0% / 5.6% | 9.0% in the third quarter of 2026 and 16% in 2025. Counted as a cash cost |
| Tax | 17% plus $8M a year | Swiss rate 13.4%, but a 15% world minimum applies to groups above EUR 750M of sales. $30.7M of cash tax in 2025, booked tax 7.7 in nine months of 2026 |
| Old losses used | 60 / 300 / 600 | $1,237M in Switzerland, but they lapse from 2026 to 2032 and the minimum tax cuts their use |
| Loan | $25M a quarter from Q3 2027 to Q2 2029 | Effective rate 11.7%. No convertible notes are left |
| Discount rate | 10% | US ten-year bond at 5.03% plus about 5 points. Risk sits in the cases |

### What gets nothing, and why
- **Brain spread (Mya):** the FDA refused it on 9 November 2026. It wants proof of benefit. No date, no new trial. WhatIf shows what a 25% chance would add.
- **Ovary:** no effect at all, hazard ratio 1.01.
- **Earlier start in brain (TRIDENT):** failed.
- **Pancreas that has spread (PANOVA-4):** 78 patients and no control group.
- **LUNAR-4 and KEYNOTE B36:** stopped.

## 3. Exit multiples (rule set before the first run)
Halfway between what the case's own later cash flows are worth and what peers fetch.
- Peers for base and bull: US device makers whose sales grow less than 14%. A maker without profit counts at its company value over 10% of its sales, so losers stay in.
- Peers for the bear: middle company value over sales of stalled makers, the Nevro and Avanos sales included.
- Peers trade on EBITDA after share pay. The engine uses EBITDA before it, so I convert.

## 4. The big idea (rule set before the first run)
Electric fields as a fourth standard cancer treatment. It counts only if it is worth at least 1.5 times the bull, is sourced, and is not already in the bull. It has no record on which to put odds: since 2014 no Novocure trial reached the effect it was sized to find. So I size it and leave it without odds.

## 5. Sale of the company
Weight 20%, below the 31% record: the loan falls due, one method carries everything, and a buyer needs to believe the trials. Price: the case's own price at the end of 2029 plus 29%, the middle of five sourced premiums.

## 6. Share count
Options at eight strike bands from the 10-K, rolled to September 2026 (9.594M). Average strikes per band are not published. I set them inside each band so that the total average is $28.06. Stock units: 9.02M judged likely, each with about $8.4 of cost not yet booked, and 1.80M that depend on goals, with all of their $15.4 cost unbooked. That unbooked cost is in my future share pay, so I treat it like a strike. Each unit counts once.

## 7. Log of runs (final numbers are in part 11)
**First run (25 December 2026).** Bear 3.01, base 11.12, bull 31.55, weighted 12.58, price 13.05. The exit multiples and the price path were still starting guesses, not the rule. Two of 127 checks failed: the option bands averaged $25.95, not $28.06, and the exit multiples did not follow the rule.

**Changes after the first run, each for a reason that holds whichever way value moves:**
1. *Costs after 2031.* My typed cost lines grew 2% to 5% a year whatever sales did. In the base, sales grew 2.8% a year and costs 3.5%, so the margin fell from 8% to 5% with no reason. In the bull, costs lagged far behind sales. New rule for all three cases: from 2032 research, selling and general cost grow 0.75% for each 1% of sales, and never fall. This lifts bear and base and lowers the bull.
2. *Bear research.* The story says the trials stop, but the line kept 125 in 2031. From the 10-K: 199 in 2025 without share pay, less 72 of trials and about 17 of the 27 for trial staff, leaves 110. I use 120 in 2030 and 110 in 2031.
3. *Options.* Rolled again so that the lapsed ones average near the reported $36.48. Now 9.594M at $28.07.
4. *Exit multiples, long-run margin and price path* now follow their written rules, by repeated runs.
5. *Bear long-run margin.* The bear's own 2036 margin is 0.2%. I use 2%: an owner would cut cost or sell before running at zero for ever. It adds a few cents.

**After these changes:** bear 2.38, base 7.64, bull 30.66, weighted 11.03. All 127 checks pass. The base margin of 8% in 2031 and 2036 is lower than the 10% and 14% I had sketched by hand. I kept it, because the middle margin of similar makers at the end of five years is 5.5%.

## 8. Rule for the February 2027 event (written before I saw what it does to the range)
Novocure should report 2026 and give a first 2027 sales guide in late February 2027 (26 February in 2026). The only first guide on record had a middle 5.3% above the year before (690 against 655), and the year then ended about 13% higher. The same habit on about 738 gives 777.
- **Good:** the middle of the first 2027 guide is $775M or more.
- Chance of good if the bear is true 15% (bear sales are 727, below 2026). If the base is true 50% (797, so a careful guide lands near the line). If the bull is true 90% (864). With my case odds the chance is 44%.
- After the news the case odds move by these chances and nothing else changes.

## 9. Stricter test: what is drawn apart
Brain device (all countries, late money, unit cost), China, lung (today's use and LUNAR-2), pancreas, and the D58 trial. Old tax losses go with the brain device. Own costs, share pay and plant follow the size of the sales.

## 10. A fault found while reading the reruns
A win of LUNAR-2 added only $0.39 to the base. The reason was a double count. First-line lung already pays 35% of its own sales for selling. My cost rule from 2032 then also raised selling, research and general cost for the same sales. The double count sits in selling only, so now only the selling line leaves out first-line lung. Research and general cost still follow all sales. I first took first-line lung out of all three lines. That gave a weighted 12.11, a start range up to 13.82 and the word Start buying. I took that back: a new use does bring more billing staff and more trials, so it went further than the fault. Both versions are shown because the word depends on it. First-line lung sales are the net addition, after patients who would otherwise get the device in second-line use.

**Result after that fix:** bear 2.38, base 8.27, bull 31.87, weighted 11.52, start range 9.97 to 13.29. The word moved from Watch to Start buying, with the price 1.8% below the top.

## 11. Final run
| | Bear | Base | Bull | Weighted | Start buying |
|---|---|---|---|---|---|
| First run, guesses for multiples and path | 3.01 | 11.12 | 31.55 | 12.58 | 10.15 to 13.53 |
| Written rules applied, cost rule from 2032 | 2.38 | 7.64 | 30.66 | 11.03 | 9.55 to 12.74 |
| Double count of lung selling cost removed | 2.38 | 8.27 | 31.87 | 11.52 | 9.97 to 13.29 |
| The stricter test on the last line | | | | 9.19 | 7.90 to 10.54 |

Of 43 one-change tests (WhatIf tab, without the guide and stricter rows) 16 say Start buying, 21 Watch and 6 Avoid.

## 12. Ten inputs checked against the filings
All from the 10-Q for September 2026 (accession 0001645113-26-000080) through the SEC company file, unless shown.

| Input | In the model | In the filing |
|---|---|---|
| Sales, third quarter of 2026 | 193.4 | 193,399 thousand |
| Cost of sales, same quarter | 44.53 | 44,529 thousand |
| Research / selling / general, same quarter | 58.1 / 53.3 / 43.6 | 58,099 / 53,297 / 43,645 thousand |
| Cash and short investments | 463.5 | 96,734 + 366,745 thousand |
| Loan, book value | 196.3 | 25,000 + 171,337 thousand |
| Shares issued, 23 October 2026 | 116.915959M | 116,915,959 (cover) |
| Options and average strike | 9.594M at $28.06 | 9,594,161 at $28.06 |
| Share pay, nine months | 97.5 | 97,504 thousand |
| Capital spending, nine months | 19.0 | 18,989 thousand |
| Receivables | 108.3 | 108,260 thousand |

Not checked against a filing, because none gives it: months of use, net price by country, late money by country, lung sales by country before Q2 2026, average strike in each option band, the cost of the brain business alone, any date at which a rival could enter.

## 13. Evidence added after the research file
- Late money, lung by country and one-time benefits: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000080/R34.htm
- Median time on the device in EF-14, 8.2 months: https://pmc.ncbi.nlm.nih.gov/articles/PMC5820703/
- Medicare bidding rule, code E0766 not listed: https://www.govinfo.gov/content/pkg/FR-2025-12-02/html/2025-21767.htm
- ViewRay, bankrupt in July 2023: https://elevenflo.com/cases/viewray-inc-1388/analysis
- Accuray, reverse split and loan swap, November 2026: https://www.sec.gov/Archives/edgar/data/0001138723/000143774926036943/ex_1043816.htm
- Deal prices and premiums: sources on the Deals tab.
- Late money in 2024 and 2025 by quarter does not add up to the year, because each quarter also trues up earlier quarters of the same year. My fourth-quarter figures (13.2 in 2024, 3.6 in 2025) are estimates used only for the fit.

# After the independent review

## 14. Inputs settled again, with reasons, before the rerun
Written on 25 December 2026 after reading `skeptic_raw.md` and before any new value was computed. I worked out sales and margins only. Parts 1 to 13 above describe the first version. Where they differ, this part holds.

**US patients.** I opened the yearly releases. Patients at the end of the year: 2,193 (2020), 2,272 (2021, with Canada), 2,191 (2022, with Canada), 2,162 (2023, 2,145 without the chest-lining use), 2,161 (2024), 2,251 (2025), 2,324 (September 2026). New prescriptions a year: 3,871, 3,781, 3,823 in 2020 to 2022, 3,778 in 2024, 3,775 in 2025.
- Paces a year: -0.4% from 2020 to 2024, 1.0% from 2020 to now, 3.0% since the end of 2023, 6.8% in the last year.
- One rule: bear keeps the pace of 2020 to 2024. Base takes the middle of the whole record and the time since 2023: 2.0%. Bull takes the middle of the time since 2023 and the last year: 4.9%. After 2031: -0.4%, 1.0%, and 3.5% fading to 1.5%.
- Months: the record is 6.8 to 7.1 at every year-end. So today's 2,324 patients mean about 3,940 starts at 7.1 months, not 3,775 at 7.4. Management credits its new US sales teams, which points to starts (third-party transcript of the second-quarter call). Base goes from 7.1 to 7.3, bull to 7.6, bear stays at 7.1.
- Reasons for more than the long record: the last year itself, the new US sales organisation, and a second randomised trial that found the same effect. An earlier start with radiation is NOT a reason: TRIDENT failed. The 8.2 months of EF-14 is not a target: those patients had already come through radiation.

**US price.** The first version took out all "earlier period" money of each quarter. The filing shows that the three quarters of 2026 add up to $32.4M but the nine months to $19.6M. So $12.8M was for care earlier in 2026 and belongs in the price. On a yearly basis the US price is about $14,100 (2024), $13,910 (2025) and $13,830 (nine months of 2026). Base: flat at 13,850 to 2036. Before: 13,700 rising to 13,950, then falling 1% a year as rivals come. The rival now has its own line, so the fall goes, or I would count it twice. Germany gets the same correction: 11,000, flat.

**A second maker.** Two are approved in China and one has a randomised trial. I searched again and found no US or European filing and no trial site outside China. My chance is 20% in base and in bull, from 2032: price 20% and starts 15% lower within three years, in the US and Europe. It is my judgment. The bear has no such line because its price already falls 1% a year from today.

**Late money.** Five years: 32 (2022), 17, 36, 23, and 19.6 in nine months of 2026 against 19.4 in nine months of 2025. In February 2023 the company called these claims "largely exhausted". They kept coming. Base: 17, the lowest year, for ever. Bull: 26, the middle. Bear: 12, because payers are tougher there.

**Pancreas.** US prescriptions fell from 418 to 209. Germany gave the other 29. I looked for device launches in the SEC's quarterly sales files that rose fast and then fell by a fifth or more in one quarter. Only two exist: HeartWare 2012 (-21%, back after two quarters) and Tandem 2014 (-31%, back after four). None halved. The closest record is Novocure's own lung launch: 92, 121, 109, 118 prescriptions, then US patients 106, 99, 97.
- One rule: after its first peak a Novocure launch holds its average and does not climb. The US average of the first three quarters is 265 a quarter, or 1,060 a year. Abroad comes on top. It is 46% of brain prescriptions.
- Base: the US holds 1,060, abroad is a third of the total. 1,600 a year in 2031, before 2,200. Bull: the US regains its peak of 418 a quarter and abroad reaches 46%: 3,100, before 3,600. Bear: unchanged at 760.
- Price: lung brought about $6,400 a month in its first full quarter, $7,900 after a year and $9,700 after six quarters. So the base price rises a little faster than before and still ends at 10,000.

**Lung today.** A fault I found in the search below: 470 patients in 2031 needed US growth that the record denies. US flat at 97, Japan at its official peak of 142, Germany 80 and others 60 make 380. Bull 700, before 870.

**Own costs.** The six list members that grew at least 4.9% a year and have a full record raised own costs by 0.16% to 1.06% for each 1% of sales, middle 0.56%. Novocure itself, without share pay: about 0.3 since 2023 and 1.2 since 2019. I use 0.6 for selling and general cost to 2031 in base and bull, from 217 and 128 in 2026. After 2031 the old 0.75 stays for all own costs, because the record stops after five years.
- **Bull margin.** This gives 16.6% in 2031, before 21.5%. The best fast grower on the list reached 13%. Their own costs were 59% of sales in the middle, which on Novocure's 78% gross margin would be 19%. So 16.6% lies between the two readings. I set the margin from the list and leave the odds on growth alone. One of the two, not both.
- **Base margin:** 6.0% in 2031. The list's middle is 5.5%.
- **Bear.** Trials and their staff end: 89 of the 553 spent in 2026. On the rest I cut 16%, the middle of two records: 13% of staff in Novocure's own plan of November 2023, three months after its last failed trial, and 19% in stalled makers (MiMedx -24% in a year, Natus -19% and Orthofix -19% in two years, Nevro -7%). The trigger is LUNAR-2 in October 2028, the cut is done in 2030. Own costs in 2031: 390, before 399. I do not go to the 339 of the brain-only sum: no stalled maker cut that deep, and Novocure spent the savings of 2023 again within a year. After 2031 costs may now fall with sales. Before, they could not, and that drove the bear's profit to zero.

**Discount rate: 11%.** The guide gives 10% to profitable companies. In this project Caris and BillionToOne make a profit and carry 10.5% for one product and payer risk. PROCEPT carries 11% because it is "still loss-making, one operation, payer risk". All three hold for Novocure. The same in every case. The share price path now uses this rate too.

**Odds: unchanged at 45 / 30 / 25.** I ran the rule again over all names and got the same 16. NuVasive sits on the 12% line and bought companies. That is why I average three sets of lines, and the third set makes it a base. Two other cuts point in opposite directions: lines halfway between my new cases (1.6% and 8.5%) give 38 / 30 / 32, and counting only growth above my bull's own 12.4% gives a bull chance of 21%. Novocure itself passes the test in 2021, grew 5.2% a year and would be a bear by the loss rule. I use that record in the patient paths, not in the odds. Doing both would count it twice.

**The buyer.** I keep the 29% premium at a 20% weight. Every device maker in this project is treated so, and 31% of the list was bought. WhatIf now shows the value without a premium.

**Brain business alone.** The owner stops when it loses money, so no loss runs on.

**February guide: a new rule.** Every first outlook I found, against what happened:

| Year | First outlook | Result | Gap |
|---|---|---|---|
| 2022 | Patients up 2% to 5% | -4% | -7.9 points |
| 2023 | "Closely reflect the core drivers", so flat without old claims | -2.7% | -2.7 |
| 2024 | No number | | |
| 2025 | Brain up "low to mid single digit" | +6.6% | +3.1 |
| 2026 | 3% to 8% | about +12.6% | +7.3 |

- So the average gap is zero over four years and +5.2 under the present finance chief. I take half: the first guide sits 2.6 points under the outcome, give or take 6.6.
- Good stays a middle of $775M or more, 5% above 2026.
- One year does not settle five. So I take the growth of each list member in its first year and work out how likely such a guide would have been, then add up by group: 18% for later bears, 39% for base, 71% for bulls. Rounded: 20 / 40 / 70. Before: 15 / 50 / 90.
- The odds after the news follow from this. Nothing else changes.

### Search for errors that make the value too high
| Checked | Result |
|---|---|
| US patients, months | Too high. Lowered as above |
| Lung patients | Too high. 470 to 380 in base |
| Pancreas starts | Too high. 2,200 to 1,600 in base |
| Bull margin | Too high. 21.5% to 16.6% |
| Discount rate | Too low against the house rule. 10% to 11% |
| Rival in no case | Now 20% in base and bull |
| Germany: base patients grow 2.7% a year, 2.7% a year since 2020 | Fits |
| France, Japan, others: 6%, 24% and 53% more patients by 2031 in base, against -1%, +25% and +25% in the last year alone | Fits |
| China: 11 in 2031 in base against 19.8 in 2026 | Fits |
| US price growth in base | Was 0.4% a year against a small fall on record. Now flat |
| Unit cost: base falls 2% in five years | Fits |
| Pancreas months: 276 patients on 238 and 418 starts give about 3.4 | Fits, 3.55 used |
| Share pay falls from 9% to 7% of sales, flat near $65M | Fits the 5M units a year |
| Base long-run margin 9.02%, just over a rounding line | The new margin follows the same rule and I state what it is before rounding |
| Tax, old losses, loan, share count | No fault found |
| LUNAR-2 sales if it wins, 250 in 2036 | No source for the pool. Kept, and shown in WhatIf |

Found after the run, not changed: in base and bear the share price falls, so share pay of about $65M a year buys 9M to 12M units, against 5M granted now. A real board might pay less. WhatIf shows share pay 2 points of sales lower.

## 15. The rerun
One run with the inputs of part 14. The exit multiples, long-run margins and share price path then followed their written rules until they stood still. No input was changed after I saw a value.

Results: bear 3.40, base 5.28, bull 20.79, weighted 8.31. Start buying 7.15 to 9.53. Stricter test 6.66, start 5.71 to 7.61. Of 51 one-change tests, 1 says Start buying, 9 Watch and 41 Avoid. All 128 model checks pass. The size of each change, by putting the old input back alone, is in `review.md`.

## 16. Change of 26 December 2026: sale multiples and shares

These rows replace the ones above. All other inputs stay. Reasons and results: `review.md`, last section, and `data/processed/multiple_inputs.json`.

| Input | Now | Why |
|---|---|---|
| Year-5 EV / sales | 2.83 / 3.73 / 5.45 | Shared formula at each case's growth and margins in 2031, times 0.955 for the industry, times 0.8 in bear |
| Year-10 EV / sales | 2.71 / 3.65 / 4.78 | The same with 2036 figures |
| Share price path | Never above what the case itself is worth that year | Share pay must not add value |

Weighted value 14.50. Start buying 12.97 to 17.57, buy more 9.73 to 12.97. Of 59 one-change tests, 21 say Buy more, 34 Start buying, 1 Watch and 3 Avoid.

## Second change of 26 December 2026

These rows replace the ones above. Reasons and results: `review.md` and `data/processed/multiple_inputs.json`.

| Input | Now | Why |
|---|---|---|
| Year-5 EV / sales | 1.87 / 3.39 / 4.95 | Shared formula, times 0.867. Bear lowered to its row in the record: it ends at 0.77 of today's price |
| Industry list | 20 makers, middle 0.65 | Accuray 0.16, IBA 0.34, Sensus 0.39, AngioDynamics 0.47, Elekta 0.57 and RaySearch 0.64 added. Penumbra out: Boston Scientific is buying it (https://stockanalysis.com/stocks/pen/, 26 December 2026) |
| Price a buyer pays | The case's own price, no premium | Same rule in all four |
| February guide | Middle of $770M. Chance 23% / 44% / 74% by case, 42% weighted | The second reader's line |

Weighted value 11.91. Start buying 10.62 to 14.47, buy more 7.97 to 10.62. Of 67 one-change tests, 1 says Buy more, 45 Start buying, 17 Watch and 4 Avoid.
