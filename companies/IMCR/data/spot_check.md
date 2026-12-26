# IMCR spot check, 2026-12-25

Key inputs in the finished workbook against the source document. Money in US$ millions.

| Input | In the model | In the source | Source | Read again today? |
|---|---|---|---|---|
| Cash and securities, 30 September 2026 | 901.298 | 512.245 + 389.053 = 901.298 | https://www.sec.gov/Archives/edgar/data/1671927/000167192726000035/R2.htm | Yes |
| Notes, book value | 394.75 | 394.750 | same | Yes |
| Receivables; inventory | 88.032; 7.467 | 88.032; 7.467 | same | Yes |
| Payables, with rebates | 268.879 (92.253 + 176.626) | 21.385 + 205.894 + 41.600 = 268.879 | same | Yes |
| Rebates owed inside that | 176.626 | 176.6 | Note in the same report, facts.csv | No, from the dossier. The release does not give the total |
| Rebates to be paid in Q4 2026 | 109.8 net, after new ones | "approximately $120 million" | https://www.immunocore.com/investors/news/press-releases/detail/138/immunocore-reports-third-quarter-financial-results-and-provides-a-business-update | Yes |
| Kimmtrak, Q3 2026: total; US; Europe; other | 102.2; 62.2; 34.9; 5.1 | same four figures | same | Yes |
| Research and selling cost, Q3 2026 | 74.7 and 40.5 | 74.7 and 40.5 | same | Yes |
| TEBE-AM date | second quarter of 2027 | "expected in the second quarter of 2027" | same | Yes |
| TEBE-AM size and goal | 540 people, longer life | 540, overall survival. The registry says March 2028, last updated February 2026 | https://clinicaltrials.gov/study/NCT05549297 | Yes |
| Shares, 31 October 2026 | 51.681376m | 51,681,376 | https://www.sec.gov/Archives/edgar/data/1671927/000167192726000035/R1.htm | Yes |
| Options | 10.713m at $30.99 | 10,713,054 at $30.99 | Note in the same report | No, from the dossier |
| Notes: size, coupon, price, date | 402.5; 2.5%; $94.70; 1 February 2030 | same. Callable from 5 February 2027 above 130% of $94.70 | https://www.immunocore.com/investors/news/press-releases/detail/81/immunocore-prices-upsized-convertible-senior-notes-offering | Yes. The release gives 350.0 plus an option for 52.5 |
| Tax losses, September 2026 | 887.3 | UK 773.7 + US 113.6 = 887.3. The older table, December 2025, has 599.1 | https://www.sec.gov/Archives/edgar/data/1671927/000167192726000035/imcr-20260930.htm | Yes |
| Chargebacks, nine months of 2026 | not a volume | a dollar table: rebates 77.9, chargebacks 33.0, returns 1.6 | same | Yes |
| Kimmtrak in Medicare Part B | 36% of US sales | $87.1M in 2024, $95.3M in 2025, $50.1M in the first half of 2026 (4,017, 4,190 and 2,091 claims) | data.cms.gov, Medicare Part B spending by drug, yearly and quarterly files | Yes |
| TEBE-AM control group | 10.5 months in the simulation | 10 to 11 months, by management | https://stockanalysis.com/stocks/imcr/transcripts/744412-12th-annual-cantor-fitzgerald-global-healthcare-conference/ and the UBS call of 17 November | Yes |
| Medicare price model | bites from approval to March 2032 | mandatory, about 25% of patients, January 2027 to March 2032, orphan-only drugs left out | https://www.cms.gov/newsroom/press-releases/cms-finalizes-new-mandatory-drug-payment-model-deliver-lower-drug-prices-beneficiaries-original | Yes. The $100M spending floor is from a law firm note (Skadden) |
| Pills after Kimmtrak | 36% switch | 5 of 14 responded. Untreated: 27.1 months, range 8.94 to not reached, 13 people | https://finviz.com/news/403760/ | Yes |
| IDEAYA's pills | FDA date 30 May 2027. 6.9 against 3.1 months | same. The release says "metastatic uveal melanoma" and names no tissue type. It does not say that the filing asks for all patients. The trial took only people without Kimmtrak's tissue type. See the last section | https://www.onclive.com/view/fda-accepts-nda-grants-priority-review-to-darovasertib-plus-crizotinib-in-metastatic-uveal | Yes |
| Kimmtrak's proof | 16% against 8% alive at five years. 21.6 against 16.9 months | same. Ratio 0.67 | https://www.immunocore.com/investors/news/press-releases/detail/129/kimmtrak-doubles-the-likelihood-of-being-alive-at-five-years-for-first-line-hla-a02-01-patients-with-metastatic-uveal-melanoma | Yes |
| Share price, 24 December 2026 | $29.08 | 29.08 | shared/data/raw/px_IMCR.json | Yes |

The dossier says the pills' main trial left out Kimmtrak's patients. That is right. I had added that the filing asks for all patients. The source does not say that. Corrected in the last section, where the share lost is set again.

## Inputs settled after the review, before the rerun (26 December 2026)

Written down first. Then the model was changed once and run once.

| Input | Draft | Now | Why, and where it comes from |
|---|---|---|---|
| Pills: patients lost in the end if approved, bear / base / bull | 30% / 13% / 4% | 39% / 21% / 8% | One rule. Loss = 1 less (1 less first treatment lost) x (1 less later months lost x label). **Later months:** Kimmtrak holds the cancer for 3.4 months (middle), about 5 on average, but people stay on it for 14. So 65% of the months come after growth. 36% (5 of 14) responded to the pills after Kimmtrak, and I let those switch: 23% of months. **Label (wrong, corrected in the last section):** I wrote that the filing asks for everyone. Three in four that the label does, and one third of the use if it does not: 83%. **Bear:** label for all, and first treatment falls by the middle of the five fallers, 21%: 39%. **Bull:** narrow label, first treatment keeps all, as with the drugs that grew: 8%. **Base:** the middle of two routes. The build-up, with one in ten first treatments lost, gives 26%. The record of eight, growers counted as zero, gives 16%. Middle 21% |
| Months on Kimmtrak, bear | 14 falling to 13 | 14 | The fall was put there for the pills. It is now in the line above, and would count twice |
| US share of eye patients | up to 80% / 84% | back to 78% / 82% | Chargebacks are dollars (10-Q: $33.0M against $30.2M). List price was about 5% higher, so volume rose about 4%, and about 1% in Q3. Medicare's own file agrees: 2,091 doses in the first half of 2026 against 4,190 in all of 2025 |
| US net price growth, bear / base / bull | 0% / 1.5% / 3% | 0% / 2.5% / 3.5% | If volume rose 4% and sales 8.8%, net price rose about 4.5%. Medicare's cost per dose: up 5% in 2024, 5% in 2025, 5% in early 2026. But the law makes the company pay back rises above inflation to Medicare, Medicaid and many hospitals. So base is inflation. Bull is halfway from there to 4.5% |
| DUET-UVEAL | not in | $83M in 2027 to 2034, times 80% | 378 people, as in Kimmtrak's own main trial. $0.22M each: the company spent $118M outside on Kimmtrak trials from 2023 to September 2026, mostly on TEBE-AM with 540 people. Its sales if it works: 20% chance, first sales 2033, $30M / 90M / 150M at the peak |
| Ovarian trial | not in | $44M in 2027 to 2032, times 75% after a win and 50% after a failure | 200 people at the same cost. The size is my guess. The company gives none |
| Research after a failure, base | 26% lower in two years, 47% in four | about 10% and 23% | 13 companies: middle 18% and average 21% lower after two years. Eight of them have four years: middle 13%, average 23%, from the bankrupt one (100%) to one that grew by 45%. New programs added from 2029. In exchange base keeps all early drugs after a failure, not 80% |
| Research staff after a win | full rise | half of the gap to a failure | No product comes from the rest. Same rule as for the trials I took out in the draft |
| Tax losses | $599M | $887.3M | 10-Q, 30 September 2026: UK 773.7, US 113.6. Read at the source |
| Chance TEBE-AM wins | 47% | 43% | Route one, the list of trials: 47%. Route two, my own simulation: 40%. The two do not support 47%, so I take the middle |
| Approval after a survival win | 92% | 95% | FDA report: first refusals of filings for new uses fell from about 30% (2008) to 7% (2024). Some of the refused come back. All drug types, not only cancer |
| Approval of PRISM's drug | 92% | 92% | A new drug, so the old rate stays |
| Medicare price model (GLOBE) after a win | not in | 5% of US sales, from approval to March 2032 | CMS page: a quarter of Medicare patients, January 2027 to March 2032, only drugs with nothing but rare-disease uses are left out. Medicare pays for about 36% of US sales. My guess of the cut is 55%, from a price in Europe a third of the US net price. 36% x 25% x 55% = 5% |
| Lowest value a board accepts | none | sell the company at the end of 2027 for 0.53 times sales, less 5% costs, plus cash, less the notes | The bottom third of ten setbacks: 0.1, 0.5 and 1.0 times sales |
| If a win is worth less than a failure | same value as a failure | the failure value plus a licence: 22% of US skin sales | Ipsen pays Exelixis 22% to 26% for cabozantinib outside the US. The board then has no launch cost and no price cut in Europe |
| Case odds, bear / base / bull | 30% / 50% / 20% | 31% / 53% / 16% | Cleaned by rule before any run. Second uses, without very large owners (Libtayo, Welireg out): 2 of 7 took off. Rivals, without drugs whose label grew (Jakafi, Blincyto out), with two found by the same rule (Juxtapid, Korlym): 5 fell, 3 grew. If very large owners go from this list too, 1 fell and 3 grew. That choice swings the odds from 11% to 21% for bull and from 45% to 18% for bear, so I take the middle of both |
| ADC Therapeutics | not on the list | 1.0 times sales | After its July 2023 setback. The figure depends on how its royalty debt is counted: from below zero to 2.6 |

## One input changed again after the rerun (26 December 2026)

Written down before the second run. While checking the text I found that my reason for the sales multiples was no longer true. The rule was set in the draft: ten times the profit margin of 2031 after a win, and after a failure halfway between 1.8 (the middle of slow one-drug peers) and 7.5 times the margin. The draft had base margins of 30% and 36%. With the trials, slower cuts and lost patients now in, they are 24.8% and 18.1% (after stock pay). The rule is the same. Only the margins are new.

| Input | First run after the review | Now | Sum |
|---|---|---|---|
| Base, business value / sales at the end of 2031, after a win | 3.0 | 2.5 | 10 x 24.8% = 2.48 |
| The same, after a failure | 2.3 | 1.6 | 7.5 x 18.1% = 1.36. Halfway to 1.8 is 1.58 |
| Bull and bear | 4.5 and 3.3, 1.3 and 1.1 | same | Bull still earns 54% and 59%, so 4.5 is about 8 times, as before. Bear is set by like companies, not by its margin |

The other half of the later value, the cash earned to 2045, already counts the years when margins recover.

**The big idea: odds from 1% to 0%.** With the new multiples the top of my range is $29.10 with the idea and $28.50 without it. The price is $29.08. So a 1% guess would decide the word by two cents. The house rule does not allow that, and the odds have no source: the one in thirty is my own judgment. So the idea is shown but not counted, as in the AIRO and ALLO files.

## Inputs settled after the second review, before the one rerun (26 December 2026)

Written down first. All go in together, the model runs once, and the result stays whatever the word.

| Input | First review | Now | Rule and source |
|---|---|---|---|
| Case odds, bear / base / bull | 31 / 53 / 16 | 26 / 55 / 19 | One owner rule on both lists. Very large owners out of both: second uses 2 of 7, rivals 3 of 4 grew, so 18 / 61 / 21. In both: 4 of 9 and 3 of 8, so 35 / 48 / 17. No source says which is right, so I take the average |
| Pills: odds of a label for Kimmtrak's tissue type | 75% | 45% | In May 2026 IDEAYA's chief executive called that label "potential upside", not the base case. But the company will add data on about 100 such people to its filing. So a bit under half. https://finance.yahoo.com/sectors/healthcare/articles/ideaya-biosciences-spotlights-darovasertib-win-230346624.html (26 May 2026) |
| Pills: use if the label leaves them out | one third | 60% | Same article: the main plan is treatment guidelines and drug lists. US payers follow those for cancer. My judgment |
| Pills: record of rivals | mixed windows, one quarter to six years | one window for all | Last full year before the rival's approval, to the second full year after it. This is the longest window with a source for every drug. Table below. Average fall 21%, middle of the five fallers 23% |
| Pills: patients lost if approved, bear / base / bull | 39 / 21 / 8 | 41 / 23 / 14 | The rule itself is unchanged. Build-up 24%, record 21%, middle 23%. Bear: 1 less 0.766 x 0.768. Bull: 60% of 23% |
| Sales multiple after a failure, bear / base / bull | 1.1 / 1.6 / 3.3 | 1.0 / 2.0 / 3.3 | One rule for all three. Halfway between ten companies three months after a setback and the five slow one-drug companies of today: the lower quarter, the middle and the upper quarter of each. (0.72+1.24)/2, (2.14+1.78)/2, (4.85+1.83)/2. Check: my own cash flows after 2031 are worth 0.8, 3.2 and 5.4 times sales on the old inputs (0.8, 3.5 and 5.4 after the rerun). The old rule priced one low year of profit for good |
| Sales multiple after a win | 1.3 / 2.5 / 4.5 | same | The winners' list has a middle of 11.4 times and is mostly larger markets. The rule of ten times the profit margin stays |
| Lowest value a board accepts | 0.53 | 0.47 | The same rule, average of the three lowest, on the sourced list: 0.19, 0.53, 0.70 |
| New programs after a failure, base | $188M of cost, no product | $188M of cost and two programs | The four early programs cost about $100M each to 2036, so $188M buys two. Odds 7%, the average of the four. $800M at the peak, the middle of the four. First sales in 2038, the same gap of about nine years. The company keeps 35%, as for the others |
| Chance TEBE-AM wins | 43% | 45% | Route one: catumaxomab joins the class list as not proven, 3 of 4. The step of 7.5 points goes, because the 47.7% start already holds drugs that had no control group. That gives 49%. Route two stays at 40%. Middle 44.5%, rounded to 45%. Without the new row it would be 47%, with the step 41% |
| PRISM: share of 10,000 patients, bear / base / bull | 6 / 12 / 22 | 7.5 / 15 / 22 | Opdualag took 30% in the US by its third year in the same setting. Base is half of that, because Europe is slower and PRISM's drug is weekly. Bear is a quarter, bull three quarters |
| Fade after 2035, base | 93%, 82%, then 86% a year | same | Checked, kept. 12 of 118 US biologics losing protection had a copy in development. Naglazyme, a rare-disease biologic first sold in 2005, still sold $485M in 2025 against $480M in 2024. That is one case, not a record. The reviewer's faster fade has no source. It goes in the tables as a test. https://www.biomarin.com/news/press-releases/biomarin-reports-fourth-quarter-and-full-year-2025-financial-and-operating-results/ (23 February 2026) |
| Big idea | 0% | 0% | Same |

### The rivals, each with a source

| Drug, rival and approval | Before | After | Change | Source and date |
|---|---|---|---|---|
| Spinraza. Evrysdi, August 2020 | $2,097.0M, 2019 | $1,793.5M, 2022 | -14% | https://www.sec.gov/Archives/edgar/data/875045/000087504520000002/q42019pressrelease.htm (30 January 2020). 2022: Biogen's annual report, read through the FMP feed |
| Nexavar. Lenvima in liver cancer, August 2018 | EUR 834M, 2017 | EUR 639M, 2020 | -23% | https://ddd.uab.cat/pub/infanu/22078/iaBAYERa2018ieng.pdf and https://ddd.uab.cat/pub/infanu/22078/iaBAYERa2020ieng.pdf (annual reports for 2018 and 2020) |
| Cinryze. Takhzyro, August 2018 | $699M, 2017 | JPY 21.9bn at 106, about $207M, year to March 2021 | -70% | https://assets-dam.takeda.com/image/upload/v1687364168/Global/Investor/Legacy-Shire/2017/FY2017_Q4_Press_Release.pdf (February 2018) and https://www.fse.or.jp/files/lis_tkj/21051145022.pdf (11 May 2021). The same company owned both drugs |
| Zelboraf. Tafinlar, May 2013 | CHF 234M, 2012 | CHF 214M, 2015 | -9% | https://www.pharmatimes.com/news/roche_puts_its_faith_in_cancer_drugs_to_fuel_growth_1004348 (January 2013) and https://assets.cwp.roche.com/imported/en/med-cor-2016-01-28-e.pdf (28 January 2016) |
| Juxtapid. Repatha, August 2015 | $158.4M, 2014 | $72.1M, 2017 | -54% | https://rss.globenewswire.com/news-release/2016/02/25/814398/16258/en/Aegerion-Pharmaceuticals-Announces-Fourth-Quarter-and-Full-Year-2015-Financial-Results.html (25 February 2016) and https://www.sec.gov/Archives/edgar/data/827809/000082780919000002/a12312018earningsreleaseex.htm (14 March 2019) |
| Unituxin. Danyelza, November 2020 | $113.7M, 2019 | $182.9M, 2022 | +61% | https://ir.unither.com/press-releases/2020/02-26-2020 (26 February 2020). 2022: United Therapeutics' annual report, read through the FMP feed |
| Firdapse. Ruzurgi, May 2019 | $102.3M, 2019, its first full year | $140.8M, 2021 | +38% | https://www.sec.gov/Archives/edgar/data/1369568/000119312522077228/d159262d10k.htm (16 March 2022). Ruzurgi: https://strongly.mda.org/fda-approves-jacobus-pharmaceuticals-ruzurgi-for-treatment-of-children-with-lambert-eaton-myasthenic-syndrome/ |
| Korlym. Isturisa, March 2020 | $306.5M, 2019 | $401.9M, 2022 | +31% | https://data.sec.gov/api/xbrl/companyfacts/CIK0001088856.json (filed 24 February 2020 and 28 February 2023). Isturisa: https://endocrinenews.endocrine.org/fda-approves-new-drug-to-treat-cushings-disease/ |

All eight stay. Weak spot: Firdapse had been on sale for only four months when its rival came, and that rival was for children and left the market in February 2022. Without Firdapse the case odds would be 32 / 52 / 16. That test is in the tables.

### The 17 multiples

Business value = shares x price, less cash and securities, plus notes, loans and royalty loans, all from the last report filed before the date. Sales are all revenue of the last four quarters in it. Prices from the FMP daily feed. Every row, with the news link, the filing link and both dates, is on the Boards tab, and the workbook does the sum. All 17 could be sourced. Two notes: the feed shows Deciphera at one hundredth of its price; its month-end price of $7.71 on https://www.digrin.com/stocks/detail/DCPH/price fits that. ADC Therapeutics now counts its royalty loan as debt, like the others.

### What came out of the one rerun

Weighted value 27.00, start buying 22.90 to 30.54, Start buying. Stricter test 24.45, 20.48 to 27.31, Watch. No input was changed after it. Faults found later are listed with their size in `review.md`.
