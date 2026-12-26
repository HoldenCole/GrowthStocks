# DUG Technology (ASX: DUG): research dossier

As of 26 December 2026. Share price **A$1.70** (24 Dec 2026 close, `shared/data/raw/px_DUG.json`). A$1 = US$0.6519 on 24 Dec 2026 ([RBA](https://www.rba.gov.au/statistics/tables/csv/f11.1-data.csv), file in `shared/data/raw/rba_fx.csv`).

**The accounts are in US dollars. The share price is in Australian dollars.** The year ends 30 June. IFRS (Australian version). Full years are audited by Grant Thornton (auditor since June 2021). Half years are reviewed, not audited. Trading updates are neither.

Labels: [R] reported. [G] guidance or company claim. [C] analyst consensus. [I] my inference. [S] secondary source.

Data files: `processed/accounts.csv` (1,437 rows, FY20 to FY26 with half years), `processed/accounts_checks.csv` (sums agree in all 11 periods), `processed/segments.csv` (sales and profit by business and region, by half year), `processed/facts.csv` (model inputs), `processed/base_rates_after_doubling.csv`, `raw/` (company releases).

Words: FWI = full waveform inversion, a way to build a rock picture by matching the whole recorded echo. MP-FWI = DUG's version. "Elastic" adds the sideways waves, so it also gives rock type. HPC = high-performance computing. PF = petaflop, a measure of computing power. Multi-client = a survey owned by the seller and licensed to many buyers.

## The 10 facts that matter most for valuation

1. **Sales grew 38% to US$86.4M in FY26, then 49% in the next four months.** But the old core shrank. Paid imaging work fell 22% to US$15.6M in July to October 2026. Computing went from US$0.9M to US$7.2M and shared surveys from US$0.1M to US$7.6M. [R] [Annual report, Aug 2026](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf); [update, 16 Nov 2026](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)
2. **DUG now rents its tools to the firms it used to serve, and to its rivals.** The company says so itself: some clients now license the software and do the work, and other processing firms use DUG's tools to compete with it. [R] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)
3. **Contracted sales were US$103.4M on 12 Nov 2026, against US$68.0M in June.** Of this US$67.6M is software and computing and US$35.8M is imaging work. That is about 1.2 years of FY26 sales. [R] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)
4. **EBITDA hides the rent.** FY26 normalised EBITDA was US$27.4M. Leases then took US$15.0M in cash and new equipment US$11.6M. What was left after everything was about **minus US$5.7M**, before a further US$12.9M of computers received on 30 June but not yet paid for. [R, my sum] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)
5. **The 69% tax rate is mostly a matter of accounting.** A US$4.3M research credit is booked as income, not as lower tax. Net of it, tax is US$1.6M, or 19%. Cash tax was US$35,000. DUG has US$41.9M of unrecognised net tax assets. [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)
6. **The imaging method is real, but no longer alone.** In October 2024 DUG claimed to be the only seller of a production-ready version. [G] [Deck](https://dug.com/wp-content/uploads/2024/10/241017_DUG_Investor_Presentation_ASX.pdf) TGS published its own elastic multi-parameter version on field data in July 2026, and SLB launched one on 18 Aug 2026. [R] [TGS paper](https://www.tgs.com/hubfs/2026%20Articles/fb2026046.pdf); [SLB](https://www.slb.com/newsroom/updates/2026/2026-0818-slb-launch-qi-fwi) I found **no independent test** of DUG's version.
7. **The core market is small.** DUG put its share of outside imaging work at about 7%. Working back, the whole market is about US$0.75B to 0.9B a year. [I, section I]
8. **Sales outside oil and gas are tiny and not disclosed.** All third-party computing was US$2.4M, or 4% of sales, in FY25, before the Malaysian oil contract began. University contracts were about A$0.5M each. My ceiling is a low single-digit share. [I, section G]
9. **One Malaysian contract matters a lot, and part of it is not DUG's.** PETRONAS pays at least US$43.3M over three years. US$13.2M of that goes to a partner, Cegal. [R] [Release, 16 Sep 2025](https://dug.com/wp-content/uploads/2025/09/250916_DUG_First_year_purchase_order_received_with_material_upgrade_to_contract_value_ASX.pdf)
10. **The price is modest.** Enterprise value with all leases is US$183M: 2.1 times FY26 sales and 6.7 times normalised EBITDA. Against EBITDA after lease payments it is about 11 times. [I, section I] Five analysts expect US$101M of sales in FY27, up 17%, with a mean target of A$3.07. [C, S] [StockAnalysis, 17 Nov 2026](https://stockanalysis.com/quote/asx/DUG/forecast/)

## MISSING

| Item | What was tried |
|---|---|
| Share of sales outside oil and gas | All annual reports, decks and releases since 2021. Never stated. Bounds are in section G |
| Use rate of the computers, by hall | Only 2021 planning assumptions (80% and 90%). No actual figure found |
| Owned against leased computing, in PF | Only money amounts. The FY26 report splits equipment by lease or purchase, not by power |
| Chips on order | No order book given. "No material commitments" at 30 June 2026 |
| Power cost and megawatts used | Not split out. It sits in "IT and facilities", US$10.5M in FY26 |
| Capital cost of the 82 NVIDIA H200 machines | [Company post](https://dug.com/dug-expands-data-centre-capacity-with-major-nvidia-h200-deployment/) gives 41 PF, no price |
| Largest customer in FY26 | Disclosed for FY21 to FY25. Not found in the FY26 report. Top five were 37% of receivables |
| Spending on shared surveys, and who bought them | Sales only. No survey asset is visible in the balance sheet |
| How much of the US$7.6M is repeatable | Not stated. Twelve projects "at varying stages" |
| Independent test of MP-FWI | Three searches. Found only DUG papers, paid trade articles and client data credits |
| Royalties from the cooling licence | Not visible in any other-income table. BAC sales are private. Search for customers found none |
| Outcome of the 2021 crypto-mining deal (US$8.7M) | [Announced Aug 2021](https://dug.com/wp-content/uploads/2021/08/210831_DUG_Signs_US8.7m_binding_HoA_and_refinances_Term_Debt_Facility_ASX.pdf). Only one later mention, in Sept 2021. No outcome found |
| Whether the acting finance chief is related to the founder | They share a surname. The FY25 and FY26 reports do not say |
| 2020 prospectus and 2020 ASX notices | Not on dug.com's list. I did not enter the ASX site's terms page. HPCwire refused. IPO facts come from the FY21 report |
| Price history before 24 Dec 2021 | The price file covers five years |
| Analyst estimates past FY27 | Paid page. FMP refused on this plan (`raw/fmp_estimates.json`) |
| A sourced case for a very large DUG | Section J. I found none |
| EIA price history from the source | The site refused my client (403). IMF series used instead |
| Seller's price in the TGS and Magseis deal; ION's asset prices | Searches gave no figure |

## A. Sales by business and region

US$M. External sales. H2 = full year less first half. Shared surveys sat inside services until November 2026. [R] [FY21](https://dug.com/wp-content/uploads/2021/09/210922_DUG_Annual_Report_FY21_ASX.pdf), [FY24](https://dug.com/wp-content/uploads/2024/08/240822_DUG_Annual_Report_FY2024_ASX.pdf), [FY25](https://dug.com/wp-content/uploads/2025/08/DUG_Annual_Report_FY25_ASX.pdf), [FY26](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) reports and half-year reports; all rows in `segments.csv`.

| Half | Services | Software | Computing | Total | Services order book, end |
|---|---|---|---|---|---|
| H1 FY21 | 18.2 | 2.6 | 1.2 | 22.0 | MISSING |
| H2 FY21 | 12.4 | 2.5 | 1.5 | 16.4 | MISSING |
| H1 FY22 | 12.4 | 2.9 | 1.7 | 17.0 | MISSING |
| H2 FY22 | 11.2 | 3.3 | 2.2 | 16.7 | 22.2 |
| H1 FY23 | 19.8 | 2.4 | 2.2 | 24.4 | 28.8 |
| H2 FY23 | 20.5 | 4.2 | 1.8 | 26.5 | 27.9 |
| H1 FY24 | 25.3 | 2.6 | 2.0 | 30.0 | 40.5 |
| H2 FY24 | 29.4 | 4.8 | 1.4 | 35.5 | 36.5 |
| H1 FY25 | 24.5 | 3.2 | 1.1 | 28.7 | 32.9 |
| H2 FY25 | 27.4 | 5.1 | 1.3 | 33.8 | 52.0 |
| H1 FY26 | 31.8 | 4.1 | 4.4 | 40.4 | 43.5 |
| H2 FY26 | 32.0 | 7.0 | 7.0 | 46.0 | 33.6 |
| **Jul to Oct 2026 (4 months)** | **15.6, plus 7.6 shared surveys** | **4.0** | **7.2** | **34.4** | **35.8 (12 Nov)** |

FY20 total: US$45.3M (services 38.0, software 6.3, computing 1.1). Listing was in August 2020.

**Region, US$M** [R] [FY26 report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf); earlier years as above. The table is by office that books the sale, not by where the field is.

| | FY20 | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|---|---|---|
| US | 8.9 | 10.8 | 9.7 | 25.2 | 30.3 | 27.8 | 28.3 |
| Malaysia | 9.7 | 6.2 | 5.0 | 5.1 | 10.8 | 10.2 | 25.3 |
| UK | 17.7 | 10.0 | 9.7 | 10.7 | 13.4 | 19.6 | 19.2 |
| Australia | 8.9 | 11.5 | 9.4 | 9.9 | 11.0 | 4.9 | 5.0 |
| Brazil | - | - | - | - | - | 0.0 | 5.9 |
| UAE | - | - | - | - | - | 0.0 | 2.6 |

The FY20 regions add up to US$0.2M less than the total. The error is in the company's own table.

**Profit by business, FY26, US$M** [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)

| | Outside sales | Sales to other DUG units | EBITDA | Operating profit |
|---|---|---|---|---|
| Computing | 11.5 | 32.6 | 22.5 | 10.5 |
| Services | 63.8 | 0 | -4.5 | -6.0 |
| Software | 11.1 | 2.7 | 7.9 | 7.7 |

Imaging work loses money only after paying the computing arm an internal rent of US$32.6M. The split depends on that rent, so read the total, not the parts. [I]

## B. What drives sales

**Orders in hand and contract length** [R]

| Contract | Value | Length | Source |
|---|---|---|---|
| Unnamed national oil company, software and computing | US$33.7M, about 8.4M a year | 4 years from Nov 2026. Equipment already installed | [9 Nov 2026](https://dug.com/wp-content/uploads/2026/11/261109_US33.7_million_Software_and_HPC_Infrastructure_Award_ASX.pdf) |
| National oil company, hosted computing and software | US$9.3M | 2 years from the first quarter of FY27 | [26 Aug 2026](https://dug.com/wp-content/uploads/2026/08/260826_DUG_US9.3_million_Software_and_HPC_Infrastructure_Award_ASX.pdf) |
| PETRONAS, software and computing | At least US$43.3M; US$30.1M net of Cegal | 3 years, plus a 2-year option for PETRONAS | [2 Sep](https://dug.com/wp-content/uploads/2025/09/250902_DUG_signs_multi-year_SaaS_and_HPCaaS_letter_of_award_ASX.pdf) and [16 Sep 2025](https://dug.com/wp-content/uploads/2025/09/250916_DUG_First_year_purchase_order_received_with_material_upgrade_to_contract_value_ASX.pdf) |
| Total contracted, 12 Nov 2026 | US$103.4M | Mix of the above and imaging jobs | [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf) |

- Imaging orders fell from US$52.0M (June 2025) to US$33.6M (June 2026), down 35%. The roadshow deck prints 38%. [R] [Deck, 31 Aug 2026](https://dug.com/wp-content/uploads/2026/08/260831_DUG_FY26_Results_Roadshow_Presentation_ASX.pdf)
- DUG published contracted revenue for the first time four days after the share price fall. It had been US$53.0M in June 2025, so almost all of it was then imaging work. [R] [31 Aug 2026](https://dug.com/wp-content/uploads/2026/08/260831_DUG_Clarification_on_30_June_2026_Order_Book_and_Contracted_Revenue_ASX.pdf)
- DUG stopped its voluntary quarterly report on 1 May 2026. In the next quarter orders fell from US$42.6M to US$33.6M and cash from US$24.4M to US$10.5M. [R] [Q3 update](https://dug.com/wp-content/uploads/2026/05/260501_DUG_FY26-Q3_Business_Update_ASX.pdf); [annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) The timing looks poor. I have no evidence of intent. [I]

**The product**

- MP-FWI starts from the raw recording, so it skips many hand steps. DUG says acoustic projects take about 10% of the time and 7% of the labor, with 15 times the computing. [G] [Deck, Aug 2023](https://dug.com/wp-content/uploads/2023/08/280828_DUG_FY2023_Investor_Presentation_ASX.pdf)
- Elastic MP-FWI needs three to four times more computing again. [G] [Deck, Oct 2024](https://dug.com/wp-content/uploads/2024/10/241017_DUG_Investor_Presentation_ASX.pdf)
- It was 33% of FY24 sales. [R] [FY24 report](https://dug.com/wp-content/uploads/2024/08/240822_DUG_Annual_Report_FY2024_ASX.pdf) 130 projects were finished by November 2026. [R] [AGM deck](https://dug.com/wp-content/uploads/2026/11/261119_DUG_AGM_2026_Presentation_ASX.pdf)

**Evidence that is not DUG's own**

| Evidence | What it shows | Strength |
|---|---|---|
| Repeat purchase. PETRONAS and two more national oil company awards since Sept 2025 | Expert buyers pay for the tools for years | Good, but not a test of picture quality |
| TGS paper, [First Break, July 2026](https://www.tgs.com/hubfs/2026%20Articles/fb2026046.pdf) | A rival finds the same class of method gives useful rock data from streamer recordings off Brazil | Supports the science. Not DUG's edge |
| [Chevron, June 2025](https://www.chevron.com/newsroom/2025/q2/innovative-imaging-method-gives-clearer-picture-of-subsurface) | Its own FWI cut project time by up to ten times [S, search extract] | Supports the size of the gain. Shows majors build in-house |
| [Shearwater, Apr 2025](https://www.shearwatergeo.com/news/elementi-spectral-element-fwi-method-making-the-complex-clear) | Its own method, elastic to follow, wider release in 2026 [S, search extract] | Shows the gap is closing |
| DUG's [Geo ExPro pieces](https://geoexpro.com/shock-comparisons-with-dug-mp-fwi-imaging/) | Striking pictures | Weak. Marked as content marketing |

**Immersion-cooled halls**

- DUG runs three halls: Perth, Houston and Kuala Lumpur, with 137 PF and 84 PB of storage. [R] [Deck, Aug 2026](https://dug.com/wp-content/uploads/2026/08/260831_DUG_FY26_Results_Roadshow_Presentation_ASX.pdf)
- US patent 11,026,344 runs to 1 December 2036. [R] [May 2021](https://dug.com/wp-content/uploads/2021/05/210524_DUG_Technology_US_Patent_Grant_ASX.pdf)
- DUG claims up to 51% less power. [G] [Deck, Aug 2023](https://dug.com/wp-content/uploads/2023/08/280828_DUG_FY2023_Investor_Presentation_ASX.pdf) I found no outside audit.
- Baltimore Aircoil has the exclusive worldwide license to sell the tanks. DUG keeps the use for itself and for Nomad. It earns 2.5% for the patent and 2.5% for know-how until 2036. BAC must pay minimum royalties until 2029 to stay exclusive. [R] [7 Aug 2024](https://dug.com/wp-content/uploads/2024/08/240807_DUG_signs_DUG_Cool_licensing_agreement_with_BAC_ASX.pdf)

**Nomad** is a data center in a shipping container. **One lease so far**: US$355,000 over three years, to a PETRONAS subsidiary. [R] [2 June 2025](https://dug.com/wp-content/uploads/2025/06/250602_DUG_First_DUG_Nomad_Lease_Secured_ASX-.pdf) DUG calls it "behind plan". [R] [AGM deck](https://dug.com/wp-content/uploads/2026/11/261119_DUG_AGM_2026_Presentation_ASX.pdf)

**AI computing for others.** In January 2026 DUG put in 82 NVIDIA H200 machines, or 41 PF, for its own work and for cloud users. It mentions AI inference. [R] [Company post](https://dug.com/dug-expands-data-centre-capacity-with-major-nvidia-h200-deployment/) I found no named AI customer. All large computing contracts are with oil companies.

## C. Guidance, promises and forecasts

DUG gives almost no numeric guidance. It has said "does not intend to issue earnings guidance" for FY23 and FY24. [R] [FY22 release](https://dug.com/wp-content/uploads/2022/08/200830_DUG_FY2022_Results_Release_ASX.pdf); [FY23 deck](https://dug.com/wp-content/uploads/2023/08/280828_DUG_FY2023_Investor_Presentation_ASX.pdf)

**Now** [G]: services should recover over the rest of FY27. [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)

**Consensus** [C, S] [StockAnalysis, last updated 17 Nov 2026](https://stockanalysis.com/quote/asx/DUG/forecast/)

| | FY26 actual | FY27 estimate | Range |
|---|---|---|---|
| Sales, US$M | 86.4 | 101.05 (+17.0%) | 97.6 to 102.7 |
| Net profit, US$M | 1.8 | 6.55 | - |
| Earnings per share | 0.02 | 0.05 | 0.03 to 0.07 |
| Free cash flow, before leases | 9.3 | 4.6 | - |

- The page shows growth of 12.2% for the year after, or US$113.4M in FY28.
- Five analysts, all "buy". Targets A$2.79 to A$3.31. Shaw helped sell the 2024 shares, so treat that one with care. [I]
- Edison published five notes in 2025 and **has since ended coverage**. No reason or date is given. [S] [Edison](https://www.edisongroup.com/equity/dug-technology/) In October 2025 it expected US$79.0M of sales and US$27.5M of EBITDA for FY26. [S] [Note](https://www.edisongroup.com/research/strong-start-to-the-year-3/BM-2323/) DUG beat the sales and matched the EBITDA after its adjustment.
- The four months to October ran at US$8.6M a month. Consensus needs US$8.3M a month for the rest of FY27. [I]

**Promises against results**

| Promise | Result | Kept? |
|---|---|---|
| May 2021: positive signs for growth in FY22. [G] [Release](https://dug.com/wp-content/uploads/2021/05/210526_DUG_Trading_Update_ASX.pdf) | FY22 sales fell 12%. [R] [FY22](https://dug.com/wp-content/uploads/2022/08/200830_DUG_FY2022_Results_Release_ASX.pdf) | No |
| June 2021: a 200 PF hall in Geraldton, first hall by Q2 2022, US$224M of sales as a scenario. [G] [Deck](https://dug.com/wp-content/uploads/2021/06/210602_DUG_Investor_Presentation_ASX-1.pdf) | Not built. Feb 2024: costs "significantly higher than expected", seeking an anchor tenant. [R] [Deck](https://dug.com/wp-content/uploads/2024/02/240227_DUG_H1_FY24_Investor_Presentation_ASX.pdf) | No |
| Aug 2021: US$8.7M crypto-mining computing deal. [G] [Release](https://dug.com/wp-content/uploads/2021/08/210831_DUG_Signs_US8.7m_binding_HoA_and_refinances_Term_Debt_Facility_ASX.pdf) | No sales seen. All FY22 computing sales were US$3.9M | Appears not |
| Aug 2024: third-party computing costs have ended. [G] [FY24 report](https://dug.com/wp-content/uploads/2024/08/240822_DUG_Annual_Report_FY2024_ASX.pdf) | Back in FY26 (US$0.9M in Q4) and US$2.5M in July to October 2026. [R] [Deck](https://dug.com/wp-content/uploads/2026/08/260831_DUG_FY26_Results_Roadshow_Presentation_ASX.pdf), [update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf) | No |
| Oct 2024: FY25 EBITDA margin in line with FY23, which was 30%. [G] [Deck](https://dug.com/wp-content/uploads/2024/10/241017_DUG_Investor_Presentation_ASX.pdf) | 25%. 30% in the second half. [R] [FY25 deck](https://dug.com/wp-content/uploads/2025/08/DUG_FY25_Results_Presentation_ASX.pdf) | No |
| Oct 2024: A$3M to turn Nomad leads into sales. [G] [Release](https://dug.com/wp-content/uploads/2024/11/241119_DUG_Results_of_Share_Purchase_Plan_ASX.pdf) | One lease, US$0.36M | No |
| Aug 2025: record orders give "confidence entering FY26". [G] [FY25 deck](https://dug.com/wp-content/uploads/2025/08/DUG_FY25_Results_Presentation_ASX.pdf) | FY26 sales +38%. Beat the board's target of US$76.5M by 13%. [R] [AGM deck](https://dug.com/wp-content/uploads/2026/11/261119_DUG_AGM_2026_Presentation_ASX.pdf) | Yes |
| Sept 2025: PETRONAS ready about early 2026. [G] [Release](https://dug.com/wp-content/uploads/2025/09/250902_DUG_signs_multi-year_SaaS_and_HPCaaS_letter_of_award_ASX.pdf) | "Earlier than anticipated ramp-up". [R] [H1 deck](https://dug.com/wp-content/uploads/2026/02/260225_DUG_FY26-H1_Results_Presentation_ASX.pdf) | Yes, early |
| Middle East and Brazil offices | First real sales in FY26: US$2.6M and US$5.9M | Yes |
| Shared-survey library | 12 projects, US$4.1M in FY26, US$7.6M in four months | Yes |

Pattern: big building plans and side products miss. Seismic work and software have mostly delivered since 2022. [I]

**Why the shares moved.** Daily closes from the price file. [S]

| Date | Move | Likely cause |
|---|---|---|
| June 2022 | Low, A$0.365 | Falling orders, thin cash |
| 28 Aug 2023 | +10% | Record FY23 results |
| 26 Aug 2024 | Peak close, A$3.23 | FY24 results, elastic FWI, cooling license |
| 17 Oct 2024 | -7%, from A$2.18 to 2.03 | Share sale at A$1.90 after a halt |
| 7 Apr 2025 | -13.5%, to A$0.90 | No DUG news found. I did not test the market's move |
| 25 Aug 2025 | +10% | FY25 results and record orders |
| 2 Sep 2025 | +25% | PETRONAS award |
| 16 Sep 2025 | +16% | PETRONAS contract raised to US$43.3M |
| 28 to 30 Oct 2025 | -19% over three days | Q1 update. Orders flat |
| 27 Aug 2026 | -17.5% at the close, -22% in the day | FY26 results. They showed imaging orders down 35%, my reading of the cause |
| 9 Nov 2026 | +14% | US$33.7M award |

The [Motley Fool story](https://www.fool.com.au/2026/08/27/dug-technology-share-price-sinks-22-on-fy26-results/) gave no cause for the August fall. The chair came closest. At the AGM he said the shares "fell sharply" and that holders told the board it "had not given a clear enough view of the work ahead". [R] [AGM deck](https://dug.com/wp-content/uploads/2026/11/261119_DUG_AGM_2026_Presentation_ASX.pdf) One-year change: -19%. Five years: +198%. [I, price file]

**Trading halts found:** 3 Sept 2021 (share sale), 18 July 2023 (Geraldton grant) and 16 Oct 2024 (share sale). None was for a cut forecast. [R] [Releases list](https://dug.com/investor-centre/asx-announcements/)

## D. Balance sheet and shares

30 June 2026, US$M. [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)

| Item | Amount |
|---|---|
| Cash | 10.5 |
| Computer leases and loans | 23.5 |
| Property and fiber leases | 19.2 |
| **Net debt, all leases** | **32.2** |
| Payable for computers received 30 June, financed later | 12.9 (inside payables of 18.7) |
| Net assets | 51.1 |

- On 12 November 2026: cash US$17.7M, equipment debt US$30.4M, net US$12.7M. This leaves out property leases. [R] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)
- Lease payments due: US$11.2M within a year, 14.1M in year two, 13.2M in years three to five, 8.0M later. Computer finance runs 24 to 60 months, ending April 2027 to July 2029, at an average 9.65%. Buildings run up to 14 years. [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)
- An overdraft of A$1.0M is unused.

**Shares**

| | Number | Source |
|---|---|---|
| Shares on issue | 135,706,722 | [R] [Notice, 12 Oct 2026](https://dug.com/wp-content/uploads/2026/10/261012_DUG_Appendix_3H_ASX.pdf) |
| Options free to use, not all earned | 3,748,895 | Same |
| Options at A$4.00, to April 2029 | 328,121 | Same |
| Approved for the founder, 19 Nov 2026 | 288,575, up to 577,150 | [R] [Notice of meeting](https://dug.com/wp-content/uploads/2026/10/271021_DUG_Notice_of_Annual_General_Meeting_ASX.pdf); [result](https://dug.com/wp-content/uploads/2026/11/261119_DUG_Results_of_Meeting_ASX.pdf) |
| Loan-funded shares (inside the first line), 30 June | 1,577,914 | [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) |

The one-pager's 4.4M options is now 4.1M, before the founder's new grant.

**Every share sale since listing**

| Date | Price | Number | Raised | Discount |
|---|---|---|---|---|
| Aug 2020, listing | A$1.35 | 19,259,259 | A$26.0M | - |
| Aug 2020, loan notes turned into shares | A$1.08 (80% of the listing price) | 16,888,889 | A$18.2M, my sum | 20% |
| Sept to Oct 2021, placement | A$0.90 | about 16.7M | A$15.0M | 12.6% to last close |
| Oct 2021, holders' offer | A$0.90 | 1,983,176 | A$1.8M of A$5M sought | Same price |
| Oct to Nov 2024, placement | A$1.90 | about 15.9M | A$30.2M | 12.8% to last close |
| Nov 2024, holders' offer | A$1.90 | 644,743 | A$1.2M | Same price. The market was lower |

[R] [FY21 report](https://dug.com/wp-content/uploads/2021/09/210922_DUG_Annual_Report_FY21_ASX.pdf); [Sept 2021](https://dug.com/wp-content/uploads/2021/09/210907_DUG_Completion_of_Placement_and_SPP_ASX.pdf); [Oct 2021](https://dug.com/wp-content/uploads/2021/10/211018_DUG_Results_of_Share_Purchase_Plan_and_Tranche_2_Placement_ASX.pdf); [Oct 2024](https://dug.com/wp-content/uploads/2024/10/241017_DUG_Successful_Completion_of_Institutional_Placement_ASX.pdf); [Nov 2024](https://dug.com/wp-content/uploads/2024/11/241119_DUG_Results_of_Share_Purchase_Plan_ASX.pdf). Shares after listing were 99,473,544. The count is up 36% since. That is 5% a year. [I]

**Holders** [R]

| Holder | Shares | % | Note |
|---|---|---|---|
| Regal | 20,642,750 votes, plus 3,063,613 by derivatives | 15.2 votes, 17.5 in all | Total up from 16.2%, but through derivatives. Its votes fell by one point. [8 Dec 2026](https://dug.com/wp-content/uploads/2026/12/261208_DUG_Substantial_Holding_Notice_Regal_Funds_Management_ASX.pdf) |
| Dr Matthew Lamont, founder | 21,390,967 | 15.9 | [Aug 2026](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) |
| Perennial | 15,713,616 | 11.6 | [Aug 2026](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) |
| Acorn | 6,605,425 | 4.9 | Fell below 5% on 11 Dec. [14 Dec 2026](https://dug.com/wp-content/uploads/2026/12/261214_DUG_Ceasing_to_be_a_Substantial_Holder_Acorn_Capital_Limited_ASX.pdf) |

- **Trading is thin.** The average day was A$0.40M over 250 days and A$0.26M over the last 20. [I, price file] A$100,000 is about 40% of a recent day.
- 52-week range: A$1.39 to A$2.49. [S, price file]
- Foreigners can buy on the ASX. I found no ownership cap in the reports. The 2020 lock-up ended on 12 August 2021. [R] [Release](https://dug.com/wp-content/uploads/2021/08/210804_DUG_Release_of_Shares_from_Voluntary_Escrow_ASX.pdf)

## E. Deals in the last 24 months

| Date | Deal | Terms |
|---|---|---|
| Jan 2025 | Old surveys from Multi-Client Resources, Australia. 34 surveys, 43,200 sq km | No cash. Paid from future sales. [R, S] [Edison](https://www.edisongroup.com/research/sorting-signal-from-the-noise/BM-1381/) |
| Sept 2025 | PETRONAS, with Cegal | Above |
| Feb 2026 | East Sarawak, Malaysia, with Searcher. Over 60 old surveys, up to 45,000 sq km | Final data from early 2027. [R] [Company post](https://dug.com/dug-signs-multi-client-3d-seismic-data-reprocessing-agreement-offshore-east-sarawak-malaysia/) |
| Mar 2026 | Settled the MP2 power dispute in Texas | US$1.5M. [R] [Release](https://dug.com/wp-content/uploads/2026/03/260318_DUG_Settlement_of_legal_proceedings_ASX.pdf) |
| FY26 | Bought the last 20% of the Brazil unit | Price not found. [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) |

The Malaysian operating unit is 49% owned but fully counted. Outside owners took US$0.8M of FY26 profit. As Malaysia grows, more leaks out. [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf); [I]

## F. Costs, cash and tax

US$M [R] [FY26 report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) and earlier; all lines in `accounts.csv`.

| | FY20 | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|---|---|---|
| Sales | 45.3 | 38.5 | 33.8 | 50.9 | 65.5 | 62.6 | 86.4 |
| Cash from operations | 6.3 | -2.8 | -0.4 | 13.4 | 12.1 | 5.6 | 20.9 |
| Equipment and intangibles | -3.2 | -6.2 | -1.5 | -3.1 | -31.3 | -8.4 | -11.6 |
| Lease payments, with interest | -2.3 | -3.3 | -3.0 | -2.8 | -7.3 | -15.4 | -15.0 |
| **Cash after leases, before new borrowing** | **0.8** | **-12.3** | **-4.9** | **7.6** | **-26.5** | **-18.2** | **-5.7** |
| New leases and loans | 4.4 | 0 | 0 | 0.8 | 24.4 | 6.7 | 0 |

A caution: some machines are counted twice here, once when bought with borrowed money and again as the loan is repaid. Add back the new borrowing for a fair sum. **FY23 to FY26 then comes to about minus US$11M over four years**, while sales rose from US$51M to US$86M. [I]

**FY26 costs**, US$M: staff 39.3 (46% of sales); IT and facilities 10.5 (7.3 the year before); general 9.1; sales and marketing 6.5 (3.4); depreciation 13.7, of which leased assets 8.8. Net finance cost 3.6. [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)

- **Gross margin** is not reported. StockAnalysis computes 57.7%. [S] [Statistics](https://stockanalysis.com/quote/asx/DUG/statistics/)
- **Pay in shares**: US$1.0M, about 1% of sales. [R]
- **Software on the balance sheet**: almost none. Intangibles are US$0.7M. Research is expensed, which is to DUG's credit. [R]
- **Tax**: US$5.9M on US$8.6M. The company shows 19% after moving the research credit. A model should use one method, not both: either a high rate with the credit as income, or a normal rate without it. [R, I]
- Unrecognised tax assets of US$41.9M could shield future profit, but the losses sit in certain countries. Withholding tax still applies. [R, I]
- **Currency**: a US$0.3M gain in FY26 and a US$0.7M loss in FY25. Sales are mostly in US dollars and many staff are paid in Australian dollars and ringgit. [R, I]
- Normalised EBITDA in the November update removes US$2.5M of rented cloud computing. I would leave it in. It is a cost of doing the work. Margin was then 25.7%, not 33%. [I] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)

## G. Customers and places

| Year | Largest customer | Share of sales |
|---|---|---|
| FY21 | US$3.8M | 10% |
| FY22 | US$3.9M | 12% |
| FY23 | US$11.6M | 23% |
| FY24 | US$11.3M | 17% |
| FY25 | US$6.4M | 10% |
| FY26 | Not found | - |

[R] annual reports. The top ten were 60% of FY24 sales. The five largest debtors were 37% of receivables in June 2026. [R] [FY26](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)

PETRONAS alone should bring about US$14.2M a year, or 14% of FY27 consensus sales, including Cegal's part. Add the two unnamed oil companies and three state buyers reach about US$27M a year. [I]

**Outside oil and gas.** Not disclosed. What can be bounded:
- All third-party computing was US$2.4M in FY25 (3.8% of sales), and that included oil clients. [R]
- Named non-oil clients: Curtin's radio astronomers, A$0.5M [R] [FY24 report](https://dug.com/wp-content/uploads/2024/08/240822_DUG_Annual_Report_FY2024_ASX.pdf); ANU, A$0.5M over two years [R] [Jan 2022](https://dug.com/wp-content/uploads/2022/02/220128_DUG_ANU_Signs_on_for_DUG_McCloud_a_ASX.pdf); Monash, Austal and the Perkins institute, no amounts.
- Software is used by offshore wind engineers. No amount. [R] [H1 FY25 deck](https://dug.com/wp-content/uploads/2025/02/DUG_FY25-H1_Results_Presentation_ASX.pdf)
- **My estimate: 1% to 5% of FY26 sales.** Carbon storage, geothermal and minerals: no contract with a value found. [I]
- Rivals see little pull either. TGS expects its new-energy unit to shrink in 2026, as wind and carbon storage run slower than hoped. That unit was US$53.1M, 3.5% of its 2025 sales. [R] [TGS 2025 report](https://www.tgs.com/hubfs/Financial%20Reports/Annual%20Reports/2025%20Annual%20Report/TGS%202025%20Annual%20Report.pdf)

**China.** No Chinese customer, supplier or owner is named in any of the 328 releases I searched. The chips are American brands. A Hong Kong arm of Regal is listed among the associates of that holder. [R] [Notice](https://dug.com/wp-content/uploads/2026/12/261208_DUG_Substantial_Holding_Notice_Regal_Funds_Management_ASX.pdf)

## H. Management, pay and insiders

- **Dr Matthew Lamont**, co-founder and managing director. Fixed pay A$490,800. Total FY26 pay A$981,813. Bonus up to 50% of fixed pay and long-term shares up to 50%. [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf)
- Hurdles are sensible: total return, and return on capital of 15% to 25%. [R]
- **Finance chief is still "acting"** after 28 months. The post has turned over often since 2021. [R]
- Chair Frank Sciarrone. Directors Bower (the former finance chief), Puzey and Monk.

**Insider trades** [R] [releases list](https://dug.com/investor-centre/asx-announcements/)
- The chair bought 25,000 shares on 28 August 2026, the day after the fall. He has bought shares in every year since 2021.
- Dr Monk bought 50,000 (Dec 2024), 25,000 (Mar 2025) and 17,500 (Mar 2026).
- The founder put A$210,000 into the 2021 placement. The company sold 176,002 of his loan-funded shares in July 2025 to repay the loan on them.
- The buys are small. I found no large open-market sale by a director. The one in December 2026 (6,264 shares) also repaid a loan. [R] [21 Dec 2026](https://dug.com/wp-content/uploads/2026/12/261221_DUG_Appendix_3Y_LBower_ASX.pdf)

**A warning from the November 2026 meeting:** 22% voted against Ms Bower and 22% against the right to issue 10% more shares. [R] [Results](https://dug.com/wp-content/uploads/2026/11/261119_DUG_Results_of_Meeting_ASX.pdf)

## I. Industry and rivals

**Size.** No clean outside figure for imaging services exists. Two cross-checks: [I]

| Method | Sum | Result |
|---|---|---|
| DUG says about 7% | US$51.9M / 7% (FY25 services) | US$0.74B |
| Viridien says about half | US$404M / 50% (2024) | US$0.81B |

Shares are from [Edison, June 2025](https://www.edisongroup.com/research/sorting-signal-from-the-noise/BM-1381/) [S]. It gives SLB about 30%. These add to 87%, so they are rough.
- **Shared surveys are a bigger pool.** TGS sold US$917M in 2025 and its chief says TGS does 60% of projects. That implies about US$1.5B. [R] [TGS report](https://www.tgs.com/hubfs/Financial%20Reports/Annual%20Reports/2025%20Annual%20Report/TGS%202025%20Annual%20Report.pdf); [S] [interview, Apr 2025](https://www.tgs.com/articles/charting-a-new-course-for-marine-seismic); [I]
- Broad "seismic services" reports say US$8.8B to 10.7B, but most is ships and crews. Grand View puts 62% in data collection. [S] [Grand View](https://www.grandviewresearch.com/industry-analysis/seismic-services-market-report)

**Rivals in imaging**

| Company | Size and growth | Margin and power |
|---|---|---|
| Viridien, imaging arm | US$444M in 2025, +10%. Nine months 2026: US$305M, -8% | 765 PF, +21%. It counts single precision, so halve it: about 380 PF against DUG's 137 |
| TGS, imaging arm | US$71.8M outside sales in 2025, **double** 2024's 35.6M | EBITDA 32% of all imaging sales |
| SLB digital arm | US$4.2B in 2024, all digital work | Imaging not split |
| Shearwater | Q3 2026 group sales US$107M, down from 146.5M | EBITDA US$14.7M |
| DUG, all | US$86.4M in FY26, +38% | EBITDA 32%, normalised |

[R] [Viridien Q3](https://stockanalysis.com/news/pr/187-viridien-2026-third-quarter-results/); [S] [Viridien 2025](https://www.globenewswire.com/news-release/2026/02/26/3245865/0/en/Viridien-2025-annual-results.html); [R] TGS report above; [S] Edison for SLB and precision; [R] [Shearwater](https://mfn.se/a/shearwater-geo/shearwater-announces-third-quarter-2026-results)

**Two readings of DUG's falling imaging work.** Viridien's imaging also fell in 2026, so part of it is the market. But TGS doubled in 2025 while DUG's services fell 5% in FY25. So DUG is not the only one gaining. [I]

**Prices, 24 Dec 2026** [S] StockAnalysis statistics pages

| | EV / sales | EV / EBITDA | One year |
|---|---|---|---|
| **DUG** (my sum, all leases) | **2.1** | **6.7 normalised; about 11 after leases** | -19% |
| [TGS](https://stockanalysis.com/quote/osl/TGS/statistics/) | 2.7 | 5.4 | +70% |
| [Viridien](https://stockanalysis.com/quote/epa/VIRI/statistics/) | 1.7 | 3.6 | +22% |
| [SLB](https://stockanalysis.com/stocks/slb/statistics/) | 2.1 | 10.6 | +23% |
| [Pulse Seismic](https://stockanalysis.com/quote/tsx/PSD/statistics/) | 5.6 | 8.2 | +9% |
| [CoreWeave](https://stockanalysis.com/stocks/crwv/statistics/), rented AI computing | 9.5 | 18.0 | -29% |

TGS and Viridien look cheap on EBITDA because they spend heavily on surveys below that line. TGS plans about US$510M in 2026. [S] [TGS Q3](https://www.energy-pedia.com/news/general/tgs-announces-q3-2026-results-205767) DUG fell while its peers rose. That is either a warning or a gap to close.

**My sum:** 135.7M shares x A$1.70 = A$230.7M = US$150.4M. Plus US$32.2M net debt = US$182.6M. EBITDA after leases = 27.4 - 15.0 = US$12.4M, against a value of US$139.9M without lease debt.

**The oil tie**

| | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|
| Brent, US$ | 43 | 71 | 99 | 82 | 80 | 68 | 96 est. |
| DUG services, year to June, US$M | 38.0 | 30.6 | 23.7 | 40.3 | 54.7 | 51.9 | 63.8 |

[S] [IMF via FRED](https://fred.stlouisfed.org/data/POILBREUSDA); 2026 from the EIA through [OGJ, Dec 2026](https://www.ogj.com/general-interest/economics-markets/news/55423792/eia-brent-to-average-85-bbl-in-2027-as-global-oil-inventories-build). DUG [R].

- Sales follow oil with a lag of about a year. After the 2020 crash, services fell 38% in two years. [I]
- **2026 breaks the simple story.** Oil averaged about US$96 on a Middle East conflict, yet imaging orders fell. Shearwater also saw few awards in early 2026. Its orders then rose 3.5 times and TGS's rose 52%. If imaging follows ship work, DUG's services could recover in 2027. [R] sources above; [I]
- The EIA sees Brent falling to about US$77 by the end of 2027. [S] Same OGJ story.
- Exploration spending peaked at US$79B a year in 2006 to 2014. Wood Mackenzie expected about US$22B a year to 2027. [S] [Wood Mackenzie, Aug 2023](https://www.woodmac.com/press-releases/oil-and-gas-exploration-spending-to-recover-from-historic-lows-average-%2422b-per-annum-through-2027/)

**Record 1: seismic shares after a strong run.** Rule: every month since December 2017 in which the 12-month return first reached +100%, for TGS, Viridien, Pulse, Geospace, Dawson and SLB. At most one per company each year. [I] from [StockAnalysis monthly prices](https://stockanalysis.com/quote/osl/TGS/history/); every case is in `base_rates_after_doubling.csv`.

| | Cases | Median | Lost money |
|---|---|---|---|
| Next 12 months | 8 | -16% | 6 of 8 |
| Next 36 months | 6 | -52% | 4 of 6 |

The good ones: SLB from March 2021 (+112% in three years) and Pulse from April 2021 (+46%). The bad ones: Viridien from December 2019 (-79%) and Geospace from September 2023 (-62%). **This flatters the group.** Firms that failed are not in the price source. The sample is tiny. DUG is not on a strong run now, so this record warns against paying up later. [I]

**Record 2: what became of the listed seismic firms.** Rule: those I could source with a clear end since 2013. This is not a full census.

| Firm | End |
|---|---|
| Global Geophysical | Bankrupt, March 2014. [S] [Filing](https://www.sec.gov/Archives/edgar/data/0001311486/000117184314001970/f10k_042914.htm) |
| Dolphin | Bankrupt, Dec 2015. [S] [World Oil](https://www.worldoil.com/news/2015/12/14/seismic-surveyor-dolphin-files-for-bankruptcy-as-oil-woes-spread) |
| CGG, now Viridien | About US$1.95B of debt turned into shares, 2017 to 2018. [S] [20-F](https://www.sec.gov/Archives/edgar/data/1037962/000119312518101439/d508233d20f.htm) |
| SAExploration | Bankrupt, Aug 2020. [S] [JPT](https://jpt.spe.org/seismic-provider-saexploration-files-bankruptcy-protection) |
| Polarcus | Liquidated 2021. Holders got nothing. [S] [Marine Link](https://marinelink.com/news/seismic-firm-polarcus-set-business-488728) |
| ION | Bankrupt, April 2022. [S] [Filing](https://www.sec.gov/Archives/edgar/data/866609/000143774922008791/ex_357386.htm) |
| Spectrum | Bought by TGS, 2019 |
| PGS | Bought by TGS, 2024 |

Six of eight ended in a debt failure. Most owned ships. DUG does not, which is a real difference. It does have equipment loans. [I]

**Record 3: small computing-hall owners.** I found two clean cases, too few for a rate. Cyxtera went bankrupt in June 2023 and its halls sold for US$775M. [S] [Data Center Frontier](https://www.datacenterfrontier.com/colocation/article/33014142/brookfield-acquires-substantially-all-of-cyxteras-data-center-assets-for-775-million) Northern Data, with 22,000 NVIDIA chips, was bought by Rumble in shares in June 2026. One source says US$767M; I could not confirm it. [S] [Nasdaq](https://www.nasdaq.com/press-release/rumble-closes-acquisition-northern-data-2026-06-17)

**Record 4: what buyers paid** [S]

| Target | Price | Note |
|---|---|---|
| Spectrum, 2019 | About US$422M in shares | Survey library. [TGS](https://www.tgs.com/press-releases/tgs-acquiring-spectrum-to-cement-its-position-as-a-leading-provider-of-multi-client-seismic-data) |
| CGG's GeoSoftware, 2021 | US$95M cash | The closest match to DUG's software. Sales not found. [Topicus](https://www.globenewswire.com/news-release/2021/10/01/2307383/0/en/Topicus-com-and-CGG-complete-sale-and-transfer-of-GeoSoftware-Business-to-Topicus-com-and-Vela-Software.html) |
| PGS, 2023 to 2024 | NOK 9.3B, US$863M, in shares | 20.7% premium. [Offshore Technology](https://www.offshore-technology.com/news/tgs-to-buy-pgs-for-862m/) |

DUG's whole enterprise value is about twice the GeoSoftware price. [I]

## J. The bull case and the bear case

**Bull**
1. The mix is improving fast. Software, computing and shared surveys were 14% of sales a year ago and 55% now. [R] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)
2. State oil companies sign for two to four years. That steadies a jumpy business. US$43.0M of new awards came in five months. [R] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf)
3. More computing per picture suits a firm that owns cheap, dense, cooled halls and writes its own code. Power grew from about 45 PF to 137 PF in two years. [R]
4. Selling the tools to rivals can beat competing with them. DUG is paid either way. [I]
5. Shared surveys sell many times over. Old data costs little to redo. [I]
6. Ship orders are up sharply. New recordings need imaging next. [R, I]
7. The founder owns 16%. Regal raised its total exposure in December. The chair bought after the fall.
8. The price is close to an oil-service multiple, with software growing 33%.

**Bear**
1. It is still oil exploration. Services fell 38% in the last bust.
2. The lead in elastic FWI has shortened from "only vendor" to months. SLB, TGS, Viridien and Shearwater have far more money, data or ships.
3. Renting out the tools may shrink the service arm for good. A 22% fall in a year of US$96 oil is not normal.
4. Cash has not followed profit. Machines last about five years and cost 9.65% to finance.
5. US$7.6M of survey sales in four months could be one or two deals.
6. Adjusted numbers get kinder. Cloud rent is now left out, and quarterly reports stopped.
7. Three state buyers will be over a quarter of sales. Part of the largest contract is Cegal's money.
8. Two more share sales like 2021 and 2024 are plausible. The right to issue 10% was renewed. Management is said to plan none in FY27. [S] [StockAnalysis](https://stockanalysis.com/quote/asx/DUG/)

**The big idea: how large could it be?**

| Pool | Size | DUG's place |
|---|---|---|
| Outside imaging work | About US$0.8B [I] | 7% to 8%. DUG aims for above 10%. [S] Edison |
| Shared surveys | About US$1.5B [I] | About US$4M in FY26 |
| Liquid cooling of data centers | Above US$12B in 2026, near US$30B by 2030. [S] [Dell'Oro, 8 Dec 2026](https://www.delloro.com/newsroom/data-center-liquid-cooling-market-forecast-2030/) | A royalty of about 5% on one maker's tanks, until 2036 |
| Carbon storage, geothermal, minerals | No sourced figure for imaging found | No contract with a value found |

- **Cooling is a long shot.** Dell'Oro calls liquid piped straight to the chip the backbone. I read tanks as the smaller branch. Each US$100M of BAC tank sales would bring DUG about US$5M. Edison's example was US$1.5M a year. [S, I]
- **To be ten times bigger, DUG must do something it has not yet shown**: win over 10% of imaging, build a large survey library, and rent computing beyond oil. I found **no sourced case** for that. The one-pager's US$450M is a picture, not a forecast.

**Could sales grow 15% a year for five years?** That needs US$174M in FY31. One way there: imaging 80, software and computing 65, shared surveys 29. [I] That is about 10% of the imaging market and 2% of shared surveys, plus about three more contracts the size of the November award, with every current one renewed. **It is possible in a good case, not the likely one.** FY20 to FY26 grew 11.4% a year with a bust in the middle. Analysts see 17% and then 12%.

## K. Dated events, next 24 months

| When | Event | Why it matters |
|---|---|---|
| About 25 Feb 2027 (site estimate) | First-half FY27 results. [S] [StockAnalysis](https://stockanalysis.com/quote/asx/DUG/statistics/) | Did services recover? Did shared surveys repeat? |
| Early 2027 | East Sarawak data ready | First large test of survey sales |
| From April 2027 | First computer loans mature | Cash is freed, or new machines needed |
| Aug 2027 | FY27 results | Consensus is US$101M |
| Aug 2027 (my guess from past years) | IMAGE meeting in the US | Rivals' new methods |
| Nov 2027 | Annual meeting, trading update | Contracted revenue |
| Late 2027 | EIA sees Brent near US$77 | Budgets for 2028 |
| Feb and Aug 2028 | FY28 results | |
| Mid 2028 | The two-year US$9.3M award ends | First renewal test |
| About Sept 2028 | PETRONAS first term ends. Option for two more years | US$14M a year at stake |

Later: BAC's minimum royalties run to 2029. The US$33.7M award ends about November 2030. The patent ends in 2036.

## L. Unit economics of computing

| Item | Figure | Source |
|---|---|---|
| 1,500 AMD machines, 2024 | US$18.2M, or US$12,100 each | [R] [Feb 2024](https://dug.com/wp-content/uploads/2024/02/240202_DUG_Update_regarding_new_compute_ASX.pdf) |
| Finance for them | US$20.9M; US$0.65M a month for 36 months; last payment of 10% to 15% | [R] [July 2024](https://dug.com/wp-content/uploads/2024/07/240710_DUG_Update_regarding_new_compute_ASX.pdf) |
| 82 NVIDIA H200 machines, 2026 | 41 PF, 0.5 PF each. Price not given | [R] [Post](https://dug.com/dug-expands-data-centre-capacity-with-major-nvidia-h200-deployment/) |
| Machines received 30 June 2026 | US$12.9M, for the US$9.3M contract and spare room | [R] [Annual report](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf) |
| Bought with cash after June | US$7.0M | [R] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf) |
| New awards since June | US$43.0M over two to four years | [R] [Update](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf) |
| Computing arm, FY26 | Sales with internal rent US$44.1M; EBITDA 51%; operating profit 24% | [R, my sum] |
| Useful life used | Computers 5 years, Nomad 10, halls 20 | [R] |

**What a new unit earns.** About US$20M of new machines stand beside US$43M of new contracts. [I] The link is mine: some machines serve other work, and the contracts also cover software and staff. If it holds, the payback is roughly one and a half to two years, before power, software and people. That is good, if the contracts are renewed while the machines still work.

**A reality check.** In 2021 DUG drew a scenario of US$224M of sales from a 200 PF hall, or US$1.1M per PF. [G] [Deck](https://dug.com/wp-content/uploads/2021/06/210602_DUG_Investor_Presentation_ASX-1.pdf) In FY26 the computing arm took in US$0.3M per PF at year-end, internal rent included. [I] Prices of computing fall fast.

**Plans for new halls.** The Houston hall can grow with A$19M from the 2024 share sale. DUG said this would make room for over 400 more PF. [G] [Oct 2024](https://dug.com/wp-content/uploads/2024/10/241017_DUG_Investor_Presentation_ASX.pdf) In August 2025 designs were done and tendering had begun. [R] [Deck](https://dug.com/wp-content/uploads/2025/08/DUG_FY25_Results_Presentation_ASX.pdf) A later summary says the work is complete; I could not confirm the capacity. [S] [Quartr](https://quartr.com/events/dug-technology-ltd-dug-h2-2026_FsWrWXjh) Geraldton has no build date.

## Corrections to the one-pager (`screen/ideas/DUG.md`)

| One-pager | Now |
|---|---|
| Tax took 69% of profit, so test 40% | Misleading. The research credit distorts it. 19% net of the credit; almost no cash tax |
| US$67.6M contracted computing and software | Right, but the total is US$103.4M |
| No cause for the 22% fall | Likely the 35% fall in imaging orders and an unclear outlook, which the chair acknowledged |
| No forecast in figures for this year | There is one: US$101M from five analysts |
| PETRONAS is worth US$43.3M | US$30.1M after Cegal's share |
| 4.4M options | 4.1M, plus the founder's new 0.3M to 0.6M |
| Founder about 16%, net debt US$32M, cash about -US$6M, EV/sales 2.1, 12 surveys, BAC exclusive | Confirmed |
