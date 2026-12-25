# Smart Eye AB (Nasdaq First North Growth Market Stockholm: SEYE): research dossier

As of 24 Dec 2026. Share price SEK 42.58 (23 Dec close). [Price history][px] December year end. **All money is Swedish kronor (SEK) unless marked.** Nothing is converted except where a line says so.

Smart Eye writes software that watches the driver through a small camera and warns if he or she is distracted or drowsy. Car makers pay a fee per car. It also sells hardware kits for trucks and buses (AIS), eye trackers for laboratories, iMotions (software for studying human behaviour) and Affectiva (testing how viewers react to adverts).

Labels: [R] reported by the company, a regulator or a rival. [G] company plan or claim. [C] broker estimate. [I] my sum or inference. [S] secondary source.

Data files: `processed/accounts.csv` (3,005 rows, each with link and page), `processed/accounts_checks.csv` (334 checks), `processed/facts.csv` (310 model inputs), `processed/design_win_orders.csv` (54 orders), `processed/design_wins_by_report.csv`, `processed/drivers_quarterly.csv`, `processed/share_issues.csv`, and `raw/` (prices, insider trades, short positions, comparable companies, Seeing Machines record, `pdf_manifest.csv` with links and hashes for the reports).

Words used: **DMS** = driver monitoring. **Cabin monitoring** (OMS, CMS, "interior sensing") = watching passengers too. **Design win** = a car maker has picked the software for one car model. **K3** = the Swedish accounting rules used until June 2026. **IFRS** = the international rules used since.

## The 10 facts that matter most for valuation

1. **The first operating profit is mostly a change of rules.** Q3 2026 showed +5.2M under IFRS. The first half was -36.5M under the old rules and +9.0M under the new ones, a gap of about 23M a quarter. [R] [Q2 report][q2], [Q3 report][q3] On the old rules Q3 would be about -17M, after -16M in Q1 and -21M in Q2. [I] The business did still improve: gross profit rose 34.4M on a year ago. [R] [Q3 report][q3]
2. **It still burns cash: 72.0M in nine months, 8.0M a month.** The "free cash flow" of -3.0M in Q3 leaves out 10.2M of lease payments and 8.8M of interest. [R] [Q3 report][q3]
3. **Cash lasts about 16 months from September 2026, or about 12 until a bond rule bites.** 64.0M of cash plus 61.5M from new bonds, at 8.0M a month. [I] [Q3 report][q3], [bond release][tap] The overdraft adds 31.7M. Growth and the 40M saving plan could stretch this a lot.
4. **360M of bonds fall due in one piece on 18 December 2028.** That is 22% of today's market value, at STIBOR plus 7%. [R] [Bond terms][bt], [I] for the 22%.
5. **Car software sales tripled, then paused.** Auto & Integration software went from 70.3M in all of 2025 to 93.2M in the first half of 2026, then 50.1M in Q3. The chief executive says car royalties *fell* in Q3 because Europeans buy fewer cars in summer. [R] [Q3 report][q3]
6. **The pipeline has stopped growing.** New orders announced fell from 2,880M (2023) to 1,360M (2024), 490M (2025) and 550M (2026). [I] Sum of `design_win_orders.csv`, which links each release. The company says it needs about 50 new wins a year to hold its share. [G] [Q3 report][q3] It added 11 in the year to February 2026 and 18 since. [I] [Q4 report][q4], [Q3 report][q3] In November it stopped publishing the total order value. [R] [Q3 report][q3]
7. **Each car seems to pay far less than the order book implies.** The book works out at 53 to 76 kronor a car. Sales and cars on the road suggest about 28 to 41 kronor in 2025. [I] Section L.
8. **The closest rival's fee per car has dropped by more than a third while volume exploded.** Seeing Machines: US$11.88 in early 2022, US$7.49 in early 2026. Cars per quarter went from 0.51M to 1.96M in a year. [I] [Q1 FY2027][s1], [FY2026][s5], [FY2024 slides][pres]
9. **Rivals are cheap or failing.** Tobii wrote off 180M of driver monitoring and is looking for a way out. [R] [Tobii Q3][t3] Cipia sold its car business to Harman and became a food importer. [R/S] [Harman][harman], [StockAnalysis][cipst] Good for market share, bad for what a buyer would pay.
10. **The law is now fully in force in Europe, and other regions follow late.** Every new car, van, truck and bus in the EU needs a distraction warning since 7 July 2026. [R] [EU law][gsr] China's rule starts 1 January 2027 but Smart Eye has announced few Chinese wins and local suppliers are strong. [I] Japan starts only in September 2031. [S] [Gasgoo][gas], [Herald][jp] The US has no rule and no date. [S] [CBT][cbt]

## MISSING

| Item | What was tried |
|---|---|
| Cars shipped per quarter | Never published. Only "more than" totals: 2M, 3M, 4M. All reports searched |
| Fee per car | Never published. Three estimates in section L |
| Licence sales in kronor before 2025 | Reports give only growth ("over 100%") |
| Minimum payments and one-off licence sums | Not disclosed. Reports say agreements "rarely include commitments regarding purchasing volumes" |
| Customers above 10% of sales | Not disclosed in the 2021 to 2025 annual reports or the 2026 prospectus |
| Value delivered from past wins, order by order | Not disclosed. Whole-book test in section B |
| Sales of iMotions, Affectiva, research instruments and AIS separately | Not given in kronor. Only growth remarks |
| Yearly cost of staff shares | Not found as one figure in the reports read. Q4 2025 says "SEK 6.2 million" more than a year earlier |
| Tap bond fees | Release gives price, not fees |
| Trading unit, price limits and rules for foreign buyers | Not found in the company or market pages opened; trading tools were off limits |
| Reason the finance chief left | Release gives none |
| Discount on the October 2021 issue | Release does not state it |
| Second broker's forecasts | One estimate on StockAnalysis. FMP estimates refused on this plan |
| Price Harman paid for Cipia | Release and two searches: none given |
| Sales of emotion3D | Not in the release |
| World DMS forecasts from S&P, TechInsights, Yole | Paid reports; S&P page refused (403) |
| NHTSA's February 2026 report to Congress | Site refused (403). Not worked around |
| Affärsvärlden analyses | Site would not load (redirect loop). Not worked around |
| Seeing Machines quarterly volumes before 2024 | Half-years used instead |

## A. Segments

Two segments since Q3 2026. The old split put research instruments in Behavioral Research; the new one moves them to Auto & Integration. So old and new series do not join.

**New split, IFRS** [R] [Q3 report][q3]

| SEK M | FY2025 | 9M 2025 | 9M 2026 | Q3 2025 | Q3 2026 |
|---|---|---|---|---|---|
| Auto & Integration sales | 244.4 | 167.6 | 290.9 | 59.5 | 95.7 |
| of which software | 70.3 | 48.6 | 143.3 | 20.7 | 50.1 |
| of which systems (hardware) | 77.9 | n/d | 54.3 | 19.6 | 18.6 |
| of which services (engineering) | 90.3 | 65.0 | 89.5 | 18.6 | 25.4 |
| Gross margin | 88% | 90% | 92% | 90% | 92% |
| EBITDA | 21.1 | 6.1 | 108.7 | 14.1 | 37.5 |
| Operating profit | -51.3 | -47.6 | 37.8 | -4.1 | 10.8 |
| Behavioral Research sales | 165.2 | 117.5 | 115.0 | 40.3 | 40.7 |
| of which software | 123.2 | n/d | n/d | 29.0 | 29.6 |
| of which systems / services | 32.9 / 9.0 | n/d | n/d | n/d | 8.4 / 2.7 |
| EBITDA | 42.6 | n/d | 30.3 | n/d | 11.8 |
| Operating profit | 5.2 | n/d | n/d | n/d | 2.1 |
| Group costs, EBITDA | -28.2 | n/d | -26.0 | n/d | -7.6 |
| **Group sales** | **403.7** | **281.3** | **402.1** | **99.1** | **134.8** |

n/d = not copied here; more lines are in `accounts.csv`. Product lines are sales to outside customers, so they add to slightly less than segment sales.

**Old split by quarter** [R] each quarter's report is linked in `drivers_quarterly.csv`; latest: [Q2 2026][q2]

| | Automotive sales | Organic growth | Licence growth stated | Behavioral sales | Organic growth |
|---|---|---|---|---|---|
| Q1 2023 | 13.7 | n/d | n/d | 50.6 | n/d |
| Q2 2023 | 19.9 | n/d | n/d | 49.0 | n/d |
| Q3 2023 | 24.0 | 83% | n/d | 53.7 | 17% |
| Q4 2023 | 30.8 | 121% | n/d | 60.5 | 29% |
| Q1 2024 | 32.8 | 138% | n/d | 53.3 | 6% |
| Q2 2024 | 32.9 | 66% | n/d | 56.7 | 16% |
| Q3 2024 | 32.4 | 35% | over 100% | 46.6 | -13% |
| Q4 2024 | 35.8 | 42% adj. | over 200% | 64.4 | 7% |
| Q1 2025 | 39.2 | 27% | over 100% | 50.9 | -5% |
| Q2 2025 | 41.6 | 42% | over 100% | 50.5 | -1% |
| Q3 2025 | 48.6 | 61% | over 150% | 50.5 | 18% |
| Q4 2025 | 65.4 | 69% [C] | over 100% | 56.9 | n/d |
| Q1 2026 | 82.1 | 122% | n/d | 44.4 | n/d |
| Q2 2026 | 93.2 | 128% | over 200% | 47.6 | -7% |

Yearly automotive sales: 41.3M (2020), 47.2M, 49.9M, 88.2M, 133.8M, 194.9M (2025). The Q4 2025 growth figure is from [Redeye][rq].

**What the units do**
- iMotions grew 7% in Q2 2026 (which includes Affectiva's media testing). [R] [Q2 report][q2] Research hardware is the weak part. [R] [Q2 report][q2]
- Behavioral Research as a whole has not grown: 214M in 2023, 221M in 2024, 209M in 2025 on the old split. [R] [2025 report][ar], [Q4 2023][q423]
- AIS kits: more than 10,000 units in 2025. [R] [2025 report][ar] Optix ordered for 4,000 vehicles. [R] [Release][optix]
- Q4 has been the best quarter in Behavioral Research three years running. [I] table above

**Group accounts, old rules (K3)** [R] [2025 report][ar], [2021 report][ar21]

| SEK M | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Sales | 49.8 | 65.1 | 109.7 | 219.5 | 302.2 | 355.0 | 403.7 |
| EBITDA | -87.2 | -55.6 | -71.7 | -193.8 | -124.9 | -82.3 | 4.9 |
| Operating result | -105.7 | -77.2 | -130.9 | -343.0 | -282.9 | -250.3 | -163.5 |

2025 under IFRS: EBITDA 35.5M, operating result -74.4M, net result -89.0M. [R] [Q3 report][q3]

**Checks.** 334 sums were tested: 290 exact, 36 rounding, 8 explained differences. The largest is a misprint in the Q4 2024 cash flow that counts 25M twice.

## B. Drivers

Car software sales = models in production x cars per model a year x fee per car, plus one-off licences.

**Design wins** [R] links in `design_wins_by_report.csv`

| Report | Wins | Lifetime value, SEK M | Car makers | Models entered production |
|---|---|---|---|---|
| May 2019 | 43 | 1,000 | 5 | |
| Oct 2020 | 83 | 2,100 | 12 | |
| Oct 2021 | 89 | 2,275 | 13 | |
| Oct 2022 | 100 | 2,485 | 14 | |
| Mar 2023 | 217 | 4,365 | 19 | |
| Feb 2024 | 315 | 6,915 | 21 | 40 (end 2023) |
| Feb 2025 | 359 | 8,335 | 22 | 75 |
| May 2025 | 365 | 8,660 | 23 | 85 |
| Aug 2025 | 365 | 8,660 | 23 | 90 |
| Nov 2025 | 366 | 8,710 | 23 | 105 |
| Feb 2026 | 370 | 8,775 | 24 | 125 |
| May 2026 | 372 | 8,850 | 24 | 140 to 155 |
| Aug 2026 | 379 | 9,015 | 24 | 175 |
| Nov 2026 | 382 | no longer given | 24 | 185 |
| Dec 2026 | 388 | no longer given | 24 | |

- Of 185 that entered production, 15 have left and 170 are running. [R] [Q3 report][q3]
- By region at August 2026: North America 126 wins (28 in production), Europe 156 (94), Asia 97 (53). [R] [Q2 report][q2] **North America has 98 models still to start, about half of the waiting list.** [I]
- The company expected 200 to 250 models in production by the end of 2026. [G] [2025 report][ar] It had 185 in September and added ten in Q3. [R] [Q3 report][q3] The low end looks out of reach. [I]
- Named customers: Volvo Cars, Audi, Porsche, GM, Geely, BMW, Polestar, Nissan. [R] [700M order][vol], [2025 report][ar]

**New orders by year** [I] sum of `design_win_orders.csv`

| | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| Value, SEK M | 475 | 600 | 650 | 175 | 1,520 | 2,880 | 1,360 | 490 | 550 |
| Models in the orders | 12 | 27 | 27 | 6 | 104 | 102 | 63 | 11 | 72 |

2026 has 46 models that only add cabin monitoring to cars already won (75M, about 1.6M a model). [R] [December order][oms46] Without them it is 26.

**The biggest orders**

| Date | Customer | Models | SEK M | Start | Link |
|---|---|---|---|---|---|
| Dec 2023 | North American maker; Smart Eye supplies directly | 46 | 1,550 | volume from 2027 | [Release][o1550] |
| Dec 2022 | Large North American maker | up to 53 | 800 | n/d | [Release][o800] |
| Aug 2024 | Volvo Cars, Audi, Porsche, GM, one more | 35 | 700 | 2025 to 2026 | [Release][vol] |
| Sep 2023 | New Japanese customer | 12 | 500 | mid 2025 | [Release][o500] |
| Mar 2020 | Four car makers | 24 | 500 | n/d | [Release][o2020] |
| Dec 2022 | European-American group | 34 | 350 | n/d | [Release][o350] |
| Mar 2023 | Korean maker | 12 | 350 | n/d | [Release][ok350] |
| Jan 2024 | One of the world's largest producers | 19 | 200 | end 2026 | [Release][o200] |
| Apr 2025 | New Japanese maker; supplies directly | 2 | 200 | mid 2027 | [Release][oj200] |

**What later came in.** In August 2026 the company put all wins at 9,015M and the part still to come at 7,600M. [R] [Q2 report][q2] So 1,415M has gone from the book. Car sales from Q2 2020 to Q2 2026 add up to only 721M, and that includes engineering and hardware. [I] So about half of what left the book was never booked as sales. Smaller volumes, ended models and a weaker dollar are the likely reasons. The company says the 9,015M uses the exchange rate on each win date, and the 7,600M uses Q1 2026 rates. [R] [Q2 report][q2]

**Cars on the road**

| When | Total | Source |
|---|---|---|
| Oct 2021 | over 0.5M | [Q3 2021][q321] |
| Apr 2025 | over 2M | [2024 report][ar24] |
| End 2025 | over 3M | [2025 report][ar] |
| Shortly after | over 4M | [2025 report][ar] |

The 2025 report says the number "more than doubled" in 2025. [R] [2025 report][ar] So 2025 added very roughly 1.7M to 2.5M cars. [I]

**Timing.** Win to production takes one to three years. A model then sells for 7 to 10 years outside China and 1 to 4 years in China. [R] [Q3 report][q3] Customers report volumes four to six weeks after the quarter, so part of each quarter is an estimate booked as accrued income. [R] [2025 report][ar]

**Accrued income keeps climbing.** 22.5M (2022), 36.6M, 76.8M, 89.2M (2025). The wider line including prepaid costs was 92.2M at year-end 2025 and 138.4M in September 2026. [R] [2025 report][ar], [2023 report][ar23], [Q3 report][q3] Some one-off licences are booked over time before they are paid. This is the line to check first each quarter.

**Next steps for the model.** The company's own scenario has 560 active wins in 2030. [G, read off a chart] [Q3 report][q3] It puts driver monitoring in 25% of the world's new cars in 2026, 50% in 2030 and 75% in 2035 to 2040. [G] [Q3 report][q3]

## C. Guidance, record and forecasts

**What the company says now**

| Goal | Words or number | Source |
|---|---|---|
| Full-year 2026 | "on track towards a positive full year"; Q4 outlook "quite strong" | [G] [Q3 report][q3] |
| Costs | 40M a year lower, starting Q1 2027, full from Q2 2027 | [G] [Q3 report][q3] |
| Free cash flow | positive in 2026 (said in February 2026) | [G] [Q4 report][q4] |
| Share of design wins | at least 40% outside China; says 38% now | [G] [Q3 report][q3] |
| 2027 (staff share programme) | pays from sales above 800M and operating margin above 12.5% | [G] [AGM notice 2025][agm25] |
| 2028 (staff share programme) | pays from sales above 925M and operating margin above 19% | [G] [EGM notice 2026][egm] |

The last two are not guidance to investors. They are the only public numbers that show what the board thinks is reachable. Reaching 800M means doubling 2025 sales in two years.

**Record against old goals**

| Said | Goal | What happened |
|---|---|---|
| 2016 report [2016 report][ar16] | 36M vehicles with eye tracking in 2025 | China sold 5.6M such cars in 2025 [S] [ResearchInChina][gii]; the company puts the world at 25% of new cars in 2026 [Q3 report][q3]. Far short |
| August 2018 [Report][q218] and October 2021 [Report][q321] | Orders worth 10 billion in the market to be decided within about 18 months | All Smart Eye wins to August 2026 add up to 9 billion [Q2 report][q2]. Far short |
| January 2023 rights issue | Cash positive in the second half of 2024 [Release][rights] | Missed. Still negative in Q3 2026 |
| February 2024 | Profitable "later in 2024" [Q4 2023][q423] | Missed. EBITDA -82M in 2024 |
| November 2024 | EBITDA positive early 2025, cash positive two to three quarters later [Q3 2024][q324] | EBITDA came in Q2 2025. Cash did not |
| April 2026 | "only a few quarters away from positive cash flow" [2025 report][ar] | Not yet |
| April 2026 | 200 to 250 models in production by year-end [2025 report][ar] | 185 in September |

Growth promises were late by about two years. Direction was right; dates were not. [I]

**Forecasts**

| SEK M | 2026 | 2027 | 2028 | Source |
|---|---|---|---|---|
| Sales, one analyst, December | 551.7 | 857.1 | n/d | [StockAnalysis][fc] |
| Operating result, same | -30.0 | n/d | n/d | [StockAnalysis][fc] |
| Sales, Redeye, February | 723.4 | 1,017.7 | 1,184.0 | [Redeye][rq] |
| Operating result, Redeye, February | 82.1 | 305.2 | 435.2 | [Redeye][rq] |

- The 2026 figure needs 149.6M in Q4, 11% above Q3. [I]
- The 2026 sales forecast has dropped 24% since February. [I]
- StockAnalysis also shows a 2026 net profit of 65M beside an operating loss. That does not fit, so do not use it. [I]
- Targets: average 98, range 88 to 108. [C] [StockAnalysis][fc] Redeye's base value is 88. [C] [Finwire][fin] A copy of its note says 91. [C] [Börsvärlden][bv] Redeye also hosts the company's results calls [R] [Q3 report][q3]; I could not confirm whether Smart Eye pays for the coverage.
- Redeye itself wrote that "Management has struggled to deliver on promises consistently". [C] [Redeye][rq]

## D. Capital structure

**Cash first** [R] [Q3 report][q3], [Q2 report][q2], [Q1 report][q1], [Q4 report][q4]

| SEK M | Q4 2025 | Q1 2026 | Q2 2026 | Q3 2026 | 9M 2026 |
|---|---|---|---|---|---|
| Rules | K3 | K3 | K3 | IFRS | IFRS |
| Operating cash flow | 2.9 | 3.9 | 9.5 | 25.2 | 74.5 |
| Investments | -36.4 | -36.1 | -33.3 | -28.3 | -97.7 |
| Lease repayments | in operations | in operations | in operations | -10.2 | -29.0 |
| Interest paid | in operations | in operations | in operations | -8.8 | -26.4 |
| Change in cash | n/d | -34.1 | -15.6 | -22.3 | -72.0 |
| Cash at the end | 134.8 | 100.0 | 85.9 | 64.0 | 64.0 |
| Cash plus unused overdraft | 166.4 | 131.7 | 117.7 | 95.7 | 95.7 |

**Do not compare Q3's 25.2M with earlier quarters.** IFRS moved leases and interest out of operating cash flow. After both, Q3 gives about 6.2M. [I]

Nine months also had 8.1M from new shares tied to the staff programme. Without it about 80M left the company. [I]

**How long the cash lasts** [I]

| Case | Months from 30 Sep 2026 |
|---|---|
| Until zero, at 8.0M a month, with the new bond money | 16 |
| Until cash is below one year of bond interest (about 33M) | 12 |
| Until zero, also using the 31.7M overdraft | 20 |
| Until zero, at 8.0M less 3.3M of savings from the start | 27 |

Fees on the new bonds and the 5.5M a year of extra interest are not included. The prospectus says cash was enough for 12 months, and that a shortfall could mean new debt or new shares. [R] [Prospectus][pro]

**The gap to close.** Annualised, 2026 operations bring in about 99M before interest. Investments (130M), leases (39M) and interest (35M) take 204M. The gap is about 105M a year. The savings plan covers 40M. The other 65M to 70M must come from more sales. [I] from [Q3 report][q3]

**The bonds** [R] [Bond terms][bt], [first issue][bond1], [addition][tap]

| Term | Detail |
|---|---|
| Amount | 300M issued 18 December 2025 at 100%; 60M added, priced 27 November 2026 at 102.5%, settled 4 December. Total 360M. Frame 600M |
| Interest | 3-month STIBOR (not below zero) plus 7.00%, paid quarterly. About 9% now [I] |
| Due | 18 December 2028, all at once |
| Security | None. Senior unsecured. No pledge of important software rights to others |
| Early repayment | 103.50% plus interest up to 18 December 2027; then 101.75%, 100.875% from month 30, 100.35% from month 33 |
| Holders may sell back | At 101% if someone takes over 50%, or on delisting |
| Tested every quarter | Cash of at least 12 months of bond interest |
| Tested for new debt | Net debt to EBITDA at most 3.0, on the old accounting rules |
| Also allowed | Overdraft of SEK 20M and DKK 8M, working capital lines to 50M, leases to 35M, earn-outs to 150M, 25M general |
| Not allowed | Dividends and share buybacks |
| Use of the 60M | "general corporate purposes", including investments and acquisitions |

- **The new-debt test looks shut today.** Net debt on bonds alone is about 235M after the addition. Old-rules EBITDA was 4.9M in 2025 and 54.3M in the first half of 2026. [R/I] [Q2 report][q2], [2025 report][ar] The 60M was still placed, so I could not confirm which exemption or test figure was used.
- Leases of 73.4M and other long debt of 64.0M (iris licence and Sightic earn-out) come on top. [R] [Q3 report][q3]
- History: a 150M loan from October 2024 at 1% a month [Release][credit], 50M more in September 2025, both repaid in December 2025 at a cost of 17.0M. [R] [Q4 report][q4] A 60M bridge loan in 2022. [R] [Rights issue][rights]

**Value today** [I] from [Q3 report][q3], price [StockAnalysis][px]

| | SEK M |
|---|---|
| 39,198,762 shares x 42.58 | 1,669 |
| + bond (book value) | 295 |
| + leases | 73 |
| + iris licence and earn-out | 64 |
| - cash | -64 |
| **Enterprise value** | **2,037** |
| Sales, last 12 months | 524 |
| **EV to sales** | **3.9** |

The new bonds add as much cash as debt, so they barely move this.

**Every share issue since listing** [R] links in `share_issues.csv`; [share history][sh]

| Date | What | New shares | Price | SEK M | Discount |
|---|---|---|---|---|---|
| Dec 2016 | Listing on First North | 1,750,000 | 46.00 | 80.5 | n/a |
| Jan 2018 | Sale to chosen investors | 991,089 | 44.00 | 43.6 | 6.4% to 5-day average |
| Sep 2018 | Sale to chosen investors | 2,191,157 | 52.00 | 113.9 | 7.0% to 10-day average |
| May 2019 | Sale to chosen investors | 1,972,041 | 101.50 | 200 | 1.6% |
| Oct 2020 | Sale to chosen investors | 1,511,898 | 125.00 | 189 | 2.9% |
| May 2021 | Sale to chosen investors | 1,122,449 | 245.00 | 275 | 0% |
| 2021 to 2023 | Affectiva, paid in shares | 2,354,668 | 238.50 | n/d | deal price |
| Oct 2021 | Sale to chosen investors | 1,200,000 | 183.00 | 220 | MISSING |
| Nov 2021 | iMotions, paid in shares | 1,019,493 | 197.39 | 201 | deal price |
| Feb 2023 | Rights issue, 4 new for 7 | 12,704,540 | 25.50 | 324 | about 45% to last close before terms [I] |
| Jan 2024 | iMotions extra payment | 153,536 | 79.99 | 12 | deal price |
| Mar 2024 | Sale to chosen investors | 1,650,000 | 91.00 | 150 | 4% |
| Jan 2025 | Fingerprint Cards licence | 460,885 | 62.38 | 29 | deal price |
| Jul 2025 | Staff, 2022 programme | 497,280 | free | 0 | |
| Feb 2026 | Sightic | 724,544 | 83.50 | 61 | 20-day average |
| May 2026 | Staff, 2023 programme | 520,285 | free | 0 | |

- Investors have put in about 1.6 billion in cash at 25.50 to 245 kronor. The whole company is worth 1.67 billion now. [I]
- **Still to come:** staff programmes for 2024, 2025 and 2026 can add at most 1,968,800 shares, 5.0%. [R] [EGM notice][egm]
- The board may issue up to 10% new shares before the next annual meeting without asking again. [R] [AGM notice][agm26] No announced plan to do so was found.
- The first version of the 2026 programme was withdrawn at the annual meeting. An extra meeting passed it on 29 June 2026. [R] [AGM bulletin][agmb]

**Holders, 30 September 2026** [R] [share page][sh]

| Holder | Share |
|---|---|
| Handelsbanken Fonder | 6.97% |
| Avanza Pension (small savers' accounts) | 6.12% |
| Mats Krantz (founder) | 3.06% |
| Anders Jöfelt (chairman) | 3.03% |
| Martin Krantz (chief executive) | 2.65% |
| Linda Jöfelt | 2.25% |
| Suka-yhtiöt | 2.04% |
| Molcap Invest | 1.94% |
| Peter Hartzbech (iMotions founder) | 1.60% |

No holder controls it. The page prints shares on an older share count, so percentages are slightly high. The November prospectus shows Handelsbanken at 8.19%. [R] [Prospectus][pro]

**Trading.** Average daily value: 6.3M over 20 days, 9.5M over 60 days, 18.2M over 250 days. [I] [Price history][px] Short positions total 3.6% of shares. [R] [Swedish regulator][short] Sightic sellers are locked in steps for up to 12 months from February 2026. [R] [Completion][sight]

**Assets.** Goodwill 618M, capitalised development 532M, bought technology 312M, other intangibles 92M. Together 1,554M against equity of 1,496M. [R] [Q3 report][q3] So nothing solid stands behind equity. [I] In Q3 the parent company wrote down its shares in subsidiaries by 144M; the group accounts did not take a hit. [R] [Q3 report][q3] That is a warning on the price paid for Affectiva and iMotions. [I]

## E. Deals

| Date | Target | Buyer | Price | Price to sales | Note |
|---|---|---|---|---|---|
| May 2021 | Affectiva | Smart Eye | US$73.5M | about 14.7 | US$67.5M in shares. Sales about US$5M. [R/I] [Release][affe] |
| Oct 2021 | iMotions | Smart Eye | 400M, plus up to 50M | about 4.2 | Sales about 95M. [R/I] [Release][imo] |
| Dec 2023 | AutoSense | Tobii | at least US$45M, nothing up front | about 10 to 15 on the sales it expected | Expected 500M sales in 2028. [R/I] [Release][tb] |
| Jan 2025 | Iris recognition licence | Smart Eye from Fingerprint Cards | about 50M | n/a | Partly in shares. [R] [2024 report][ar24] |
| Jun 2025 | Cipia's car business | Harman | MISSING | MISSING | Rest of Cipia became a shell. [R] [Harman][harman] |
| Aug 2025 | emotion3D | indie Semiconductor | US$20M, plus up to US$10M | MISSING | [R] [Release][emo] |
| Feb 2026 | Sightic (drug tests by phone camera) | Smart Eye | 60.5M in shares, plus up to 50M | n/d | Extra payment depends on sales and orders. [R] [Release][sight] |
| Dec 2026 | Seeing Machines loan | Magna | US$64M loan, 10% interest | n/a | Not a purchase, but ties the rival to a big car supplier. [S] [Proactive][smre] |

Losing bidders: none named in any release. Peak prices were paid in 2021, mostly in Smart Eye shares at about 238 and 197 kronor. Recent deals are small and mostly shares or promises. **No recent deal supports a high multiple for this kind of software.** [I]

**Listed companies, about 24 December 2026** [S] StockAnalysis, links in `comps_stockanalysis_2026-12-24.csv`

| Company | EV to sales | Price to sales | Closeness |
|---|---|---|---|
| Smart Eye | 3.9 | 3.2 | |
| Seeing Machines | 3.1 | 2.4 | Same product. Best match |
| indie Semiconductor | 2.8 | 1.6 | Chips; owns emotion3D |
| Cerence | 1.3 | 1.2 | Voice software for cars, fee per car |
| Mobileye | 1.3 | 2.0 | Driver assistance; new DMS rival |
| Tobii | 1.1 | 0.3 | Eye tracking, in distress |
| Minieye (China) | 0.6 | 0.6 | Driver assistance and DMS |
| ArcSoft (China) | 9.5 | 11.4 | Phone camera software plus cars |

**Smart Eye is dearer than every match except ArcSoft.** [I]

## F. Costs, staff shares, depreciation and tax

| SEK M | Q3 2025 | Q3 2026 | Source |
|---|---|---|---|
| Gross profit | 86.4 | 120.8 | [R] [Q3 report][q3] |
| Gross margin | 87% | 89.6% | [R] [Q3 report][q3] |
| Selling costs | 36.3 | 41.1 | [R] [Q3 report][q3] |
| Administration | 32.0 | 27.2 | [R] [Q3 report][q3] |
| Research and development | 25.6 | 51.4 | [R] [Q3 report][q3] |
| Depreciation and amortisation (inside the lines above) | 27.3 | 36.4 | [R] [Q3 report][q3] |

- Selling, administration and research together: 93.8M a year ago, 121.0M a quarter on average in the first half of 2026, 119.7M in Q3. Costs rose 28% in a year but are now flat. [I] [Q3 report][q3]
- **Development on the balance sheet.** 175.1M was added in 2025 (97.2M in 2024), including the iris licence. Only 51.7M was amortised. The write-off time is ten years, long for software. [R] [2025 report][ar]
- Cash put into intangibles: 114.9M in 2025 and 94.1M in nine months of 2026. That is 23% of 2026 sales. [R/I] [2025 report][ar], [Q3 report][q3]
- If that spending were a cost, nine-month EBITDA of 113M would be 19M. Take off leases of 29M and it is negative. [I]
- Staff: 270 on average in 2025, 289 in 2024. Pay 223.6M, down from 266.0M. [R] [2025 report][ar]
- About half of costs (51%) are in kronor. A 10% move in the euro and dollar changes costs by about 25M. No hedging. [R] [Prospectus][pro]
- Staff shares: three programmes run now. The yearly cost was not found as one figure. The model can use the share count (up to 1.97M) instead. [R] [Q3 report][q3]
- **Tax losses: 1,779M** at September 2026. The balance sheet counts 262.6M of deferred tax for them and other items. A change of owner can limit their use. [R] [Q3 report][q3], [2025 report][ar] At Sweden's tax rate little tax is due for years. [I]

## G. Customers and countries

**Sales by region** [R] [2025 report][ar]

| SEK M | 2024 | 2025 |
|---|---|---|
| Nordics | 7.6 | 11.4 |
| Rest of Europe | 76.9 | 108.6 |
| North America | 164.5 | 163.3 |
| Asia | 91.6 | 112.1 |
| Other | 14.5 | 8.3 |

- North America did not grow in 2025. Asia had been 51.1M in 2023. [R] [2025 report][ar], [2024 report][ar24]
- **Customers above 10%: not disclosed.** Order values hint at concentration: two North American orders are 2,350M, about a quarter of the published order book. [I] [1,550M][o1550], [800M][o800]
- Of the 24 car makers won, 20 had a car in production in August 2026. [R] [Q2 report][q2]
- Agreements rarely promise volumes. [R] [2023 report][ar23] The customer bears no cost if a car sells badly. [I]

## H. Management and insider dealing

| Person | Role | Note |
|---|---|---|
| Martin Krantz | Chief executive, founder | Owns 2.65%. [R] [share page][sh] |
| Anders Jöfelt | Chairman | Owns 3.03%. [R] [share page][sh] |
| Mats Benjaminsson | Finance chief to 15 December 2026 | Leaving announced 26 November, one day before the 60M bonds. No reason given. [R] [Release][cfoout] |
| Tural Bababejli | Finance chief until the new one starts | [R] [Correction][cfocorr] |
| Viktor Siewertz | Next finance chief, by 1 March 2027 | Earlier at IRLAB and PulPac. [R] [Release][cfoin] |

The one before him, Martin Bjuve, stayed from November 2022 to April 2023. [R] [Release][bjuve] The year-end report on 18 February 2027, the first full year under IFRS, may be prepared without a permanent one. [I]

**Insider trades** [R] [Swedish regulator][fi]; file `raw/insider_register_fi.csv`

| Date | Who | What | Price |
|---|---|---|---|
| Feb 2023 | Founders | Sold many subscription rights, used others | 25.50 for new shares |
| Jun 2024 | Lars Olofsson, director | Bought 21,000 | 108.30 |
| Aug 2024 | Finance chief | Bought 1,300 | 87.10 |
| Nov 2024 | Chief executive | Sold 41,000 | 59.73 |
| Jan 2025 | Chief executive | Sold 53,052 | 57.74 |
| Jul 2025, May 2026 | Management | Free shares from staff programmes | |

**No insider bought in the market after the August 2026 fall** (register checked 25 December 2026). [R] [Swedish regulator][fi]

**Why the shares fell 33% on 26 August 2026.** Sales grew 41%, so the price reaction was about quality:
- Order value hardly moved: 8,850M to 9,015M. [R] [Q2 report][q2]
- Cash fell from 134.8M to 85.9M in six months. [R] [Q2 report][q2]
- Accrued income and prepaid costs rose to 147.6M. [R] [Q2 report][q2]
- Behavioral Research shrank 7%. [R] [Q2 report][q2]
- Commentators feared another share sale. [S] [Placera][plac]
- The shares had risen to 101.70 a week before. [S] [Price history][px]

## I. Industry

**Law**

| Region | Rule | Dates | What it means |
|---|---|---|---|
| EU | Drowsiness warning | New models 6 Jul 2022; every new vehicle 7 Jul 2024 | Can be met by reading the steering. No camera needed. [R] [EU law][gsr] |
| EU | Distraction warning | New models 7 Jul 2024; every new vehicle 7 Jul 2026 | Cars, vans, trucks and buses. In practice needs a camera [I]. The law may also accept other technical ways to avoid distraction. [R] [EU law][gsr], [technical rule][addw] |
| Europe, crash tests | Euro NCAP from January 2026 | Checks of the driver give up to 25 points in Safe Driving | 15 for distraction and phones, 10 for drowsiness, impairment and an unresponsive driver. [R] [Protocol][ncap] |
| US | Impaired-driving technology (2021 law) | Rule was due November 2024. Missed, no date | The House voted 268 to 164 to keep it in January 2026. [S] [Carscoops][house], [CBT][cbt] |
| China | GB 47955-2026 for driver assistance | 1 January 2027 | Hands and eyes must be watched while assistance is on. Applies to cars with such assistance, not all. [S] [Gasgoo][gas] |
| Japan | Driver monitoring | New models September 2031; all September 2033 | [S] [Herald][jp], [MarkLines][ml] |
| Korea | Crash-test points only | 2026: up to 2 points | No law found. [S] [Asia Business Daily][kr] |

**The July 2026 date was the last big push from EU law.** After it, European growth comes from old models being replaced, from share and from car sales. [I]

**How many cars have it**

| Area | Year | Share or number | Source |
|---|---|---|---|
| World | 2026 / 2030 / 2035 to 2040 | 25% / 50% / 75% | [G] [Smart Eye][q3] |
| World | 2027 | 47M units, over half of new cars | [C] [ABI Research][abi] |
| World | 2030 | 71M units, driver and cabin together | [C] [ABI Research][abi2] |
| World | 2026 | up to about 22M cars | [C] [Redeye][rq] |
| China | 2025 | 5.64M cars, 24.6%. Cabin monitoring 1.42M, 6.2% | [S] [ResearchInChina][gii] |
| China | 2027 | over 14M cars | [S] [ResearchInChina][gii] |

World car output should be about 91M in 2027. [S] [AJOT][ajot] Smart Eye's 25% then means about 23M cars, in line with Redeye. [I] ABI's older forecast looks much too high. [I]

**Europe's car market.** 12.84M new cars were registered in January to November 2026, up 6.1%. BYD sold 365,203, up 128%. [R] [ACEA][acea] Chinese brands often use Chinese suppliers, so their growth takes cars away from Smart Eye's customers. [I]

**Rivals**

| Rival | State of play |
|---|---|
| Seeing Machines (Australia) | Now level or ahead in cars. 10.2M on the road in September 2026. 18 programmes with 11 car makers at June 2024. [R] [Q1 FY2027][s1], [FY2024][s24] |
| Tobii AutoSense (Sweden) | Won 100+ models with its purchase. Now wants out. Its contracts could go to Smart Eye, or to a stronger owner. [R] [Q3][t3], [I] |
| Cipia (Israel) | Car business now inside Harman. [R] [Harman][harman] |
| Mobileye | Won a big US car maker from 2027, "millions of vehicles", on the same chip as driver assistance. **The most serious threat.** [R] [Mobileye][mob], [I] |
| Magna | Mirror with camera for a German maker in China. Tied to Seeing Machines. [R] [Magna][mag] |
| Qualcomm | Its car chips can run several suppliers' software. No price or win found. [S] [Qualcomm][qc] |
| Chinese suppliers (ArcSoft, Minieye and others) | Strong at home; the market was 5.6M cars in 2025. Their shares were not found. [S/I] [ResearchInChina][gii] Minieye trades at 0.6 times sales, a sign of thin profit. [S/I] [Minieye][mini] |
| Car makers' own work | Tesla is said to do its own. No solid source for others. MISSING |

**Shares of cars by supplier: MISSING.** Smart Eye's 38% is of design wins, not cars. [G] [Q3 report][q3]

A cross-check: Seeing Machines added about 4.5M cars in the year to June 2026. Smart Eye added about 2M in 2025 and more in 2026. [R/I] [FY2026][s5], [2025 report][ar] **In cars built, Smart Eye does not look like the clear leader.** [I]

**Seeing Machines, the closest record**

| Half-year | Cars built | Royalties, US$ thousand | US$ per car [I] | Source |
|---|---|---|---|---|
| Jan to Jun 2022 | 203,503 | 2,418 | 11.88 | [Slides][pres] |
| Jul to Dec 2022 | 253,824 | 3,116 | 12.28 | [Slides][pres] |
| Jan to Jun 2023 | 385,127 | 4,464 | 11.59 | [Slides][pres] |
| Jul to Dec 2023 | 430,369 | 4,200 | 9.76 | [Slides][pres] |
| Jan to Jun 2024 | 694,877 | 6,432 | 9.26 | [Slides][pres] |
| Jul to Dec 2024 | 672,323 | 6,346 | 9.44 | [H1 FY2026][s6] |
| Jan to Jun 2025 | 846,456 | 8,060 | 9.52 | [FY2026][s5] |
| Jul to Dec 2025 | 1,088,530 | 8,444 | 7.76 | [H1 FY2026][s6] |
| Jan to Jun 2026 | 3,397,412 | 25,432 | 7.49 | [FY2026][s5] |

- Early 2026 leaves out US$10.0M from the early end of a guarantee. [R] [FY2026][s5]
- Cars built by quarter: 510,167; 578,363; 1,284,557; 2,112,855; then 1,963,046 in Q3 2026, down 7%. [R] [Q1 FY2027][s1] **The rival also fell in Q3, which supports Smart Eye's summer explanation.** [I]
- It also missed its volume goal: 1.52M cars in the year to June 2025 against 1.9M to 2.1M hoped for. [R] [FY2026][s5]
- It still lost US$14.3M in the year to June 2026, and refinanced at 10%. [R] [FY2026][s5]

**Tobii AutoSense sales, SEK M:** 2024: 7, 9, 11, 23. 2025: 14, 12, 6, 37. 2026: 45, 40, 12. [R] [Tobii Q3][t3] Lumpy one-off licences, not steady fees. Tobii had hoped for 500M in 2028. [G] [Deal release][tb]

**What could make Smart Eye far bigger**

| Idea | Signed | Only talk so far |
|---|---|---|
| Cabin monitoring | Yes. 65 models with 5 car makers, up from 19 in October. But the last 46 are worth only 75M. [R] [Release][oms46] | Law or test points for children left in cars |
| Alcohol detection | Two models for a new Japanese maker, 50M, from 2028. [R] [Release][alc] | A US rule. No date |
| Drug tests for police | 40M over four years, one European force. [R] [Release][pol] | Other countries |
| Camera under the screen | Six models, 75M, from mid 2028. [R] [Release][und] | |
| Trucks and buses | AIS: over 10,000 kits in 2025. Two truck orders of 15M each. [R] [2025 report][ar], [2026 order][trk] | A large fleet deal |
| Iris sign-in | Licence bought for about 50M. [R] [2024 report][ar24] | Paying customers |
| "Agentic AI" in the cabin | No order | "early days" says the company. [R] [Q3 report][q3] |
| Aircraft | Training and research users only. [R] [2025 report][ar] | Cockpit use |
| Robots and glasses | Nothing found | Nothing found |

## J. The strongest case each way

**Bull**
1. Car software tripled in a year with almost no cost of goods. 9M software: 143.3M against 48.6M. [R] [Q3 report][q3]
2. Order book of 7.6 billion still to deliver is 4.6 times the market value. [R/I] [Q2 report][q2]
3. The biggest order (1.55 billion) has not started. About half the models waiting are North American. [R/I] [Release][o1550], [Q2 report][q2]
4. EU law covers every new car since July 2026, and cars stay in production 7 to 10 years. [R] [EU law][gsr], [Q3 report][q3]
5. Rivals are leaving: Cipia sold, Tobii looking for an exit. [R] [Harman][harman], [Tobii][t3]
6. Q3 weakness was seasonal. Seeing Machines dipped too. Europe share held and ten more models started. [R] [Q3 report][q3], [Q1 FY2027][s1]
7. Total costs have stopped rising: about 120M in Q3, the same as the first-half average. Another 40M a year is to go. [I/G] [Q3 report][q3]
8. The bond market lent another 60M at 102.5% three months after the crash. [R] [Release][tap]
9. If sales reach the staff-programme level of 925M in 2028 with a 19% margin, today's price is about 12 times operating profit. [I] [EGM notice][egm]
10. The shares are 58% below their August high while sales are up 43%. [R] [Price history][px], [Q3 report][q3]

**Bear**
1. The first operating profit is an accounting change. On the old rules the three 2026 quarters are about -16M, -21M and -17M: no progress through the year. [R/I] [Q1][q1], [Q2][q2], [Q3 report][q3]
2. Cash fell in every quarter of 2026. The company says "free cash flow" but leaves out interest and leases. [R] [Q3 report][q3]
3. A quarter of sales is spent on development that never touches EBITDA, written off over ten years. [R/I] [2025 report][ar]
4. 360M falls due in 2028. Without strong cash flow it must be replaced by dearer debt or new shares. The last crisis sale was at about 45% below the market. [R/I] [Bond terms][bt], [Rights issue][rights]
5. The order book is a company estimate, was hardly growing, and is no longer published. About half of what left it never became sales. [R/I] [Q2 report][q2], [Q3 report][q3]
6. To deliver 7.6 billion over ten years, car sales must average 760M a year. Car software now runs at 200M. [I] [Q2 report][q2], [Q3 report][q3]
7. Fees per car fall as volume grows. The closest rival lost 37% in four years. New cabin orders bring about 5 kronor a car. [I] section L
8. Chip and driver-assistance makers can give the function away in a bundle. Mobileye has already won a large US maker. [R/I] [Mobileye][mob]
9. The research half does not grow: sales down 2% in nine months. [R] [Q3 report][q3]
10. Promised dates have slipped since 2016. The finance chief left one day before a bond sale. No insider bought after the crash. [R] [Release][cfoout], [Swedish regulator][fi]
11. The best listed match trades at 3.1 times sales. Voice and driver-assistance firms trade at 1.3. [S] [StockAnalysis][cst]

## K. Dated events, next 24 months

| Date | Event | Why it matters |
|---|---|---|
| 1 Jan 2027 | China's assistance rule starts | More cars with DMS; local rivals. [S] [Gasgoo][gas] |
| Q1 2027 | Savings begin | [G] [Q3 report][q3] |
| 18 Feb 2027 | Q4 report | Cash, sales against 551.7M forecast, models in production against 200. [R] [Calendar][q3] |
| By 1 Mar 2027 | New finance chief starts | [R] [Release][cfoin] |
| 18 Mar 2027 | Bond interest; then every quarter | First full payment on 360M. [R] [Bond terms][bt] |
| 4 May 2027 | Annual meeting | New right to issue shares; staff programme. [R] [Q3 report][q3] |
| 18 May 2027 | Q1 report | Cash test. [R] [Q3 report][q3] |
| Q2 2027 | Full savings; first cabin order starts | [G] [Q3 report][q3] |
| Mid 2027 | 200M Japanese order starts | [G] [Release][oj200] |
| 2027 | 1.55 billion North American order ramps | The most important event. [G] [Release][o1550] |
| 2027 | Mobileye's US programme starts | [G] [Mobileye][mob] |
| 17 Aug 2027 | Q2 report | [R] [Q3 report][q3] |
| 16 Nov 2027 | Q3 report | [R] [Q3 report][q3] |
| 18 Dec 2027 | Bond can be repaid at 101.75% | Likely time to refinance. [R] [Bond terms][bt] |
| 31 Mar 2028 | Seeing Machines' loan is due | Rival may change hands. [S] [Proactive][smre] |
| 2028 | First alcohol, truck and under-screen cars | [G] [Alcohol][alc], [Under-screen][und] |
| 18 Dec 2028 | 360M bond due | [R] [Bond terms][bt] |

No date: US impaired-driving rule; sale of Tobii AutoSense.

## L. Unit economics

**Fee per car, three ways** [I]

| Method | Sum | SEK per car |
|---|---|---|
| Order book, 10-year life | 9,015M / (379 models x 45,000 x 10) | 53 |
| Order book, 7-year life | 9,015M / (379 x 45,000 x 7) | 76 |
| 2025 sales | 70.3M software / 1.7M to 2.5M cars | 28 to 41 |
| Q3 2026 pace | 200M / (170 models x 45,000) | 26 |
| Latest cabin add-on | 75M / (46 models x 45,000 x 7) | 5 |
| Seeing Machines, early 2026 | US$7.49 at 9.15 kronor | 69 |
| Redeye view | EUR 6 to 7 at 10.70 kronor | 64 to 75 |

Inputs: [Q2 report][q2], [Q3 report][q3], [2025 report][ar], [Release][oms46], [FY2026][s5], [Redeye][rq].

How to read it:
- The company says 45,000 cars per design win. That must be per year. Over a lifetime the book would mean 529 kronor a car, which no rival comes near.
- The 2025 figure also includes one-off licences and other software, so the true royalty per car was lower.
- Either Smart Eye earns less per car than Seeing Machines, or its models sell far fewer than 45,000 a year. New models start slowly, and in some cars the feature is optional.
- **For the model: keep cars per model and fee per car separate, and do not use 45,000 and 60 kronor together. That pair gives 459M a year from today's 170 models, more than twice the actual pace.**

**One average design win**

| Item | Value |
|---|---|
| Lifetime value | 23.8M (9,015M / 379) [I] |
| Wait before royalties | 1 to 3 years, helped by engineering fees [R] |
| Selling life | 7 to 10 years outside China [R] |
| Sales a year when running | 2.4M to 3.4M [I] |
| Gross margin on software | Near 100%; whole segment 92% [R/I] |
| Risk | No promised volume in most cases [R] |

Sources: [Q2 report][q2], [Q3 report][q3], [2023 report][ar23].

**What break-even needs.** 65M to 70M more gross profit a year after the savings plan (section D). At 30 to 60 kronor a car that is about 1.1M to 2.3M more cars a year. [I] Seeing Machines' yearly volume rose by 3M in one year, so it is possible. The question is price and timing.

**What growth to 2030 would look like on company claims.** 23M cars with DMS in 2026 and about 46M in 2030. Take out China and give Smart Eye 38%: the answer depends almost entirely on China's part. If China holds 40% of the 46M, Smart Eye gets about 10M cars. At 25 kronor that is 260M; at 60 kronor it is 630M. [I] The 40% for China is my assumption, not a sourced figure.

**A forced share sale is a main way to lose.** At 42.58, raising 200M means 4.7M new shares, 12% more. At a 45% discount it means 8.5M, 22% more. [I]

[px]: https://stockanalysis.com/quote/sto/SEYE/history/
[fc]: https://stockanalysis.com/quote/sto/SEYE/forecast/
[q3]: https://storage.mfn.se/c533b261-ee7b-47b3-8c80-f2e5766fe1ee/smart-eye-interim-report-q3-2026.pdf
[q2]: https://storage.mfn.se/5d4e046d-772e-4a39-9d68-a7e356da281c/smart-eye-interim-report-q2-2026.pdf
[q1]: https://storage.mfn.se/37e5a8eb-549d-45f3-b85f-1d4ae66aa0d7/interim-report-q1-2026.pdf
[q4]: https://storage.mfn.se/cc0ee860-96d2-48c3-a22f-d09951f8660c/smart-eye-year-end-report-q4-2025.pdf
[ar]: https://storage.mfn.se/3ce49464-1347-4e60-8d59-f7c4bd7f8df5/smart-eye-annual-report-2025.pdf
[ar24]: https://storage.mfn.se/1a705b79-c67d-47c6-b729-a02dbbaa6e89/2-smart-eye-annual-report-2024-english-final-doc-april-14.pdf
[ar23]: https://storage.mfn.se/175e24ad-ba6b-4c20-94f1-ef120422c6b9/smart-eye-annual-report-2023.pdf
[ar21]: https://storage.mfn.se/ad6d2f42-0a33-4242-99f3-26cb1abc9639/smart-eye-annual-report-2021.pdf
[q423]: https://storage.mfn.se/c7dfe599-aa40-4d2c-b242-f10902641b18/year-end-report-q4.pdf
[q324]: https://storage.mfn.se/2a4cfde7-dabe-4036-aab3-64eb166bcf19/smart-eye-interim-report-q3-2024.pdf
[q321]: https://storage.mfn.se/debeff19-e35c-4d15-8ce9-a3b80fc578d5/interim-report-january-september-2021.pdf
[q218]: https://mb.cision.com/Main/15057/2596043/894252.pdf
[ar16]: https://mb.cision.com/Main/15057/2278936/682832.pdf
[tap]: https://storage.mfn.se/65e1e1d5-49ce-45af-a3db-63dc8cc3c98a/smart-eye-successfully-places-sek-60-000-000-subsequent-senior-unsecured-bonds.pdf
[bt]: https://wp.smarteye.se/wp-content/uploads/2026/08/Bond-Terms-and-Conditions-Smart-Eye-2026.pdf
[bond1]: https://storage.mfn.se/60729eb6-c14b-4b8a-baa7-252c359dc1f0/smart-eye-successfully-issues-senior-unsecured-bonds-of-sek-300-000-000.pdf
[pro]: https://wp.smarteye.se/wp-content/uploads/2026/11/Prospectus-–-Smart-Eye-–-Admission-to-Trading-on-Nasdaq-Stockholm.pdf
[credit]: https://storage.mfn.se/a608ebd2-67d7-4cb9-a0a6-8c3dd913654e/smart-eye-expands-its-credit-facility.pdf
[agm25]: https://storage.mfn.se/35e5d71a-0916-4cc7-9de0-71d21f073462/notice-to-attend-the-annual-general-meeting-in-smart-eye-aktiebolag-publ.pdf
[egm]: https://storage.mfn.se/b8340900-5dd2-4f34-87c6-8f4bf57ad1d4/notice-to-attend-extraordinary-general-meeting-in-smart-eye-aktiebolag-publ.pdf
[agm26]: https://storage.mfn.se/5f125f81-3510-4d5a-97dd-8e03aea28583/notice-to-attend-the-annual-general-meeting-in-smart-eye-aktiebolag-publ.pdf
[agmb]: https://storage.mfn.se/cfbbcc87-9a97-4b40-aa9a-c5bf0ea88dc8/bulletin-from-annual-general-meeting-in-smart-eye-aktiebolag-publ.pdf
[rights]: https://mfn.se/a/smart-eye/smart-eye-has-resolved-on-the-fully-secured-rights-issue-and-announces-terms
[bjuve]: https://mfn.se/a/smart-eye/smart-eyes-chief-financial-officer-leaves-the-company
[s1]: https://pdf.dfcfw.com/pdf/H22_AN202611090006879260_1.pdf
[s5]: https://pdf.dfcfw.com/pdf/H22_AN202611270006940344_1.pdf
[s6]: https://pdf.dfcfw.com/pdf/H22_AN202603271820795403_1.pdf
[s24]: https://pdf.dfcfw.com/pdf/H22_AN202410311640636392_1.pdf
[pres]: https://seeingmachines.com/wp-content/uploads/2024/10/FY2024-Results-Presentation-FINAL-31-10-24.pdf
[smre]: https://www.proactiveinvestors.com/companies/news/1103807/seeing-machines-completes-64m-refinancing-deal-update-1103807.html
[t3]: https://storage.mfn.se/38e2002d-5d0f-4d5d-8dbe-56bd4145e0ad/rapport-q3-2026.pdf
[tb]: https://news.cision.com/tobii-ab/r/tobii-acquires-autosense-from-xperi-accelerating-path-to-leadership-in-automotive-interior-sensing-w,c3891950
[harman]: https://www.automotiveworld.com/news-releases/harman-acquires-assets-of-intelligent-sensing-solutions-leader-cipia/
[cipst]: https://stockanalysis.com/quote/tlv/CPIA/statistics/
[mini]: https://stockanalysis.com/quote/hkg/2431/statistics/
[cst]: https://stockanalysis.com/quote/aim/SEE/statistics/
[gsr]: https://eur-lex.europa.eu/eli/reg/2019/2144/2026-08-02/eng
[addw]: https://eur-lex.europa.eu/eli/reg_del/2023/2590/oj
[ncap]: https://cdn.euroncap.com/cars/assets/Euro_NCAP_Protocol_Safe_Driving_Driver_Engagement_v1_2_ebce03a443.pdf
[gas]: https://autonews.gasgoo.com/articles/news/china-issues-first-mandatory-national-standard-for-l2-combined-driving-assistance-effective-january-2075588167955427329
[jp]: https://mbiz.heraldcorp.com/article/10849811
[ml]: https://www.marklines.com/en/news/349938
[kr]: https://www.asiae.co.kr/en/article/2026010416263903514
[cbt]: https://www.cbtnews.com/controversial-kill-switch-mandate-lives-on/
[house]: https://www.carscoops.com/2026/01/kill-switch-tech-vote-congress-privacy-debate/
[gii]: https://www.giiresearch.com/report/rinc2039281-cabin-monitoring-systems-dms-oms-etc-research.html
[abi]: https://abiresearch.com/press/driver-monitoring-systems-shipments-will-jump-4875-between-2022-and-2027-increasing-safety-and-creating-a-lucrative-monetization-opportunity-for-carmakers
[abi2]: https://www.abiresearch.com/research-resources/research-highlight/vehicle-safety-interior-monitoring-solutions/
[ajot]: https://www.ajot.com/news/mobility-global-2027-automotive-outlook-ten-trends-reshaping-the-industry
[acea]: https://www.acea.auto/files/Press_release_car_registrations_November_2026.pdf
[mob]: https://mobileye.com/news/mobileye-secures-major-dms-production-program-with-leading-us-automaker/
[mag]: https://www.magna.com/stories/news-press-release/2025/magna-ramps-up-driver-and-occupant-monitoring-system-deployment-in-china-with-germany-based-oem
[qc]: https://www.qualcomm.com/automotive/solutions/snapdragon-ride
[rq]: https://res.cloudinary.com/redeye/image/upload/v1771394856/article-pdfs/update/smart-eye-q4-review-accelerating-while-the-market-hits-the-brake_bhubke.pdf
[fin]: https://www.placera.se/telegram/smart-eye-redeye-positiva-till-smart-eye-ser-stor-uppsida-20261118
[bv]: https://borsvarlden.com/artiklar/smart-eye-q3-review-a-leaner-engine-and-a-new-dashboard-redeye
[plac]: https://placera.se/nyheter/rekordtillvaxt-racker-inte--smart-eye-rasar-2026-08-26
[short]: https://www.fi.se/sv/vara-register/blankningsregistret/
[fi]: https://marknadssok.fi.se/Publiceringsklient/sv-SE/Search/Search?SearchFunctionType=Insyn&Utgivare=Smart+Eye+Aktiebolag
[sh]: https://smarteye.se/investors/share-information/
[affe]: https://storage.mfn.se/55433235-24a0-42b2-a758-084cf3b0dda8/pr-smart-eye-affectiva-english.pdf
[imo]: https://storage.mfn.se/e4b62b7e-ee7a-4e97-acc3-ba17a9942cf0/smart-eye-enters-into-an-agreement-to-acquire-imotions-and-intends-to-raise-equity-in-a-directed-share-issue.pdf
[sight]: https://storage.mfn.se/c0f9fa43-8f4b-4a35-bb3c-8fe4cef4db43/smart-eye-completes-acquisition-of-sightic-analytics-and-resolves-on-a-new-share-issue.pdf
[emo]: https://s21.q4cdn.com/900030961/files/doc_news/2025/08/1/indie-Semiconductor-to-Acquire-Automotive-Perception-Software-Leader-emotion3D-2025.pdf
[cfoout]: https://mfn.se/a/smart-eye/smart-eyes-cfo-to-step-down
[cfocorr]: https://mfn.se/a/smart-eye/correction-smart-eyes-cfo-to-step-down
[cfoin]: https://mfn.se/a/smart-eye/smart-eye-appoints-viktor-siewertz-as-chief-financial-officer
[optix]: https://mfn.se/a/smart-eye/smart-eye-receives-milestone-ais-order-from-fleet-safety-company-optix
[pol]: https://mfn.se/a/smart-eye/smart-eye-announces-breakthrough-agreement-with-european-police-authority-for-drug-impairment-detection
[und]: https://mfn.se/a/smart-eye/smart-eye-secures-worlds-first-under-display-camera-dms-design-wins
[oms46]: https://mfn.se/a/smart-eye/smart-eye-expands-interior-sensing-footprint-46-car-models-with-global-oem
[alc]: https://mfn.se/a/smart-eye/smart-eye-announces-first-design-wins-including-alcohol-impairment-detection-with-new-japanese-oem-customer
[trk]: https://mfn.se/a/smart-eye/smart-eye-secures-two-additional-driver-monitoring-system-design-wins-with-european-truck-oem
[vol]: https://mfn.se/a/smart-eye/smart-eye-announces-700-msek-deal-with-volvo-cars-audi-porsche-gm-and-one-more-european-oem
[o1550]: https://mfn.se/a/smart-eye/smart-eye-announces-largest-ever-driver-monitoring-system-dms-deal-delivering-its-software-as-a-tier-1-supplier
[o800]: https://mfn.se/a/smart-eye/smart-eye-wins-800-msek-dms-deal-with-large-north-american-oem-up-to-53-design-wins
[o500]: https://mfn.se/a/smart-eye/smart-eye-announces-12-driver-monitoring-system-design-wins-with-new-japanese-customer
[o2020]: https://mfn.se/cis/a/smart-eye/smart-eye-crowned-by-success-announces-24-new-design-wins-with-four-different-oems-in-one-fell-swoop-9494b037
[o350]: https://mfn.se/a/smart-eye/smart-eye-wins-largest-driver-monitoring-system-dms-deal-to-date
[ok350]: https://mfn.se/a/smart-eye/smart-eye-announces-12-new-driver-monitoring-system-design-wins-with-korean-oem
[o200]: https://mfn.se/a/smart-eye/smart-eye-announces-19-new-driver-monitoring-system-design-wins-with-one-of-the-worlds-largest-vehicle-producers
[oj200]: https://mfn.se/a/smart-eye/smart-eye-secures-200-msek-design-win-deal-delivering-to-major-new-japanese-oem-customer-as-a-software-tier-1
