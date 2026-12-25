# XVIVO: source check of model inputs

Checked 24 December 2026. Facts only, no view on value. "Match" means I opened the source today and read the number there.
"Secondary" means a transcript, data site or news page, not the original filing.
Direction is the likely effect on the weighted value (SEK 181.9) if the model or memo followed the source. Sizes use the static reruns in `processed/reruns.json`.

## A. Mismatches and omissions, largest first

| # | In the memo or model | At source | Link | Result | Direction |
|---|---|---|---|---|---|
| 1 | FDA has "received" the heart file. "I could not confirm that it has accepted it for review" | CEO, Q3 call: "The submission has been accepted by the FDA in September and the review process is now ongoing." The written release and the Q3 report say only that receipt was acknowledged | [Q3 call][c3], [release][pma], [Q3 report][q3] | **Omission.** The transcript the memo already cites answers the question. Secondary, and possibly loose wording. No written confirmation found | Up. In the reruns a certain approval gives 230 and a refusal 84, so 10 points of odds is about SEK 15. Acceptance alone removes only an early hurdle (8.7% and 6.8% failed it) |
| 2 | US trial: 91.4% alive at one year, "no control group". Used as a reason for odds below the base rate | "the study met its pre-specified primary endpoints": 92.1% success at 30 days and 91.4% survival at one year. Single arm, open label | [Release][pres] | **Omission.** Numbers match, the met goals are left out | Up |
| 3 | SEK 19M of help in Q3 is treated as sales only (8.5M leases, 10M stock build) | Note 5: the leases gave "a positive operating profit effect of SEK 8.5 milion" (sic). A receivable of 9.2M was booked, so it is not yet cash | [Q3 report][q3], note 5 | **Omission.** Q3 operating profit was 28.0M, or about 19.5M without it. The stock build may add about 8.5M more at an 85% margin (my sum). Four-quarter operating profit of 121.7M is flattered by about 8.5M to 17M. On the call the CFO said costs were booked too, which fits poorly with note 5 | Down |
| 4 | TorEx "uses its own fluid" | FDA: "STEEN Solution and TLP are identical in composition and key characteristics" | [FDA summary][torex] | **Omission.** The rival fluid is a close copy | Down |
| 5 | TransMedics cold box price: "Lower", in quotation marks | "two distinct options at different price points". Asked about price: "we are not going to discuss any of the pricing" | [TransMedics Q3 call][tmc] | **Not a quote.** No source for "lower". "Hints" is the author's reading | Up, slightly. The rerun with heart prices down 25% gives 164.2 |
| 6 | Paragonix heart box US$10,000 to 20,000 | "The Paragonix single-use products range in price from $10,000 to $20,000". All products, not hearts alone | [Boston Globe][globe] | **Number matches, label is too narrow** | Unclear |
| 7 | 12.5% of US livers pumped in 2023 | The cited page refused me. Another national study gives 15.5% in 2023 (data to 30 September) and 50.0% of DCD livers, against 37.2% in the dossier | [PubMed 39724135][zhou] | **Not confirmed. A second source is higher** | Slightly down: US market more taken |
| 8 | 76% are "a yes the first time" | The counts match (section 4). FDA lists refusals, withdrawals and deletions. The model treats the rest as yes. The table does not say that all the rest were approvals | [FDA report][mdufa] | **Label goes further than the source** | Slightly down |
| 9 | Paragonix earn-out "up to" US$224M | Future payments "may exceed USD 224 million". Total estimated at US$477M | [Getinge][para] | **Wording wrong** | None to slightly up |
| 10 | US kidneys 28,492 (2024) to 27,573 (2025) | UNOS says 2025 was only 102 lower than 2024. The two rows use different counting bases (SRTR and UNOS) | [SRTR][srtr], [UNOS][unos] | **Bases mixed.** Looks like -3%, is about -0.4% | Slightly up |
| 11 | Kidney growth of about 30% in 2027 | CEO on the call: "probably around 30%". The report says growth will "continue to be temporarily moderated" over 12 months. Q3 grew 19% in local currency | [Q3 call][c3], [Q3 report][q3] | **Call matches, the report is more cautious** | Slightly down |
| 12 | Peers: "most expense their development" | Several capitalise some: Getinge 643M of 2,096M SEK, CellaVision SEK 67M, Vitrolife SEK 63M, Ambu DKK 374M | [Getinge][getar], [CellaVision][cevi], [Vitrolife][vitr], [Ambu][ambu] | **Partly contradicted.** I checked four of the eight. Getinge expenses about two-thirds. Ambu's addition exceeds its reported development cost | Up, slightly: a like-for-like peer multiple would be higher |

Small errors with almost no effect:
- Loans 89.8M and leases 30.8M. The parent balance sheet shows a loan of 85.3M, which leaves leases near 35.3M. The total of 120.6M matches.
- 60,000 share rights were due in May 2026, but the share count had not moved by 30 September. The model may slightly overcount shares.
- The "30.6% a year ago" inventory note is the year-end 2025 figure.
- XVIVO's own papers differ on US trial centres: 14 in the releases, 20 in the Q3 report and annual report.
- `model.py` cites FDA tables 1.7 and 1.10. The numbers are in tables 1.7 and 1.9.
- The "not accepted at first check" row says "accept or file". The 8.7% and 6.8% are for acceptance only. Refusals to file were a further 2.9% and 1.1%.

## B. The eight topics

### 1. Accounts and four-quarter totals (SEK M)

| Item | Model | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| Shares outstanding | 31,499,470 | same | [Q3][q3] | Yes | None |
| Cash / interest-bearing debt | 313.2 / 120.6 | 313.240 / 120.610 | [Q3][q3] | Yes | None |
| Equity / goodwill | 2,265.7 / 646.8 | 2,265.671 / 646.777 | [Q3][q3] | Yes | None |
| Development on balance sheet | 919.9 | 919.888 | [Q3][q3] | Yes | None |
| Inventory / receivables / payables | 227.9 / 187.1 / 174.2 | 227.915 / 187.075 / 174.185 | [Q3][q3] | Yes | None. Payables were 107.8 at year-end, with no reason given |
| Sales Q4 2025 to Q3 2026 | 226.1, 241.0, 239.0, 252.6 = 958.7 | same | [YE25][ye25], [Q3][q3] | Yes | None |
| Q3 lung / heart / liver / kidney / service | 154.9 / 21.8 / 40.1 / 22.0 / 13.7 | same | [Q3][q3] | Yes | None |
| Operating profit, four quarters | 121.7 | 36.820 + 31.945 + 24.988 + 27.968 = 121.721 | [YE25][ye25], [Q3][q3] | Yes | See A3 |
| Development capitalised | Q4 43.1, 9M 131.7, FY25 152.8, FY24 119.9 | same | [YE25][ye25], [Q3][q3], [AR25][ar25], [AR24][ar24] | Yes | None. Q1 and Q2 not checked one by one |
| Amortisation of development | Q4 5.0, Q3 8.6, FY25 20.1, FY24 26.5 | same. The heart asset costs about 39M a year. Q3 held one month | same | Yes | None |
| Operating / investing cash flow | 268.8 / -237.8, so 31.0 free | 268.774 / -237.788 | [YE25][ye25], [Q3][q3] | Yes | Lease repayments (about 12M a year) are not deducted |
| Exchange rates 23 Dec | USD 10.51, EUR 11.22 | 10.51086 / 11.2235 | Riksbank API | Yes | 2026 averages (9.566 and 10.962) give 164.7 in the rerun |

### 2. One-off, organic growth, largest customer, kidney

| Item | Model or memo | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| Help in Q3 | 19M = 8.5M + 10M | "approximately SEK 19 million", 8.5M leases, about 10M stock | [Q3][q3] | Yes, but see A3 | Down |
| Organic growth | 32% Q3, 30% nine months | same | [Q3][q3] | Yes | None |
| Growth without help | about 22% | The author's sum, arithmetic holds. Not a company figure | [Q3][q3] | Derived | None |
| Largest customer | SEK 132M in 2025, 131M in 2024 | "SEK 132 million (131)", thoracic segment. 16% of sales | [AR25][ar25], [AR24][ar24] | Yes | None |
| Its future | Will shrink, date unknown | Sales will "decline as it begins using its own EVLP platform", timing "uncertain", "at a lower sales value" | [Q3][q3] | Yes | Gone after 2027: 172.9. Never leaves: 202.2 |
| Growth outside that customer | 92% | CEO: "I think YTD, we are at 92%". The report shows 56% (nine months) and 67% (Q3) for all lung-testing disposables | [Q3 call][c3], [Q3][q3] | Yes, secondary | None |

### 3. Trials and FDA filing

| Item | Memo | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| European trial | 19% v 30%, p = 0.059, goal missed | same. 204 patients analysed, hazard ratio 0.56 (95% interval 0.32 to 0.99), log-rank p = 0.059 | [Lancet abstract][lancet] | Yes | Neutral. The interval excludes 1, the p-value misses 0.05. The memo gives only the p-value |
| 76% fall in severe early failure | Called a secondary result | Company claim. The abstract gives 11% v 28% | [AR25][ar25], [Lancet][lancet] | Yes | None |
| US trial | 141 patients, 91.4%, severe failure 7.9% | same | [Release][pres] | Yes, but see A2 | Up |
| Filing | August, received September | same in writing. "Accepted" on the call | [Q3][q3], [Q3 call][c3] | See A1 | Up |
| Company launch guidance | Late 2027 | Call: "late 2027", "difficult to predict". Report: "during 2027" | same | Yes | None |
| Extra trial places | 120, only 3 used in Q3 | same | [Q3 call][c3] | Yes, secondary | None |

### 4. Customer's machine, second rival, FDA record

| Item | Model | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| LungFX | Approved 22 Jun 2026, missed its goal, 84.0% (79 of 94), in service 2027 | same. The goal was 81.2%, with certainty of 88% against 95% needed. Control group 92.5% | [FDA][lungfx], [United Therapeutics][ut] | Yes | None |
| Customer is United Therapeutics | Inferred | XVIVO never names it. The broker SB1 calls the customer "LBE" | [SB1 summary][sb1] | Strong inference | None |
| TorEx | Approved 15 Jul 2026 | same. Filed 7 Jul 2025, broad use like XVIVO's machine | [FDA][torex] | Yes, but see A4 | Down |
| Seven review times | 351, 373, 455, 512, 630, 693, 982 days | same | FDA PMA database, e.g. [P180014][pmax] | Yes | None |
| FDA decisions FY23 and FY24 | 68 and 62. Withdrawn 3, 2. Not approvable 13, 8. Deleted 1, 4 | same. FY2025 so far: 62 decided, 5 not a yes, 25 still open, so not comparable | [FDA report][mdufa], tables 1.7, 1.9 | Yes, but see A8 | None |
| Simpler filings, 510(k) | 3,684 and 3,462 accepted, 3,108 and 2,883 cleared | same | [FDA report][mdufa], table 6.6 | Yes | None |

### 5. Transplant counts and machine use

| Item | Model | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| World 2024 | Kidney 110,467, liver 42,497, heart 10,287, lung 8,236 | same | [GODT report][godt] (PDF at graphics.tts.org) | Yes | None |
| Europe 2024, for reference | Not compared line by line | Kidney 28,034, liver 11,269, heart 2,899, lung 2,524 (WHO region, 43 countries) | same | Source only | None |
| US 2024 | Kidney 28,492, liver 11,458, heart 4,636, lung 3,404 | same | [SRTR][srtr] | Yes | None |
| US 2025 | 49,064 total, liver 12,344, kidney 27,573 | same | [UNOS][unos] | Yes, but see A10 | Slightly up |
| US 2025 heart and lung | 4,587 / 3,490 | Seen only in a search summary of organdonor.gov. The page refused me | none opened | Not confirmed | None |
| Hearts pumped, US | 12%, 2018 to 2025 | 2,703 of 22,463 = 12%. Survival 88.3% v 88.8%. Severe early failure was higher when pumped, 9.4% v 5.2% | [PubMed 42526616][ucla] | Yes | None. This counts warm-type perfusion |
| Lungs kept cold 18 hours or more | 0.4% to 7.7% | same. The study left out machine-tested lungs | [Study][coldlung] | Yes | None |
| Livers pumped, US | 12.5% | see A7 | | Not confirmed | Slightly down |

### 6. Prices

| Item | Model | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| XVIVO US trial fee | US$32,000 | "cost recovery is $32,000" | [Q3 2024 call][c324] | Yes, secondary | It is cost recovery, not a sale price |
| TransMedics heart | US$65,000 | "$65,000 per transplant", service extra | [Boston Globe][globe] | Yes, secondary | None |
| TransMedics heart set, UK | GBP 30,000, console GBP 180,000 | same | [NICE][niceocs] | Yes (old document) | None |
| OrganOx, UK | GBP 30,000 a year, GBP 6,000 a set | The NICE page is now empty. Its replacement (HTG780) gives no device prices | [NICE][nice], [HTG780][htg] | Not confirmed | The liver price of SEK 75,000 leans on it |
| XVIVO heart in Europe, lung, liver (75,000), kidney (10,000) | Assumptions | Not published by XVIVO in anything I opened | none | No source | Either way |
| SherpaPak severe early failure | 6.8% v 10.8% on ice | same, 1,261 hearts | [Registry][sherpa] | Yes | None |

### 7. Deals and peer multiples

| Item | Model | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| Paragonix | US$253M upfront, 2023 sales 43.1M | same. SEK 1,555M of earn-out paid in 2025 | [Getinge][para], [AR25][getar] | Yes, but see A9 | None |
| OrganOx | US$1.5bn, sales US$69.1M, 21.7x | About US$1.5bn, sales about GBP 55.2M. That is 21x to 22x depending on the rate | [MedTech Dive][mtd] | Yes, secondary | None |
| Vivoline | SEK 128.5M, premiums 17% and 71% | same | [Offer][viv] | Yes | None |
| Lifeline (LifePort) | US$87.8M, sales 39.4M, 2.2x, premiums 1% and 51% | One law-firm page: "US$87 million". No sales or premium found | [Legal Monitor][life] | Price roughly, rest not confirmed | None, multiple not used |
| Peer EV/EBITDA | Getinge 13.5, UTHR 15.1, Terumo 16.4, Vitrolife 17.6, LeMaitre 19.4, Ambu 23.0, CellaVision 25.4, Penumbra 59.4. Middle 18.5 | same today. TransMedics 29.5, Bonesupport 52.0 and iRhythm 94.9 also match | stockanalysis.com | Yes, secondary | Multiples 25% higher or lower: 205 or 158. See A12 |

### 8. Consensus and short positions

| Item | Memo | Source | Link | Match | Direction |
|---|---|---|---|---|---|
| Sales 2026 / 2027 | 988M / 1.20bn | same | [Forecast page][fc] | Yes, secondary | None |
| Earnings per share | 3.78 / 5.29 | same, but "adjusted" on the page and compared with reported profit in the memo | [Forecast page][fc] | Yes, basis differs | None |
| Seven broker targets | 180 to 415, last four months average 237 | same, dates match | [Börskollen][bk] | Yes, secondary | None |
| SB1 | Sell, 180 | same. Heart sales 2028 310M v consensus 374M | [Placera][sb1] | Yes | None |
| Short positions | 9.72% | same, holders and dates match | [Finansinspektionen][fi] | Yes | None |

## C. What I could not open or confirm

- **Refused (403), not worked around by other routes:** ox.ac.uk, nds.ox.ac.uk, in.marketscreener.com, terumo.com, organdonor.gov, jamanetwork.com, onlinelibrary.wiley.com. PubMed and PMC web pages showed a robot check. I used the official NCBI data service for abstracts.
- **To disclose:** direct download failed for medtechdive.com (refused, 403) and graphics.tts.org (connection cut). The WebFetch tool then opened both. Discard the OrganOx sales and GODT lines if you count that as getting round a refusal.
- **Down for maintenance:** transplant-observatory.org.
- **FDA acceptance in writing:** none found, from XVIVO or the FDA.
- **Read only as an abstract:** the Lancet paper. Its October 2024 correction was not opened. The European Heart Journal paper has no abstract, so its figures rest on XVIVO's own reports.
- **Not checked:** Organ Assist price at source, premiums for Biotage, Elos, MedHelp, Sobi and Lifeline, "almost no short positions before April 2025", quarterly development spend for Q1 and Q2 2026.
- **Transcripts and multiples** come from one data site (stockanalysis.com), not from the companies.

[q3]: https://storage.mfn.se/da3d67d3-b4cf-49c1-b30a-7bfd45510b92/xvivo-interim-report-jul-sep-2026.pdf
[ye25]: https://storage.mfn.se/03b7a7e3-3474-4520-b527-8435cba222e5/xvivo-year-end-report-2025.pdf
[ar25]: https://storage.mfn.se/8af960a1-3e44-42ed-be2d-3fe433eaf8d6/xvivo-perfusion-ab-publ-annual-report-2025.pdf
[ar24]: https://storage.mfn.se/fbb9457b-ac6c-4455-968f-6c25667393de/xvivo-perfusion-ab-publ-annual-report-2024.pdf
[c3]: https://stockanalysis.com/quote/sto/XVIVO/transcripts/645265-q3-2026
[c324]: https://stockanalysis.com/quote/sto/XVIVO/transcripts/115945-q3-2024
[pma]: https://mfn.se/a/xvivo-perfusion/xvivo-announces-fda-receipt-of-pma-application-for-the-xvivo-heart-assist-transport-system
[pres]: https://mfn.se/a/xvivo-perfusion/preliminary-one-year-follow-up-data-from-the-us-preserve-trial-for-xvivos-heart-technology-presented-at-ishlt-in-toronto
[lancet]: https://doi.org/10.1016/S0140-6736(24)01078-X
[lungfx]: https://www.accessdata.fda.gov/cdrh_docs/pdf24/P240033B.pdf
[torex]: https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250025B.pdf
[pmax]: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P180014
[mdufa]: https://www.fda.gov/media/192669/download
[ut]: https://ir.unither.com/~/media/Files/U/United-Therapeutics-IR/documents/press-releases/2026/united-therapeutics-corporation-announces-fda-approval-of-the-lungfx-device-for-centralized-ex-vivo-lung-perfusion.pdf
[tmc]: https://stockanalysis.com/stocks/tmdx/transcripts/723973-q3-2026
[globe]: https://www.bostonglobe.com/2026/05/31/business/paragonix-transmedics-organ-transplants/
[zhou]: https://doi.org/10.1097/TP.0000000000005290
[ucla]: https://doi.org/10.1016/j.athoracsur.2026.07.018
[coldlung]: https://doi.org/10.1111/ctr.70752
[sherpa]: https://doi.org/10.1016/j.healun.2025.10.002
[para]: https://www.getinge.com/dk/company/news/press-releases/2024/4885864-Getinge-to-acquire-Paragonix-Technologies-a-growth-leader
[getar]: https://mb.cision.com/Main/942/4327032/4007629.pdf
[cevi]: https://storage.mfn.se/c928e5ce-15b6-4299-bdaa-da644724a1a2/cellavision-annual-and-sustainability-report-2025.pdf
[vitr]: https://mb.cision.com/Main/1031/4325108/4006207.pdf
[ambu]: https://www.ambu.com/Files/Files/Ambu/Financial%20Reports/2025-2026/Annual-Report-2025-26.pdf
[srtr]: https://srtr.hrsa.gov/adr/2024/Overview/
[unos]: https://unos.org/media-resources/releases/u-s-surpasses-49000-organ-transplants-while-deceased-organ-donations-dip/
[godt]: https://esot.org/2024-report-of-the-global-observatory-on-donation-and-transplantation-godt/
[nice]: https://www.nice.org.uk/advice/mib275/chapter/summary
[htg]: https://www.nice.org.uk/guidance/htg780/resources/exsitu-machine-perfusion-devices-to-preserve-deceased-donor-livers-for-transplantation-pdf-1809600998465221
[niceocs]: https://www.nice.org.uk/advice/mib86/resources/ocs-heart-system-for-heart-transplantpdf-63499411285189
[mtd]: https://www.medtechdive.com/news/Terumo-acquires-OrganOx-liver-transplant-device/758547/
[viv]: https://mb.cision.com/Main/4567/9964359/506489.pdf
[life]: https://www.legal-monitor.com/news/king-wood-mallesons-advises-genext-pharmaceutical-acquisition-uk-listed-us-company-lifeline
[fc]: https://stockanalysis.com/quote/sto/XVIVO/forecast/
[bk]: https://www.borskollen.se/aktie/xvivo-perfusion-ab/riktkurs
[sb1]: https://www.placera.se/telegram/xvivo-perfusion-sb1-inleder-bevakning-av-xvivo-perfusion-med-salj-och-riktkurs-180-kronor-20261116
[fi]: https://www.fi.se/en/our-registers/fis-marknadsregister/blankning/net-short-positions/Emittent?id=549300G2464FYLS14B41
