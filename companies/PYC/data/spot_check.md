# PYC spot check, 25 December 2026

Key inputs read back from the finished workbook and compared with the source document. I opened each source again for this check. Company notices are the ASX files in `data/raw/`. A$ millions unless stated.

| Input | In the model | In the source | Source |
|---|---|---|---|
| Share price, 24 Dec 2026 | 1.525 | 1.525 | shared/data/raw/px_PYC.json |
| Cash and treasury investments, 30 Sep 2026 | 655 | "$655 million" | Quarterly report, notice 03158905 |
| Research payments, September quarter | 21.370 | (21,370) thousand | same, item 1.2(a) |
| Interest received, September quarter | 8.054 | 8,054 thousand | same, item 1.4 |
| Cash, deposits, notes and bonds, 30 Jun 2026 | 668.764 | 668,764,456 | 2026 annual report, notice 03132719, risk note |
| Total assets, 30 Jun 2026 | 708.517 | 708,517,189 | same, balance sheet |
| Total equity, 30 Jun 2026 | 693.339 | 693,338,537 | same |
| Research cost, FY26 and FY25 | 73.982 and 70.052 | 73,982,263 and 70,051,892 | same, expense note |
| Net loss, FY26 and FY25 | 43.768 and 51.013 | 43,767,697 and 51,013,174 | same, income statement |
| Cash used in operations, FY26 and FY25 | 44.519 and 51.560 | 44,518,893 and 51,560,080 | same, cash flow |
| Tax refund booked, FY26 | 25.994 | 25,994,414 | same, income note |
| Interest income, FY26 | 13.683 | 13,682,983 | same |
| Refund rule | 43.5% under A$20M a year | "annual aggregated revenue of less than $20 million can receive cash amounts equal to 43.5%" | same |
| Share of RP11 drug owned by PYC | 97.1% | 97.1%, Lions Eye Institute 2.9% | same |
| PC1 protein, day 14 | +46%, 11% to 92% | "1.46 (95% CI: 1.11-1.92...)" | Notice 03149278 |
| Kidney trial money in the plan | 350 | "$350m" | Notice 03055621 |
| Eye drug goal | 15 letters at month 36 | "≥15 letter mean difference in favour of VP-001 versus sham", month 36 | Notice 03072376 |
| Patent on PYC-003 | June 2044 | "13 June 2044" | Notice 03112871 |
| Novartis Phase 3 | Start 8 Dec 2026, 966 people, June 2030 | 2026-12-08, 966, 2030-06-28 | https://clinicaltrials.gov/study/NCT07981012 |
| Regulus board forecast | US$51M in 2030 to US$1,472M in 2042 | Same in every year. It goes on: 449, 137 and 42 in 2043 to 2045 | https://www.sec.gov/Archives/edgar/data/1505512/000110465925052756/tm2515290-1_sc14d9.htm |
| Adviser's value of Regulus | US$2.45 to US$5.90 a share | "$2.45 to $5.90 per Share" at 15.5% to 18.5% | same |

All match.

## What this check corrected

- **Regulus's forecast runs to 2045, not 2042.** The three extra years are small. The present value goes from about US$3.6B to US$3.7B, so what Novartis paid is still 22% of it up front, and 43% with the later payment, not 44%. No input changed.
- **Cash at June 2026** is A$668.764M in the accounts. The quarterly report has 668.761. The model starts from the September figure, so nothing changes.

## Revision after the skeptic review, 25 December 2026

I wrote this table before I changed any input or ran the model again. Cases are bear / base / bull. The numbers in brackets in the first column are the objections in `data/skeptic_raw.md`.

| Input | Before | Now | Reason and evidence |
|---|---|---|---|
| (2) US patients it could suit | 42,000 in each case | 42,000 / 54,900 / 67,800 | 140,000 diagnosed x share that moves fast x 80% with a PKD1 change. Bear: 37.5%, from insurance claims with early signs of trouble. Bull: 60.5%, the share in classes 1C to 1E among 590 Mayo Clinic patients. That is a referral clinic, so it is a high end. Base: 49%, halfway. The two abstracts are confirmed at Europe PMC. The 60.5% comes from a search extract, because the full paper is closed to me |
| (2) Europe and Japan | 47,300 in each case | 47,300 / 61,800 / 76,300 | Same change in the fast-moving share |
| (2) Share of them treated by this class | 16% / 25% / 34% | Same | This is the cut for who is treated in practice. As a share of all 112,000 diagnosed PKD1 patients it is 6% / 12% / 21%. In the US about 7,000 to 9,000 of 140,000 take tolvaptan, or 5% to 6%. In Japan 5,426 patients took it in 2020, or 5% to 28% of those not on dialysis. So bear is US practice today, base is twice that for a drug that is easier to live with, and bull is inside the Japanese range |
| (3) When the board can stop | March 2027 in any case where going on is worth less | End of 2027, after the 12-month data, in every case | The patients are already enrolled. Cash is far from out. After bad first data the trial also runs on, because about 20 samples of a noisy protein test cannot settle kidney size |
| (3) Chance the 12-month data are good, after bad first data | 0 | 5% / 8% / 10% | Needed once the trial runs on. Judgment |
| (3) Same, after mixed first data | 20% / 30% / 40% | 14% / 23% / 33% | Lowered so that the chance of passing both tests stays at 16% / 30% / 44%. The base then still gives the published 30% for rare diseases (67.4% x 44.6%) |
| (4) Big idea | A$6.0B of sales, 1.5% odds, beside the cases | A$11.4B of sales, 1.0% odds, taken from the bull's 20% | It must be clearly larger than an approved bull. Half of 112,000 diagnosed PKD1 patients on this class, 70% of them on PYC-003, at US$150,000 with 2% a year for 12 years: US$7.5B. Vertex sells US$12.0B a year for one gene disease with about 94,000 patients in its main markets. Margin 40% (Vertex 38%). Odds: my chance of approval, about 14%, times one in fifteen. Of nine RNA and kidney drugs on sale none passed US$5B; Amvuttra comes nearest. Rule set now: I keep the big idea only if it is worth at least a quarter more today than the bull with approval certain |
| (4) Odds of the cases | 35% / 45% / 20% | 35% / 45% / 19%, plus 1% big idea | The big idea comes out of the bull |
| (5) Up-front licence fee, US$M | 112.5 in each case | 75 / 112.5 / 280 | Roche paid Ionis 75 for a kidney drug, Travere paid Everest 112.5 (June 2026), Ono paid Ionis 280 (March 2025). All in Phase 1 or 2. Biogen paid Stoke 165, for rights outside North America only. Still never more than half of what a buyer would pay |
| (5) Payment at approval, US$M | None | 50 / 130 / 165 | Later payments ran up to 1,030 for five uses (206 for one), 385, 660 and 680. The deals do not say how much depends on approval and how much on sales. I count a quarter: of 206, of the middle (520), and of 660. Counted only at the odds of approval, after tax, and never more than half of what a buyer would pay then |
| (5) Royalty before Phase 2/3 | 9% / 10% / 11% | 8% / 12% / 15% | Travere: high single to double digits. Ono: mid-teens. Biogen: low double digits to high teens |
| (5) After a licence | Company might close | It stays open with a small team | Somebody has to collect the royalty and run the small drugs. The licence fee also counts as revenue, so the refund for that year is lost |
| (7) What a buyer pays, share of the present value of US sales | 17% / 22% / 33% | 12% / 15% / 23% | The 22% and 43% assume that Regulus's forecast had no cut for risk. The filing lists the chance of approval among its assumptions but does not say how it was used. If the forecast was cut, the full sales were larger and Novartis paid a smaller share. The chance of approval then was between 25% (from Phase 2, rare diseases) and 57% (from Phase 3), middle about 40%. Halfway between no cut (1.0) and a full cut (0.4) is 0.7. I multiply all three by 0.7 |
| (8) Share of the class | 20% / 32% / 50% | 15% / 24% / 40% | I read the full paper: 0.23 + 0.46 x share of promotion - 0.009 x quarters late - 0.06 if a third drug comes. PYC can spend US$115M a year. Travere spends US$265M to US$337M. So PYC has 25% to 30% of promotion, comes about 8 quarters late, and Vertex and AbbVie are behind it. That gives 22%, or 28% without a third drug. Real cases: Tegsedi had 20% against Onpattro in 2019 (42 against 166). Wainua had 8% against Alnylam's two drugs in 2025 (212 against 2,487, which also treat the heart). Izervay has about 40% against Syfovre, with a large company behind it. Bear lies between the first two, bull is the best of the three |
| (9) Eye drug RP11 | Runs to 2032 in every case | Stops at June 2027 where its odds-weighted sales are worth less than its cost from then on | The board can do this sum already. FY27 is spent in full, and winding down costs a quarter of the FY28 budget |
| (10) Chance that interest counts as revenue | 50% | 85% | The tax office says that turnover for the research refund follows the rules for small businesses. Its list for small businesses includes interest from business bank accounts. I have both from search extracts only. Not 100%: no ruling deals with a drug company's deposits |
| (1) Weights when the drug works or fails | 35 / 45 / 20 | Each case by its own odds of that result | Otherwise win, failure and weighted value do not tie |

I ran the model once with this table. No input changed after I saw the result.

Unchanged on purpose: cash, spending, prices, launch dates, Phase 2/3 and approval odds, discount rate. I found no new evidence on them.

Sources for this table: [Regnier and Ridley](https://zenodo.org/record/896657), [Mayo classes](https://pmc.ncbi.nlm.nih.gov/articles/PMC4279733), [claims study](https://pubmed.ncbi.nlm.nih.gov/33970726/), [diagnosed count](https://pubmed.ncbi.nlm.nih.gov/31019924/), [Japan](https://www.jstage.jst.go.jp/article/ace/6/2/6_24006/_html/-char/en), [Travere and Everest](https://www.fiercebiotech.com/biotech/travere-bolsters-rare-kidney-disease-platform-103b-biobucks-deal-everest-btk-inhibitor), [Ono and Ionis](https://www.businesswire.com/news/home/20250310343970/en), [Biogen and Stoke](https://investors.biogen.com/news-releases/news-release-details/biogen-and-stoke-therapeutics-enter-collaboration-develop-and), [Roche and Ionis](https://medcitynews.com/2022/07/roche-pays-55m-for-late-stage-drug-for-rare-kidney-disease-with-no-approved-treatment/), [Tegsedi](https://www.biospace.com/akcea-reports-financial-results-and-highlights-for-fourth-quarter-and-year-end-2019), [Onpattro](https://www.businesswire.com/news/home/20200206005508/en), [Wainua](https://mb.cision.com/Public/309/4305098/80ce8f98cc37eca1.pdf), [Alnylam 2025](https://www.businesswire.com/news/home/20260212811388/en), [Izervay](https://www.fiercepharma.com/pharma/astellas-reports-22-sales-bump-izervay-projects-trend-continue-year), [Syfovre](https://www.fool.com/earnings/call-transcripts/2026/02/25/apellis-apls-q4-2025-earnings-call-transcript), [Vertex 2025](https://news.vrtx.com/news-releases/news-release-details/vertex-reports-fourth-quarter-and-full-year-2025-financial), [refund turnover](https://ato.gov.au/forms-and-instructions/research-and-development-tax-incentive-schedule-2024-instructions/part-d-aggregated-turnover), [small-business list](https://www.ato.gov.au/forms-and-instructions/trust-tax-return-2018-instructions/appendixes/appendix-13-small-business-entities?page=48).

## Changes to inputs in the first build, after I first saw a result, and why

- **Buyer's price.** I first typed in fixed prices. In the bear case the buyer then paid more than all the drug's sales were worth. Now each buyer pays a share of the sales, set by the Regulus deal. The bear and base prices fell and the bull price rose. The weighted value hardly moved, from A$0.753 to A$0.750.
- **Licence before Phase 2/3.** I first counted only the up-front payment. I added a royalty after approval. That moved the weighted value from A$0.750 to A$0.760.
- **Value after approval.** It is now the average of the cash flows and a sales multiple in 2036, as for other companies on the list. That moved the weighted value from A$0.713 to A$0.753.
- **The board can stop after good or mixed data** if going on is worth less than stopping. This binds only in the bear case.

## Second calculation

`independent_check.py` works out the value in plain Python from `inputs.py`, without the workbook. It gives the same value in all three cases to within A$0.0005. It also gives the same cash along the path in the statements, and it builds the failure value a second way, from each point where the drug can fail. The Checks tab tests all three. `strict_check.py` first reproduces the normal values and ranges, then does the stricter test.

## Not checked a second time

- The 60.5% of Mayo Clinic patients in classes 1C to 1E comes from a search extract and from the reviewer. The paper itself is closed to automated readers. The 140,000 diagnosed and the 37.5% are now confirmed in the abstracts at Europe PMC.
- Tolvaptan list prices come from a search summary. The page refused the request.
- PC1 at days 28 and 42 and the average gain in the eye trial are my readings of charts.
- The company talks are machine transcripts. The Q1 2027 date rests on one of them.
