# ZEAL spot check, 24 December 2026

Each figure was read again in the text of the filing or the source file and compared with the model input. DKK millions unless stated. Zealand reports in kroner, and the share price is in kroner, so no company figure is converted.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Cash and securities, 30 Sep 2026 | 13,509 | 3,293 cash + 10,216 securities = 13,509 | Yes | Q3 2026 report, balance sheet and notes 12 and 14 |
| 2 | Trade receivables, 30 Sep 2026 | 3,792 inside 4,223 of receivables | 3,792 | Yes | Same, note 8. The rest is 401 of other receivables and 30 of tax |
| 3 | Revenue, nine months 2026 / Q3 2026 | 4,529 / 4 | 4,529 / 4 | Yes | Same, income statement |
| 4 | R&D, nine months 2026 / Q3 2026 | 1,557 / 572 | -1,557 / -572 | Yes | Same |
| 5 | Operating result, nine months 2026 / Q3 | 3,267 / -54 | 3,267 / -54. The report also shows 2,636 / -685 before other items | Yes | Same |
| 6 | Net result, nine months 2026 | 3,469 | 3,469 | Yes | Same |
| 7 | Still owed for CT-388 rights | US$175M in 2027, off the balance sheet | Remaining instalments "totaling USD 175 million, will be capitalized as they become due" | Yes | Same, note on the Roche agreement (lines 957 to 977 of the text) |
| 8 | Own shares held / issued | 4,772,905 / 71,611,949 | 4,772,905 / 71,611,949 | Yes | Q3 report, note 15; share notice of 18 December 2026 |
| 9 | Share buy-back so far | 1,195 paid, 105 left for October | "DKK 1,195 million"; programme of 1,300 | Yes | Same, note 15 |
| 10 | Staff warrants / performance units / restricted units | 790,250 at 239.1 / 216,068 / 351,979 | 790,250 at 239.1 / 216,068 / 351,979 | Yes | Annual report 2025, note 4.9 |
| 11 | EIB warrants | 40 | "DKK 40 million as of September 30, 2026" | Yes | Q3 report, note on fair value |
| 12 | Roche: development, sales milestones, profit split | US$1,225M, US$2,400M, 50/50 | "up to USD 1,225 million in development milestones and USD 2,400 million in net sales-based milestones"; "50/50 split" | Yes | Annual report 2025, note 2.1 |
| 13 | Survodutide milestones | EUR 315M | "up to EUR 315 million in outstanding potential milestone payments" | Yes | Annual report 2025 |
| 14 | Stock pay 2025 / 2024 / 2023 / 2022 | 115.9 / 87.0 / 61.4 / 52.3 | 115,890 / 87,032 / 61,426 / 52,286 (thousands) | Yes | Annual reports 2025, 2024, 2023 |
| 15 | Depreciation 2023 / 2022 | 25.1 / 118.0 | 25,086 / 117,961 (thousands). 2022 includes write-downs on the V-Go business | Yes | Annual report 2023, note on non-cash items |
| 16 | ZUPREME-3 size and main date | 3,900 people, 21 December 2028 | 3900, 2028-12-21 | Yes | ClinicalTrials.gov, data/raw/clinicaltrials_zeal.json |
| 17 | ZUPREME-4, ZUPREME-5, ZYNERGY | 600, 2,500, 486 people | 600, 2500, 486; dates 2028-10-20, 2030-07-28, 2028-03-06 | Yes | Same |
| 18 | Kroner per US dollar, 24 December 2026 | 6.989 | 7.4748 / 1.0695 = 6.9891 | Yes | European Central Bank file, shared/data/raw/ecb_fx.xml |
| 19 | Share price, 23 December 2026 | 231.50 | 231.50 | Yes | shared/data/raw/px_ZEAL.json |

**History.** Every balance sheet from FY2022 to 30 September 2026 balances to the million: 12 period ends. Operating and net results tie to the filings in four years and nine quarters.

**Plugs and joins, explained.**
- FY2022: the net loss includes 237 from units sold that year. It sits in the line "Interest income and other".
- FY2022: 348.6 of cash "subject to certain conditions" is counted as cash, as the filing does.
- FY2024: the company changed what counts as cash in 2025. The 2024 quarters use the old basis, so the Q4 2024 cash flow holds a 219 switch between cash and securities. Total cash and securities is not affected.
- Q4 of each year is the full year less nine months.
- Diluted share counts for Q3 2024 to Q2 2026 are the net result divided by the printed result per share. Q4 2024, Q4 2025 and Q3 2026 are my averages, because the figure is not printed or the result is too close to zero.

**New facts found while modelling, not in the dossier.** Losses in Denmark can cover only 60% of profit above DKK 21.8M in 2026 (Deloitte Denmark Highlights 2026). A political deal of 12 November 2026 would cut the tax rate to 19% by 2029; it is not law (EY). The median key trial cost US$41,117 a person in 2015 to 2016 (JAMA Internal Medicine, through AJMC). Madrigal spent US$265.7M on selling and overhead in Q3 2026 to sell US$431.3M of its liver drug (company release).

# Inputs for the revision of 25 December 2026, written down before the rerun

Every changed input and rule is listed here with its reason. They are changed together and run once. The case odds come out of rule 1, so nobody picks them.

| # | Input or rule | Before | After (bear / base / bull) | Why |
|---|---|---|---|---|
| 1 | Case odds | 35 / 45 / 20, by judgment | A rule. Sort the inputs that differ by case into seven groups. Tie inputs only where one causes the other. In each group the low, middle and high values get 25% / 50% / 25%, because I set each low and high as my one-in-four mark around a base that already holds this year's bad news. Draw the groups apart (3 to the power 7 = 2,187 mixes). A mix counts for the case whose value is nearest. Odds are rounded to a whole percent | Shows how often such steps come together. Bear, base and bull follow the same rule |
| 2 | Groups | `cls` and `mon` sat with market demand | Petrelintide trial (approval, launch, share, class appeal, months on drug, Roche's payments, trial cost). Number of patients. Price. Combination. Survodutide. Rare drugs. Board (research, cuts, waste, bid) | A clean, strong trial result is what makes people choose a gentle drug and stay on it. It does not set prices or the number of patients. Same view as the reviewer |
| 3 | Phase 3 cost by year, share of the total | 10 / 30 / 28 / 16 / 11 / 5% | 8 / 32 / 36 / 16 / 8 / 0% | The annual report (note 2.4) says trial contracts are booked 5% to 20% at start-up, 75% to 90% over patient treatment and 5% at the end. I spread treatment by patient time: 7,000 people join over about a year from 30 September 2026, 4,500 finish by December 2028, 2,500 by July 2030 |
| 4 | Other petrelintide development, DKK m, 2027 / 2028 / 2029 / 2030 / 2031 | base 250 / 250 / 200 / 150 / 100 | bear 650 / 700 / 380 / 250 / 150. base and bull 500 / 500 / 300 / 200 / 130 | Named work adds up to about 3.15B for 2027. The guide for 2026, less nine months, puts the fourth quarter near 0.86B, or 3.4B a year. I take the middle of the two, about 3.3B, and put the difference here because the company does not name it. Bear is set near 3.8B, which is what the consensus implies |
| 5 | Own research, DKK m, 2027 / 2028 / 2029 / 2030 | base 1,250 / 1,350 / 1,400 / 1,450 | bear 1,450 / 1,550 / 1,600 / 1,650. base and bull 1,350 / 1,450 / 1,500 / 1,520 | The CFO named ZP9830 and more research among the building blocks of 2027 costs. 605 staff against 481 a year ago |
| 6 | Launch and combination: go or stop | A switch: launch if worth more than the trials still to pay | A chance. What the drug turns out to be worth lies evenly between zero and twice my estimate. The partners go if it beats the cost still to pay. Chance = 1 less cost / (2 x worth), never below zero. If they go, it is worth the average of the outcomes in which they go | Over 60% of published drug sales forecasts missed the real peak by more than 40% (Cha and others, Nature Reviews Drug Discovery 2013, read through a quotation). An even spread from zero to twice the estimate misses by more than 40% exactly 60% of the time |
| 7 | Will Roche pay the US$575M? | Fixed chance: 10 / 35 / 75% before the result, 50 / 85 / 95% after a good one | 5 / 20 / 50% before, 50 / 85 / 95% after. Each is then multiplied by the chance that the drug is worth more to Roche than the milestone and its half of that trial, by rule 6. Before the result, Roche counts the drug at the chance of approval | The medical chief said in December 2025 that Phase 3b follows the filing of Phase 3a, which means 2029. The finance chief said 2027 on the same day. No call in 2026 gives a date. A payer looks at worth |
| 8 | Roche's own margin on sales outside the US and Europe, before the royalty | none | 50 / 60 / 70% | Needed for rule 7. Roche makes and sells it. The reviewer uses the same range |
| 9 | Rate for near-certain money to the end of 2028 (trials under way, research, overhead, licences, the Roche settlement and the anniversary payment) | 11% | 2.1%, what the cash earns | These flows do not depend on a trial result. Later costs stay at 11%, because the company can still cut them |
| 10 | What a bidder pays | Cash plus US$1.0B / 1.8B / 3.0B | The case's own value plus half of what a buyer saves (overhead, the loss on own research, wasted cash). Odds stay 4 / 8 / 12% | A buyer pays for worth in that case. It can drop the overhead at once |
| 11 | Own research kept after a failure | 25 / 45 / 35% | 45 / 45 / 35%, but never more than the cash can pay to 2036 with DKK 800M left | The special bear cut of 25% goes. The same rule now holds in all cases and all tests |
| 12 | Survodutide: chance of approval for liver disease | 40 / 60 / 75% | 40 / 56 / 70% | Base goes to the industry record of 55.7%. One broker cut its odds for the drug from 60% to 40% this year, so I see no reason to sit above the record |
| 13 | Sell trigger on yearly costs | 3.8B | 4.0B | 3.8B is what the consensus already implies |

**Looked at and left alone.** Approval odds of 50 / 65 / 80% (the reviewer calls them fair, if anything low). Share on a gentle drug (no source exists). Price path. Size of the market. The big idea at 1.5%, unless the bull after success comes within 10% of it.

**Events, set before the run.** Novo's cagrilintide result, May 2027: 70% that it is close to the 11.8% of its last large trial (petrelintide's share of the class rises 15%), 30% that it is clearly better (share falls 35%). The two average to no change, as they must. Cost guidance on 25 February 2027: costs of 2027 and 2028 DKK 0.3B lower, or 0.4B higher, than mine. Combination Phase 2 in March 2028: good or bad. Main result in late 2028: approval certain, or failure certain.

## After the run of 25 December 2026

- **Case odds from rule 1:** 10.9 / 86.6 / 2.6% before rounding, 11 / 86 / 3% in the model. The rule was applied as written.
- **What the rule hides:** the plain average of the 2,187 mixes is DKK 214. The three cases at the rounded odds give 177, because the base value (171) sits low among the many mixes it stands for (111 to 493). Rounding adds DKK 2.6.
- **Two faults in the build were fixed after a first look at values** (at the old odds, before the rule for odds was run). The cap on research by cash now holds after an approval too: base 163.1 to 167.3. The forecast error in rule 7 now applies to Roche's gross worth, as rule 6 says, not to its worth after costs: base 167.3 to 171.0.
- **No input was changed after the odds or the signal were known.**
- **Every rerun in the Tests tab passes every check,** including own research 20% dearer and half the leftover cash wasted, which failed before.
