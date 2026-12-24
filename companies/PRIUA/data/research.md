# Primoco UAV SE (Prague: PRIUA): research dossier

As of 24 Dec 2026. Share price CZK 558 (23 Dec close). [Price history][px] EUR 1 = CZK 24.470, US$1 = CZK 22.915 on 23 Dec 2026. [Czech National Bank][cnb] December year end. Figures are CZK unless marked.

Labels: [R] reported by the company, a government or a register. [G] management guidance or claim. [C] broker estimate. [I] my inference or sum. [S] secondary source.

Data files: `processed/accounts.csv` (1,299 rows, every line with page), `processed/facts.csv` (model inputs), `raw/` (28 source PDFs, prices, register extract, comparable companies; `pdf_manifest.csv` lists all 101 company files with hashes).

One 150 = the only aircraft the company sells. Backlog = signed aircraft not yet delivered. CAS = Czech accounting rules. AGM = yearly shareholder meeting.

## The 10 facts that matter most for valuation

1. **No order for 2027 is public.** 18 aircraft were left to deliver at 30 September, all in Q4 2026: 2 in October, 12 in November, 4 in December, worth about CZK 515M. [G] [Oct report][oct] Only 2 aircraft were sold in nine months, against a target of 50 for the year. [R] [Q3 deck][q3] [C] [Wood, April][wd4] No contract news since: the only company post after 2 November is a New Year card. [News page][news]
2. **Management has missed its unit or revenue target every year from 2020 to 2025** (table in section C). Claimed "advanced" pipelines of 150, 233, 78 and 200+ aircraft led to orders of about 5 to 42 a year.
3. **The two large deals are unsigned and unnamed.** Each is "exceeding EUR 100 million", up to 200 aircraft together. First stated in those terms on 5 October 2026. The company declines to forecast "the outcome or timing". [G] [Oct report][oct] In June it expected "several" big contracts to close "during the current year". [G] [Letter, June 2026][let]
4. **Past sales were mostly aid for Ukraine, paid by other governments.** The German list shows 18 aircraft. [R] [German government][ger] Luxembourg and Benelux papers show 15 to March 2024 and 12 in a September 2024 release. [R] [Luxembourg parliament][lux1], [Luxembourg government][lux2] That is 39 to 45 of the 69 delivered in 2022 to 2024, or 57% to 65%. [I] Wood says over 65%. [C] [Wood][wd]
5. **The accounts do not name customers or countries.** No major-customer or country table appears in any IFRS report, including who was billed in the big quarters. [R] [2025 report, p48][ar25]
6. **Revenue arrives in lumps.** Quarters in 2025 and 2026: 0.9M, 248.2M, 5.6M, 134.6M, 100.5M, 0.7M, 329.7M. [I, from accounts.csv]
7. **Price per aircraft has risen, so units understate growth.** Revenue per delivered aircraft: 18.1M in 2023, 18.5M in 2024, 24.3M in 2025, 27.5M in Q3 2026. [I] Larger packages may explain it, not price rises.
8. **The plant is planned, not committed.** About CZK 600M for the building alone, "excluding production technologies". Bids came in on 30 September. No builder is named. [G] [Oct report][oct] Cash was 205M. [R] [Q3 deck][q3] The chair told the June AGM that a loan or new shares are possible if cash falls short. [R] [AGM minutes 2026][agm26]
9. **Control sits with one person, and the vote that cut minority protection is in court.** The founder holds 50.5%. [R] [Q3 deck][q3] The change passed with 75.38% of all votes against 75% needed. [R] [Minutes, 30 Jan 2026][gm30]
10. **The only broker is paid by the company.** Wood rates it HOLD, target CZK 1,099, set when the price was 1,000. [C] [Wood][wd], [Wood, Sept][wd2]

## MISSING

| Item | What was tried |
|---|---|
| Names of the buyers of the 24-, 16- and 26-aircraft orders, and of the two large deals | All company news, reports, AGM answers, Czech and English searches. The company withholds them |
| Revenue by country or customer | IFRS notes 2023 to H1 2026. Not disclosed, although IFRS 8 normally asks for it even with one segment |
| Ageing of receivables | Notes give no ageing table and say no loss allowance was needed |
| Why provisions rose from 0.2M to 15.4M in Q3 2026 | Q3 deck has no note |
| Cash flow statements for 9M 2023 and 9M 2024 and all first quarters | Decks for those dates show profit and balance sheet only |
| Plant technology cost, builder, contract | Oct 2026: "will be specified following the evaluation" |
| Outcome or next date of the lawsuit | Company notices, searches to 24 Dec 2026. Nothing after May to August 2026 |
| Wood's 2027 estimates after 1 Sept 2026 | Later notes not found on the investor page |
| Estimates on FMP | Search returned nothing; estimates refused on this plan (`raw/fmp_estimates.json`) |
| Price history before Dec 2021 in one file | Yahoo gave 5 years once, then refused (429). StockAnalysis stops at 5 years |
| Two signed protests of 13 June 2025 (scans, Czech) | Dividend one read in part; the other not read |
| December 2023 and June 2024 meeting minutes | Scans, not read in full |
| NATO agency tender for an Arctic drone of 150 kg or less | Seen only as a search summary. The page refused (429). See section K |
| Official price lists of rivals | None publish them. Contract totals used instead |
| Independent tally of losses in Ukraine | Only photo-based counts, mostly from Russian sources |

## A. Segments

One segment: making and selling the One 150 with ground stations, sensors, training and spares. [R] [2025 report, p48][ar25]

| CZK M | 2023 IFRS | 2024 IFRS | 2025 IFRS | 9M 2025 | 9M 2026 | Last 12 months |
|---|---|---|---|---|---|---|
| Revenue | 597.5 | 444.4 | 389.3 | 254.7 | 430.9 | 565.5 |
| of which services | 6.5 | 1.2 | 21.0 | n/d | n/d | n/d |
| EBITDA | 284.7 | 147.2 | 145.6 | 74.9 | 144.0 | 214.7 |
| EBITDA margin | 48% | 33% | 37% | 29% | 33% | 38% |
| Profit after tax | 228.5 | 122.1 | 104.1 | 49.7 | 107.9 | 162.3 |
| EPS, CZK | 48.52 | 25.93 | 22.12 | 10.56 | 22.91 | 34.47 |
| Operating cash flow | 235.5 | 68.2 | 302.0 | -1.8 | -193.6 | 110.2 |
| Capex and intangibles | 20.2 | 112.5 | 44.2 | 19.2 | 65.3 | 90.4 |
| Cash | 277.6 | 230.6 | 486.4 | 194.8 | 205.4 | 205.4 |

[R] [2024 report][ar24], [2025 report][ar25], [Q3 deck][q3]; last 12 months, nine-month EPS and margins [I].

Free cash flow over 12 months is **about CZK 20M**, or 12M after lease payments. [I]

**Older years (CAS, audited).** Revenue: 1.4M (2019), 27.8M (2020), 13.3M (2021), 102.8M (2022). Profit: -24.0M, -9.5M, -28.0M, +29.8M. [R] [Investor page][inv], [2022 report][ar22] The 2023 CAS and IFRS figures differ, so never join the two series.

**Revenue by quarter (CZK M, differences of published totals)** [I]

| | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| 2023 | 87.8 | 95.7 | 124.1 | 290.0 |
| 2024 | 0.5 | 330.7 | 113.1 | 0.04 |
| 2025 | 0.9 | 248.2 | 5.6 | 134.6 |
| 2026 | 100.5 | 0.7 | 329.7 | guided 469 to 569 |

### Audit and accounting rules

| Period | Rules | Audited? |
|---|---|---|
| FY2020 to FY2022 | CAS, consolidated | Yes (TPA for 2021 and 2022) |
| FY2023 | CAS as first issued; a corrected report came in May 2024 | Yes (TPA) |
| FY2023 restated, FY2024, FY2025 | IFRS. Switch date 1 Jan 2023 | Yes (Grant Thornton). The rule change was its key audit matter |
| All quarters, half-years and nine months | IFRS | **No** |

The FY2025 report reached the Prague court register on 14 May 2026. [R] [Court register][sl]

### Checks on the accounts

**Every balance sheet balances. Every published cash flow runs from opening to closing cash.** These items do not tie:

| Period | Problem |
|---|---|
| H1 2024 cash flow | It covers **12 months, not 6**. Profit before tax there is 315.0M against 153.4M in the income statement. Opening cash of 179.3M is June 2023. True half-year cash change was -220.0M, not -121.8M |
| H1 2025 cash flow, first version | Same error: operating cash +272.7M. The H1 2026 report restated it to **+3.3M**. Use the restated figure |
| H1 2024 costs | First version put 91.8M in other costs. Later moved to materials |
| 9M 2026 capex | 62.4M, below the 70.7M shown for H1. A running total cannot fall. Unexplained |
| Contract liabilities, opening 2026 | 44.1M in the H1 2026 note against 15.3M in the 2025 report |
| FY2020 (CAS) | Cash 721K in the cash flow, 726K on the balance sheet. The cash flow starts from the parent's loss, not the group's |
| Equity roll-forward | Small gaps (up to 0.15M in 9M 2026). The H1 2024 equity table is out by 7.0M |
| 2 Nov 2026 press release | "EBITDA grows 246%" compares with 41.6M, which is the H1 **2026** figure. The deck shows 74.9M for 9M 2025, so growth was **92%**. [Release][rel], [Q3 deck][q3] |
| H1 2026 report | Says Q2 revenue was "comparable to the first quarter". It was 0.7M against 100.5M. [Report][h26web] |

**Can these support a three-statement model? Yes, by year from 2023 and by half-year from 2025.** Cash flow by quarter exists only from 2025 for H1, nine months and year end. Drive revenue from a delivery schedule, not a growth rate.

## B. Drivers

**Units** [R] 2022 and 2023: [Wood][wd]. 2024 and 2025: [2025 deck][d25]. 2026: [Q3 deck][q3]. Last two rows [I].

| | 2022 | 2023 | 2024 | 2025 | 9M 2026 |
|---|---|---|---|---|---|
| Aircraft sold (signed) | 22 | 33 | 26 | 42 | **2** |
| Aircraft delivered | 12 | 33 | 24 | 16 | 14 |
| Revenue per delivery, CZK M | 8.6 (CAS) | 18.1 | 18.5 | 24.3 | 30.8 |
| Book-to-bill, units | 1.8 | 1.0 | 1.1 | 2.6 | 0.1 |

**Eight sold aircraft cannot be traced.** Sold minus delivered since 2022 is 26. The stated backlog is 18. [I] The November 2022 order for 8 from a non-European buyer was "subject to the approval" of the Czech export licence office. [R] [Notice][o8] It may be the gap. I could not confirm that.

**Q4 2025 looks odd.** Two aircraft were delivered in the quarter, with 134.6M of revenue and 49% of the year's EBITDA. [C] [Wood, April][wd4] In August the last **four** aircraft of earlier orders were worth 150M. [R] [H1 2025 letter][l25] Ask what was billed.

**Contracts**

| Signed | Aircraft | Value | Per aircraft | Buyer | Source |
|---|---|---|---|---|---|
| Oct 2022 | 2 | EUR 1.7M | 0.85M | European | [Notice][o8] |
| Nov 2022 | 8, option on 16 | EUR 6.8M | 0.85M | Non-European | [Notice][o8] |
| Dec 2022 | 5 | EUR 3.65M | 0.73M | European | [Defense Mirror][dm5] [S] |
| Q1 2023 | 11 | EUR 10.75M | 0.98M | n/d | [Q1 2023][g23] |
| Apr 2023 | 2, airport checks | EUR 3.7M | 1.85M | GIAAN, Malaysia | [Notice][giaan] |
| June 2024 | 24 | EUR 18M | **0.75M** | European | [Notice][o24] |
| June 2024 | 2, airport checks | EUR 2.5M | 1.25M | n/d | [Notice][o25] |
| H1 2025 | 16 | EUR 15M | 0.94M | European | [H1 2025 letter][l25] |
| Late 2025 | 26 | about EUR 29M | 1.1M [I] | n/d | [Notice, Dec 2025][bil] |
| Mar 2026 | 2 | EUR 4M | **2.0M** | Guardia Civil, Spain | [Notice][gc] |

Prices include ground stations, sensors and training, so they vary with the package.

**Backlog and delivery dates.** 30 aircraft worth CZK 850M at 4 May 2026. [R] [Q1 2026 deck][d126] Then: 12 in August (done), 2 in October, 12 in November, 4 in December. [G] [Q3 deck][q3] The October report calls the second contract "6 aircraft", for airport checks. The November deck calls it "16-aircraft". Whether the Q4 deliveries happened is not yet public.

**Signed after 30 September 2026: nothing found.** The investor news page shows 5 Oct (sales), 18 Oct (security certificate), 2 Nov (results) and 15 Dec (greeting card). [R] [News page][news]

**Working capital.** Customers owe 50% within 14 days of signing and 50% 14 days before delivery. [R] [2025 report, p49][ar25]

| CZK M | Dec 2025 | June 2026 | Sept 2026 |
|---|---|---|---|
| Receivables | 162.0 | 295.9 | 133.4 |
| Customer advances (contract liabilities) | 394.0 | 462.4 | 160.4 |
| Inventories | 117.4 | 356.6 | 287.1 |
| Cash | 486.4 | 142.0 | 205.4 |

[R] [H1 2026 report][h26], [Q3 deck][q3]

- **Headline cash was largely customers' money.** Cash less advances was 92M in December 2025 and 45M in September 2026. [I]
- **Receivables barely moved in September.** The report of 31 August cites 132M. [R] [H1 report][h26web] The end-September figure is 133M. Some may be bills for advances on Q4 aircraft, not late payments. The company does not say.
- **Q4 could lift cash.** If the 18 aircraft are delivered and paid: 515 + 133 - 160 = about CZK 490M of receipts, with most stock already built. [I]

## C. Guidance and consensus

**Targets against results**

| Year | Target given in the year | Result | Hit? |
|---|---|---|---|
| 2020 | Up to 18 aircraft; 200M to 300M revenue. [J&T 2020][jt20], [J&T 2021][jt21] | 27.8M | No |
| 2021 | Up to 18 aircraft; about 300M. [J&T 2021][jt21] | 13.3M | No |
| 2022 | 40 aircraft; about 500M; 40% margin. [J&T 2022][jt22] | 12 delivered, 22 sold; 102.8M | No |
| 2023 | 1bn of orders; 750M to 850M revenue. [Q1 2023][g23], [H1 2023][g23b] | 33 sold; 597.5M | No |
| 2024 | 50 to 60 aircraft; 900M to 1.1bn. [Q1 2024][g24] | 26 sold, 24 delivered; 444.4M | No |
| 2025 | 50 sold, 30 delivered; 500M revenue, 200M EBITDA. [Wood][wd] Cut on 1 Dec to 397M and 135M. [Notice][bil] | 42 sold, 16 delivered; 389M and 146M | No on the first target. EBITDA beat the cut one |
| 2026 | 50 sold; 32 delivered; 900M to 1bn revenue; 225M to 300M EBITDA. [H1 report][h26web], [Wood, April][wd4] | 9M: 2 sold, 14 delivered, 431M, 144M | Open. 431 + 515 = 946M if Q4 is delivered [I] |

**Turning talks into orders**

| When | Claim | What followed |
|---|---|---|
| May 2020 | "Advanced negotiations" for 150 aircraft, EUR 86M, 37 customers. [J&T 2020][jt20] | 27.8M revenue |
| Apr 2021 | 233 aircraft, EUR 236M, 40 customers. [J&T 2021][jt21] | 22 sold in 2022 |
| Oct 2023 | 78 aircraft to 8 customers. [Investor day deck][sd23] | 26 sold in 2024 |
| June 2025 | Tenders for over 200 aircraft in 5 countries, plus over 100 outside tenders. [AGM answers][qa] | 26 more sold in 2025, 2 in 9M 2026 |
| Aug 2025 | Up to 36 aircraft, EUR 45M, in H2. [H1 2025 letter][l25] | 26 signed |
| May 2024 | Plant near Tashkent, Uzbekistan, in 2025. [Q1 2024 deck][d124] | Suspended. [AGM minutes 2025, p10][agm25] |

**The nearest miss is useful.** The August 2025 claim was about 70% met within four months. Pipelines measured in hundreds have not been met so far. [I]

**Broker estimates: one broker, so weak evidence.** Wood & Company is paid by Primoco and is also its market maker. [C] [Wood, Nov 2025][wd]

| CZK M | 2026 | 2027 |
|---|---|---|
| Deliveries | 40 | 50 |
| Revenue | 920 | 1,242 |
| EBITDA | 369 | 499 |
| Net income | 274 | 360 |
| EPS, CZK | 58.2 | 76.5 |
| Capex | 248 | 311 |

Its 2026 EBITDA is 23% above the top of guidance. The 11.2% discount rate and the 80 to 97 deliveries a year from 2029 drive the target. Ten aircraft more or fewer moves it by 12%. J&T Bank comments on the stock but I found no current target. Data sites quote 1,099 or 1,204 from the same single broker. [S] [Eulerpool][eul]

## D. Capital structure and price

| Item | Figure | Source |
|---|---|---|
| Shares | 4,708,910, one class. No options, warrants or share pay from the company | [R] [Commercial register][ares], [H1 2026][h26] |
| Market value | CZK 2,628M | [I] 558 x shares |
| Cash, leases | 205.4M, 11.7M. No bank debt | [R] [Q3 deck][q3] |
| Enterprise value | CZK 2,434M | [I] |
| EV/sales, EV/EBITDA, P/E, last 12 months | 4.3x, 11.3x, 16.2x | [I] |
| EV on 2026 guidance | 2.4x to 2.7x sales, 8.1x to 10.8x EBITDA | [I] |

**Share history** [R] [Commercial register][ares]

| Registered | Shares | Event |
|---|---|---|
| Feb 2018 | 4,092,210 | Split to CZK 1 nominal |
| Oct 2018 | 4,344,710 | IPO of 252,500 shares at CZK 250 |
| May 2021 | 4,708,910 | 364,200 new shares, CZK 90.5M raised. [2021 report][ar21] |
| Since | No change | No buybacks |

**Dividends: none ever.** At the IPO management called a dividend an "important company policy" once results allow. [S] [J&T 2022][jt22] The co-founder proposed CZK 13 a share in 2025 and again in 2026. Both failed. In 2026 81.35% of votes present backed keeping the profit. [R] [AGM minutes 2026][agm26] The company may issue new shares. [R] [2025 report, p62][ar25]

**Trading.** 52-week range 500 to 1,150. Highest close 1,250 on 29 Jan 2024. Daily value averages 0.69M over 20 days and 1.25M over 63 days. The median day is 0.43M. [I, S] [Price history][px]

**Since 30 September:** no new shares, debt or contracts found. The register shows no board change beyond a data update on 14 November. [R] [Commercial register][ares]

## E. Deals in the last 24 months

- **No acquisitions or disposals.** [R] [2025 report][ar25]
- **Land.** Bought in 2024: 51M from the town of Písek and 40M beside the airfield. [R] [AGM answers][qa]
- **Plant moved.** The neighbouring village of Čížová changed its zoning plan. The company moved the plant to Písek and is suing over the plan. [R] [AGM answers][qa]
- **Airbus.** Works on its MARS control software. No revenue disclosed. [G] [Q3 deck][q3]
- **Rheinmetall.** An armed One 150 concept was shown in August 2025. The missile was at an early test stage (level 3 of 9). [S] [Militarnyi][rh] Wood says up to 100 aircraft could follow if it goes ahead. No contract. [C] [Wood][wd]

### The new plant

| Date | Cost claimed | Source |
|---|---|---|
| 2024 to Apr 2026 | 750M for the whole airfield site | [Q1 2024 deck][d124], [2025 results][d25n] |
| Nov 2025 | 500M to 550M | [Wood][wd] |
| May 2026 | 500M plus 100M for technology | [Q1 2026 deck][d126] |
| Oct 2026 | **about 600M, technology extra** | [Oct report][oct] |

- **Timing.** Building permit April 2026. Start January 2027, finish summer 2028, 300 aircraft a year from 2029. [G] [Q3 deck][q3]
- **Status.** Six bids by the October report, seven by the November deck. At the June AGM the builder was due in August. None is named. **Not committed on public evidence.** [I]
- **Funding.** "Own resources, no debt" is the stated line. The chair allowed for a loan or new shares. [R] [AGM minutes 2026][agm26]
- **Need.** Current capacity is put at 50 to 70 aircraft a year, against a record 33 delivered. The plant only pays if a large deal lands. [I]

## F. Costs, tax, capex

| CZK M | 2023 | 2024 | 2025 | 9M 2026 |
|---|---|---|---|---|
| Materials, net of stock change | 246.1 (41%) | 194.1 (44%) | 138.3 (36%) | 176.9 (41%) |
| Staff | 37.7 | 53.5 | 62.2 | 58.7 |
| Services and repairs | 32.4 | 55.9 | 42.3 | 57.0 |
| Depreciation | 4.3 | 8.5 | 13.7 | 10.5 |
| Capex on property and equipment | 14.2 | 107.5 | 42.0 | 62.4 |

[R] accounts.csv; percentages of revenue [I]

- **No share-based pay.** Tax rate 21%. 2025 effective rate 21.5%.
- **Sales commissions** were 13.0M in 2025 and 35.5M in 2024 (8% of revenue). [R] [2025 report][ar25]
- **Lease payments** jumped to 17.7M in 9M 2026 while leased assets fell from 26.0M to 11.6M in Q3. No explanation in the deck. [R] [Q3 deck][q3]
- **Currency.** A 10% move in EUR/CZK shifts 2025 pre-tax profit by 23.3M. [R] [2025 report][ar25]
- **Weapons work** cost "low tens of millions". [R] [AGM minutes 2026][agm26]
- **Training centre.** 69M, opened June 2026. [R] [AGM minutes 2026][agm26]

## G. Customers and countries

| Evidence | Finding |
|---|---|
| Company, June 2025 | 2024 deliveries went to only 2 customers, all outside the EU. The war was "fundamental" for deliveries. [R] [AGM answers][qa] |
| Germany | 18 to Ukraine. [R] [Government list][ger] |
| Luxembourg, Benelux | 9 + 6 by March 2024; 12 "in Benelux cooperation" in Sept 2024. The 6 may be inside the 12. [R] [Parliament][lux1], [Government][lux2] |
| User list | Malaysia 6, Burkina Faso 6 ("never put into operation"), Iraqi Kurdistan 5, Greece fire service 4 in 2025, Slovakia 2, Spain 2. The Netherlands paid for the 2024 Ukraine batch. [S] [Armed Conflicts][ac] |
| Germany, civil | BioConsult SH, 2 aircraft for bird surveys. [S] [Wikipedia][wiki] |
| Company, H1 2026 | The 30 aircraft for H2 go to "European customers". [G] [H1 2026 report, p5][h26] |

- **Likely buyer of the 24-aircraft order of June 2024: Dutch or Benelux aid for Ukraine.** The count, year and buyer region match. [I]
- **A contradiction to resolve.** The H1 2026 report says it has no direct customers in Ukraine. [R] [H1 2026 report, p13][h26] That is true of who pays, not of who flies them.
- **Aid demand looks thinner.** No One 150 aid batch dated 2026 was found. Management says new business is independent of Ukraine. [G] [AGM minutes 2026][agm26]
- **Its home army is not a customer.** The company fought two disputes with the defence ministry. The competition office rejected its complaint over a CZK 285M helicopter-drone order in April 2025. [S] [Security Magazín][sec]; the ruling is from a search summary of Aktuálně.cz
- **An old test was reposted.** A company post dated 5 June 2026 about tests "for the needs of the Army of the Czech Republic" describes flights of 6 to 9 September **2021**. [R] [Company post][armytest]
- **Export licences.** The aircraft counts as dual-use or military goods. A refusal can mean repaying advances. [R] [H1 2026 report, p15][h26]
- **Bad debts.** None recorded. The company says delivery follows full payment. [R] [2025 report, p62][ar25]

## H. Management, governance, insider deals

**Owners**

| Holder | Stake | Source |
|---|---|---|
| Ladislav Semetkovský, founder and CEO | 50.5% | [Q3 deck][q3] |
| Gabriel Fülöpp, co-founder | 13% (company says 12%) after 20 Nov 2025; 24.99% before | [S] [J&T Bank][jtf] |
| J&T group (Dalinton Limited) | 8% | [S] [Kurzy.cz][kz8] |
| PLATH, sensor supplier | Bought 3% in May 2024. J&T says 0% from 16 Nov 2025, yet the January 2026 minutes record it protesting | [Notice][plath], [S] [J&T Bank][jtf], [Minutes][gm30] |

**Insider deals**

| Date | Deal |
|---|---|
| 8 Mar 2024 | A 2015 private option: Fülöpp got 324,554 shares from Semetkovský at CZK **294.42**, when the price was about 1,000. Three managers got 13,330 each at CZK 1. No new shares. [R] [Notice][opt] |
| 20 Nov 2025 | Fülöpp sold about 12 points. 8 points went to J&T. Price not disclosed. [S] [Seznam Zprávy][sz] |
| 24 Sept 2026 | Semetkovský bought 5,967 shares for 3.83M, about CZK 642 each. [S] [J&T via Kurzy.cz][kzb] |

**The court case**

- **What changed.** Meetings now need 50% of shares present, not 75%. Listed decisions need a simple majority of those present, not 75% of all shares. [R] [Letter, June 2026][let] With 50.5%, the founder can now pass them alone. [I] The law still asks for two thirds of those present for changes to the articles. [R] [Minutes][gm30]
- **How it passed.** A first try in June 2025 failed with 52%. On 30 January 2026 it got 75.382%, about 18,000 votes above the line. The founder personally held proxies for 466,487 votes from 303 holders. [R] [Minutes][gm30]
- **The claim.** Fülöpp says the proxies were gathered improperly. The suit was made public on 21 May 2026. [R] [Notice][suit] Open as far as I can find.
- **Company reply.** It calls the suit unfounded and blames the same holder's steady selling for the weak share price. [R] [Letter, June 2026][let]

**Board and pay**

- The supervisory board is made up of three company managers. [R] [Q3 deck, p15][q3]
- The CEO got 2.4M from the parent and 3.9M from a subsidiary in 2025. [R] [Pay report][pay] In June 2026 the parent fee doubled to 400K a month, plus 100K a month from a subsidiary. [R] [AGM minutes 2026][agm26]
- The sales chief got 7.9M in 2025, two thirds tied to paid deliveries. [R] [Pay report][pay]

**Related parties.** The group rents a Piper M600 plane from a company the CEO owns: 1.5M in 2024, 5.8M in 2025 and **7.2M in H1 2026** with flight hours. [R] [2025 report][ar25], [H1 2026 report][h26] Fülöpp protested when the board refused to put it on the 2025 agenda. [R] [AGM minutes 2025][agm25]

## I. Industry, rivals, pricing

**Price points.** Contract totals differ in content, so treat them as ranges.

| System | Class | Deal | Per aircraft |
|---|---|---|---|
| **One 150** | 150 kg, runway, 10 h | 24 for EUR 18M (2024) to 2 for EUR 4M (2026) | EUR 0.75M to 2.0M |
| Quantum Systems Vector | light, vertical take-off | Spain, 91 for EUR 27M. [S, search summary] | about EUR 0.3M |
| Tekever AR3 (jammer version) | small fixed-wing | UK, 24 for US$25.2M. [S] [Armada][storm] | US$1.05M |
| Tekever AR5 | up to 20 h, 50 kg payload | UK army, up to GBP 400M over ten years, 6 first and up to 24. [S] [Army Recognition][ar5] | Not comparable |
| AeroVironment JUMP 20 | vertical take-off | Italy, US$46.6M over five years. [S] [Defense Mirror][jump] Wood says 20 aircraft. [Wood][wd] | about US$2.3M |
| JUMP 20 | same | Denmark, ceiling US$181M over ten years. [S] [UAS Vision][jumpdk] | n/d |
| Schiebel S-100 | helicopter | Thailand, 4 aircraft for THB 556M in 2022. [S] [Defense Studies][thai] | THB 139M |

- **It is cheap for its size.** That fits its reputation. It needs 500 to 800 m of runway, which the vertical take-off rivals do not. [R] [Q3 deck, p24][q3]
- **Rivals are far better funded.** Tekever raised US$580M in September 2026 at a US$6.4bn value. [S] [AI Insider][tek] That is about 56 times Primoco's market value. [I]
- **The certificate is not unique.** Primoco calls itself the first with NATO standard 4703. [G] [Q3 deck][q3] Wood lists Rheinmetall's Luna NG, Orbiter 3 and the S-100 as holders. [C] [Wood][wd]
- **The spec sheet shrank.** The Q1 2026 deck says 15 hours and 1,800 km. The Q3 deck says **10 hours and 1,200 km**. No reason given. [R] [Q1][d126], [Q3][q3]

**Does cheap technology kill this class?**

| Against | For |
|---|---|
| Ukraine says interceptor drones downed over 33,000 Russian drones in March 2026, twice February. The count includes patrol drones such as Orlan and Zala. [S] [Unmanned Airspace][ua33] | Peacetime border, coast, fire and airport work faces no interceptors |
| One hit an Orlan at 5,478 m. [S] [United24][u24] The One 150's ceiling is 3,300 m. [R] [Q3 deck][q3] | The UK bought the AR5, a larger drone of the same idea, in September 2026 |
| At least 5 One 150s lost in Ukraine by May 2025, one to small arms by report. [S] [Armed Conflicts][ac] | 5 of about 45 is a low count, but the tally is incomplete |
| Wood sees a risk that buyers move to small cheap drones. [C] [Wood][wd] | Primoco tests its own jet interceptor: up to 10 kg, 700 km/h target. [G] [Q3 deck][q3] No sales |

**My read [I].** Near a front line the class is already exposed. In border and civil roles it is not. Past sales came mostly from the front-line use.

**Market size.** US$36.8bn in 2024 to 74.3bn in 2029, all drones. [C] [Wood][wd] Far too broad to use for this product.

### Comparable companies (24 Dec 2026, last 12 months) [S]

| Company | EV | EV/sales | EV/EBITDA | EBITDA margin |
|---|---|---|---|---|
| **Primoco** | CZK 2.4bn | **4.3x** | **11.3x** | 38% |
| [CSG][c1], Czech defence | EUR 11.9bn | 1.7x | 6.6x | 26% |
| [Colt CZ][c2], Czech firearms | CZK 75.8bn | 2.5x | 11.1x | 22% |
| [Exail][c3], French sea drones | EUR 2.1bn | 3.9x | 31.7x | 11% |
| [MilDef][c4], Swedish field computers | SEK 14.6bn | 5.0x | 24.3x | 19% |
| [RENK][c5], German gearboxes | EUR 4.3bn | 3.0x | 18.4x | 16% |
| [Hensoldt][c6], German sensors | EUR 12.2bn | 4.4x | 28.0x | 14% |
| [AeroVironment][c7], US drones | US$7.2bn | 3.5x | 31.6x | 11% |
| [Drone Volt][c8], French drones, tiny | EUR 11M | 1.2x | loss | -51% |

**The two Prague-linked defence names trade at 7x to 11x EBITDA.** The western European group trades at 18x to 32x. Primoco sits with its Czech peers, with no visible orders.

## J. Strongest cases

**BULL**
1. 2026 is set to be a record: about 946M revenue if Q4 is delivered.
2. It earns 33% to 48% EBITDA margins with no bank debt and no new shares since 2021.
3. One large deal, at EUR 100M, equals about 2.6 times 2026 guidance revenue at its midpoint. [I]
4. At 8x to 11x guided EBITDA it is far below western peers.
5. The CEO bought at 642 in September, 15% above today's price.

**BEAR**
1. Nothing is signed for 2027. Two aircraft were signed in nine months. A year of such orders would bring in about 100M. [I]
2. Six years of missed first targets. The two big deals come from the same source.
3. The best customer was wartime aid. It has faded and the front line is now hostile to slow drones.
4. A plant of 600M plus tools, for a firm with 205M cash and 160M of that owed as aircraft.
5. The founder decides alone, pays rent to their own company, and refuses dividends.
6. Reporting errors recur: two 12-month cash flows labelled as half-years, and a growth rate based on the wrong year.

## K. Dated events

| Date | Event | Source |
|---|---|---|
| Jan 2027 | Results of Q4 deliveries (18 planned); planned start of plant works | [Q3 deck][q3] |
| By 31 Dec 2026 | Management's own June deadline for "several" large contracts | [Letter][let] |
| Late Apr 2027 | 2026 report (data site says 27 April) | [S] [StockAnalysis][st] |
| June 2027 | AGM: profit, dividend, any share issue under the new thresholds | Past pattern [I] |
| No date | Court ruling on the January 2026 meeting | [Notice][suit] |
| 2027 to 2028 | Decision window for the two large deals | [Q3 deck][q3] |
| Summer 2028 | Plant finished | [Q3 deck][q3] |

**One lead on a large buyer.** A January 2026 NATO agency notice sought an Arctic drone of 150 kg or less with at least 10 hours of flight. That is the exact spec the company now prints. I saw it only in a search summary, and no source links Primoco to it.

## L. Unit economics

| Per aircraft | CZK M | Basis |
|---|---|---|
| Revenue, 2026 deliveries | 27.5 to 28.6 | Q3 actual and Q4 plan [I] |
| Materials at 41% | about 11.5 | 9M 2026 share [I] |
| Left to cover running costs | about 16.5 | [I] |
| Running costs a year (staff, services, other) | 152 in total | Last 12 months [I] |
| **Aircraft needed to break even on EBITDA** | **about 9 a year** | [I] |
| Labour | 1,000 hours each | [R] [AGM answers][qa] |

- **Profit is mostly a count of deliveries.** At 28M each, 32 aircraft give roughly 375M of EBITDA before mix effects. Guidance of 225M to 300M is lower, so management expects higher costs or lower margins in Q4. [I]
- **At 15 deliveries a year** EBITDA would be near 95M. [I]
- **Not all built aircraft are sold.** The company says over 250 were built. In June 2025, with about 200 built, only 100 to 150 had been sold. About 41 were test aircraft and 9 were in stock. [R] [AGM answers][qa]
- **After-sales is small.** J&T was told spares run at about 15% of price a year. [C] [J&T 2023][jt23] Reported services were 21.0M in 2025. [R] [2025 report][ar25]

## Check of the idea file

| Claim in `screen/ideas/PRIUA.md` | Result |
|---|---|
| Price, shares, net cash, revenue, EV/sales, 52-week range | Match |
| Free cash flow 24M | 20M once software and development spend is included |
| Plant CZK 600M "and machines" | **Out of date.** The 600M now excludes machines |
| "Three times net cash" | Right, but about 160M of the cash is customer advances |
| Growth "+69%" | Right for nine months. It is one delivery of 12 aircraft in August |
| Trading 1.3M a day | Right for 63 days. The last 20 days average 0.69M |
| CZK 25M an aircraft in the bull case | Fair. The last large order at a low price was EUR 0.75M (about 18M) |

[px]: https://stockanalysis.com/api/symbol/a/pra-priua/history?range=5Y&period=Daily
[st]: https://stockanalysis.com/quote/pra/PRIUA/statistics/
[cnb]: https://www.cnb.cz/en/financial-markets/foreign-exchange-market/central-bank-exchange-rate-fixing/central-bank-exchange-rate-fixing/year.txt?year=2026
[ares]: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty-vr/03794393
[sl]: https://or.justice.cz/ias/ui/vypis-sl-firma?subjektId=888866
[inv]: https://www.uav-stol.com/en/for-investors
[news]: https://www.uav-stol.com/en/us-and-media
[oct]: https://media.uavonline.cz/primoco-cms/Report%20for%20investors%203Q_2026_EN.pdf
[q3]: https://media.uavonline.cz/primoco-cms/Presentation%20Primoco%20UAV%20Q3%202026%20EN.pdf
[h26]: https://media.uavonline.cz/primoco-cms/Primoco_financni_zprava_H1_2026_EN_825f08c749.pdf
[h26web]: https://www.uav-stol.com/en/us-and-media/half-yearly-financial-report
[let]: https://media.uavonline.cz/primoco-cms/Letter%20Shareholders%2009062026%20EN.pdf
[rel]: https://www.uav-stol.com/en/us-and-media/primoco-uav-nine-month-revenue-rises-69-ebitda-grows-246
[ar25]: https://media.uavonline.cz/primoco-cms/anglicka_verze_kompletovana_signed_49d78340e3.pdf
[ar24]: https://media.uavonline.cz/primoco-cms/Primoco_vyrocni_financni_zprava_2024_FINAL_EN_483aa34e08.pdf
[ar22]: https://media.uavonline.cz/primoco-cms/Vyrocni_zprava_Primoco_UAV_2022_1_312e683e4d.pdf
[ar21]: https://media.uavonline.cz/primoco-cms/VZ_PRIMOCO_2021_4cb1fef3d2.pdf
[d25]: https://media.uavonline.cz/primoco-cms/IR_Primoco_UAV_Y2025_EN_8d6fef9231.pdf
[d126]: https://media.uavonline.cz/primoco-cms/IR_1_Q2026_EN_6464cbf335-1.pdf
[d124]: https://media.uavonline.cz/primoco-cms/Primoco_UAV_IR_2024_english_1_69f52e122f.pdf
[wd]: https://media.uavonline.cz/primoco-cms/WOOD_Primoco_Czech_Republic_Aerospace_Defence_Initiation_of_Coverage_1_db9357297f.pdf
[wd4]: https://media.uavonline.cz/primoco-cms/Primoco_UAV_4_Q25_flash_301212dda1-1.pdf
[wd2]: https://media.uavonline.cz/primoco-cms/Primoco_UAV_2_Q26_flash_f5db97b2b7.pdf
[jt20]: https://media.uavonline.cz/primoco-cms/Primoco_15_05_2020_EN_0451ab7a3a.pdf
[jt21]: https://media.uavonline.cz/primoco-cms/Company_valuation_042021_EN_58abfd180f.pdf
[jt22]: https://media.uavonline.cz/primoco-cms/Primoco_UAV_analysis_2022_EN_f20da6edbc.pdf
[jt23]: https://media.uavonline.cz/primoco-cms/Analyticka_zprava_Primoco_UAV_12052023_english_5184be2fad.pdf
[sd23]: https://media.uavonline.cz/primoco-cms/Start_Day_10102023_en_a6bc525efb.pdf
[qa]: https://media.uavonline.cz/primoco-cms/PRIMOCO_odpovedi_ke_zverejneni_060625_final_bf98d4a3ea.pdf
[agm25]: https://media.uavonline.cz/primoco-cms/Primoco_zapis_VH_podepsany_130625_d792279551.pdf
[agm26]: https://media.uavonline.cz/primoco-cms/zapis_z_VH_2026_oprava_93_0f1929b13c.pdf
[gm30]: https://media.uavonline.cz/primoco-cms/Primoco_UAV_SE_Zapis_z_jednani_valne_hromady_30_1_2026_web_79_99d6a6dae1.pdf
[suit]: https://media.uavonline.cz/primoco-cms/Primoco_uverejneni_vnitrni_informace_210526_en_90a268b589-2.pdf
[pay]: https://media.uavonline.cz/primoco-cms/Primoco_UAV_SE_zprava_o_odmenovani_2025_signed_43af3f4687-1.pdf
[opt]: https://media.uavonline.cz/primoco-cms/Oznameni_09302024_EN_3f8ca2ae6a.pdf
[o8]: https://www.uav-stol.com/en/us-and-media/primoco-uav-se-czech-uav-manufacturer-has-sold-8-new-aircraft
[o24]: https://www.uav-stol.com/en/us-and-media/primoco-announced-the-largest-order-in-its-history
[o25]: https://www.uav-stol.com/en/us-and-media/another-new-contract-2-5-mil-eur
[giaan]: https://www.uav-stol.com/en/us-and-media/navigational-calibration-of-airports-in-southeast-asia-will-be-provided-by-czech-uavs-primoco-uav-will-deliver-the-complete-system-including-two-uavs-to-malaysias-giaan-group
[gc]: https://www.uav-stol.com/en/us-and-media/primoco-uav-unmanned-aircraft-guardia-civil
[bil]: https://www.uav-stol.com/en/us-and-media/primoco-uav-billion-milestone-certifications-expansion-2025
[l25]: https://www.uav-stol.com/en/us-and-media/shareholders-report-h1
[g23]: https://www.uav-stol.com/en/us-and-media/primoco-uav-delivered-ebitda-of-czk-65-9-million-in-q1-2023-and-expects-orders-of-czk-1-billion-in-2023
[g23b]: https://www.uav-stol.com/en/us-and-media/primoco-uav-czech-uav-manufacturer-doubled-its-sales-and-profit-in-the-first-half-of-the-year-its-share-price-increased-by-75
[g24]: https://www.uav-stol.com/en/us-and-media/primoco-uav-announces-2024-outlook-and-first-quarter-results
[plath]: https://www.uav-stol.com/en/us-and-media/german-plath-corporation-gmbh-become-the-fourth-largest-shareholder-of-primoco-uav-se
[armytest]: https://www.uav-stol.com/en/us-and-media/testing-of-the-primoco-uav-one-150-for-the-czech-army
[dm5]: https://www.defensemirror.com/news/33128/Primoco_UAV_to_Sell_5_One_150_Drones_to_European_Customer
[ger]: https://www.bundesregierung.de/breg-de/service/archiv-bundesregierung/military-support-ukraine-2054992
[lux1]: https://wdocs-pub.chd.lu/docs/exped/0148/153/297530.pdf
[lux2]: https://defense.gouvernement.lu/en/actualites.gouvernement2024%2Bfr%2Bactualites%2Btoutes_actualites%2Bcommuniques%2B2024%2B09-septembre%2B06-backes-ramstein.html
[ac]: https://www.armedconflicts.com/Primoco-One-150M-t245525
[wiki]: https://en.wikipedia.org/wiki/Primoco_UAV
[d25n]: https://www.uav-stol.com/en/us-and-media/primoco-uav-2025-record-contracts-signed-nato-certification-and-strong-cash-position-for-further-growth
[sec]: https://www.securitymagazin.cz/defence/drony-liaz-namestek-sulc-uohs-primoco-1404073130.html
[jtf]: https://www.jtbank.cz/clanky/comments/j3irae4ewy-primoco-uav-spoluzakladatel-g-fulopp-snizil-podil
[kz8]: https://zpravy.kurzy.cz/838813-skupina-jt-se-stala-druhym-nejvetsim-minoritnim-akcionarem-primoco-uav/
[kzb]: https://zpravy.kurzy.cz/876254-primoco-uav-l-semetkovsky-kupoval-akcie/
[sz]: https://www.seznamzpravy.cz/clanek/ekonomika-finance-akcie-fondy-zakladatele-primoca-se-rozesli-cast-vyrobce-dronu-koupila-j-t-293186
[eul]: https://eulerpool.com/stock/CZ0005135970
[rh]: https://militarnyi.com/en/news/one-150-uav-with-rheinmetall-air-to-air-missiles-to-complete-testing-in-2026/
[storm]: https://www.armadainternational.com/2025/06/hold-that-door-electronic-warfare/
[ar5]: https://www.armyrecognition.com/news/aerospace-news/2026/british-army-orders-combat-proven-tekever-ar5-surveillance-drones-deployed-in-ukraine
[jump]: https://defensemirror.com/news/39337
[jumpdk]: https://www.uasvision.com/2025/02/13/aerovironment-gets-181m-contract-from-denmark-for-jump-20-reconnaissance-drones/
[thai]: https://defense-studies.blogspot.com/2022/03/navy-signs-purchase-of-schiebel.html
[tek]: https://theaiinsider.tech/2026/09/23/tekever-raises-580m-in-series-d-funding-at-6-4-billion-valuation/
[ua33]: https://www.unmannedairspace.info/counter-uas-systems-and-policies/ukrainian-interceptors-downed-more-than-33000-russian-drones-in-march/
[u24]: https://united24media.com/war-in-ukraine/ukrainian-thermal-camera-spots-russian-orlan-31-km-away-before-drone-hunts-it-down-24246
[c1]: https://stockanalysis.com/quote/ams/CSG/statistics/
[c2]: https://stockanalysis.com/quote/pra/COLT/statistics/
[c3]: https://stockanalysis.com/quote/epa/EXA/statistics/
[c4]: https://stockanalysis.com/quote/sto/MILDEF/statistics/
[c5]: https://stockanalysis.com/quote/etr/R3NK/statistics/
[c6]: https://stockanalysis.com/quote/etr/HAG/statistics/
[c7]: https://stockanalysis.com/stocks/avav/statistics/
[c8]: https://stockanalysis.com/quote/epa/ALDRV/statistics/

## Added after review, 24 December 2026

Added by the modeler while answering `data/skeptic_raw.md`. The dossier above is unchanged.

- **Large contracts.** The June 2026 letter said "final-stage negotiations are underway regarding several additional significant contracts, which we expect to conclude during the current year". None was found by 24 December 2026.
- **Cash.** The half-year report, signed 28 August 2026, gives "approximately CZK 275 million in bank accounts and a further CZK 132 million in receivables". The balance sheet for 30 September shows 205.4M. No aircraft was delivered in September. No reason is given.
- **Leases.** Published repayments for 2025 are 11.4M for six months, 14.9M for nine months and 5.0M for the year. A running total cannot fall, so the "12M after lease payments" above is not reliable, and the derived fourth quarter shows a payment coming in. The lease table in the 2025 report is the better source: 5.6M due in 2026 (935K + 4,700K), 22.6M in all.
- **Supervisory board.** Jan Sechter resigned as chair on 25 February 2026 and as a member on 28 February. Vladan Sevcik (quality director) became chair. Lenka Holsteinova (legal director) joined on 1 March. Jakub Fojtik (sales director) is the third member. Source: 2025 annual report, note 30 and governance statement.
- **Wrong citation above.** The 100M for plant machines is in the half-year report of August 2026, not in the May deck.
- **Fourth quarter of 2025.** Two aircraft delivered, 134.6M of revenue, about half of the year's EBITDA. What was billed is not disclosed.
- **Peer multiples, StockAnalysis, 24 December 2026** (value to sales, value to EBITDA, shares that trade freely). Pages are `https://stockanalysis.com/quote/<exchange>/<ticker>/statistics/`.

| Company | EV / sales | EV / EBITDA | Free float |
|---|---|---|---|
| CSG | 1.70 | 6.56 | 15% |
| Colt CZ | 2.45 | 11.07 | 24% |
| Dassault Aviation | 2.11 | 13.51 | 22% |
| Theon | 6.77 | 25.60 | 30% |
| Kongsberg | 9.03 | 39.66 | 46% |
| Avon Technologies | 2.99 | 17.73 | 82% |
| RENK | 3.02 | 18.41 | 77% |
| Chemring | 3.45 | 20.02 | 81% |
| Invisio | 4.66 | 22.66 | 99% |
| MilDef | 4.95 | 24.30 | 89% |
| Exail | 3.94 | 31.71 | 58% |
| Exosens | 7.31 | 33.63 | 64% |
| Bittium | 9.83 | 43.36 | 52% |
