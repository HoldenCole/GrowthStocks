# 3-D Matrix (7777, Tokyo Growth): research dossier

As of 26 Dec 2026. Share price ¥342 (25 Dec close). [R] [Price file][px] Accounts are in yen under Japanese GAAP. The year ends 30 April, so **FY2027 = May 2026 to April 2027**. H1 = May to October. Nothing is converted unless marked.

Labels: [R] reported by the company, a government, an exchange or a journal. [G] management guidance, estimate or claim. [C] consensus. [I] my inference or sum. [S] secondary source.

Data files: `processed/accounts.csv` (1,914 rows, all three statements, FY2021 to H1 FY2027, with page), `processed/accounts_checks.csv` (276 checks, none failed), `processed/quarters_derived.csv` (single quarters by subtraction, [I]), `processed/segments.csv`, `processed/facts.csv`, `processed/industry_peers.csv`, `raw/pdf_manifest.csv` (links and hashes; PDFs stay local). Full-year accounts are audited. The totals I spot-checked in the results notices match the audited reports. The half-year is reviewed by the auditor (Grant Thornton Taiyo); first and third quarters are not audited.

The product: a clear gel made of RADA16, a man-made peptide of 16 amino acids. It turns solid when it touches blood. Names: PuraStat (stomach and bowel), PuraGel / PuraSinus (ear, nose, throat), PuraBond (surgery). "ESD" and "EMR" = cutting a growth out of the gut wall through an endoscope.

## The 10 facts that matter most for valuation

1. **Fully diluted shares are about 138.8M, 8.4% above the 128.0M outstanding.** [I] No convertible bond is left. [R] One hedge-fund warrant (8.62M shares at ¥124, to 20 Jul 2028) makes up most of it. [R] [Half report][hr] [Annual report FY2026][ar26] The dilution doubt is mostly solved.
2. **But the share count has grown 2.9 times in five years.** 44.4M in April 2021 to 128.0M in April 2026. Every new share came from a warrant, option or convertible bond. [R] [FY2022 report][ar22] [FY2026 report][ar26] The past two years' average issue price was ¥117 and ¥178. [I]
3. **The 81% fall in pre-tax profit is a currency entry, not trading.** H1 currency result swung from a gain of ¥1,668M to a loss of ¥845M. [R] [H1 results][h1] Equity rose ¥878M from the opposite entry, so owners lost nothing. [I]
4. **Operating profit is real but the plan does not extrapolate it.** H1: ¥1,231M, 18.3% of sales. That is 74% of the full-year plan of ¥1,652M, which was not raised. [R]/[G] [H1 results][h1] Some costs moved into H2. [R]
5. **The US is the whole story.** H1 US sales +75%; Europe −4%; Japan −12%; other +28%. US = 67% of sales. [R] [H1 results][h1] In dollars the US grew about 72%. [I]
6. **Cash went the other way.** H1 operating cash flow was −¥649M, because stock rose ¥1,328M and tax took ¥564M. [R] [H1 results][h1] Stock equals about 620 days of cost of sales. [I]
7. **The basic RADA16 patents have run out or are running out.** The listed MIT patents ended 2022 to January 2026. [R] [FY2021 report][ar21] The company's own patent on RADA16 for bleeding had a 2025 end date, was revoked in Europe and lapsed in Japan. [S] [Europe][gpE] [Japan][gpJ] The next peptide (IEIK13) is covered to 2031–2036 in the US. [S] [US 10,576,123][gp1] [US 12,115,264][gp2]
8. **The best trial for prevention failed.** PURPLE (Germany, 232 patients) was stopped early: late bleeding 11.7% with the gel, 6.3% without. [R] [Gut 2025][purple] A 2026 pooled study also found no benefit for prevention. [R] [Surg Endosc][meta] For stopping live oozing, the evidence is good. [R] [PROTECT-EST][protect]
9. **The step beyond bleeding is late in the US.** The gut wound-healing filing of May 2025 was moved to the longer De Novo route after talks with the FDA, and is not yet refiled. [R] [Q1 FY2026 results][q1f26] [H1 results][h1]
10. **EV is ¥42.3B, 3.3 times twelve-month sales and 19 times operating profit** (3.5 times sales fully diluted). [I] The nine peers' middle value is 3.8 times. [I] [Peer table](#i-industry-rivals-patents-and-trials)

## MISSING

| Item | What was tried |
|---|---|
| MIT royalty rate, any minimum fee, remaining life of the licence | Six annual reports, business plan decks, Arch Therapeutics 10-K FY2021 (two of four parts read). Licence runs until all licensed patents end or are dropped |
| US price per syringe | Papers, search. A review gives $250 / $430, but these equal the UK pound figures, so I do not trust the unit. The company says US prices are being raised; no number |
| US sales split between gut and ear-nose-throat; any sales split by use; heart sales | Results notices, decks, talk transcripts. Only growth rates are given |
| Number of sales staff | Only "sales per rep" growth is given |
| Repeat rate as a number | Only "orders per site at or above last year" |
| Breakdown of about ¥625M of the ¥845M currency loss | Company names only the €20M loan (¥220M). My estimate is in section A |
| Name of the main peptide powder maker in legal filings | Annual report says "a long-time contract maker". A 2025 management talk and the 2026 deck name CPC |
| Patent end dates in the last five annual reports | The table was dropped after FY2021. Dates above come from Google Patents, not a legal opinion |
| US status of the RADA16 purity patent | Listed as "pending" in 2021; not found as granted |
| Current stake of Heights Capital after 9 Mar 2026 | No later large-holder report seen |
| Analyst consensus | None exists: zero analysts. FMP estimates refused on the current plan |
| Definition behind "about 880 regular users" (700 in July) | Not given. 128 new accounts do not explain a rise of 180 |
| Sales of Cook Hemospray and Olympus EndoClot | Not split out by the makers |
| Europe insurance price and Australian list price now | Search only; no file found |

## A. Accounts

**Years (¥M).** [R] Sources: results notices in `accounts.csv`. Margins [I].

| | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | H1 FY26 | H1 FY27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sales | 1,024 | 1,506 | 2,314 | 4,589 | 6,934 | 10,886 | 4,808 | 6,712 |
| Growth | | 47% | 54% | 98% | 51% | 57% | 47% | 40% |
| Cost of sales | 719 | 845 | 1,026 | 1,502 | 2,510 | 2,314 | 1,104 | 1,312 |
| Gross margin | 29.8% | 43.9% | 55.7% | 67.3% | 63.8% | 78.7% | 77.0% | 80.5% |
| R&D | 785 | 685 | 452 | 556 | 498 | 640 | 322 | 435 |
| Selling and admin | 2,168 | 2,713 | 3,995 | 4,648 | 5,083 | 6,596 | 3,022 | 3,735 |
| **Operating profit** | −2,649 | −2,737 | −3,158 | −2,117 | −1,156 | **1,336** | 361 | **1,231** |
| Operating margin | −259% | −182% | −136% | −46% | −17% | 12.3% | 7.5% | 18.3% |
| Currency gain or loss | 743 | 899 | 853 | 2,345 | −1,129 | 2,662 | 1,668 | −845 |
| Net profit | −2,013 | −1,895 | −2,446 | −256 | −2,501 | 4,156 | 1,702 | 128 |
| Operating cash flow | −3,250 | −2,903 | −4,585 | −1,900 | −1,714 | 397 | −38 | −649 |

[FY2026][fy26] · [FY2025][fy25] · [FY2024][fy24] · [H1 FY2027][h1]. FY2025 cost of sales includes ¥620M of stock written down; without it the gross margin was about 73%. [I] [FY2025 report][ar25]

**Single quarters (¥M).** [I] By subtraction.

| | Q1 26 | Q2 26 | Q3 26 | Q4 26 | Q1 27 | Q2 27 |
|---|---:|---:|---:|---:|---:|---:|
| Sales | 2,195 | 2,613 | 2,538 | 3,540 | 3,225 | 3,487 |
| Gross margin | 76.5% | 77.5% | 78.7% | 81.1% | 80.1% | 80.8% |
| Operating profit | 10 | 351 | 347 | 628 | 495 | 736 |
| Margin | 0.4% | 13.4% | 13.7% | 17.8% | 15.3% | 21.1% |
| Currency | 938 | 730 | 385 | 609 | −149 | −696 |
| Net profit | 766 | 936 | 652 | 1,802 | 303 | **−175** |

Management calls Q4 FY2026 a one-off peak. [G] [July Q&A][qa7] So Q2 FY2027 sales were still below that peak. The company books a foreign unit's year-to-date sales at the rate on the last day of the period. [R] [FY2026 report][ar26] So single quarters mix rates.

### Why pre-tax profit fell 81% while operating profit rose 3.4 times

| ¥M | H1 FY26 | H1 FY27 | Change | Lasting? |
|---|---:|---:|---:|---|
| Operating profit | 361 | 1,231 | +870 | Yes, less costs moved to H2 |
| Currency | +1,668 | −845 | **−2,513** | No. Can swing either way every half |
| Interest expense | −13 | −10 | +4 | Tiny; bonds are gone |
| Other, impairment, warrant items | −32 | −5 | +26 | No |
| **Pre-tax profit** | 1,983 | 371 | −1,613 | |
| Income tax | −282 | −243 | +39 | **Yes**. US unit now earns taxable profit |
| **Net profit** | 1,702 | 128 | −1,574 | |

[R] [H1 results][h1]; last column [I].

- The parent lends to its foreign units in euros and dollars. A stronger yen cuts the yen value of those loans. The euro went from ¥187.36 to ¥176.37 in the half. [R] [H1 results][h1]
- The company names ¥220M on a €20M loan. [R] [H1 results][h1] The rest is not explained. My estimate: the French unit had negative equity of ¥11.1B in April, about €59M. [R] base [FY2026 report][ar26] Funding of that size times ¥11 per euro is about ¥650M. The dollar loan adds about ¥90M. That covers most of the ¥845M. [I]
- No cash moved. The company says so. [R] [FY2026 talk][lm26] The mirror entry of +¥878M went straight to equity. [R] [H1 results][h1]
- There is no hedge. The company looked at repayment, new capital structure and hedging, and "cannot yet name" a workable step. [R] [July Q&A][qa7]
- Warrants are not marked through profit each quarter. Only lapsed ones give a gain (¥233M in FY2026, ¥2M in H1). [R] [FY2026][fy26]
- Without currency, H1 pre-tax profit was about ¥1,215M and net about ¥970M, or ¥7.6 a share. [I] FY2026 profit of ¥4,156M was the opposite: currency plus a ¥552M deferred tax gain. [R] [FY2026][fy26]

**Balance sheet, 31 Oct 2026 (¥M).** Cash 2,111; trade receivables 2,967; stock 4,438 (finished goods 2,870, up from 1,366 in April); total assets 10,447; short-term loans 600; total net assets 7,829; past losses still 21,982. [R] [H1 results][h1] [Half report][hr] Equipment is written off each year as impairment (¥41M in FY2026), so depreciation is almost nil. [R] [FY2026][fy26]

## B. Drivers

**Sales by area (¥M).** [R] [H1 results][h1] [FY2026][fy26] [FY2025][fy25] [FY2024][fy24]

| Area | FY2023 | FY2024 | FY2025 | FY2026 | H1 FY26 | H1 FY27 | Growth |
|---|---:|---:|---:|---:|---:|---:|---:|
| US | 307 | 1,527 | 3,152 | 6,249 | 2,584 | 4,525 | +75% |
| Europe, Middle East | 1,156 | 1,700 | 2,052 | 2,595 | 1,242 | 1,192 | −4% |
| Japan | 457 | 902 | 1,234 | 1,256 | 646 | 567 | −12% |
| Other, mostly Australia | | 460 | 493 | 783 | 334 | 426 | +28% |

FY2026 areas were redrawn slightly; H1 FY26 is on the new basis.

**Currency.** [I] Year-to-date yen divided by the period-end rate:

| US sales | Q1 26 | Q2 26 | Q3 26 | Q4 26 | Q1 27 | Q2 27 |
|---|---:|---:|---:|---:|---:|---:|
| $M | 7.8 | 9.0 | 9.7 | 12.5 | 13.3 | 15.5 |

FY2025 $22.1M, FY2026 $39.0M (+76%, against +98% in yen). H1 FY2027 about +72% in dollars. Group growth at constant rates in H1 was about 37%, against 39.6% reported. So the weak yen helped FY2026 a lot and H1 a little. Rates: company figures and [ECB][ecb].

**US (direct sales force).** [R]/[G] [H1 results][h1] [November Q&A][qa11] [July Q&A][qa7]
- About 4,500 hospitals do gut endoscopy. About 880 use the gel regularly (700 in July).
- New accounts: 128 in Q2, 100 in Q1, 88 a quarter on average last year.
- About 90 contracts with buying groups and hospital chains. They open about 1,000 more sites. They do not promise sales. Hospital committees take about six months, sometimes years.
- Sales per rep +70% on the year. From FY2027 each rep sells both gut and ear-nose-throat products.
- Company estimate of share: 20–25% of its market; 15–20% of EMR cases.
- Ear-nose-throat: "200% growth" in FY2026, but still small. It added one salesperson and raised its average price. [R] [FY2026 talk][lm26]
- In March 2026 management said selling was getting harder. [R] [Q3 talk][lm9m]

**Europe.** FUJIFILM Europe has sole rights in gut endoscopy: ¥1,456M, 13.4% of FY2026 sales. [R] [FY2026 report][ar26] Other uses are mostly sold direct. H1: Germany down; UK and Ireland up; ear-nose-throat +21%; Middle East far down; eight new urology hospitals. [R] [H1 results][h1]

**Japan.** Some prefectures refuse to pay hospitals' claims, so hospitals hold back. [R] [H1 results][h1] Share is already high, and new customers are smaller. [R] [FY2026 talk][lm26] Plan: ¥1.1B a year, flat to FY2029. [G] [Plan][plan]

**Heart.** Investment was stopped in FY2025. [R] [FY2025 talk][lm25] A ¥350M stock write-down covered the heart and ear-nose-throat products held in Europe. [R] Same source. PuraBond's heart use is no longer a driver. [I]

**Price per unit.**

| Place | Price | Date | Source |
|---|---|---|---|
| Japan, insurance price | ¥13,200 per mL; 4 mL limit per operation as a rule | Dec 2021 and 2026 | [R] [Ministry 2021][mhlw21] [Ministry 2026][mhlw26] |
| UK hospital | £250 for 3 mL, £430 for 5 mL | 2021 | [R] [Paper][uk21] |
| UK hospital | £450 for 5 mL | 2026 | [R] [Paper][uk26] |
| Australia, one hospital | $394 per use; Floseal $390 (currency not stated) | 2023 | [R] [Paper][aus] |
| US | MISSING | | |

Company list prices given to the ministry in 2021: £100, €145, €154 and A$184 per mL. [R] [Ministry 2021][mhlw21] Japan's price has not moved in five years. Australian prices were cut in steps to July 2024, then the product was moved to a cheaper class. [R] [Q3 FY2025 talk][lm9m25]

**Pipeline, by dates and proof.** See section K. The mid-term plan leaves out all new products. [G] [Plan][plan]

## C. Guidance, record and consensus

| ¥M | FY2027 plan | FY2028 target | FY2029 target |
|---|---:|---:|---:|
| Sales | 13,422 (+23%) | 16,143 (+20%) | 18,792 (+16%) |
| US | 8,590 (+37%) | 10,750 | 12,666 |
| Europe | 2,922 | 3,408 | 4,101 |
| R&D | 1,142 | 1,457 | 1,717 |
| Selling and admin | 7,903 | 8,956 | 10,083 |
| Operating profit | 1,652 (12.3%) | 2,546 (15.8%) | 3,250 (17.3%) |

[G] [FY2026 results][fy26] [Correction of 12 June][corr] [Plan][plan] The first print of selling cost (¥6,635M) was wrong and was corrected next day. Rates used: $1 = ¥160.40, €1 = ¥187.36.

H1 is 50% of planned sales and 74% of planned operating profit. The rest of the plan implies H2 sales of ¥6,710M, flat on H1, and operating profit of ¥421M. [I] That looks low, unless delayed costs are large.

**Record against first plan of the year.** [R] Results notices for each year; gaps [I].

| Year | Planned sales | Actual | Gap | Planned operating profit | Actual |
|---|---:|---:|---:|---:|---:|
| FY2023 | 3,652 | 2,314 | −37% | −1,694 | −3,158 |
| FY2024 | 3,708 | 4,589 | +24% | −1,524 | −2,117 |
| FY2025 | 6,040 | 6,934 | +15% | −1,009 | −1,156 |
| FY2026 | 9,283 | 10,886 | +17% | 400 | 1,336 |

[FY2022][fy22] · [FY2023][fy23] · [FY2024][fy24] · [FY2025][fy25]. Three sales beats in a row, but profit missed in three of the four years.

**Consensus: none.** Zero analysts and no target price. [C] [StockAnalysis][sa] Do not read the company plan as consensus.

## D. Shares, debt, holders, trading

**Fully diluted count.** [R] parts, [I] sums. [Half report][hr] [FY2026 report][ar26]

| Item | Shares | Strike ¥ | Ends | Holder |
|---|---:|---:|---|---|
| Outstanding, 31 Oct 2026 (same 10 Dec) | 127,997,935 | | | after 246 treasury |
| 36th warrant | 8,622,600 | 124 | 20 Jul 2028 | Heights Capital (hedge fund) |
| Options 16, 18, 22, 26 | 446,400 | 477–905 | Mar 2027–Jul 2030 | staff |
| Options 29, 32 | 393,000 | 321, 339 | Jul 2031, Jul 2032 | staff |
| Options 37, 41, 45 | 682,900 | 195, 148, 218 | Jul 2033–Jul 2035 | staff |
| Options 38, 40, 42, 43, 44 | 144,000 | 130–169 | Nov 2033–May 2035 | outside advisers |
| Option 46 ([July 2026][op46]) | 517,800 | 394 | Jul 2028–Jul 2036 | 1 director, 57 staff |
| Used in H1 FY2027 | −26,300 | | | |
| Convertible bonds | **0** | | | last one converted 24 Feb 2026 |
| **Fully diluted** | **138,778,335** | | | **+8.4%** |

- At ¥342 the treasury method gives about 133.9M shares. [I] All in-the-money strikes would bring in ¥1.35B. [I]
- The company's own count is 10.29M potential shares at June 2026, 7.4% of the total. [R] [Plan][plan] It is before option 46.
- Row-by-row series are in `facts.csv`.

**The one clause to watch.** The 36th warrant has a fixed price with no market reset. But if the company issues anything below ¥124, the strike drops to that price. While it is open, the company may not issue reset-price paper without the holder's written consent. The holder may not pass 9.9%. [R] [FY2026 report][ar26] Its strike started at ¥218 and fell to ¥124. [R] Same source. In FY2026 the holder used it for 4.0M shares (¥496M). [R] Same source.

**Five years of new shares.** [R] [FY2026 report][ar26] [FY2022 report][ar22]; average price [I].

| Year | New shares | Growth | Added to capital ¥M | Average ¥ |
|---|---:|---:|---:|---:|
| FY2022 | 10,715,149 | 24% | 2,476 | 231 |
| FY2023 | 9,253,134 | 17% | 2,249 | 243 |
| FY2024 | 17,256,200 | 27% | 2,286 | 132 |
| FY2025 | 28,652,697 | 35% | 3,343 | 117 |
| FY2026 | 17,678,475 | 16% | 3,141 | 178 |
| **Five years** | **83,555,655** | **2.9 times** | **13,496** | **162** |

All to one investor group, apart from staff options:

| Paper | Terms | Result |
|---|---|---|
| 27th warrant, Nov 2020 | Price resets with market | 5.50M shares, ¥1,327M, done [8 Jul 2021][w27] |
| 30th warrant and 4th bond, Aug 2021 | Reset at 90% of the lowest daily average; bond ¥800M at ¥311 | 6.50M shares, ¥1,484M, done [13 Oct 2021][w30] |
| 5th bond and 31st warrant, Apr 2022 | Bond ¥1,765M at ¥441, could fall to ¥184 | [Terms][cb5] Part repaid; rest replaced July 2025 |
| 6th bond and 33rd warrant, Sep 2022 | Bond ¥2,050M at ¥371, could fall to ¥155 | [Terms][cb6] Converted at ¥155 in FY2026: 9.92M shares |
| 7th bond and 34th warrant, Feb 2023 | Bond ¥500M at ¥239, floor ¥133; 90% reset | [Terms][cb7] Warrant 4.0M shares, ¥655M, done [18 Jul 2023][w34] |
| 8th bond, 35th and 36th warrants, Jun 2023 | Bond ¥661M at ¥179; 35th resets at 90% | [Terms][cb8] Bond repaid in cash. 35th: 12.67M shares, ¥1,663M, done [20 Dec 2023][w35] |
| 39th warrant, Mar 2024 | 26M shares; 90% reset, floor ¥69 | ¥2,902M at an average ¥112, done [20 Dec 2024][w39] |
| 9th bond, Jul 2025 | ¥1,103M at ¥294, no interest; replaced the 5th | [Terms][cb9] Converted by Feb 2026: 3.75M shares |

What to take from it: past owners paid for the losses. The need has now stopped, since the business earns a profit. But stock build-up is eating cash, and holders approved up to 800,000 more options in July. [R] [AGM result][agm]

**Debt.** ¥600M drawn. Resona line ¥500M, to 31 Oct 2027, unsecured. Terms: net assets of at least ¥500M and cash at least 1.2 times borrowings each quarter. SMBC overdraft raised to ¥1.0B, to 1 Nov 2027. [R] [Half report][hr] Net cash about ¥1.5B. [I]

**Going concern.** The warning was in the accounts for years and was removed on 11 June 2026. [R] [FY2026 results][fy26]

**Holders.** Individuals own 83.9%; 39,110 holders. Largest holder 2.2%. Foreign companies 5.8%. [R] [FY2026 report][ar26] [Half report][hr] Heights had 7.4% including unused warrants on 9 March 2026. [R] [FY2026 report][ar26] It had 12.1% before a cut reported in January. [S] [IR Bank][irb]

**Trading.** 52-week range ¥277 (20 Nov) to ¥793 (11 Mar 2026). Five-year low ¥97 (Aug 2024). Average day: 2.5M shares, ¥886M over 20 days. [R]/[I] [Price file][px] The stock fell 21% the day after Q3 results in March and 18% after the June plan. It rose 11% after the December report. [R] Same source. Price is 57% below the March peak. [I]

## E. Deals

No purchase or sale of a business was found in the last 24 months in the exchange notices I read. [I] Agreements that matter:

| Date | Deal | Terms |
|---|---|---|
| Jun 2022 | Fuso Pharmaceutical fills syringes in Japan under a new agreement | The old deal ended in July 2020; it kept filling in between. Price not given. [R] [Notice][fuso] |
| Dec 2021 | PharmPur (Germany) fills syringes | Second site. [R] [Q3 FY2022 results][fy22q3] |
| 2019 | FUJIFILM Europe, sole gut-endoscopy seller | [R] [FY2026 report][ar26] |
| Jul 2026 | TrillaMed, seller to US veterans' and military hospitals | No volume promised. [R] [November Q&A][qa11] |

## F. Costs, cash, tax

- **Gross margin 80.5% is at full cost of sales.** It covers powder, contract filling and stock losses. [R]/[I] The company called 78% its true level in June. [G] [FY2026 talk][lm26] Its plan uses 80%. [G]
- **Stock pay is small and is already in costs:** ¥24M in FY2026, ¥23M in H1. [R] [FY2026][fy26] [H1][h1] That is 0.3% of H1 sales. [I]
- **People are the main cost.** Pay was ¥2,922M of selling and admin cost in FY2026 (¥2,280M in FY2025). [R] [FY2026 report][ar26] Staff 129, going to 139. [G] [July Q&A][qa7]
- **Cash flow.** FY2025 −¥1,714M; FY2026 +¥397M; H1 −¥649M. [R] Management builds stock on purpose, citing political risk. [R] [FY2026 talk][lm26]
- **Investment** is under ¥50M a year. There is no plant. [R] [FY2026][fy26]
- **Tax.** Rate 30.6%. Past losses are worth ¥5.4B in future tax, of which only ¥552M is on the books. [R] [FY2026 report][ar26] The booked part is being used up: ¥159M of H1's ¥243M tax was non-cash. [R] [H1][h1]
- **US unit, FY2026:** sales ¥6,290M, ordinary profit ¥1,108M (17.6%). French unit: sales ¥2,604M, ordinary loss ¥241M, negative equity ¥11.1B. [R] [FY2026 report][ar26]

**Supply.** The company owns no factory. The peptide powder comes from one long-time contract maker; it is in talks with others. [R] [FY2026 report][ar26] Management named the maker as CPC (Chinese Peptide Company) in June 2025. [R] [FY2025 talk][lm25] A would-be second source failed: ¥220M of its powder was written off. [R] Same source. CPC also holds the China rights to the product. [R] [FY2021 report][ar21] So one Chinese supplier is a single point of failure, and could also know the product well. [I] The lead time from order to powder is about six months. [R] [2023 notice][cb8]

## G. Customers and places

- One customer above 10%: FUJIFILM Europe, 13.4% in FY2026, 18.3% in FY2025. [R] [FY2026 report][ar26]
- US sales go direct to hospitals, so no single buyer is named. HCA is cited as an example of a chain. [R] [November Q&A][qa11]
- Repeat use: orders per US site are at or above last year. [R] [H1][h1] No churn number. MISSING.
- US share of sales: 13% in FY2023, 57% in FY2026, 67% in H1. [I]

## H. Management and control

- A new president took over on 1 April 2026 and now runs the US closely. [R] [FY2026 talk][lm26] [July Q&A][qa7]
- Holders approved a takeover defense on 23 July 2026 with 82.0% in favor. It targets buyers of 20% or more. [R] [AGM result][agm] [Defense plan][def] For small holders this lowers the odds of a buyout premium. [I]
- Retirement pay for a leaving director passed with 71.5%, the weakest vote. [R] [AGM result][agm]
- In January 2024 the company lost ¥199M to a payment fraud. Someone posed as a supplier. [R] [FY2024 results][fy24] It says controls were tightened.
- A dispute with a former employee was settled for ¥12M in FY2026. [R] [FY2026][fy26]
- Dividends, buybacks and a US or Prime listing are "under study". [G] [July Q&A][qa7]

## I. Industry, rivals, patents and trials

**Market size.**

| Market | Size | Source |
|---|---|---|
| Gut endoscopy, products to stop bleeding, now | ¥41.9B world | [G] company estimate, [Plan][plan] |
| Same, not yet served | ¥104.3B | [G] same |
| Gut bleeding treatment devices | $0.89B in 2025, to $1.19B in 2031 | [S] [Mordor][mord] |
| All products to stop bleeding | ¥380B | [S] MarketsandMarkets 2020, in [Plan][plan] |
| Products against scar tissue | about ¥100B | [G]/[S] [Plan][plan] |
| Inflamed bowel drugs | $28.1B in 2025, to $50.3B in 2035 | [S] [GMI][gmi]; [Mordor][mordi] has $27.4B |

The company builds its gut estimate from 430,000 oozing bleeds a year in five European countries times its own price, scaled up to the world. [G] [Plan][plan] FY2027 planned sales of ¥13.4B already equal about a third of that "existing" market. [I] So the "several times more room" claim rests on the unserved part. [I]

**Rivals.** FDA product class QAU holds the direct gut rivals. [R] [openFDA][qau]

| Product | Seller | First US clearance | Note |
|---|---|---|---|
| Hemospray powder | Cook | May 2018 | New version June 2026. Recalls in 2019, 2020, 2023, 2024 and Aug 2026 (sticks to the scope). [R] [openFDA recalls][qrec] About $1,500–3,000 in 2022. [S] [Doctor's thread][tau] |
| EndoClot powder | Olympus sells it | Jan 2021 | About $1,200–1,500 plus a compressor. [S] [Thread][tau] |
| Nexpowder | Medtronic sells it; Nextbiomedical makes it | Sep 2022 | About $750. [S] [Thread][tau] Maker's sales about ₩11.9B in nine months of 2026, +10%. [S] [Medigate][nex] |
| Resolv | Hemostasis LLC | Jul 2024 | |
| **PuraStat** | 3-D Matrix | Jun 2021 | Clear gel; not for spurting bleeds |
| Floseal (Baxter); Surgicel, Surgiflo (Ethicon) | | | Open surgery. Far larger sales forces. [I] Floseal costs about the same per use. [R] [Paper][aus] |

- Powders are for hard bleeding and cloud the view. The gel is clear and suits slow oozing. [G] [Plan][plan] So the main rivals in daily use are heat tools and metal clips, which are cheap. A clip costs ¥3,000–10,000; 3 mL of gel costs ¥39,600. [R] [Japan paper][jpc]
- A second Japanese peptide gel (SPG-178, Menicon) is in its first human surgery trial. [R] [Protocol][spg]

**Patents.** [R] where from filings; [S] Google Patents, status there is not legal advice.

| Patent | Covers | Ends | Status |
|---|---|---|---|
| MIT set (US 7,713,923; 8,901,084; Japan, Europe) | Modified peptides | 25 Jun 2024 | ended. [R] [FY2021 report][ar21] |
| MIT US 7,846,891; 7,179,784; 7,671,258 | Nerve repair; detergent-like peptides | Oct 2023; Jul 2022; Jan 2026 | ended. [R] same |
| Own EP 3,031,466 | **RADA16 at 2–5% to stop bleeding** | 6 Jul 2025 | revoked after opposition. [S] [Link][gpE] |
| Own JP 5,730,828 | RADA16, purified | 6 Jul 2025 | lapsed, fee. [S] [Link][gpJ] |
| MIT and Hong Kong US 9,327,010, held by Arch | Peptides for bleeding | 25 Apr 2026 | expired. [S] [Link][gpA] |
| Own US 10,576,123 | IEIK13 peptide (NxPura) | 8 Sep 2031 | active. [S] [Link][gp1] |
| Own US 12,115,264 | Heat sterilizing of IEIK13 | 4 Jan 2036 | active. [S] [Link][gp2] |
| Own US 12,138,291 | Spray of IEIK13 | 14 Dec 2036 | active. [S] [Link][gp3] |
| Japan 7,971,357, with Gunma University | RADA16 plus either of two drugs, for inflamed bowel | MISSING | granted Dec 2026; mouse data only. [R] [Notice][ibdp] |

- **What it means.** The gel that makes nearly all sales has little basic patent cover left. [I] Its guard is know-how, clearances, trials and sales reach. A copy could use the US 510(k) route, naming PuraStat as the model. [I] I found no such clearance in the FDA class for gut products. The company rates patent risk "low". [G] [Plan][plan]
- **MIT licence.** Exclusive, worldwide, may be sublicensed; since April 2003; runs until the licensed patents end. [R] [FY2021 report][ar21] The rate is not disclosed. If the patents are gone, the fee may end too. [I]
- **Arch Therapeutics.** It also held an MIT licence for bleeding, on overlapping peptides. The company says this was never tested. [R] [FY2026 report][ar26] Arch filed a bankruptcy notice (8-K, item 1.03) on 23 May 2025 and ended its US share registration in January 2026. [R] [SEC filing list][archs] I could not open the notice itself; a search summary dates the Chapter 11 filing to 18 April 2025. [S] Arch's own 10-K gave 2026–2027 as the end of those patents. [R] [Arch 10-K][arch10k] So this risk is fading. [I]

**Trials.** [R]

| Study | Type | Result |
|---|---|---|
| [PURPLE][purple], Germany 2025 | Random, 232 patients, prevention after EMR | **Failed.** Late bleeding 11.7% with gel, 6.3% without (p = 0.23) |
| [Pooled study][meta], 2026 | 11 studies, 928 patients, prevention | No benefit; risk ratio 1.34 (0.83–2.18) |
| [PROTECT-EST][protect], Japan 2026 | Random, 130 patients, live oozing after bile-duct cut | Gel 92.3% success, balloon 76.9% (p = 0.027, exploratory) |
| [Japan ESD study][esd], 2026 | Look-back, 1,419 growths | Less late bleeding with gel; not random |
| [PuraBond PROOF][proof], UK 2025 | Random, 68 patients, mouth and throat | Less rise in pain over 30 days; too small for bleeding |
| [Gullet narrowing][gull], Japan 2026 | 20 patients, no control | 4 of 20 narrowed |
| [European society review][esge], 2025 | Review | 94% success in live bleeding; more trials needed |

US clearance includes prevention of late bleeding after ESD and EMR as an added step. [R] [FDA K261503][k26] That is the use the best trial does not support.

**US clearances.** [R] [openFDA][k510] PuraSinus Apr 2019; PuraStat gut Jun 2021; mouth sores Oct 2021; rectal sores Apr 2022; wider gut use including first-time gut bleeding Feb 2023; repeat clearances for new makers and steam steps Oct 2024 to Aug 2026. The August 2026 ones add no new use. [R] [K261503][k26] FDA side-effect files list only three PuraStat reports, all faults of the device, not injuries. Across all the company's brand names I found eight, five of them injuries. [R] [openFDA][maude]

**Listed peers.** The names were fixed before I read their ratios. Kuros and PolyNovo figures had already appeared in earlier project files. All [S] StockAnalysis, 26 Dec 2026; growth is [C].

| Peer | EV / sales | Growth this year | Next year | Gross margin | Operating margin |
|---|---:|---:|---:|---:|---:|
| Kuros (bone) | 5.29 | 49%* | 29%* | 88% | 6% |
| PolyNovo (skin) | 3.80 | 8% | 15% | 86% | 9% |
| Aroa (wound) | 1.84 | 14% | 17% | 87% | 7% |
| Sanara (surgery, wound) | 3.12 | 12% | 13% | 93% | 7% |
| Avita (skin) | 7.76 | 30% | 23% | 82% | −34% |
| Artivion (heart, sealants) | 2.93 | 11% | 9% | 63% | 8% |
| Axogen (nerve) | 13.85 | 29% | 28% | 74% | −5% |
| Bonesupport (bone) | 13.65 | 30% | 33% | 92% | 25% |
| Integra (tissue, neuro) | 1.69 | 1% | 2% | 56% | 10% |
| **Middle value** | **3.80** | 14% | 17% | 86% | 7% |
| **3-D Matrix** | **3.30** | 23% [G] | 20% [G] | 80% | 17% |

*Forecasts in dollars; check against Kuros's own accounts. Links are in `industry_peers.csv`. Its operating margin is second only to Bonesupport and its growth is above the middle, yet it trades near Artivion. [I] Reasons for the gap: no analysts, retail holders, share-issue record, thin patents. [I]

## J. Strongest cases

**For.**
1. The US business went from $22M to a yearly pace of about $62M in 18 months, with a direct sales force and rising sales per rep. [I]
2. Only about one in five US hospitals uses it, and contracts already open 1,000 more. [G]
3. Gross margin 80%, operating margin 21% in the last quarter. Extra sales are very profitable: H1 sales rose ¥1.9B and operating profit ¥0.87B. [R]/[I]
4. The financing trap is over: no convertible bonds, no going-concern note, net cash. [R]/[I]
5. One gel, many body sites. Wound healing would change it from a stop-the-bleeding tool to a treatment. [G]
6. Price: 19 times trailing operating profit, with no analyst cover. [I]

**Against.**
1. **It is a one-country, one-product story.** Outside the US, sales were flat to down: ¥2,185M against ¥2,222M. [I]
2. **The best random trial failed**, and showed more bleeds with the gel, though not clearly so. [R] US hospital committees read such papers. [I]
3. **Patent cover on RADA16 is mostly gone.** A Chinese supplier makes the powder. [I]
4. **Japan and Germany show what happens after the early years:** full reach, then payers push back. Japan's plan is flat for three years. [G]/[I]
5. **Growth slows by plan:** 23%, 20%, 16%. [G] Selling cost grows almost as fast.
6. **Cash lags profit.** Stock covers about 620 days of cost. FY2025 already had a ¥620M write-down. [I]/[R]
7. **The next leap has slipped.** De Novo for gut healing is not filed; the inflamed bowel work is eight patients at one site and mice. [R]
8. **Share count rose 2.9 times in five years**, mostly at 10% discounts to one fund. [R] A takeover defense is now in place. [R]
9. Net profit will stay a currency lottery while the loans remain. [I]

**How big in ten years?** [I] To be worth ten times more (about ¥440B) at 5 times sales, it would need about ¥88B of sales. That is seven times today, or 21% a year for ten years. It is also about 60% of the whole gut market the company itself estimates, served and unserved. So a tenfold result needs a new use that works: gut healing, urology, tonsils or drug delivery. The bleeding gel alone could plausibly make it two to four times larger.

## K. Dated events

| Date | Event | Why it matters |
|---|---|---|
| About 11–12 Mar 2027 [I] | Q3 FY2027 results. Past dates: 12 Mar 2025, 12 Mar 2026 | US against the FY2026 pattern; plan raised? |
| 29 Mar 2027 | Option 16 ends | tiny |
| 30 Apr 2027 | Year end | Yen rate that day sets the currency entry |
| About 10–12 Jun 2027 [I] | FY2027 results and new three-year plan | Selling cost and US growth beyond FY2027 |
| About late Jul 2027 [I] | AGM; growth plan deck | |
| 31 Oct and 1 Nov 2027 | Resona and SMBC lines end | renewal |
| 20 Jul 2028 | 36th warrant ends | 8.62M shares at ¥124 |
| No date given | EU approval for mucosal wound healing, filed Mar 2026 | first true "healing" label. [R] [H1][h1] |
| No date given | US De Novo refiling for the same | the main step for the big idea. [R] [H1][h1] |
| No date given | US filing for prostate surgery and radiation cystitis | second US specialty. [R] [H1][h1] |
| Dec 2026 on paper | Adult tonsil study, 134 patients, Rutgers | early data shown Oct 2026. [R] [Registry][ct1] |
| Dec 2027 on paper | Child tonsil study, 134 patients | larger market. [R] [Registry][ct2] |
| No date given | NxPura full launch in Europe | 62 test cases so far. [R] [H1][h1] |

## L. Unit economics

[I] unless marked. Inputs in `facts.csv`.

- **US sales per regular user:** Q2 pace $62M a year / 880 hospitals = about $70,000 a year. It includes ear-nose-throat sales, so gut-only is lower.
- **Uses per hospital:** at an assumed $400 to $500 a syringe, about 140 to 175 a year, or three a week. The price is my assumption.
- **US ceiling at today's use:** 4,500 hospitals × $70,000 = $315M. Half of that is about $160M, or ¥25B. New hospitals are likely smaller, so this may be too high.
- **What each extra yen earns:** H1 operating profit rose ¥870M on ¥1,904M of extra sales, or 46%. FY2026: 63%, but helped by the FY2025 write-down; 47% without it.
- **Japan warns on the end state:** high reach, fixed price of ¥13,200 per mL, sales about ¥1.1–1.3B.

## Audit

- 276 arithmetic checks on the accounts: none failed. Balance sheets balance, cash ties to the balance sheet, quarters add to years.
- Area sales tie to total sales within ¥3M from FY2025. The FY2023 first-quarter and half-year notices do not give US and Japan sales.
- The first quarter and nine-month notices give no cash flow statement, so there is none here.
- Refused or blocked, and left alone: the company's own site, Minkabu, Kabutan, Justia, the full text of the European society review, Grand View Research, FMP estimates, and the text of Arch's bankruptcy notice.
- Weakest numbers: US sales in dollars, US sales per hospital, the split of the currency loss, and patent status. All are marked [I] or [S].

[px]: https://stockanalysis.com/api/symbol/a/tyo-7777/history?range=5Y&period=Daily
[sa]: https://stockanalysis.com/quote/tyo/7777/
[h1]: https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf
[hr]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ZM99.pdf
[ar26]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YR3G.pdf
[ar25]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100WDJ9.pdf
[ar22]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OS4P.pdf
[ar21]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100M24U.pdf
[fy26]: https://www2.jpx.co.jp/disc/77770/140120260611567948.pdf
[corr]: https://www2.jpx.co.jp/disc/77770/140120260612569784.pdf
[fy25]: https://www2.jpx.co.jp/disc/77770/140120250612587965.pdf
[fy24]: https://www2.jpx.co.jp/disc/77770/140120240613527779.pdf
[fy23]: https://www2.jpx.co.jp/disc/77770/140120230614502937.pdf
[fy22]: https://www2.jpx.co.jp/disc/77770/140120220531565303.pdf
[plan]: https://www2.jpx.co.jp/disc/77770/140120260730502859.pdf
[qa7]: https://www2.jpx.co.jp/disc/77770/140120260717595973.pdf
[qa11]: https://www2.jpx.co.jp/disc/77770/140120261124584722.pdf
[op46]: https://www2.jpx.co.jp/disc/77770/140120260722597697.pdf
[agm]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YSEJ.pdf
[def]: https://www2.jpx.co.jp/disc/77770/140120260622575567.pdf
[irb]: https://irbank.net/E25884/share
[fuso]: https://www2.jpx.co.jp/disc/77770/140120220621584088.pdf
[fy22q3]: https://www2.jpx.co.jp/disc/77770/140120220314504854.pdf
[q1f26]: https://www2.jpx.co.jp/disc/77770/140120250911556243.pdf
[ibdp]: https://www2.jpx.co.jp/disc/77770/140120261222500539.pdf
[w27]: https://www2.jpx.co.jp/disc/77770/140120210708463593.pdf
[w30]: https://www2.jpx.co.jp/disc/77770/140120211013410183.pdf
[w34]: https://www2.jpx.co.jp/disc/77770/140120230718523291.pdf
[w35]: https://www2.jpx.co.jp/disc/77770/140120231220506095.pdf
[w39]: https://www2.jpx.co.jp/disc/77770/140120241220541807.pdf
[cb5]: https://www2.jpx.co.jp/disc/77770/140120220411519626.pdf
[cb6]: https://www2.jpx.co.jp/disc/77770/140120220930538989.pdf
[cb7]: https://www2.jpx.co.jp/disc/77770/140120230228519693.pdf
[cb8]: https://www2.jpx.co.jp/disc/77770/140120230629514099.pdf
[cb9]: https://www2.jpx.co.jp/disc/77770/140120250623596850.pdf
[lm26]: https://finance.logmi.jp/articles/384724
[lm9m]: https://finance.logmi.jp/articles/384276
[lm25]: https://finance.logmi.jp/articles/382124
[lm9m25]: https://finance.logmi.jp/articles/381336
[ecb]: https://data-api.ecb.europa.eu/service/data/EXR/D.USD+JPY+AUD.EUR.SP00.A?startPeriod=2021-04-01&format=csvdata
[mhlw21]: https://www.mhlw.go.jp/content/12404000/000842515.pdf
[mhlw26]: https://www.mhlw.go.jp/content/12400000/001665200.pdf
[uk21]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8640411/
[uk26]: https://pubmed.ncbi.nlm.nih.gov/43135469/
[aus]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10719771/
[jpc]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10805485/
[purple]: https://pubmed.ncbi.nlm.nih.gov/39988360/
[meta]: https://pubmed.ncbi.nlm.nih.gov/42156572/
[protect]: https://pubmed.ncbi.nlm.nih.gov/42250776/
[esd]: https://pubmed.ncbi.nlm.nih.gov/40912496/
[proof]: https://pubmed.ncbi.nlm.nih.gov/40669355/
[gull]: https://pubmed.ncbi.nlm.nih.gov/41970677/
[esge]: https://pubmed.ncbi.nlm.nih.gov/40738122/
[spg]: https://pubmed.ncbi.nlm.nih.gov/42928181/
[gpE]: https://patents.google.com/patent/EP3031466B1/en
[gpJ]: https://patents.google.com/patent/JP5730828B2/en
[gpA]: https://patents.google.com/patent/US9327010B2/en
[gp1]: https://patents.google.com/patent/US10576123B2/en
[gp2]: https://patents.google.com/patent/US12115264B2/en
[gp3]: https://patents.google.com/patent/US12138291B2/en
[archs]: https://data.sec.gov/submissions/CIK0001537561.json
[arch10k]: https://www.sec.gov/Archives/edgar/data/1537561/000141057821000550/arth-20210930x10k.htm
[qau]: https://api.fda.gov/device/510k.json?search=product_code:QAU&limit=100
[qrec]: https://api.fda.gov/device/recall.json?search=product_code:QAU&limit=50
[k510]: https://api.fda.gov/device/510k.json?search=applicant:%223-D+Matrix%22&limit=100
[maude]: https://api.fda.gov/device/event.json?search=device.brand_name:purastat&limit=20
[k26]: https://www.accessdata.fda.gov/cdrh_docs/pdf26/K261503.pdf
[tau]: https://threadreaderapp.com/thread/1599157073371353093.html
[nex]: https://www.medigatenews.com/news/2714983506
[mord]: https://www.mordorintelligence.com/industry-reports/gastrointestinal-bleeding-treatment-market
[mordi]: https://www.mordorintelligence.com/industry-reports/inflammatory-bowel-therapeutics-market
[gmi]: https://www.gminsights.com/industry-analysis/inflammatory-bowel-disease-treatment-market
[ct1]: https://clinicaltrials.gov/study/NCT07060495
[ct2]: https://clinicaltrials.gov/study/NCT07188779
