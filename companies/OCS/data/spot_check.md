# OCS spot check, 2026-12-25

Key inputs read back from the finished workbook and compared with the source document. I opened each source again for this check. Money is in millions. The accounts are in Swiss francs (CHF). The workbook is in US dollars at one rate, 1.1563412 (European Central Bank, 24 December 2026), so each franc figure is shown both ways. "Q3 accounts" is the unaudited report for 30 September 2026: https://www.sec.gov/Archives/edgar/data/1953530/000119312526445380/ocs-ex99_1.htm

## Inputs settled before the last run, 25 December 2026

The second review (`data/skeptic_raw_2.md`) raised eight points. I checked each at source and wrote these values and reasons down before I ran anything. They go in together, in one run.

| Input | Before | Now (bear / base / bull) | Why, and where I read it |
|---|---|---|---|
| The big idea | 2.6% odds, $2,000M of sales | Left out | It is the bull case with wider use working, not a larger idea. The bull already counts that at 30%, so the odds overlapped. The only larger claim I found is the chief executive's: MS attacks at the same price would be a "multi-billion dollar product". That has no patient data, and three insurers refuse to pay for Acthar, the drug sold at such a price for MS attacks. No sourced idea is clearly larger |
| Net price, US$ thousand | 60 / 120 / 200 | 60 / 80 / 100 | Bear: Medicare paid $73,093 for a filled Acthar prescription in 2024, before rebates. Rare-disease drugs keep about 80% of their list price (middle of 16 drugs, 2022). That gives 58. Base: the chief executive's $100,000 "price tag" less the same 20%. Bull: the whole $100,000 kept after discounts. The insurers' 2026 policies say a high price needs proof against steroids, so I go no higher. "Tepezza kept 58%" was a forecast on approval day, so it is out |
| Royalty from abroad, US$ M | 3 / 13 / 56 | 3 / 9 / 28 | The same sum at the new price: 18,000 cases, 4% / 9% / 23% treated, a third of the US price, a 20% royalty |
| Case odds | 35% / 45% / 20% | 55% / 30% / 15% | One rule for all three. Among eight real launches, three sold less than about $167M in their latest year, three sold $167M to $617M, and two more. Those limits lie midway (as a ratio) between my cases' 2036 sales of $76M, $366M and $1,043M. So the approved worlds should split 3 : 3 : 2. I divide by each case's chance of approval, which gives 56% / 30% / 14%, and round to 5. A wider count agrees: 23% of 265 US launches had expected peak sales above $1 billion |
| Staff awards, % of shares a year | 2%, then 1% from 2031 | 3%, then 1.5% from 2031 | Before sales: stock pay over the public float at six drug developers worth $0.3B to $1.2B, 16 yearly figures. Middle 1.9%, average 2.6%. Oculis itself plans $20M for 2027, which is 3.4% of today's value. I take 3%. Once selling: 17 yearly figures at four companies, middle 1.4%. The base launch is in mid-2030, so the lower rate starts in 2031 |
| One win is enough, if PIONEER-2 fails | 10% / 20% / 30% | 5% / 10% / 15% | Halved. Not zero: the FDA approved Syfovre in 2023 although one of its two final trials missed. Of 210 approvals in 2018 to 2021, 21 had a missed main measure, and for 13 the FDA pointed to another trial that won. I found no count of how many such filings were refused, so I cannot support more |
| Result date | 31 December 2027 | 15 May 2028 | The company says "around year-end 2027" and promises the last patient by the end of 2027, with the measure at month 3. So the window runs to the end of March 2028, and its middle is mid-February. Usual slip: two thirds of 1,787 company final trials ended within a month of plan, and the rest ran later. An older survey of mid and final-stage trials is worse: 47% filled on time. Oculis's own dates have slipped by none to half a year. I add three months |
| Cost of that delay | none | $15M | Four and a half months at my earlier $20M for half a year |
| Small trial, times the odds | 2.0 / 5.8 / 16.7 | 1.3 / 3.7 / 10.3 | The formula I used gives the most a p-value can say. I used that ceiling as the estimate. The standard default test (Rouder and others, 2009) gives an estimate instead: 1.3 for p=0.069 and 10.3 for p=0.004. Base is midway as a ratio |

**What follows from these, by the odds chain alone.** PIONEER-1 wins 23% / 41% / 58%. Approval 15% / 28% / 40%. Weighted: 34% and 22%.

**One side effect I accept.** The case odds were set by launch size, but each case also carries its own trial odds. More weight on bear therefore lowers the average chance of approval, from 26% at the old weights to 22%. Published: 16.6% for eye drugs from mid-stage trials, 46.7% from final trials.

**Kept.** Uptake stays at 40% / 55% / 65%. The second review said it should fall if price rises. Price now falls. Sales of wider use, deal prices, costs and the discount rate stay too.

Sources: Medicare spending, https://data.cms.gov/data-api/v1/dataset/7e0b4365-fd63-4a29-8f5e-e0ac9f66a81b/data (836 people, 4,926 prescriptions, $360.1M). UnitedHealthcare policy of 1 July 2026, Cigna IP0178 of 1 June 2026, Premera 5.01.561 of 1 July 2026: I read all three. Discounts on rare-disease drugs, https://www.ajmc.com/view/us-spending-on-high-revenue-rare-disease-drugs-in-2022 . Tepezza's forecast, https://www.ajmc.com/view/fda-approves-biologic-teprotumumab-first-drug-for-thyroid-eye-disease . The $100,000, https://stockanalysis.com/stocks/ocs/transcripts/793618-r-d-day/ . Launch sizes, https://www.zs.com/insights/launch-sizes-and-blockbuster-potential . Missed trials and approvals, https://www.raps.org/resource/study-10-of-fda-approved-drugs-since-2018-had-pivo.html . Syfovre, the FDA's own review: "Study APL2-303 failed to meet its primary endpoint for both groups", https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/217171Orig1s000SumR.pdf. Trial slips, https://www.appliedclinicaltrialsonline.com/view/are-phase-iii-clinical-trials-really-consistently-behind-schedule and https://www.appliedclinicaltrialsonline.com/view/enrollment-performance-weighing-facts . Stock pay and float, data.sec.gov company facts. The default test, doi 10.3758/PBR.16.2.225; I worked the numbers out myself from the p-values and group sizes.

## Read back against the sources

| Input | In the model (US$) | Same, in CHF | In the source | Source |
|---|---|---|---|---|
| Share price, 24 Dec 2026 | 8.34 | | 8.34 | shared/data/raw/px_OCS.json |
| Cash and deposits, 30 Sep 2026 | 243.168 | 210.291 | 66,292 + 143,999 = 210,291 thousand | Q3 accounts, balance sheet |
| Total assets, 30 Sep 2026 | 268.639 | 232.318 | 232,318 thousand | same |
| Payables and accrued costs, 30 Sep 2026 | 17.552 | 15.179 | 1,445 + 13,734 = 15,179 thousand | same |
| Total equity, 30 Sep 2026 | 241.389 | 208.752 | 208,752 thousand | Q3 release |
| Research and development, Q3 2026 | 17.408 | 15.054 | 15,054 thousand | Q3 accounts, income statement |
| General and administrative, Q3 2026 | 9.934 | 8.591 | 8,591 thousand | same |
| Operating loss, Q3 2026 | -27.334 | -23.638 | (23,638) thousand | same |
| Net loss, Q3 2026 | -21.087 | -18.236 | (18,236) thousand | same |
| Cash used in operations, nine months 2026 | -63.056 | -54.531 | (54,531) thousand | same |
| Shares outstanding, 30 Sep 2026 (m) | 61.919609 | | 68,123,712 issued less 6,204,103 held by the company = 61,919,609 | same |
| Shares sold to TCGX, 7 Dec 2026 (m) | 5.405405 at 9.25 | | "5,405,405 ordinary shares ... $9.25 per share, for total gross proceeds of $50 million" | company release, mfn.se |
| Research by drug, Q3 2026: privosegtor, licaminlimab, OCS-01 | | 6.491, 4.533, 3.609 | 6,491; 4,533; 3,609 thousand | https://www.sec.gov/Archives/edgar/data/1953530/000119312526445380/ocs-ex99_2.htm |
| ACUITY, average letters at month 3 | p=0.004 | | "18.15, P=0.004" | December slides, https://www.sec.gov/Archives/edgar/data/1953530/000119312526491010/ocs-ex99_1.htm |
| ACUITY, 15 letters or more | p=0.069 | | "P=0.0691" | same |
| PIONEER-1 size | 210, two to one | | About 210: 140 and 70. The main measure is the share gaining 15 pale-chart letters at month 3 | same, and https://clinicaltrials.gov/study/NCT07623668 |
| US optic neuritis rate | 3.9 per 100,000, so 13,300 cases | | "incidence of 3.9 per 100,000" | https://pubmed.ncbi.nlm.nih.gov/32707199/ |
| Share given a steroid drip | 18.2% | | "(18.2%) patients received intravenous steroids" | https://pubmed.ncbi.nlm.nih.gov/31140885/ |
| Retraction, dry eye gene paper | Stated in the memo | | Marked "RETRACTED ARTICLE". Notice: Cornea 2024 Oct 1;43(10):e43, "Retraction of Cornea. 2024 Oct 1;43(10):e36-e42" | https://pubmed.ncbi.nlm.nih.gov/38416549/ and https://pubmed.ncbi.nlm.nih.gov/39225356/ |

| Acthar dose and vial | 2.8 to 6.3 vials a course | | "80-120 units for 2-3 weeks"; "5 mL multi-dose vial containing 80 USP units per mL" | https://www.accessdata.fda.gov/drugsatfda_docs/label/2021/008372s071lbl.pdf |
| Stock pay 2024 and 2025 | 11.31 and 18.55 | 9.782 and 16.044 | 9,782 and 16,044 thousand | US filing data, https://data.sec.gov/api/xbrl/companyfacts/CIK0001953530.json |
| Average shares 2024 and 2025 (m) | 40.4 and 52.2 | | 40,406,551 and 52,243,100 | same |

All match.

## After the last run

No input changed after the run. The workbook gives back the values planned above: 2036 sales of $76M, $366M and $1,043M, chances of approval of 15%, 28% and 40%, and case odds by the launch record of 56%, 30% and 14%. The default test in the script gives 1.30 and 10.26. The Checks tab of the workbook tests the case odds and the default test.

## What this check corrected

- **The $3.5B market.** The first version of the notes said Oculis sizes US optic neuritis at $3.5B. I could not find that figure in the slides or the call. The slides give over $7B for optic neuritis and NAION together and over $4B for NAION, so about $3B. I corrected facts.csv, research.md, the workbook and the memo. No model input used it.
- **The price example.** The slides show $100,000 to $400,000 a treatment, not only $100,000. My cases now use $60,000, $80,000 and $100,000 after discounts.
- **The trial date.** The registry has the last measurement in December 2027. The slides promise only the last patient in before the end of 2027. The model now uses 15 May 2028. Half a year later than that gives $3.05 instead of $3.43.

## Second calculation

`independent_check.py` uses the price file for the price and the date. It works out the value in plain Python from `inputs.py`, without the workbook. It gives the same value in all three cases to within $0.0005. The workbook tests this on its Checks tab. `strict_check.py` does the stricter test and first reproduces the normal result.

## Not checked a second time

The web tool cut off the long annual report and the notes to the Q3 accounts. So the option, award and warrant counts, the patent years, the tax losses, the loan dates and the Novartis payments come from the research notes. They were not read again here. The reasons for the retraction are not in any source I could open.
