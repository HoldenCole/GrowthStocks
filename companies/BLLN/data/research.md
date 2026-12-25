# BillionToOne (Nasdaq: BLLN): research dossier

As of 25 Dec 2026. Share price **$92.66** (23 Dec close, valuation date); $94.37 on 24 Dec. [S] [Price history][px] December year end, US accounting rules. Dollars in millions unless marked.

Labels: [R] reported by the company, a regulator or a journal. [G] management guidance or claim. [C] broker estimate. [I] my inference or sum. [S] secondary source; all call transcripts are third-party text. **"Extract"** means I saw only a search result's extract, because the page refused me or came back empty. Treat those as weaker.

Files: `processed/facts.csv` (294 inputs), `processed/accounts.csv` (1,676 rows), `processed/accounts_checks.csv` (81 checks, all pass), `raw/` (broker estimates, insider trades, federal Medicaid payment rows, trials, transcript links, peer pages).

Words used: **NIPT** = blood test in pregnancy that reads the baby's DNA. **Carrier screen** = does the mother carry a gene fault. **Single-gene NIPT** = does the baby have it. **Aneuploidy** = wrong number of chromosomes, such as Down syndrome. **ASP** = average price per test, all products. **Prior-period revenue** = cash or claims won now for tests done in earlier quarters (the company says "true-up"). **MRD** = cancer left after treatment. **PLA code** = a billing code that belongs to one lab's test. **PAMA** = the law that resets Medicare lab prices. LTM = last 12 months.

## The 10 facts that matter most for valuation

1. **Medicaid was at least 25% of 2024 revenue and 41% of 2023.** The company does not disclose this. Federal data show Medicaid paid it $38.5M in 2024 and $29.2M in 2023. These are floors. [I] on [HHS data][hhs]
2. **The Tennessee claim is unproven, not answered.** A short seller says state papers show a 2024 fraud referral. The company denies the report in general but has never addressed Tennessee. I found no public case. (Section J)
3. **Federal data weaken the short seller's best chart but do not kill it.** Carrier tests per NIPT in Medicaid, all states, 2024: BillionToOne 82%, Natera 48%, Myriad 52%. The report showed 88% v 32% and 31% in Michigan. [I] on [HHS][hhs]
4. **Of the 18% price rise, about half is underlying prenatal price.** About $46 of $90 is prenatal, $30 is oncology mix and $15 is prior-period revenue. [I] (Section B)
5. **Cash is lagging sales.** Days to collect went 38, 40, 51, 62, **66** over five quarters. Receivables doubled in nine months to $88.3M. [I] on [accounts][xb]
6. **Prenatal stalled for one quarter.** Prenatal plus other went $97.7M, $95.8M, $105.9M through 2026. That stall, with no guidance rise, cost 39% in a day in August. [R] [Q2 call][q2], [Q3 10-Q][r8]
7. **Prenatal is a bounded market.** Management claims about 20% share. Its own market size is $2.5B. [G] [Wells Fargo][wf], [Prospectus][b4]
8. **Oncology must carry the next leg, and it is small.** $17.1M in Q3, +96%. Gross margin 45% against 75% in prenatal. [R] [R8][r8], [G] [Q3 call][q3]
9. **Medicare price reset could help.** Its main code would more than double; the shared aneuploidy code falls. Congress has delayed cuts to at least 1 April 2027. [G] [Q3][q3], [S] [ADLM][adlm]
10. **Today's price already needs about $1.35B of sales,** 3 times LTM, at a 25% operating margin and 20 times earnings. [I]

## MISSING

| Item | What was tried |
|---|---|
| Medicaid, private and Medicare shares of revenue | Not in 10-K, 10-Qs, prospectus or calls. HHS data give a floor to 2024 only |
| Medicaid by state | HHS file has no state field. Company discloses only which states do not cover |
| Tests and price by product, by quarter | Never disclosed. Only totals, plus one analyst's 190,000 prenatal tests |
| Any payer above 10% of revenue | I found no named payer in the parts of the 10-K I read |
| Tennessee papers themselves, or any state confirmation | Searches found only the report and law-firm notices |
| BillionToOne v. Elevance (N.D. Cal.), named by the short seller | Two searches found no docket or news. I cite the report only |
| Tests per cancer patient | Asked on a call, no number given |
| Repeat accounts in 2026 | Last data are from the prospectus |
| Patent titles, expiry, judge, remedies sought by Illumina | Docket copy shows 7 May entries only; news page is behind a login |
| Contract terms with Illumina, or share of spending | Filings name no sequencer supplier |
| Final 2027 Medicare rates by code | Rate files not opened, as instructed. CMS page has no code rates |
| Medicare decision on Northstar Response | Search found none by 25 Dec 2026 |
| Rivals' prenatal share, and Natera women's health volume in Q3 | Not in its release or slides. Market-research sites conflict |
| GenomeWeb articles on false negatives and the report | Site refused (403). Not worked around |
| US justice department settlement pages | Came back empty. Amounts are from search extracts |
| Causes of moves on 30 Sep, 6 Oct, 16 and 30 Nov, 10 and 16 Dec 2026 | News search found no company trigger |
| Capital spending guidance | Not found |

## A. Segments

One reporting segment. Sales are split by line. No profit by line in filings; calls give gross margins. [R] [10-Q R8][r8], [Prospectus][b4], [Q4 release][rel4], [accounts][xb]

| $M | 2023 | 2024 | 2025 | 9M 25 | 9M 26 |
|---|---|---|---|---|---|
| Prenatal | n/a | 145.9 | 277.1 | 191.0 | 295.1 |
| Oncology | n/a | 2.9 | 25.0 | 15.8 | 41.4 |
| Trial support, other | n/a | 3.7 | 3.1 | 2.2 | 4.3 |
| **Revenue** | 71.7 | 152.6 | 305.1 | 209.1 | 340.8 |
| Gross margin | 24% | 53% | 68% | 67% | 71% |
| Operating income | -69.5 | -47.1 | 16.0 | 5.7 | 34.4 |

| $M | Q4 24 | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|---|
| Prenatal | 43.2 | 56.1 | 60.9 | 74.1 | 86.1 | 97.7* | 95.8* | 104.3 |
| Oncology | 1.1 | 2.2 | 4.9 | 8.7 | 9.1 | 10.7 | 13.7 | 17.1 |
| Other | 0.8 | 0.7 | 0.8 | 0.8 | 0.8 | in* | in* | 1.6 |
| **Revenue** | 45.1 | 59.0 | 66.6 | 83.5 | 96.1 | 108.4 | 109.4 | 123.0 |
| Gross margin | 57% | 64% | 65% | 70% | 71% | 73% | 70% | 71% |
| R&D | 11.0 | 10.4 | 11.8 | 13.0 | 14.3 | 14.7 | 17.3 | 20.2 |
| SG&A | 26.4 | 29.9 | 33.3 | 35.8 | 44.0 | 46.6 | 54.3 | 55.9 |
| Operating income | -11.7 | -2.3 | -1.6 | 9.6 | 10.3 | 17.8 | 5.5 | 11.0 |
| Operating cash flow | -8.4 | 2.6 | 1.2 | 10.0 | 10.8 | 15.4 | 9.1 | 12.5 |

*From the calls, prenatal and other together. [Q1][q1], [Q2][q2] Q3 26 on the same basis is $105.9M.

## B. Drivers

### 1. Tests

| Thousand | Q1 24 | Q2 24 | Q3 24 | Q4 24 | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Received | 89 | 98 | 108 | 115 | 137 | 148 | 163 | 168 | n/a | n/a | 207 |
| Delivered, billable | n/a | n/a | 109 | 116 | 131 | 145 | 165 | 170 | 188 | 196 | 206 |

Years, delivered: 264, 405, 610 thousand in 2023, 2024, 2025. [R] [Prospectus][b4], [Q4 release][rel4], [Q3 release][rel3], [Q1][q1], [Q2][q2]

- Growth slowed: +47% in Q4 25, +25% in Q3 26. [R]
- **By product:** an analyst put Q3 prenatal at about 190,000. That leaves about 16,000 oncology tests. [C]/[I] [Q3][q3] Oncology is about two Response tests for each Select test. Select earns about five times Response per test. [G] [UBS][ubs]
- **Share of births:** about 1 in 11 US babies in mid 2025. [G] [Prospectus][b4] About 20% of the prenatal market claimed in September 2026. [G] [Wells Fargo][wf] The bases may differ. US births were 3.61M in 2025, down slightly. [R] [CDC][cdc] (extract)
- **Repeat use:** 12 of 18 quarterly groups of prenatal accounts ordered more after a year than at the start. [R] [Prospectus][b4]
- **Channel:** independent clinics are 40% of the market and hold almost all its share. Health systems are 60%. It won about three in 2025 and one in 2026, with more than 20 in the pipeline. Each adds 2,000 to 5,000 tests a quarter. Epic ordering volume is due Q1 to Q2 2027. [G] [Q3][q3], [Stifel][sti]
- **Sales reps:** 137 at end 2024, 231 at end 2025, about 70 added in H1 2026. [R]/[G] [10-K][k25], [Q2][q2]

### 2. Price per test

| $ | Q4 24 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|
| ASP | 382 | 501 | 561 | 571 | 551 | 589 |
| Prior-period revenue, $M | 1.1 | 3.7 | 8.4 | 9.2 | 2.8 | 7.6 |
| ASP without it [I] | 373 | 479 | 512 | 522 | 537 | 552 |
| Cost per test | 167 | 151 | 161 | 152 | 161 | 169 |

[Q4 release][rel4], [Q1][q1], [Q2][q2], [Q3][q3], [R27][r27]. Other prior-period revenue: $11.2M in 2024, $2.9M Q1 25, $2.1M Q2 25, $17.1M in 2025, $19.6M in 9M 26. [R]

**Why price rose 18% in a year.** Revenue per test rose about $90. [I]

| Cause | $ | Evidence |
|---|---|---|
| Underlying prenatal | 46 | More contracts, and better pay for the RhD test under its own code [G] [Q3][q3] |
| More oncology in the mix | 30 | Oncology revenue spread over all tests: $53 to $83 |
| More prior-period revenue | 15 | $22 to $37 a test |

So **about half is prenatal price** (contracts and coding, which the company does not split), a third is mix and a sixth is catch-up money. Coding matters: the carrier screen got its own code, 0449U, on 1 January 2025. Medicare pays $1,825 for it. [R] [Prospectus][b4] Most tests are now billed on such codes. [G] [Q2][q2] A price set by code can also be reset by code.

### 3. Collection

| | Q4 24 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|
| Receivables, $M [R] | 24.7 | 34.6 | 41.6 | 61.3 | 74.9 | 88.3 |
| Days to collect [I] | 50 | 38 | 40 | 51 | 62 | 66 |

[accounts][xb] The 10-Q blames "new agreements entered into with payors in 2026" in part. [R] [10-Q][full] One large new in-network payer agreed that over $10M of claims be held while codes load state by state. Part is already in revenue. [G] [Q2][q2] In May the finance chief expected receivables to fall by Q2 or Q3. [G] [Q1][q1] **They did not.** Allowance for bad debt is zero. [R] [accounts][xb]

### 4. Payers and coverage

- More than 90% of revenue comes from insurers and public programmes. [R] [10-K][k25]
- Under contract: 225M people (June 2025), 250M (Dec 2025), over 300M (May 2026). UnitedHealthcare from 1 April 2026; Anthem by May 2026. [G] [Q4][q425], [Q1][q1]
- Carrier screen and aneuploidy are paid about 70% of the time. Single-gene NIPT and 22q only about 20%. Full coverage would lift prenatal from about $500 to $800 or more. [G] [Wells Fargo][wf]
- **Medicaid:** enrolled in over 40 states. Alabama, Michigan and Nevada do not cover the carrier screen. Nebraska and Utah do not cover aneuploidy. Ten states added 0449U in 2025, and Florida in Q1 2026. [R]/[G] [10-K][k25], [Q4][q425]
- **Medicare:** Northstar Select covered from February 2025. [R] [10-K][k25] Northstar Response was filed around Q1 2026. "By year-end" became "timing is uncertain" in November. [G] [Q3][q3]

**Medicaid payments to its lab numbers** [R] [HHS data][hhs], sums and ratios [I]

| | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Paid, $M | 0.3 | 3.1 | 10.6 | 29.2 | 38.5 |
| Share of company revenue | n/a | 38% | n/a | 41% | 25% |

2024 is preliminary: November and December are clearly incomplete. At the January to October pace it is 28%. Rows with under 12 patients are hidden, so all figures are floors. Dates are by service, not revenue booking. Medicaid's share of 2025 and 2026 revenue is unknown, after big private contracts.

| Medicaid 2024, all states, main lab numbers [I] | BillionToOne | Natera | Myriad |
|---|---|---|---|
| Carrier (81329) per NIPT (81420) | 82% | 48% | 52% |
| Same, adding large panels (81443) | 82% | 58% | 59% |
| Paid per NIPT patient, 13 codes | $629 | $530 | $597 |
| Unlisted codes, share of payments | 6.3% | 0.8% | 0.9% |

BillionToOne's ratio fell from 103% in 2022 to 82% in 2024. Its unlisted codes averaged $244 a line, nationally.

## C. Guidance, record and consensus

| Item | Figure |
|---|---|
| 2026 revenue, 4 Nov | $460M to $470M, no more prior-period revenue. Implies Q4 of $119M to $129M v $123.0M in Q3 [G]/[I] [Q3][q3] |
| 2026 path | 415-430 (Jan), 430-445 (Mar), 450-465 (May), unchanged (Aug), 460-470 (Nov) [G] |
| Gross margin | At least 70% [G] [Q3][q3] |
| 2027 framework, not guidance | Prenatal about +20% without new health systems. Oncology tests more than double. Clear modest [G] [UBS][ubs] |
| Long-term, by product | Gross margin 70% to 80%, operating margin 30%+. Company margin not to rise much soon [G] [UBS][ubs] |

**Record:** 2025 was projected at $220M in January 2025 and came in at $305.1M. 2024 was projected at $125M and came in at $152.6M. [G]/[R] [SEC letter][cl1], [accounts][xb] It beats. But the one flat quarter showed how little slack the price allows.

| Consensus [C] [S] | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Revenue, $M | 460 | 589 | 731 | 899 | 1,034 |
| Analysts | 6 | 7 | 7 | 3, weak | 5 |
| EPS, $ | 0.97 | 1.09 | 1.67 | 2.56 | 2.97 |

Source: broker feed, `raw/fmp_estimates.json`. [stockanalysis][fc] has $463M and $579M. Mean target $126.63, range $105 to $145, nine analysts.

**August 6, -38.9%.** Second-quarter revenue rose 1% on the quarter. ASP fell $20 as prior-period revenue dropped from $9.2M to $2.8M. Prenatal fell. Over $10M of claims were held. Operating margin went from 16% to 5%. Guidance was only repeated. The stock had hit its high of $150.44 the day before. [R]/[S] [Q2][q2], [px][px]

## D. Capital structure

| Item | Amount |
|---|---|
| Class A, 1 vote | 43,272,198 (2 Nov 2026) [R] [10-Q][q10] |
| Class B, 15 votes, two founders | 4,502,650 [R] [10-Q][q10] |
| Options | 8,071,301 at $17.71; 4,465,456 can be used now at $9.54 [R] [R14][r14] |
| Restricted shares | 236,120 [R] [R14][r14] |
| Warrants | None left. Bank warrants became 113,116 shares in May 2026 [R] [R13][r13] |
| Plan top-up | Up to 5% of shares each January 2027 to 2035, plus 1% for staff purchases [R] [Proxy][proxy] |
| Preferred, convertibles, at-market programme | None found |
| **Diluted shares at $92.66** | **54.5M** (treasury method) [I] |
| Cash | $561.5M [R] [accounts][xb] |
| Debt | $80M principal at 8%, due 5 Aug 2031. Booked at $89.0M [R] [R13][r13] |
| **Enterprise value** | **$4.58B, 10.5 times LTM sales** [I] |

- Early repayment is costly: 130% to 145% of principal, then a price that gives the lender 11% to 12% a year. The lender can call the debt on a change of control. [R] [R13][r13]
- Covenants: six-month revenue of $120M and gross margin of 30%. Actual is $232M and 71%. [R] [R13][r13]
- **Control:** the founders hold 63.3% of votes. Class B ends within seven years of the IPO charter. [R] [Proxy][proxy], [R14][r14]
- The 180-day IPO lock-up ended in May 2026.

## E. Deals

BillionToOne has bought nothing. Growth is organic. [R] [accounts][xb]

| Sector deal | Price | Price to sales |
|---|---|---|
| Labcorp buys Myriad prenatal, 19 Oct 2026 | $210M plus stock [R] [Myriad][myg] | **1.3** on about $160M [I] |
| Abbott buys Exact Sciences, closed March 2026 | $23B with debt [S] [Medtech Dive][exas] (extract) | about 7.7 on $3B [I] |
| Tempus buys Personalis, closed 1 Dec 2026 | $1.5B [S] [Medtech Dive][psnl] (extract) | about 17 on Q2 x 4 [I] |
| Swiss Rockets buys Complete Genomics | about $50M [S] [Bloomberg][cg] (extract) | MISSING |

The market pays for cancer blood tests, not for shrinking prenatal labs. Myriad's unit was falling 12%, so 1.3 is a floor, not a match. [I]

## F. Costs, tax and capital needs

- Stock pay: $15.9M in 2025, $24.4M in 9M 26, $9.7M in Q3 26. Unbooked: $82.0M options, $19.5M restricted shares. [R] [accounts][xb], [R14][r14]
- Depreciation $6.9M and capital spending $8.9M in 2025; spending $12.5M in 9M 26. [R] [accounts][xb]
- Tax losses: $147.0M federal, no expiry; $67.9M state and city. Ownership-change limits may apply. [R] [10-K][k25]
- New oncology lab in Union City: 62,659 sq ft, 12 years from August 2027, $46.7M base rent. Landlord pays up to $12.5M of fit-out. [R] [8-K][lease]
- Lab can handle at least four times today's volume with modest spending. [G] [Q3 25][q325]

## G. Customers, suppliers and government

- Almost all sales are in the US. No state split. [R] [R8][r8]
- SEC staff asked for revenue by payer group. The company answered that groups behave alike, so it would not split them. [R] [SEC letter][cl1]
- Risk factor: it gets "subpoenas from government authorities for records involving Medicaid patients". [R] [10-K][k25] The Q3 10-Q still says no formal proceeding has begun and no matter is material. [R] [10-Q][full]
- **Supply:** the 10-K admits sole or single-source suppliers for sequencers and reagents, names none, and calls Illumina a competitor. Changing one could take 1 to 9 months. [R] [10-K][k25]
- The short report says a federal test registry lists Illumina and Complete Genomics among its vendors. [Allegation] [Report][fp] Complete Genomics is Chinese-owned until its sale closes. I found no proof that it has. [S] [Bloomberg][cg]

## H. Management, owners and insiders

| Holder, 31 March 2026 | Votes |
|---|---|
| Founder and president David Tsao | 32.2% |
| Founder and chief executive Oguzhan Atay | 31.1% |
| Hummingbird Ventures (17.0% of Class A at 30 Nov) | 7.2% |
| Neotribe Ventures | 4.0% |

[R] [Proxy][proxy], [13D/A][d13]

- **No insider has bought in the market.** Six officers sold about $52M from June to December 2026: Atay $26.7M, Tsao $13.1M. [S] `raw/fmp_insider_trades.json` The report says $58.5M. Most sales appear pre-planned; I did not check each form.
- New sale plans signed 25 August to 8 September cover up to 213,720 shares and options, to March 2027. [R] [R19][r19]
- Hummingbird handed 639,030 shares to its investors on 30 November. [R] [13D/A][d13] Those can now be sold.
- **Controls:** three material weaknesses "were not remediated as of September 30, 2026": too few accounting staff, debt and warrant accounting, and who can post journal entries. [R] [10-Q][full] That matters more when revenue rests on estimates of what payers will pay.
- Auditor PwC since 2022. Fees $3.1M in 2025. [R] [Proxy][proxy]

## I. Rivals

| Company | Latest quarter | Price to sales (LTM) |
|---|---|---|
| **Natera** | Revenue $794M, +34%. 1.09M tests, of which 339,500 cancer. Rest +10% [R]/[I] [Release][ntr] | 15.7 |
| **Labcorp** | Owns MaterniT; buying Myriad prenatal [R] [Myriad][myg] | 2.1 |
| **Myriad** prenatal | $39.3M, -12%. 138,000 tests, -11%. About $285 a test [R]/[I] [Release][myg] | 0.7 |
| **Guardant** | Cancer $231M, +25%, on 117,000 tests, +58% [R] [Release][gh]. Per test $1,977 v $2,490 [I] | 18.7 |
| **Tempus** | $411.5M, +23%. Cancer units +32%. MRD about 12,000 tests, +300% [R] [Release][tem] | 8.0 |
| **Caris** | $275.4M. 61,500 cases, +21%. Gross margin 66% [R] [Release][cai] | 4.6 |
| **BillionToOne** | $123.0M, +47%. 206,000 tests. Gross margin 71% | 10.3 |

Multiples: [stockanalysis][st] pages, 24 December. [S] Others: NeoGenomics 3.0, Veracyte 4.8, CareDx 8.7, Adaptive 17.3. Foundation Medicine is inside Roche: MISSING.

- **Whom it beats:** about half of new accounts come from one unnamed rival. [G] [Q3][q3] Myriad's decline fits, and so does Invitae's exit. [I]
- **Whom it could lose to:** Natera. It launched a 21-gene single-gene NIPT in January 2026. [S] [Natera][ff] (extract) On 1 December management said it welcomes that competition. [G] [Piper][pip]
- **In health systems it loses on breadth.** It had no expanded carrier panel until 2026. [G] [Stifel][sti]
- **Losers in the field:** Progenity shut its prenatal lab in 2021 after settlements. Invitae went bankrupt in 2024. [S] (extracts: [Progenity][progx], [Invitae][inv])

### Medical evidence

| Test | Evidence | Weak point |
|---|---|---|
| Single-gene NIPT | Prospective, 2,212 pregnancies: finds 94.4%, 99.5% correct negatives. Green Journal, Aug 2026 [G] [Q3][q3] | ACOG did not recommend this type of test in its 2022 statement [S] [ObG Project][acog] (extract). I found no newer change |
| Cystic fibrosis | 100% in a 2025 journal study [G] | Colorado doctors reported three misses. The company said 13 in about 650,000 pregnancies [S] [GenomeWeb][gwcf] (extract) |
| RhD and antigens | Backed by 2024 ACOG updates [G] [Prospectus][b4] | Niche |
| Northstar Select | 51% more small mutations than rivals, own head-to-head [G] [Q4][q425] | Company-run |
| Northstar Response | Agreed with a tissue-based test in 67 of 71 pairs [G] [Q3][q3] | Report says 21 pairs were dropped; counting them gives 73% [Allegation] [Report][fp] |
| Northstar Clear | 96% agreement in bowel cancer; detects 30 parts per million [G] [Release][clear] | An internal white paper. No coverage. No outcome trial |

**Rules:** the FDA's plan to regulate lab-made tests was struck down and withdrawn. These tests are not FDA approved. [R] [10-K][k25], [Release][clear]

## J. Bull and bear

### The short report, claim by claim

Fuzzy Panda Research, 18 November 2026. **The author is short the shares and gains if they fall. Everything in the first column is an allegation.** [Report][fp] The company "categorically rejects" the report, says its practices follow the law and that it is weighing legal action. [G] [Reply][resp]

| Alleged | Company's answer | What filings and records show |
|---|---|---|
| **Tennessee.** The state referred the company to its Medicaid fraud unit in 2024 after 11 tips. All 53 claims reviewed lacked support. The author infers the case is still open | Nothing on Tennessee, on 18 Nov or since | **I found no public case, charge or state statement.** The 10-K discloses Medicaid subpoenas in general terms and no Tennessee matter. Only the short seller has shown the papers |
| **Unlisted codes** paid $2,380 on average in Tennessee, against $62 to $343 | None | Nationally such codes averaged $244 and were 6% of its 2024 Medicaid payments. High next to rivals at 1%, small in dollars ($2.4M) [I] [HHS][hhs] |
| **Too many carrier tests.** Michigan ratio 88% v 32% Natera and 31% Myriad | Michigan compares unlike codes. Rivals split small and large panels. Many Medicaid patients were never screened before [G] [Piper][pip] | Partly fair. Adding large panels lifts rivals from about 50% to about 58%. BillionToOne is still 82% [I] [HHS][hhs]. Its test reads the baby each time, so repeats have some logic. [I] Michigan does not cover its carrier screen |
| **22q test bundled in** more often: Texas 51% v 26% Natera and 14% Myriad | None | Nationally, 2024, 22q lines (81422) per NIPT were 12%, 12% and 9%. Texas alone not testable [I] [HHS][hhs] |
| **Penalties above $1.2B** | None | The author's own "back of the envelope". Assumes 56,774 false claims at the average penalty. No record supports the count |
| **80% of EBITDA and 20% of sales at risk** ($73M, $88M) | None | Medicaid was 25% to 41% of sales in 2023 and 2024, so exposure of this order is possible. That part of it is improper is unproven [I] |
| **Capped patient bills** of $99 to $349 with no income check; payments for blood draws | "Practices comply with law" | Not testable from public records |
| **Insurers pushed back.** Ambetter stopped paying 0449U in 2026; Elevance once paid $9.12 at the median | None | Not verified. Elevance's Anthem is now in network [G] [Q1][q1] |
| **Missed cases**, up to "120" by an unnamed expert; a suit over a missed trisomy 18; claims about a fetal-sex test | None found on these | Company count for cystic fibrosis was 13. The rest I could not verify |
| **Slow collection** | Codes are loading at a new payer [G] [Q2][q2] | **True.** Section B |
| **Insiders sold and plan more** | None | **True** in kind: about $52M [S], plans in [R19][r19] |

Law firms advertise "investigations". I found no shareholder suit filed by 20 December. [S] [Rosen][rosen]

### What similar cases cost

| Company | Amount | Conduct alleged |
|---|---|---|
| Progenity, 2020 | $49M, of which $19.4M Medicaid and Veterans. Plus insurers: UnitedHealthcare $30M, Aetna $15M, Cigna $12M [S] [Justice][dojp] (extract); [R] [10-K][prog] | Wrong code for NIPT; doctor payments |
| Natera, 2018 | $11.4M, of which $0.8M to states [S] [Justice][dojn] (extract) | Wrong code, denied |
| Myriad, 2019 | $9.1M, not prenatal [S] [G2][g2] (extract) | Medicare codes, denied |

So settlements ran from $9M to about $106M with insurers. BillionToOne has $561.5M of cash. **The larger risk is not the fine. It is losing Medicaid payment or price.** Progenity closed its prenatal lab the next year. [I]

### Illumina patent suit

Filed 7 May 2026 in Delaware, No. 1:26-cv-00531. Patents 10,612,096, 12,139,760 and 12,435,373, on measuring the baby's share of DNA and reading variants in mixed DNA. Unity is accused. The company moved to dismiss on 23 October and has booked nothing. [R] [R11][r11], [S] [docket copy][dock]

Yardsticks: a Texas jury gave Ravgen about $273M from Labcorp and $57M from Natera over prenatal patents. [S] (extracts: [Bloomberg Law][rav]) A royalty of 5% on prenatal sales would be about $20M a year. [I] That rate is my assumption. A sales ban would hit 85% of revenue.

### Strongest bull case

- It grew from $8.1M (2021) to $437M LTM and makes money. Natera and Guardant still lose money. [R]
- Unpaid tests are the hidden price rise. Single-gene NIPT is paid about 20% of the time. Coverage could add 20% to revenue. [G]
- Health systems are 60% of the market and nearly untouched.
- Oncology nearly doubled, before Medicare covers Response and before Clear.
- Net cash is about $480M. Invitae left prenatal testing and Myriad is leaving.

### Strongest bear case

- Medicaid was a quarter or more of 2024 sales, and one state is alleged to have referred it for fraud. The company has not said yes or no.
- Growth in tests fell from 47% to 25% in three quarters while selling costs rose 56%.
- Receivables grew 112% in nine months; revenue in Q3 was 28% above Q4. Accounting controls are weak by its own words.
- Cancer testing is crowded. Guardant's volume grew 58% on a falling price per test.
- MRD is late. Natera did about 316,000 such tests in one quarter. [R] [Slides][nt]
- Founders have 63% of votes and are selling.

### Could it be several times larger?

| Piece | Real | Talk |
|---|---|---|
| Prenatal | $424M a year now, share gains | Company's own market is $2.5B |
| Cancer choice and response | $68M a year now | $21B market claim |
| Leftover cancer (Clear) | On sale since 15 Dec 2026 | $30B claim. No coverage, price or outcome data |
| Early detection | Nothing in development when it listed; now "groundwork" | $50B claim |

[Prospectus][b4], [SEC letter 2][cl2], [Q3][q3], [Release][clear]

## K. Dates

| When | What | Could change |
|---|---|---|
| Mid January 2027 | J.P. Morgan conference [S] [notice][jpm27]. In 2026 it gave guidance there | 2027 sales outlook |
| About early March 2027 | Q4 results, 10-K (last year 4 and 11 March) | Material weaknesses; days to collect; Medicaid wording |
| Any time | Medicare on Northstar Response | Oncology price, about $1,644 a test |
| 31 March 2027 | Stopgap on Medicare lab cuts ends. A House bill would extend to 31 Dec 2027 [S] [ADLM][adlm] | Its main code up over 100%; aneuploidy down up to 15% a year |
| Q1 to Q2 2027 | Epic ordering brings volume [G] | Health-system thesis |
| H1 2027 | First Unity Confirm readouts [G] | New product |
| March 2027 | Insider sale plans end | Supply of shares |
| 2027 | Ruling on motion to dismiss, Illumina. No date | Royalty or ban |
| Early 2027 | Labcorp closes Myriad prenatal | Stronger rival, or accounts in play |
| 1 Jan 2027 on | Medicaid work rules start; pregnant women exempt [S] [Georgetown][ccf] (extract). States are cutting provider pay | Medicaid price |
| Aug to end 2027 | New oncology lab | Cost ahead of volume |
| Undated | Any Tennessee action; any shareholder suit | See J |

## L. Unit economics and drivers for the model

| Q3 2026, per test | Prenatal | Oncology |
|---|---|---|
| Revenue | about $549 | about $1,066 |
| Gross margin | 75% | 45% |
| Gross profit | about $410 | about $480 |

[I] on the analyst's 190,000 split, margins from [Q3][q3]. Weak: the split is not disclosed.

These are starting points, not forecasts. [I] unless linked above.

| Driver | Today | Bear | Base | Bull |
|---|---|---|---|---|
| Prenatal tests, 2027 growth | about 17% to 20% | 8% | 15% | 22% |
| Prenatal share, end state | about 20% claimed | 20% | 28% | 38% |
| Prenatal price per test | about $509 before prior-period revenue | -4% a year | +2% a year | $750 by 2032 |
| Medicaid | 25% to 41% of sales, 2023-24 | half lost or repaid | small settlement | no action |
| Prior-period revenue, yearly | $28M LTM | 0 | $10M | $20M |
| Oncology tests, 2027 growth | not disclosed | 50% | 90% | 130% |
| Oncology price per test | about $1,066 | $900 | $1,200 | $1,700 |
| MRD revenue starts | launched | never material | 2029 | 2028 |
| Gross margin, end state | 71% | 62% | 70% | 75% |
| Operating margin, end state | 10% LTM | 10% | 22% | 30% |
| Shares, yearly growth | about 2% to 3% | 4% | 2.5% | 1.5% |
| Legal cost | none booked | $150M plus royalty | $30M | 0 |

**Ceiling check.** 3.6M births at $800 is $2.9B a year for every US birth. At 28% share it is about $800M. [I]

## Is it still a frontier growth company? What would "ten times bigger" need?

**Yes in growth, only partly in kind.** Sales rose 47% and the counting method is real. But 85% of revenue is prenatal testing, a finite and mostly state-and-insurer-priced market. The frontier part, cancer, is 14% of sales and faces larger rivals.

| Value [I] | Equity | Sales needed at 25% margin, 20x earnings, 25% tax |
|---|---|---|
| Today | $5.1B | $1.35B, 3 times LTM |
| 3 times | $15.2B | $4.0B, 9 times LTM |
| 10 times | $50.5B | $13.5B, 31 times LTM |

Ten times cannot come from pregnancy: every US birth at full price is $2.9B. It would need about a fifth of the company's whole claimed cancer market outside early detection ($51B), or a screening test that does not exist yet. **A two- to three-fold rise needs oncology and MRD to work. Ten-fold is not supported by the evidence here.**

[px]: https://stockanalysis.com/api/symbol/s/blln/history?range=1Y&period=Daily
[st]: https://stockanalysis.com/stocks/blln/statistics/
[fc]: https://stockanalysis.com/stocks/blln/forecast/
[xb]: https://data.sec.gov/api/xbrl/companyfacts/CIK0002070849.json
[k25]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000017/blln-20251231.htm
[q10]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/blln-20260930.htm
[full]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/0002070849-26-000082.txt
[r8]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/R8.htm
[r11]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/R11.htm
[r13]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/R13.htm
[r14]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/R14.htm
[r19]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/R19.htm
[r27]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000082/R27.htm
[rel3]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000078/a991blln-earningspressrele.htm
[rel4]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000013/a991blln-earningspressrele.htm
[b4]: https://www.sec.gov/Archives/edgar/data/2070849/000119312525270155/d903739d424b4.htm
[cl1]: https://www.sec.gov/Archives/edgar/data/2070849/000095012325007487/filename1.htm
[cl2]: https://www.sec.gov/Archives/edgar/data/2070849/000207084925000001/filename1.htm
[proxy]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000024/blln-20260421.htm
[lease]: https://www.sec.gov/Archives/edgar/data/2070849/000207084926000042/0002070849-26-000042.txt
[d13]: https://www.sec.gov/Archives/edgar/data/2070849/000110465926134451/xslSCHEDULE_13D_X02/primary_doc.xml
[q325]: https://stockanalysis.com/stocks/blln/transcripts/484229-q3-2025/
[q425]: https://stockanalysis.com/stocks/blln/transcripts/529049-q4-2025/
[q1]: https://stockanalysis.com/stocks/blln/transcripts/540610-q1-2026/
[q2]: https://stockanalysis.com/stocks/blln/transcripts/661649-q2-2026/
[wf]: https://stockanalysis.com/stocks/blln/transcripts/745781-wells-fargo-21st-annual-healthcare-conference/
[q3]: https://stockanalysis.com/stocks/blln/transcripts/728319-q3-2026/
[ubs]: https://stockanalysis.com/stocks/blln/transcripts/789703-ubs-global-healthcare-conference/
[sti]: https://stockanalysis.com/stocks/blln/transcripts/789713-stifel-2026-healthcare-conference-2026/
[pip]: https://stockanalysis.com/stocks/blln/transcripts/806516-piper-sandler-38th-annual-healthcare-conference/
[hhs]: https://opendata.hhs.gov/datasets/medicaid-provider-spending/
[fp]: https://fuzzypandaresearch.com/billiontoone-undisclosed-fraudulent-deductible-capping-medicaid-inappropriate-billing/
[resp]: https://finviz.com/news/424859/billiontoone-responds-to-inaccurate-and-misleading-short-seller-report
[rosen]: https://www.newsfilecorp.com/release/329346/ROSEN-RECOGNIZED-INVESTOR-COUNSEL-Encourages-BillionToOne-Inc.-Investors-to-Inquire-About-Securities-Class-Action-Investigation-BLLN
[clear]: https://finviz.com/news/433534/billiontoone-launches-northstar-clear-an-ultrasensitive-tissue-free-mrd-test-with-proven-performance-against-both-exome-and-genome-based-tissue-informed-testing
[jpm27]: https://www.globenewswire.com/news-release/2026/12/22/3425919/0/en/billiontoone-to-participate-in-the-45th-annual-j-p-morgan-healthcare-conference.html
[adlm]: https://myadlm.org/cln/The-Lab-Advocate/2026/December/Congress-advances-healthcare-extenders-package-as-laboratory-funding-priorities-remain-unresolved
[ccf]: https://ccf.georgetown.edu/2026/07/17/medicaid-work-reporting-requirements-how-will-states-protect-coverage-for-pregnant-and-postpartum-women/
[cdc]: https://www.cdc.gov/nchs/products/databriefs/db571.htm
[dock]: https://ipverse.greyb.com/litigations/illumina-inc-v-billiontoone-inc--ded--1-26-cv-00531
[rav]: https://news.bloomberglaw.com/ip-law/fed-cir-upholds-ravgen-dna-test-patent-challenged-by-labcorp
[prog]: https://www.sec.gov/Archives/edgar/data/1580063/000156459021014182/prog-10k_20201231.htm
[progx]: https://www.biospace.com/progenity-launches-strategic-transformation-into-biotech-company-eliminating-costs-of-progenity-genetics-lab-and-focusing-on-robust-innovative-r-and-d-pipeline
[inv]: https://www.mobihealthnews.com/news/genetic-testing-company-invitae-files-bankruptcy
[dojp]: https://www.justice.gov/usao-sdny/pr/acting-manhattan-us-attorney-announces-49-million-settlement-biotech-testing-company
[dojn]: https://www.justice.gov/usao-wdky/pr/california-genetic-testing-service-pays-11-million-resolve-false-claims-allegations
[g2]: https://www.g2intelligence.com/myriad-genetics-pays-9-1-million-to-settle-hereditary-cancer-test-false-billing-claims/
[myg]: https://www.sec.gov/Archives/edgar/data/0000899923/000162828026070135/ex991mygn-xearningsrelease.htm
[ntr]: https://www.sec.gov/Archives/edgar/data/0001604821/000160482126000032/ntra-20260930xex991.htm
[nt]: https://www.sec.gov/Archives/edgar/data/0001604821/000160482126000032/ntra-20260930xex992.htm
[gh]: https://www.sec.gov/Archives/edgar/data/0001576280/000157628026000043/gh-09302026xexhibit991.htm
[tem]: https://finviz.com/news/413037/tempus-reports-third-quarter-2026-results
[cai]: https://finviz.com/news/415814/caris-life-sciences-reports-third-quarter-2026-financial-results-and-increases-2026-revenue-guidance
[ff]: https://www.natera.com/company/news/natera-launches-21-gene-fetal-focus-single-gene-nipt-powered-by-ultra-sensitive-linkedsnp-technology/
[acog]: https://www.obgproject.com/2022/02/13/acog-guidance-on-using-nips-for-screening-for-single-gene-disorders/
[gwcf]: https://www.360dx.com/molecular-diagnostics/cystic-fibrosis-false-negatives-spark-clinician-concern-around-billiontoones
[exas]: https://www.medtechdive.com/news/abbott-acquire-exact-sciences/806020/
[psnl]: https://www.medtechdive.com/news/tempus-to-buy-cancer-test-maker-personalis-for-15b/825684/
[cg]: https://www.bloomberg.com/news/articles/2026-02-24/china-s-mgi-tech-to-divest-us-subsidiary-citing-geopolitics
