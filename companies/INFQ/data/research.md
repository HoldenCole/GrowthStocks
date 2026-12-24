# Infleqtion, Inc. (INFQ, CIK 2007825): research dossier

Prepared 2026-12-24. Price used: $9.11, the 23 Dec 2026 close (`shared/data/raw/px_INFQ.json`).
USD thousands or millions as stated. Tags: **[R]** reported, **[G]** company guidance or management comment, **[C]** consensus, **[I]** my inference. `secondary` = not a primary filing (call transcripts are third-party and may contain errors). Numbers for the model are in `processed/facts.csv`. The first-look page is `screen/ideas/INFQ.md`; this file corrects it in four places (see the end of section J).

**Accounting acquirer.** The operating company (ColdQuanta, Inc., trading as Infleqtion) is the accounting acquirer. The merger with Churchill Capital Corp X closed on 13 Feb 2026 and is a reverse recapitalisation: no goodwill, and all history before that date is the operating company's. [R] https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/R9.htm

## Ten facts that matter most for valuation

1. **Gross profit turned negative.** Q3 2026 revenue was $9.1M, down 32% from Q2, and gross profit was -$1.1M. Part of this is stock pay booked in cost ($2.2M). Without it, gross margin was 11%, still far below 37% in FY2025. [R]/[I] https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/R4.htm
2. **The "74% customer" is almost certainly the whole U.S. government, not one contract.** The filing gives Customer A 74% of nine-month revenue. The same filing says U.S. government customers were about 75%. [R]/[I] https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/0001628280-26-074188.txt
3. **One NASA contract drives the growth.** The gravity gradiometer contract added $12.9M of the $11.8M net rise in nine-month revenue. It has $40.1M obligated, a $52.9M ceiling, a fixed price, and ends on 30 Dec 2027. [R] https://www.usaspending.gov/award/CONT_AWD_80NSSC24CA177_8000_-NONE-_-NONE-
4. **The Army clock contract has finished.** It was $10.9M, ended on 28 Sep 2026, and I found no replacement of similar size. Product revenue has fallen each quarter in 2026: 3.6, 3.2, 2.7. [R] R4 above; https://api.usaspending.gov/api/v2/search/spending_by_award/
5. **Firm orders more than doubled.** Remaining performance obligations are $51.2M (Q2: $22.5M), with $36.1M due in 2027 and $4.2M in 2028. Two UK awards after quarter-end add about $30M. [R]/[I] Section B.
6. **The last guidance increase was not a real one.** On 18 Aug it moved from about $43M to about $45.1M because an accounting correction moved $2.1M of 2024 and 2025 revenue into 2026. [R] https://www.sec.gov/Archives/edgar/data/2007825/000162828026057510/infq-20260630xex9918x17x20.htm
7. **Net cash is about $532M, not $560M.** $28.3M is payroll and income tax withheld on option exercises and not yet paid over. Interest and penalties are possible. There is no debt. [R]/[I] Section D.
8. **The published paper shows how early the logical-qubit result is.** Of 88,218 runs, 39 passed the checks (0.044%) and 8 landed in the correct set. The method detects errors; it does not correct them. [R] https://arxiv.org/abs/2612.14493v1
9. **The $100M from Commerce is a share sale at a discount, and it is not signed.** The price is 85% of the lower of two closing prices. At $9.11 that is about 12.9M new shares; at the 24 Nov close of $6.34 it is 18.6M. [R]/[I] Section D.
10. **A close peer sold for about 5 times sales.** IonQ paid $181.5M for Vector Atomic (clocks and inertial sensors), which then had $8.7M revenue in its first quarter inside IonQ. INFQ trades at about 38 times 2026 guided revenue on enterprise value. [R]/[I] https://www.sec.gov/Archives/edgar/data/1824920/000119312526071562/R13.htm

## MISSING

| Item | What was tried |
|---|---|
| Revenue split: computing, sensing, clocks, software | 10-K, 10-Qs, S-4, prospectus, releases. One segment is reported. Only rough words on calls: "two thirds sensing, one third computing" historically |
| Number of clocks, sensors and computers sold per period; list prices | Filings and nine transcripts. One clock price from the CEO; three computers sold in total |
| Name of Customer A, B and C | Not named. Matched to government totals by percentage only |
| Illinois (IQMP) contract value in a filing | Not in 10-Q. About $10M from the CEO; "about $11M incl. $5M state tax credit" from the deck. The July 2026 Business Wire page returns 403 |
| End dates of UK awards (ProQure, QuDiFi) and price or terms of the NVIDIA installation | Company releases read; not stated |
| Order backlog beyond RPO; definition of "booked and awarded" | Deck gives about $50M for 2025 with no definition of the firm part |
| Rydberg Technologies price, revenue and headcount | 8-K exhibit and press read; undisclosed |
| Final terms of the Commerce award; whether signed | No filing or release up to 24 Dec 2026 |
| Capex budget in dollars; dollar cash-burn guidance | Only words: "modest uptick", "measured increase" |
| Q4 2024 quarterly figures; revised gross profit by type for FY2023 | No filing gives them. FY2023 totals are secondary |
| Q2 2026 contract-level revenue drivers | Q2 10-Q text file is over 10 MB and the main page is cut off |
| Management forecasts given to the SPAC board; fairness opinion workings | Main proxy text searched in full (539,000 characters); none found. The Ocean Tomo opinion is in Annex G, which I could not reach |
| Section 382 study; UK loss expiry | 10-K says no study has been done |
| February 2026 option grants by executive, with vesting tests | Form 4s give grants at $13.22; the prospectus pay section does not describe them |
| Current list prices for rival clocks (Microchip, Safran, Vector Atomic) | Vendors do not publish. Only old or informal figures found |
| DIU Project Farseer winners | None published in pages found |
| Tax interest and penalty on the late withholding | 10-Q says it is being evaluated |

## A. Segments

One reportable segment. Revenue is split into "products" and "services" only. **"Product" does not mean off-the-shelf sales**: only $0.8M of Q3 revenue was recognised at a point in time. The rest is long contracts, mostly at fixed prices, booked by cost incurred. [R] https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/0001628280-26-074188.txt

USD thousands, as corrected in August 2026.

| Period | Product rev | Service rev | Total | Product GP | GM | Service GP | GM | Total GP | GM |
|---|---|---|---|---|---|---|---|---|---|
| FY2023 (secondary) | | | 10,950 | | | | | 4,440 | 41% |
| FY2024 | 21,583 | 6,511 | 28,094 | 2,776 | 13% | 4,310 | 66% | 7,086 | 25% |
| FY2025 | 18,258 | 12,850 | 31,108 | 5,623 | 31% | 5,757 | 45% | 11,380 | 37% |
| Q1 2025 [I] | 6,292 | 1,903 | 8,195 | 2,365 | 38% | 1,178 | 62% | 3,543 | 43% |
| Q2 2025 | 3,561 | 1,716 | 5,277 | -265 | -7% | 943 | 55% | 678 | 13% |
| Q3 2025 | 5,243 | 2,068 | 7,311 | 3,073 | 59% | 627 | 30% | 3,700 | 51% |
| Q4 2025 [I] | 3,162 | 7,163 | 10,325 | 450 | 14% | 3,009 | 42% | 3,459 | 34% |
| Q1 2026 | 3,596 | 6,311 | 9,907 | 864 | 24% | 1,671 | 26% | 2,535 | 26% |
| Q2 2026 | 3,173 | 10,365 | 13,538 | 217 | 7% | 1,950 | 19% | 2,167 | 16% |
| Q3 2026 | 2,650 | 6,499 | 9,149 | -731 | -28% | -390 | -6% | -1,121 | -12% |
| 9M 2025 | 15,096 | 5,687 | 20,783 | 5,173 | 34% | 2,748 | 48% | 7,921 | 38% |
| 9M 2026 | 9,419 | 23,175 | 32,594 | 350 | 4% | 3,231 | 14% | 3,581 | 11% |

Sources: Q3 https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/R4.htm ; Q2 and H1 https://www.sec.gov/Archives/edgar/data/2007825/000162828026057508/R4.htm ; corrected FY2024 and FY2025 https://www.sec.gov/Archives/edgar/data/2007825/000162828026057508/R8.htm . Q1 2025 is H1 less Q2; Q1 2026 is H1 less Q2; Q4 2025 is the year less nine months [I]. FY2023: stockanalysis.com (secondary).

**Correction history.** On 17 Aug 2026 the company said its 10-Q would be late. On 18 Aug it filed corrections for revenue timing and loss provisions, tied to a material weakness.

| Period | Revenue first reported | Corrected | Net loss effect |
|---|---|---|---|
| FY2024 | 28,836 | 28,094 | 1,978 worse |
| FY2025 | 32,464 | 31,108 | 433 worse |
| Q1 2026 | 9,461 | 9,907 | 544 better |
| Q2 2026 (12 Aug release) | 12,633 | 13,538 | 778 better |

FY2025 growth on corrected numbers was 10.7%, not 12.6%. [R]/[I] https://www.sec.gov/Archives/edgar/data/2007825/000119312526354303/d64914dnt10q.htm ; https://www.sec.gov/Archives/edgar/data/2007825/000162828026057510/infq-20260630xex9918x17x20.htm

**Computing versus sensing.** All of this is `secondary` (calls).
- April 2026: historically about two thirds sensing, one third computing. https://stockanalysis.com/stocks/infq/transcripts/634537-q4-2025/
- Analyst day, about Feb 2026: could move to "50/50". https://stockanalysis.com/stocks/infq/transcripts/560304-analyst-day-2026/
- August and November 2026: H2 2026 mix similar to H1; computing "meaningfully" larger in 2027. https://stockanalysis.com/stocks/infq/transcripts/731528-q3-2026/
- Software has no separate figure anywhere.

## B. Drivers

### Firm orders (RPO, non-cancelable)

USD millions.

| Date | Total | Rest of 2026 | 2027 | 2028 and after | Implied net bookings in quarter [I] |
|---|---|---|---|---|---|
| 31 Dec 2025 | 23.6 | 23.4 | 0.2 | 0 | |
| 31 Mar 2026 | 19.5 | 17.2 | 2.2 | 0.1 | about 5.8 |
| 30 Jun 2026 | 22.5 | 8.9 | 12.5 | 1.1 | about 16.5 |
| 30 Sep 2026 | 51.2 | 10.9 | 36.1 | 4.2 | about 37.9 |

Implied bookings = change in RPO plus revenue. Q3 book-to-bill is about 4.1 times, but two orders made most of it: NASA ($20.1M) and Illinois (about $10M). The first six months ran below revenue. [R]/[I] https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/0001628280-26-074188.txt ; https://www.sec.gov/Archives/edgar/data/2007825/000162828026057508/R7.htm ; https://www.sec.gov/Archives/edgar/data/2007825/000119312526227206/d131935d10q.htm

**2027 cover [I].** RPO for 2027 of $36.1M covers 64% of the $56.5M consensus. The two UK awards signed after 30 Sep add about $30.2M over an unstated period.

**2026 finish [I].** The $45.1M target needs $12.5M in Q4. RPO for the rest of 2026 is $10.9M, so about $1.6M must come from new or short orders.

### Largest contracts

| Contract | Value | Dates | Type and note | Source |
|---|---|---|---|---|
| NASA Quantum Gravity Gradiometer (80NSSC24CA177) | $40.1M obligated; $52.9M with options | 25 Jul 2024 to 30 Dec 2027 | Fixed price; Phase III small-business award; $22.7M paid out so far | https://www.usaspending.gov/award/CONT_AWD_80NSSC24CA177_8000_-NONE-_-NONE- |
| Army Rack Mount Optical Clocks (W911QX24C0024) | $10.9M | 27 Sep 2024 to 28 Sep 2026 | Fixed price; finished | https://api.usaspending.gov/api/v2/search/spending_by_award/ |
| UK ProQure Phase 1, 1,000-qubit computer | £14M (about $18.2M) | Announced 6 Dec 2026; end not stated | After quarter-end | https://ir.infleqtion.com/news-events/press-releases/detail/221/uk-government-selects-infleqtion-to-advance-utility-scale-quantum-computing-as-part-of-flagship-proqure-programme |
| UK QuDiFi phase two, radio direction finding | £9M (about $12M) | Announced 13 Oct 2026; end not stated | After quarter-end | https://ir.infleqtion.com/news-events/press-releases/detail/215/infleqtion-uk-to-develop-deployable-quantum-radio-frequency-direction-finding-system |
| Illinois IQMP computer | about $10M (CEO); about $11M incl. $5M tax credit (deck) | Delivery "by the end of 2027" | Management says revenue lands in 2027 | https://stockanalysis.com/stocks/infq/transcripts/731528-q3-2026/ (secondary); https://www.sec.gov/Archives/edgar/data/2007825/000162828026063328/infq-20260924xexx992.htm |
| ARPA-E ENCODE | $5.3M | Jan 2026 | Announced at $6.2M in Mar 2025 | Q3 10-Q text |
| DARPA HARQ | $2.0M | Feb 2026 | | Q3 10-Q text |
| Army artificial intelligence (Sapient) | $2.0M | to 1 Oct 2026 | | USAspending search |
| Air Force Tiqker | $1.9M | to 30 Oct 2026 | | USAspending search |
| Navy (N6833526C0102) | $1.0M | 5 Feb 2026 to 15 Feb 2028 | | USAspending search |
| NIST optical clocks for official U.S. time | $0.42M | 22 Sep 2026 to 12 Feb 2027 | A product-like sale | USAspending search |

**NASA payments by date:** $1.0M (Jul 2024), $2.0M (Mar 2025), $17.0M (Sep 2025), $12.0M (29 Jul 2026), $8.1M (10 Aug 2026). $12.8M of options is not yet exercised. I estimate $17M to $18M of the contract was still to be booked at 30 Sep [I]. NASA plans the flight for 2030 (secondary: https://thequantuminsider.com/2026/02/10/infleqtion-and-nasa-to-fly-the-worlds-first-quantum-gravity-sensor-to-space/ ).

**U.S. federal obligations by calendar quarter, $M:** Q3 2025 17.1; Q4 2025 0.0; Q1 2026 6.3; Q2 2026 0.0; Q3 2026 20.5; Q4 2026 to date 0.0. Orders arrive in lumps, and defence entries can post late. [R] https://api.usaspending.gov/api/v2/search/spending_over_time/

### Units, prices and pipeline

- **Quantum computers sold in total: three.** UK national centre (100 qubits), Japan (529 qubits, "Shunkai", running) and Illinois (2027). https://www.sec.gov/Archives/edgar/data/2007825/000162828026063328/infq-20260924xexx992.htm
- **NVIDIA.** A Sqale system will go into NVIDIA's research centre. The 1 Dec release does not say if it is sold, leased or lent, and gives no value or date. https://ir.infleqtion.com/news-events/press-releases/detail/220/infleqtion-to-install-first-neutral-atom-quantum-computer-at-nvidia-accelerated-quantum-research-center-to-advance-quantum-supercomputing
- **Clock price.** The CEO said a current Tiqker sells for "about $225,000 a pop", with a goal near $100,000 (secondary). https://stockanalysis.com/stocks/infq/transcripts/560304-analyst-day-2026/
- **Clock volume.** Not disclosed. $10.9M divided by $225,000 is 48 clocks. That is only a ceiling for the Army contract, because it also paid for development [I].
- **Pipeline.** The company cites "$300M+" of customer pipeline and "about $50M booked and awarded" in 2025. Both are soft figures. [G] September 2026 deck above.
- **Capacity.** Louisville adds 68,000 sq ft, Oxford 52,000, Chicago 7,900. Contract manufacturers for sensors are under review. Q3 10-Q text.

## C. Guidance, record and consensus

| Date | 2026 revenue guidance | Comment |
|---|---|---|
| 8 Apr 2026 | about $40M | First guidance. https://stockanalysis.com/stocks/infq/transcripts/634537-q4-2025/ (secondary) |
| 14 May | at least $40M | https://www.sec.gov/Archives/edgar/data/2007825/000119312526224350/d89415dex991.htm |
| 12 Aug | about $43M | https://www.sec.gov/Archives/edgar/data/0002007825/000162828026056222/infq-20260630xex991.htm |
| 18 Aug | about $45.1M | All of the change is the accounting correction; "no changes to previously provided assumptions" |
| 16 Nov | at least $45.1M (release); "approximately" (call) | https://www.sec.gov/Archives/edgar/data/0002007825/000162828026074184/infq-20260930xex991.htm |

**Record.** Too short to judge: the company has been public for ten months and has not closed a guided year. One real raise (about $3M in August), one accounting shift, no miss. FY2025 had no formal guide that I could find.

**2027 comments [G], secondary.** Computing grows its share, cash burn rises by "another measured increase", no revenue number. Long-term gross margin: "best-in-class semiconductor" (CFO, April) and 50% to 60% for sensors (CEO, May). No date given. https://stockanalysis.com/stocks/infq/transcripts/634537-q4-2025/ ; https://stockanalysis.com/stocks/infq/transcripts/668390-j-p-morgan-54th-annual-global-technology-media-and-communications-conference/

**2026 cash burn [G].** "Modest uptick" on about $36M in 2025. Capex a "measured step-up".

**Consensus [C]** (https://stockanalysis.com/stocks/infq/forecast/ ; raw FMP in `raw/fmp_estimates.json`)

| Year | Revenue $M | EPS (FMP) | Analysts (revenue) | Weight |
|---|---|---|---|---|
| 2026 | 45.2 | -0.25 | 8 (stockanalysis), 4 (FMP) | Usable |
| 2027 | 56.5 | -0.29 | 4 | Thin |
| 2028 | 73.7 | -0.32 | 1 | Weak |
| 2029 | 101.3 | -0.38 | 1 | Weak |
| 2030 | 273.3 | -0.17 | 1 | Weak: a 170% jump in one year |

Consensus 2026 gross profit is $12.4M (27% margin). Nine months gave only $3.6M, so that number is stale or uses non-GAAP gross profit [I]. Price targets: average 17.88, median 17, low 12, high 25; seven buys, one hold. The price is 24% below the lowest target. FMP's operating-loss estimates (-$11.8M for 2026) are formula-driven and wrong: the nine-month loss is $97.4M.

## D. Capital structure

| Item | Number | Terms | Source |
|---|---|---|---|
| Common shares, 12 Nov 2026 | 226,246,945 | One class | Q3 10-Q cover |
| Options | 25,795,719 | Average strike $3.34, 7.3 years left | https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/0001628280-26-074188.txt |
| of which exercisable | 17,596,237 | Average strike $1.18 | same |
| of which granted in 2026 | 5,838,865 | Average strike $13.16 (above the price) | same |
| RSUs / restricted shares | 850,835 / 239,766 | Grant value $12.40 per RSU | same |
| Warrants | 10,412,167 | Strike $11.50; expire 13 Feb 2031; 75,000 private, rest public | same |
| Warrant redemption | | Company may redeem public warrants at $0.01 if the price is $18.00 or more for 20 of 30 trading days | https://www.sec.gov/Archives/edgar/data/2007825/000119312526151430/d946641d424b3.htm |
| 2026 share plan reserve | 33,419,882 | 13% of diluted shares, plus a 2% purchase plan | same |
| Morton deferred shares | up to 569,444 | plus about $0.2M cash | Q3 10-Q text |
| SiNoptiq contingent payment | 512,092 shares + $1.5M | "Not probable"; lapses 26 Jan 2028 | Q3 10-Q text |
| Commerce award (unsigned) | 12.9M shares at $9.11 [I] | $100M at 85% of the lower of two closes | https://ir.infleqtion.com/news-events/press-releases/detail/188/infleqtion-signs-letter-of-intent-with-the-u-s-department-of-commerce-for-100-million-to-accelerate-u-s-leadership-in-quantum-computing |
| Preferred, converts, term debt | None | | https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/R2.htm |

**Diluted count [I], treasury method.** The $3.34 average hides two groups: about 20.0M older options at about $0.47 and 5.8M new ones at $13.16. At $9.11: 226.2 + 18.9 + 0.9 = **246.0M shares**, before Commerce and Rydberg. At $20: 253.0M. Equity value is about $2.24B and enterprise value about $1.71B.

**Merger money.** Gross $551.4M: trust $424.8M plus $126.5M private placement (12.65M shares at $10). Redemptions were only 37,821 shares. Net $528.2M. After closing: 216,471,927 shares; legacy holders 70.1%. [R] R9 above.

**Earn-out.** The only one was the sponsor's 1.5M founder shares. It vested in April 2026 (price above $12 for 15 days). Legacy holders have no earn-out. https://www.sec.gov/Archives/edgar/data/2007825/000119312526021087/d22517d424b3.htm

**Lock-ups.** The 180-day lock-up ended early, in April 2026. Substantially all shares can trade, and 121.8M are registered for resale. April prospectus above.

**Holders at closing:** LCP Quantum 30.5M (14.1%), Global Frontier 25.6M (11.8%), Maverick 19.9M (9.2%), BOKA 12.4M (5.8%), CEO 8.5M (3.9%). Global Frontier has since passed out 23.25M shares, and Maverick has sold almost all (section H). https://www.sec.gov/Archives/edgar/data/2007825/000119312526053097/d900344d8k.htm

**Share sales by the company since listing.** None found. No at-the-market programme found.

**Cash, 30 Sep 2026.** Cash $51.9M + securities $508.1M = $560.0M. Less $28.3M withheld tax = **$531.7M** [I]. In August management said about $27M would be paid in Q3. It was not. The 10-Q now says the company is assessing interest and penalties. R2 and Q3 10-Q text; https://stockanalysis.com/stocks/infq/transcripts/669380-q2-2026/ (secondary).

**Leases.** $29.0M undiscounted, including $25.1M for Louisville to 2037. A November 2026 amendment adds $6.8M.

**Events after 30 Sep:** QuDiFi award (Oct); Louisville amendment (Nov); NVIDIA installation (1 Dec); ProQure (6 Dec); joint paper with JPMorganChase (10 Dec); Rydberg agreement (22 Dec).

**Commerce accounting changed.** In August management expected to book the money as other income. In November it called it a financing. Do not put it in earnings [I]. Both calls are secondary.

## E. Deals

| Deal | Date | Price | Effect |
|---|---|---|---|
| Rydberg Technologies (Michigan) and Rydberg Photonics (Berlin) | Signed 22 Dec 2026; closes 2027 after German clearance | Undisclosed; press says cash and stock | Radio sensing. Rydberg has $9.5M of federal contracts on record since 2017 |
| Oratomic stake | May 2026, $3.0M | Marked up to $12.7M in Q3 | $9.7M unrealised gain cut the Q3 net loss. Oratomic also buys INFQ parts |
| Morton Photonics | Jan 2024, $3.9M | | Impaired in 2024 |
| SiNoptiq | Jan 2024, $9.4M | | Impaired in 2024 |

Morton and SiNoptiq led to $13.5M of FY2024 impairment. All revenue growth is organic [I]. Sources: https://www.sec.gov/Archives/edgar/data/0002007825/000162828026080778/infq-20261222xexx991.htm ; https://quantumcomputingreport.com/infleqtion-to-acquire-rydberg-technologies-and-its-berlin-photonics-affiliate-to-scale-quantum-rf-sensing/ (secondary); Q3 10-Q text; https://www.sec.gov/Archives/edgar/data/2007825/000119312526134690/d104197dex991.htm ; USAspending search.

The stock fell 9.4% on the day of the Rydberg news (`px_INFQ.json`).

## F. Costs

USD thousands.

| | FY2024 | FY2025 | Q1 26 | Q2 26 | Q3 26 | 9M 26 | 9M 25 |
|---|---|---|---|---|---|---|---|
| R&D | 22,303 | 24,089 | 9,951 | 12,675 | 11,486 | 34,112 | 15,324 |
| SG&A | 27,287 | 25,343 | 26,320 | 19,818 | 22,031 | 68,169 | 18,023 |
| Impairment | 13,539 | 0 | 0 | 0 | 0 | 0 | 0 |
| Grant income (offset) | 1,057 | 2,333 | 705 | 468 | 159 | 1,332 | |
| Operating loss | 54,986 | 35,719 | 33,031 | 29,858 | 34,479 | 97,368 | |
| Interest income | | | 3,202 | 5,021 | 5,289 | 13,512 | |
| Net loss | 55,742 | 32,228 | 29,719 | 24,695 | 19,679 | 74,093 | |
| SBC in cost of revenue | | | 1,017 | 1,821 | 2,166 | 5,004 | |
| SBC in R&D | | | 2,414 | 4,820 | 1,653 | 8,887 | |
| SBC in SG&A | | | 4,862 | 5,425 | 7,118 | 17,405 | |
| SBC total | 3,741 | 3,056 | 8,293 | 12,066 | 10,937 | 31,296 | 2,660 |
| Company non-GAAP operating loss | 35,700 | 28,100 | 13,185 (first report) | 16,201 | 22,668 | 51,510 | |
| Operating cash flow | -32,467 | -24,145 | -19,159 | 13,200 | -16,300 | -22,313 | |
| Capex | 2,858 | 2,372 | | 1,400 | 5,200 | 6,899 | |

Sources: R4 pages in section A; https://www.sec.gov/Archives/edgar/data/0002007825/000162828026074184/infq-20260930xex991.htm ; Q3 10-Q text; amended Q2 release; Q1 release; FY2025 accounts.

**Why gross margin turned negative.** The 10-Q gives three reasons: $2.1M more stock pay in cost, the timing of NASA revenue after the August follow-on, and lower margin as the Army clock contract closed. My reading: this is a mix problem as well as a timing one. Over nine months NASA added $12.9M of revenue and $8.7M of direct cost, so it earns about 33% before shared costs. Subcontractors take a large part: $12.5M of NASA subawards, including $8.4M to Monarch Quantum. [R]/[I]

**Loss provisions.** Fixed-price contracts mean cost overruns hit the company. The August correction was partly about these provisions.

**One-offs.** Q1 2026: $11.5M of listing costs in SG&A. Q2: $0.75M release payment to a former executive. Deal and integration costs: $0.6M, $0.8M, $0.9M by quarter.

**Operating cost run rate [I].** Non-GAAP R&D plus SG&A rose from $16.9M in Q1 to $20.7M in Q2 and $23.9M in Q3. That is $95M a year on $45M of revenue.

**Cash burn.** Q2 cash flow was positive only because of the $27M tax collected. Without it, Q2 was about -$14M [I]. Q3 operating outflow plus capex was $21.5M, or $86M a year. At that rate net cash lasts about six years [I].

**D&A.** Q3 $1.1M; nine months $3.0M (9M 2025: $2.4M). **Unrecognised stock pay:** $32.6M for options and $7.2M for RSUs, over about 1.8 years.

**Tax losses.** Federal $117.4M (no expiry), UK $7.8M, R&D credits $0.4M from 2034. Full valuation allowance. No Section 382 study, and the merger and 2026 selling make a limit possible [I]. https://www.sec.gov/Archives/edgar/data/2007825/000119312526134690/d104197dex991.htm

## G. Customers, government, geography

| | FY2024 | FY2025 | 9M 2025 | Q2 2026 | Q3 2026 | 9M 2026 |
|---|---|---|---|---|---|---|
| Customer A | | 60% | 52% | 82% | 81% | 74% |
| Customer C | | | 17% | | | |
| All governments | 80% | 81% | | 92% | 89% | 89% |
| U.S. government (MD&A) | 32% | about 60% | 54% | | | about 75% |
| UK government (MD&A) | 36% | about 12% | 15% | | | about 6% |

Customer A tracks the U.S. government line closely in each period, and no single contract is big enough to be 74%. "When does the contract end?" therefore has several answers: NASA on 30 Dec 2027 (at least about 40% of nine-month revenue), Army clocks already ended, and the rest small. [I] One customer is 80% of receivables. Q3 10-Q text; FY2025 accounts.

USD thousands by region, 9M 2026 (9M 2025): U.S. 27,417 (13,357); UK 2,046 (3,046); France 846 (673); Australia 699 (1,700); Japan 307 (1,950); other 1,279 (57). **Revenue outside the U.S. fell 30%** [I]. The new UK awards should reverse that.

## H. Management and governance

| Person | Role | Since | 2025 pay |
|---|---|---|---|
| Matthew Kinsella | CEO | Apr 2024 (director since 2018; ex Maverick) | $465,474 |
| Ilan Hart | CFO | Nov 2025 (ex Zoox, Intel) | MISSING (not in the pay table) |
| Pranav Gokhale | CTO | Aug 2025 | $252,849 |
| Paul Lipman | Chief revenue officer | 2021 | $399,526 |

Cash pay is low. Pay is mostly options: the CEO's June 2024 grant covers 7.84M options, vested at once, at a strike of $0.90 in the closing Form 4s. He also got 481,727 options at $13.22 at closing. https://www.sec.gov/Archives/edgar/data/2007825/000119312526151430/d946641d424b3.htm ; https://www.sec.gov/Archives/edgar/data/2007825/000210918026000006/0002109180-26-000006-index.htm

**Insider trades, last 12 months** (FMP list with Form 4 links; Maverick and director Singer report the same shares, so count once)

| Seller | When | Shares | Price | Value |
|---|---|---|---|---|
| Maverick Capital (director's firm) | 21 to 29 May | about 16.3M | $14.69 to $17.91 | about $256M |
| Maverick Capital | 24 Nov to 1 Dec | 417,829 | $6.17 to $7.96 | now at zero |
| CEO Kinsella | 22 to 26 May | about 770,000 | $15.56 to $17.91 | about $13M |
| CTO Gokhale | 4 Jun | 120,000 | $17.73 | $2.1M |
| CRO Lipman | | 100,000 | $15.83 | $1.6M |
| Director K. Johnson | | 50,000 | $16.45 to $18.00 | about $0.9M |

No open-market purchase by an executive. The one purchase (Maverick, 52,071 at $12.42 in August) was outweighed by its sales. The CFO and chief legal officer had only tax withholding. The May sales began on the day the Commerce letter was announced. https://www.sec.gov/Archives/edgar/data/2007825/000101297526000481/0001012975-26-000481-index.htm ; https://www.sec.gov/Archives/edgar/data/2007825/000210918026000008/0002109180-26-000008-index.htm

**Governance flags**
- **Material weaknesses:** duties not separated, too few accounting staff, weak UK oversight, equity records, and a broad IT controls failure found in 2026. The fix may run into 2027. Q3 10-Q text.
- **Correction of 2024, 2025 and Q1 2026 accounts** in August.
- **Auditor.** KPMG audited the operating company before and after. The SPAC's auditor, Withum, left with no disagreements. This is not a red flag. https://www.sec.gov/Archives/edgar/data/2007825/000119312526126442/d35442d8k.htm
- **Related parties.** Monarch Quantum, linked to former director Tim Day: $3.2M of purchases in nine months, and $8.4M of NASA subawards. The sponsor's firm gets $250,000 a quarter for two years.
- **Classified board.** One share class.

## I. Industry

### Clocks and sensors: market size

| Forecast | Maker | Note |
|---|---|---|
| Sensing up to $10B by 2035; about $30B by 2040 | McKinsey, quoted by the company | Company picks the high end. The first page's $23B "sensing and networking" for 2035 is a subtraction, not a published figure |
| All quantum technology $60B to $100B in 2035, of which computing $43B to $71B | McKinsey 2026 (secondary) | So sensing plus communication is $17B to $29B [I] |
| Quantum sensors $0.76B (2025) to $1.57B (2031), 12.8% a year; clocks 36% | Mordor | Clocks reach $0.55B in 2031 |
| Quantum navigation $1.0B (2025) to $7.3B (2035), 21.6% a year; clocks 40% | GMI | Names Infleqtion as leader with 15.4% |

Sources: https://www.sec.gov/Archives/edgar/data/0002007825/000162828026080778/infq-20261222xexx991.htm ; https://postquantum.com/industry-news/mckinsey-quantum-monitor-2026/ ; https://www.mordorintelligence.com/industry-reports/quantum-sensors-market ; https://www.gminsights.com/industry-analysis/quantum-navigation-market

**Do not trust the GMI share.** 15.4% of $1.0B is $154M. Infleqtion's whole revenue was $31M [I]. The low-end market houses put today's market under $1B, which fits the revenue seen better.

### Buyers

- **DIU Project Farseer**: up to $200M over about a year for quantum sensors, with a line for portable clocks of 5 litres or less. Bids closed in July 2026. Winners not published. This is the most visible clock order in reach [I]. https://quantumcomputingreport.com/department-of-wars-diu-launches-200-million-farseer-initiative-to-field-dual-use-quantum-sensing-and-timing-hardware/ (secondary)
- **Pentagon positioning and timing request for FY2027**: $1.3B, flat, with $680M of it for two GPS satellites. https://www.janes.com/osint-insights/defence-news/air/pentagon-budget-2027-request-seeks-satcom-pnt-spending-boost (secondary)

### Rivals in clocks and sensors

| Rival | Facts | Source |
|---|---|---|
| Vector Atomic (IonQ) | Bought Oct 2025 for $181.5M in stock. $8.7M revenue in Q4 2025. 36 federal contracts worth $82M since 2019, incl. $11.0M Army clock scaling to 22 Mar 2027 and $10.3M Navy iodine clock to 28 Feb 2028 | https://www.sec.gov/Archives/edgar/data/1824920/000119312526071562/R13.htm ; USAspending search |
| AOSense | 55 federal contracts worth $108M in the search window, incl. $25.1M DARPA and an $8.1M NASA gravity gradiometer contract | USAspending search |
| Q-CTRL | $24.4M from DARPA (Aug 2025); raised $290M in Nov 2026 at over $1B. Magnetic and gravity navigation, not clocks | https://q-ctrl.com/blog/darpa-selects-q-ctrl-to-develop-next-generation-quantum-sensors-for-navigation-on-advanced-defense-platforms ; https://siliconangle.com/2026/11/12/quantum-sensor-and-software-maker-q-ctrl-raises-290m-in-funding/ (secondary) |
| Microchip | Incumbent in caesium, maser and chip-scale clocks. Its CFO chairs INFQ's audit committee | April prospectus |
| Safran | Partner and reseller of Tiqker in its timing line; also named as a competitor | FY2025 10-K https://www.sec.gov/Archives/edgar/data/2007825/000119312526134544/d94946d10k.htm |

**The Army hedged.** It gave Vector Atomic $11.0M and Infleqtion $10.9M for rack clocks one week apart in September 2024. Vector Atomic's runs to March 2027; Infleqtion's has ended. [R]/[I]

**Clock prices**

| Clock | Price | Quality of source |
|---|---|---|
| Tiqker (optical) | about $225,000; goal about $100,000 | CEO, secondary transcript |
| Microchip 5071A (caesium) | "greater than $70k" | Vendor reply quoted on a hobby list, 2023. https://febo.com/pipermail/time-nuts_lists.febo.com/2023-June/107948.html |
| Active hydrogen maser | €192,036 before VAT, installed | Signed Czech contract, 2021. https://zakazky.cesnet.cz/document_audit_11698/h-maser-contract_en_signed_public-pdf |

So Tiqker is priced like a maser today. The caesium clock is the volume market, and Tiqker must fall by more than half to reach it [I].

### Rivals in neutral-atom computing

| | Infleqtion | QuEra | Atom Computing | Pasqal |
|---|---|---|---|---|
| Physical qubits | 1,600-atom array; 100 and 529 in sold systems | 260 in sold system; 3,000 in lab | More than 1,200 | More than 1,000 (lab); 140 to 200 in systems |
| Best logical result | 30, error detection only | Up to 96, with errors falling as size grew (with Harvard, MIT) | 24 entangled (with Microsoft); multi-round correction claimed | No count given |
| Next promise | 100 logical in 2028 | 256 logical in 2028 | About 50 logical in Denmark, early 2027 | 200+ logical by end-2029 |
| DARPA benchmarking | **Not listed** | Stage B | **Stage C, up to $300M** | Not listed |
| Best known sale | Illinois about $10M; UK £14M | Japan ¥6.5B (about $41M) | Denmark; whole project €80M | €69.8M booked and awarded |
| Latest revenue | $45M guided, but computing perhaps a third [I] | about $46M in 2025, about $30M in 2026 (Sacra estimate) | about $27M in 2026 (Sacra estimate) | €3.3M in Q3 2026 |
| Money | $532M net cash | $230M+ raised Feb 2025; value $0.75B to $1B, unconfirmed | $100M raised Jun 2026; $714M value (Sacra); $100M Commerce letter | €312.8M cash; about $1.3B enterprise value |

Sources: https://www.darpa.mil/research/programs/quantum-benchmarking-initiative ; https://www.quera.com/press-releases/quera-computing-marks-record-2025-as-the-year-of-fault-tolerance-and-over-230m-of-new-capital-to-accelerate-industrial-deployment ; https://www.quera.com/press-releases/aist-selects-quera ; https://sacra.com/c/quera-computing/ ; https://sacra.com/c/atom-computing/ ; https://thequantuminsider.com/2026/10/08/atom-computing-advances-to-final-stage-of-darpa-quantum-program/ ; https://postquantum.com/industry-news/infleqtion-30-logical-qubits/ ; https://www.sec.gov/Archives/edgar/data/0002119292/000121390026116581/ea031109801ex99-1.htm ; https://www.sec.gov/Archives/edgar/data/0002119292/000121390026102831/ea030634601ex99-1.htm ; https://quartr.com/events/pasqal-holding-sa-psql-q3-2026_FtPjWyDJ (Pasqal 2029 target); https://stockanalysis.com/stocks/psql/statistics/ . Sacra, PostQuantum, Quartr and The Quantum Insider are secondary.

**My comparison [I].** Infleqtion has the best funding and the only real sensor business. On logical qubits it trails QuEra and Atom Computing in both count and method. DARPA's page says its list shows only active work, so absence is not proof of rejection.

### Technology claims and who checked them

| Claim | Status | Checked by |
|---|---|---|
| 99.73% two-qubit fidelity | Company figure | No independent test found |
| 12 logical qubits, 2025 | Delivered | Company papers |
| 30 entangled logical qubits on 80 atoms, 24 Sep 2026 | Delivered on count | Paper posted 9 Dec 2026, written with JPMorganChase staff. No peer review yet |
| 100 logical qubits and 1M operations, 2028 | Promise | Needs about 2,000 physical qubits. The company's September restatement left out the operations target |
| 1,000 logical qubits, 2030 | Promise | |

**What the paper says** (https://arxiv.org/abs/2612.14493v1). [R]

| | Strict checks | With lost atoms filled in |
|---|---|---|
| Runs | 88,218 | 88,218 |
| Kept | 39 (0.044%) | 1,408 (1.6%) |
| Correct set | 8 | 96 |
| Fidelity score | 20.5% (95% range 5.8 to 44.2) | 6.8% (4.6 to 9.6) |

- The authors call low yield "a bottleneck" and say larger, deeper circuits need more runs. They name repeated error correction as "the full solution".
- The mortgage test (nine loans) kept 1.15% of 9,105 runs and found 13 valid answers. The best reached 89.7% of the optimum. Normal computers can also sample this circuit efficiently, the authors say.
- **The goal changed.** The original 2026 target was "10 logical qubits with error correction". The delivered result is 30 without correction (secondary: PostQuantum link above).

**Clocks and sensors.** Tiqker came from a $1.75M DARPA small-business award and later got $20.75M, of which $9.6M was private money. DARPA says it uses about 14% less power and weighs 70% less than standard atomic clocks. https://www.darpa.mil/sites/default/files/attachment/2026-02/infleqtion-success-story.pdf . It has run at sea. A unit is planned for the space station with Voyager.

**Patents:** 125 issued, 108 pending at YE2025. A Wisconsin (WARF) licence can lose its exclusivity if no quantum computing product is on sale by **31 Dec 2026**. FY2025 10-K.

## J. Bull, bear, litigation

**Strongest bull case**
1. **It is paid for.** $532M of net cash is about a quarter of the market value, with no debt. Rivals must raise.
2. **Orders have turned.** RPO rose 2.3 times in a quarter, and about $30M of UK awards came after. 2027 consensus is 64% covered before those awards [I].
3. **The UK award is a bigger computer sale than Illinois,** and success opens a path to a UK purchase programme of up to £1B after 2030.
4. **Sensors sell today.** NIST bought its optical clocks for official U.S. time. NASA put $40M into one sensor.
5. **Timing demand is real.** GPS jamming pushes defence buyers toward clocks, and Farseer has up to $200M to spend soon.
6. **The bar is low.** The price is $9.11 against a $10 deal price and a $21.28 high in April. The lowest target is $12.

**Strongest bear case**
1. **It is a contract research firm on a product multiple.** Most revenue is fixed-price development work. Vector Atomic went for about 5 times annualised sales; INFQ is at about 38 times [I].
2. **Margins are falling as revenue grows.** FY2025 37%, Q1 26%, Q2 16%, Q3 -12%.
3. **Growth is one NASA contract** that ends in December 2027, with much of it passed to subcontractors. Outside it, nine-month revenue fell by about $1.1M [I].
4. **Clock sales are shrinking.** The main clock contract ended with no follow-on seen, while its twin at Vector Atomic runs on.
5. **The logical-qubit lead is thin.** 39 good runs in 88,218, no correction, and no place on DARPA's list while Atom Computing got up to $300M.
6. **Insiders sold hard.** A director's firm (Maverick) sold about $256M in May and is now out. The CEO sold about $13M.
7. **Controls are weak.** Corrected accounts, a late filing, $28M of tax not passed on, and weaknesses that may last into 2027.
8. **More shares are coming:** Commerce (12.9M to 18.6M), Rydberg (unknown), 25.8M options.

**Litigation:** none material reported. **Going concern:** no such language. **Short reports:** no hostile report by a named short seller found. Short interest figures conflict: 12.9% and 19% in search extracts from two secondary sites, so treat as unverified.

**Corrections to `screen/ideas/INFQ.md`**
- "One unnamed customer 74%" is most likely the U.S. government as a whole.
- Commerce shares are about 12.9M at $9.11, not 11M.
- Prior-quarter RPO was $22.5M, not about $21M.
- 2025 growth is 10.7% on corrected figures.

**A headline to discount.** The Q3 release title says "Record Revenue Results". Q3 revenue was 32% below Q2.

## K. Catalysts

| When | Event | What it could change |
|---|---|---|
| 31 Dec 2026 | WARF licence condition | Exclusivity on key patents |
| 31 Dec 2026 | First year-end with an auditor test of controls | An adverse opinion is likely [I] |
| Any time | Commerce award signed | $100M in; 12.9M or more shares out |
| Any time | Farseer clock winners | First sign of volume clock orders |
| 12 Feb 2027 | NIST clock delivery ends | A reference customer |
| About Mar 2027 | Q4 results, 10-K, first 2027 guidance | Tests $45.1M and the $56.5M consensus; gross margin |
| Early 2027 | Atom Computing's 50-logical-qubit system starts in Denmark | Would pass INFQ on delivered logical qubits |
| 2027 (press: first half) | Rydberg closes | Price and share count become known |
| By end 2027 | Illinois system delivered | About $10M of revenue; a slip moves it to 2028 |
| Through 2027 | NASA options, $12.8M | Extends the largest contract |
| 30 Dec 2027 | NASA contract ends | About 40% or more of today's revenue |
| 2028 | 100 logical qubits | Main roadmap test |
| 2030 | NASA flight | Proof in space |

Sources are in sections B, D, E and I. The March date is my inference from this year's reporting (8 April) and filer rules.

## L. Unit economics

| Unit | Revenue | Cost or margin | Quality |
|---|---|---|---|
| Tiqker clock | about $225,000 | Cost not disclosed; sensor goal is 50% to 60% gross margin | CEO, secondary |
| NASA gradiometer, 9M 2026 increase | $12.9M | $8.7M direct cost; about 33% margin before shared cost | [R]/[I] |
| Quantum computer | about $10M (Illinois), £14M (UK, 1,000 qubits) | Not disclosed; CEO speaks of "tens and tens of millions" later | Secondary; QuEra got about $41M for one |
| Revenue per employee | about $152,000 (FY2025, 205 staff) | Well below cost per head | [I] |
| Order cost | Q3 non-GAAP SG&A of $14.0M is 1.5 times revenue | | [I] |

**What the model needs to believe [I].** At $95M of yearly non-GAAP R&D and SG&A, and a 50% gross margin, break-even needs about $190M of revenue. That is four times 2026 guidance. Consensus gets there only in 2030, on one analyst.

## M. Added after the skeptic review (24 December 2026)

**What buyers paid for quantum companies.** USD millions. I opened both filings again. [R]

| Target | Buyer, closed | Total price | Cash | Shares | Cash in target | Sales then |
|---|---|---|---|---|---|---|
| Oxford Ionics | IonQ, 16 Sep 2025 | 1,589.7 | 10.0 | 25,372,150 | 8.7 | "Not material" |
| Quantum Circuits | D-Wave, 20 Jan 2026 | 538.5 | 256.0 | 10,430,444 | 3.2 | 1.3 to 30 Sep 2026, with a 25.4 net loss |
| Lightsynq | IonQ, 30 May 2025 | 306.2 (56.6 in share awards) | 0.1 | 6,185,119 | 16.9 | "Not material" |
| Vector Atomic | IonQ, 2 Oct 2025 | 181.5 | none listed | 2,607,452 | 13.6 | 8.7 in the first quarter |

Sources: https://www.sec.gov/Archives/edgar/data/1824920/000119312526071562/R13.htm ; https://www.sec.gov/Archives/edgar/data/0001907982/000190798226000186/qbts-20260930.htm

- **At today's share prices** (IonQ $31.24, D-Wave $9.18 on 24 December) the packages are worth about 794, 349, 176 and 68 after the cash in the target. [I]
- **How often are companies bought?** "Five percent of U.S. public firms acquired in a typical year", or about 23% over five years. https://ecgi.global/node/117 (paper abstract); the five-year figure is my sum. [I]
- **No bid found.** A search on 24 December 2026 found no report of an offer for Infleqtion.
- **Vector Atomic multiple.** $181.5M is 5.2 times one quarter's sales times four. Against its average federal awards since 2019 (about $12M a year) it is about 15 times. [I]

**Commerce money comes in parts.** The release says "a portion of the award being funded up front and the remainder funded on a milestone-based award structure". It does not give the split. All shares are issued on the award date. https://ir.infleqtion.com/news-events/press-releases/detail/188/infleqtion-signs-letter-of-intent-with-the-u-s-department-of-commerce-for-100-million-to-accelerate-u-s-leadership-in-quantum-computing [R]

**Signed work I cannot name.** Signed work is $51.2M. NASA (17.5, my estimate), Illinois (10), ENCODE (5.3), HARQ (2.0), Navy and NIST (1.4) come to $36.2M at most. About $15M has no named contract. [I]
