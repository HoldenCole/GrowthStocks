# HawkEye 360 (NYSE: HAWK) research dossier

As of 26 December 2026. Price $21.97 (24 December 2026 close). Fiscal year = calendar year. USD.
Labels: [R] reported, [G] company claim, guide or target, [C] consensus, [S] secondary source, [I] my inference or arithmetic.
Numbers for the model: `processed/facts.csv`, `accounts.csv`, `segments.csv`, `industry_peers.csv`.

**How pages were read.** SEC pages came through WebFetch, which returns extracted text, not the raw page. Long filings are cut off, so some late sections could not be read. Calls came from third-party transcripts. "(search summary)" means I saw the claim only in search results and did not open the page. Check any quote before it is used in public.

SEC base used below, `SEC/` = `https://www.sec.gov/Archives/edgar/data/1750704/`

| Short name | Path |
|---|---|
| Q3 10-Q | SEC/000175070426000034/hawk-20260930.htm and R pages in the same folder |
| Q3 release | SEC/000175070426000032/exhibit991-earningsrelease.htm |
| Q2 10-Q, Q2 release | SEC/000175070426000022/hawk-20260630.htm , SEC/000175070426000018/exhibit991-earningsrelease.htm |
| Q1 10-Q, Q1 release | SEC/000175070426000014/hawk-20260331.htm , SEC/000175070426000009/exhibit991-earningsrelease.htm |
| Prospectus (May 2026) | SEC/000162828026032207/hawkeye360424b4.htm |
| S-1 (April 2026) | SEC/000162828026024593/hawkeye360-sx1.htm |
| Draft filings | SEC/000162827925000877/filename1.htm , SEC/000162828026007765/filename1.htm |
| SEC data | https://data.sec.gov/api/xbrl/companyfacts/CIK0001750704.json |
| Q3 call (12 Nov 2026) | https://stockanalysis.com/stocks/hawk/transcripts/732859-q3-2026/ |
| Q2 call (13 Aug 2026) | https://stockanalysis.com/stocks/hawk/transcripts/698522-q2-2026/ |

ISA = Innovative Signal Analysis, a Texas signal-processing firm bought on 18 December 2025. NRO = the US spy-satellite agency.

## Ten facts that matter most for valuation

1. **Own growth is slowing.** Without ISA, sales grew 51%, 33% and 24% in the first three quarters of 2026 [I]. The reported figure for Q3 was 84% [R]. (Q3 10-Q)
2. **The whole group stood still for three quarters, then jumped.** Counting ISA throughout, sales were about $50.0M, $49.8M, $49.8M and then $59.3M [I]. ISA gave $5.1M of that last $9.5M step. (S-1; Q3 10-Q)
3. **The largest customer has stopped falling.** Customer A, very likely the NRO [I], went from about $31.9M to $22.3M in nine months. By quarter in 2026 it was about $7.0M, $7.5M and $8.3M [I]. (Q1, Q2, Q3 10-Q)
4. **Backlog of $300M is mostly not binding.** Binding obligations are $132.8M, and $100M of that is one agreement to 2032 [R]. Without it they rose from $5.3M in June to $32.8M in September [I]. (Q2 and Q3 10-Q)
5. **About $135M was signed after the quarter,** over $70M of it in Europe [G]. "The vast majority" falls in 2027 and later. The company gave no term, options or binding share. (section B)
6. **2027 has no guide yet.** The company promised one early in 2027 [G]. Consensus is $283M, 25% above 2026 [C]. (Q2 call; FMP)
7. **Margins fell with ISA.** Q3 gross margin was 71% before depreciation, against 83% a year earlier. After indirect cost and all depreciation it was 47%, against 63% [I]. (Q3 10-Q R4)
8. **It has cash and no debt.** Cash is $494.9M [R]. Twelve-month free cash flow was -$12.2M [I]. (Q3 10-Q)
9. **Shares count more than the headline.** 99.3M shares become about 112.3M with options and stock units [I]. Equity is then $2.47B and enterprise value $1.99B. That is 10.2 times twelve-month sales and 7.0 times 2027 consensus [I]. (section D)
10. **Allies have started to buy their own.** France chose Airbus and Unseenlabs in September 2026 to replace its signals satellites by 2032 [S]. Unseenlabs is HawkEye's closest rival. (section I)

## MISSING

| Item | What was tried |
|---|---|
| Sales for 2023; quarters of 2024 | Prospectus, S-1, two draft filings, SEC data. 2022 ($30.5M) and 2024 are known |
| Management discussion in the Q3 10-Q and for full 2025 | WebFetch text ends before these sections |
| Terms and binding share of the $135M | Release and Q3 call. The CFO declined to give conversion figures |
| Value and exact end date of NRO contracts | Two NRO pages returned 403. Releases, SpaceNews, Aviation Week and Breaking Defense give no figure |
| US budget line for commercial radio data, fiscal 2027 | The NRO budget is classified. Several searches |
| Dollar cost and design life of today's satellites | Not disclosed in what I could read. My estimate is in section L |
| Number of satellites lost early | Prospectus says hardware problems have affected performance; no count |
| ISA sales by customer, ISA margin | Not disclosed. My inference is in section G |
| Sales from AI | Not disclosed |
| 2027 guide and its date | Not announced |
| Name of the UK customer | Q1 10-Q shows 14% of sales from the UK, no name |
| Unseenlabs sales | Private. Searches found funding only |
| UK, Japanese, German or Polish plans for own signals satellites | Searches found no order. The IISS report on European space returned 403 |
| Early-release terms of the lock-up | Prospectus text cut off before that part |
| Odds of a bad outcome in the two compliance reviews | No source gives any. Base rates are in section G |
| CEO pay | Not reached |
| Value of the Space Force sensor award to ISA (July 2026) | Trade press gives none. An Air Force lab award was $1.2M (satnews.com, 6 October 2026) |

## A. Segments

One reported segment. The company splits sales by place and by contract type.

**By place and origin, $M.** US and foreign are [R], except Q4 2025, which is the full year less nine months [I]. "Without ISA" rows are [I] and treat all ISA sales as US. Sources: Q1, Q2 and Q3 10-Q; prospectus; Q3 10-Q R10.

| | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|
| US | 14.9 | 17.6 | 18.9 | 20.2 | 28.9 | 28.8 | 36.0 |
| Foreign | 8.1 | 9.0 | 13.3 | 15.7 | 20.9 | 21.0 | 23.3 |
| **Total** | **23.0** | **26.6** | **32.2** | **35.8** | **49.8** | **49.8** | **59.3** |
| ISA | | | | small, 13 days | 15.0 | 14.4 | 19.5 |
| HawkEye without ISA | 23.0 | 26.6 | 32.2 | 35.8 | 34.8 | 35.4 | 39.8 |
| growth on a year | | | | | 51% | 33% | 24% |
| US without ISA | 14.9 | 17.6 | 18.9 | 20.2 | 14.0 | 14.4 | 16.5 |
| growth on a year | | | | | -6% | -18% | -13% |
| Foreign growth | | | | | 157% | 134% | 76% |

- Full years: $67.6M in 2024 (US $40.8M) and $117.7M in 2025 (US $71.6M, 61%) [R]. Japan was 16% of 2025. (draft filing; prospectus)
- Q1 2026 by country: US 58%, UK 14%, Japan 10%, others 18% [R]. (Q1 10-Q)
- Foreign sales barely moved from Q1 to Q2 2026 and rose 11% in Q3 [I].

**The ISA effect.** ISA had sales of $60.8M from 1 January to 18 December 2025 [R] (S-1). Counting it throughout, the group grew 34%, 20% and 22% in the three quarters of 2026 [I] (Q1, Q2, Q3 10-Q). ISA alone grew about 6%, -4% and 18% [I]. The Q4 2025 group figure of $50.0M subtracts a 10-Q number from an S-1 number, so small differences in method are possible.

**By contract type, $M** [R; Q1 by subtraction]. (Q2 and Q3 10-Q)

| | Q3 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|
| Fixed price, booked on delivery (mostly data) | 31.7 | 35.2 | 34.6 | 41.0 |
| Fixed price, over time | 0.5 | 3.6 | 4.2 | 4.2 |
| Cost plus | 0 | 9.3 | 9.2 | 11.9 |
| Time and materials | 0 | 1.7 | 1.8 | 2.2 |

Cost-plus and hourly work came with ISA. It earns less margin than data. This is why the mix now looks partly like a defense contractor.

## B. Drivers

**Orders and backlog, $M** (prospectus; Q1, Q2, Q3 10-Q) [R; last row I]

| | Dec 24 | Dec 25 | Mar 26 | Jun 26 | Sep 26 |
|---|---|---|---|---|---|
| Total backlog | 44.1 | 302.7 | 285.0 | 292.2 | 300.3 |
| Binding obligations | | | 106.4 | 105.3 | 132.8 |
| of which the agreement to 2032 | | | 100.0 | 100.0 | 100.0 |
| Binding without it | | | 6.4 | 5.3 | 32.8 |

- Backlog counts work a customer may cancel. It also counts unused ceiling on contracts with one supplier, even with no order placed [R]. (prospectus)
- Nearly all contracts can be cancelled at will, usually with under 12 months of notice [R]. The top ten customers held 96% of backlog at the end of 2025 [R]. (Q3 10-Q; prospectus)
- Binding work by due date: $22.0M within 12 months, $28.9M in the next 12, $28.5M in the third year, $53.3M later [R]. (Q3 10-Q)
- The $100M agreement pays $5.0M a quarter from Q2 2027 to 2032 [R]. It is very likely the Japan deal for satellites that serve one country [I]. (Q3 10-Q; Q2 call)
- Q3 orders were $67.3M, 1.1 times sales [R]. (Q3 release)
- One Navy contract has a ceiling of $98.9M, of which $34.7M had been obligated [S]. Orders can run to September 2030. It probably sits in backlog at its ceiling [I]. (https://www.highergov.com/idv/N6600125D0065/)

**The $135M since September** (https://finviz.com/news/421603/hawkeye-360-secures-approximately-135-million-in-global-contracts-reflecting-continued-demand-for-signals-intelligence ; Q3 call)
- Signed between 1 October and 12 November. Over $70M is Europe, mostly follow-on work. About $60M is restricted US government work [G].
- The CEO said "the vast majority" flows into 2027 and beyond. The CFO gave no conversion figures.
- The filing for the year will show how much became binding. That is the best single check on it.
- Another $36M of multi-year foreign awards came in Q3, from more than ten nations [G]. That is already in the September figures [I]. (https://www.prnewswire.com/news-releases/hawkeye-360-secures-36-million-in-new-international-contracts-driven-by-increasing-demand-for-signals-intelligence-302909323.html)

**Satellites**
- The company has launched 51 since it began and has over 30 in orbit, flying in groups of three [G]. (Q3 call; Q3 release)
- Clusters 15 and 16 went up on 20 and 23 October 2026. They mainly replace satellites at the end of their lives [G]. So the count rises slowly. (Q3 call)
- The next model, Block 3 or "Kestrel", is about two-thirds the size and 75% cheaper [G]. It catches about 80% of the signals of interest [G]. The first cluster is due in Q1 2027 and the second in mid-2027. (Q2 and Q3 call)
- Block 4 is larger, for higher frequencies, with a trial in late 2027 [G]. Launches are booked through 2028 [G]. (Q3 call)
- A place is now revisited about every 30 to 37 minutes. The goal is 10 minutes by about 2029 or 2030 [G]. (Q2 and Q3 call)

**How more satellites turn into sales.** More satellites mean more looks a day and faster data. The company sells that as volume and as speed, and says the price per collection is rising at a double-digit rate [G] (Q3 call). Foreign buyers pay more per unit. There is no disclosed use of capacity, so I cannot say if capacity limits sales. In 2026 it did not look like the limit: the US legacy business fell while the fleet grew [I].

**AI signal reading.** The company uses its own machine learning to find and name signals, tested on over one billion data points [G]. ISA adds radar algorithms that can sort more types of emitter [G]. No sales are attributed to AI. I count it as a cost and quality tool, not a separate business [I]. (Q3 10-Q; Q3 call)

## C. Guidance and consensus

| | Guide in August | Guide in November | Implied Q4 |
|---|---|---|---|
| 2026 sales, $M | 215 to 220 | 225 to 227 | 66.1 to 68.1 [I] |
| 2026 adjusted EBITDA, $M | 30 to 36 | 38 to 40 | 10.3 to 12.3 [I] |

(Q2 release; Q3 release) [G]

- The Q4 guide means own growth of about 30% to 36% if ISA holds at $19.5M [I]. That would be a turn upward from 24%.
- Q3 EBITDA was guided to be like Q2's $7.0M and came in at $13.3M. (Q2 call; Q3 release)
- For space sales to companies, the CEO called 2027 a year of trials and 2028 the start of real sales [G]. (Q3 call)
- Long-term goal: about half of sales from the US and half abroad [G]. No long-term sales or margin target was found.

| Consensus [C] | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Sales, $M | 226.1 | 283.1 | 345.8 | 418.2 | 495.8 |
| Growth [I] | 92% | 25% | 22% | 21% | 19% |
| Earnings per share, $ | -0.24 | 0.03 | 0.31 | 0.73 | 1.11 |
| Analysts, sales / earnings | 8 / 5 | 9 / 6 | 7 / 4 | 3 / 1 | 5 / 1 |

(FMP, 26 December 2026, raw/fmp_estimates.json. The 2026 EBITDA estimates there do not match the company's measure, so I left them out.) The average price target is $27.64 from 12 analysts [C]. (https://stockanalysis.com/stocks/hawk/forecast/)

`screen/frontier/famous.md` says "None found" for a guide. A 2026 guide does exist; only the 2027 guide is absent.

## D. Capital structure and holders

| Item | Number | Terms | Source |
|---|---|---|---|
| Shares, 9 Nov 2026 | 99,317,330 | one share, one count | SEC data |
| Options, time vested | 11,837,750 | average strike $4.21 | Q3 10-Q R17 |
| Options, performance | 1,307,388 | average strike $2.62 | Q3 10-Q R17 |
| Stock units | 1,954,262 | | Q3 10-Q R17 |
| Warrants | 299,924 | strike about $2.30 | Q3 10-Q R23; prospectus |
| **Diluted at $21.97** | **about 112.3M** | all awards counted | [I] |
| Room left in the 2026 plan | 9,963,323 | | Q3 10-Q R17 |

- **Value.** Equity $2,466M, less cash of $494.9M, plus $17.5M still owed for ISA, gives $1,989M [I].
- **Ratios.** 10.2 times twelve-month sales ($194.8M). 9.5 times if ISA is counted in all four quarters ($208.9M). 7.0 times 2027 consensus [I].
- StockAnalysis shows 8.8 times because it uses basic shares. It shows net cash of $474M because it takes off leases of $20.4M. (https://stockanalysis.com/stocks/hawk/statistics/)
- **Debt.** None. A $125M credit line to May 2031 is unused, at SOFR plus 2.25% to 3.00% [R]. (Q3 10-Q R14)
- **Listing.** 18.4M shares at $26.00, closed 8 May 2026, net $437.5M [R]. No later share sale by the company was found. (Q2 10-Q)
- **Lock-up.** 180 days, so it ended about 2 November 2026 [R; date I]. The stock closed at a low of $11.67 on 22 October and at $18.16 on 13 November, the day after results. (prospectus; StockAnalysis price history)

| Holder | Stake | As of | Source |
|---|---|---|---|
| Insight Partners | 14.5% | 30 Jun 2026 | SEC/000089914026000889/xslSCHEDULE_13G_X02/primary_doc.xml |
| David DeWalt, NightDragon (director) | 9.3% | mid-2026 | SEC/000182224226000009/xslSCHEDULE_13G_X02/primary_doc.xml |
| GIC | 7.1% | 8 May 2026 | SEC/000119312526220288/xslSCHEDULE_13G_X02/primary_doc.xml |
| BlackRock unit | 5.4% | 30 Sep 2026 | SEC/000205211326001119/xslSCHEDULE_13G_X02/primary_doc.xml |

Holders from before the listing paid $6.49 a share on average [R] (prospectus). They still have large gains, so more selling is likely [I].

## E. Deals

**ISA.** The price was $166.5M: $117.7M cash, $25.0M preferred stock at $18.86, and $23.8M of other parts [R] (Q3 10-Q R10). That is 2.7 times ISA's 2025 sales [I]. Goodwill was $118.0M and other intangibles $35.6M. A payment of up to $10M for good results is carried at almost nothing, which suggests the target will be missed [I]. ISA lost $1.3M in nine months and earned $1.3M in Q3 [R].

**Plans for the cash.** The CEO called ISA the template: $150M to $170M, "digestible and repeatable". Targets are electronic warfare, watching objects in space, and radio work in the air, at sea and on land. They do not want another picture-satellite firm [G]. (Q2 and Q3 call) Two or three such deals would use most of the cash [I].

**What buyers paid**

| Deal | Price | Price to sales | Source |
|---|---|---|---|
| HawkEye buys ISA, 2025 | $166.5M | 2.7 | above [I] |
| CACI buys ARKA (space sensors), closed by March 2026 | $2.6B | 4.0 on next year's $650M; 17.9 times EBITDA of $145M | https://virginiabusiness.com/caci-to-buy-arka-group-for-2-6b/ [S, ratio I] |
| Parsons buys Altamira (missile warning, signals), 2026 | $330M, up to $375M | about 1.7 to 1.9 on over $200M; 12.8 times EBITDA | https://finviz.com/news/277068/parsons-acquires-altamira-technologies-corporation [S, ratio I] |
| Kpler buys Spire's ship-tracking unit, April 2025 | about $241M | 5.8 to 6 (search summary) | https://virginiabusiness.com/spire-sells-maritime-business-for-241m-to-kpler/ |
| Advent buys Maxar, 2023 | see BKSY file | 4.0 | companies/BKSY/data/research.md section E, not reopened |

The cash deals above were done at about 2 to 6 times sales. HawkEye trades at 10. Two exceptions, both from the BlackSky file and not reopened: IonQ paid $424.8M, mostly in its own stock, for Capella, whose last known sales were tiny. Investors valued ICEYE, which is private, at about 40 times 2025 sales in June 2026. That was a funding round, not a purchase.

## F. Costs and margins

$M [R; Q4 2025 by subtraction]. (Q1, Q2, Q3 10-Q; prospectus)

| | FY24 | FY25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|
| Sales | 67.6 | 117.7 | 32.2 | 35.8 | 49.8 | 49.8 | 59.3 |
| Direct cost, no depreciation | 18.9 | 21.7 | 5.5 | 6.4 | 16.1 | 14.9 | 17.1 |
| Indirect cost | 1.4 | 2.1 | 0.4 | 1.0 | 4.3 | 4.6 | 5.0 |
| Selling and overhead | 31.9 | 46.3 | 10.5 | 19.0 | 18.1 | 25.0 | 24.3 |
| Research | 24.8 | 28.9 | 8.2 | 8.0 | 9.2 | 8.2 | 8.0 |
| Depreciation and amortization | 25.2 | 23.6 | 5.9 | 6.8 | 7.7 | 8.6 | 9.3 |
| Operating result | -34.7 | -4.9 | 1.7 | -5.4 | -5.6 | -11.5 | -4.4 |
| Net result | -29.0 | 2.7 | 1.7 | 1.0 | -9.0 | -15.3 | -0.2 |
| Adjusted EBITDA | -6.3 | 24.8 | 9.6 | 3.5 | 7.4 | 7.0 | 13.3 |
| Stock pay | 2.9 | 4.3 | 1.3 | 1.1 | 2.3 | 7.5 | 7.4 |
| Free cash flow | -23.8 | -28.4 | -6.0 | see note | -7.3 | 5.4 | 0.1 |

| Gross margin [I] | FY24 | FY25 | Q3 25 | Q1 26 | Q2 26 | Q3 26 | 12 months |
|---|---|---|---|---|---|---|---|
| Before depreciation, direct cost only | 72% | 82% | 83% | 68% | 70% | 71% | 72% |
| After indirect cost | 70% | 80% | 82% | 59% | 61% | 63% | 64% |
| After indirect cost and all D&A | 33% | 60% | 63% | 43% | 44% | 47% | 48% |

- **For the modeler.** The twelve-month operating margin is -13.8% after stock pay and depreciation [I]. The 2025 profit of $2.7M came from a $6.7M tax gain tied to the ISA purchase; before tax it was a $4.1M loss [R; link to ISA is I].
- **Capital spending is understated.** Some satellite money is first paid as a deposit and passes through operating cash flow. In nine months, $28.3M of deposits moved into property while long-term deposits fell $14.8M. That suggests about $13.5M of satellite spending outside the $19.8M of capex [I]. Total free cash flow is not affected. (Q3 10-Q)
- Q4 2025 capex works out as -$8.0M, a sign of reclassification. Do not use it as a run rate.
- Q3 interest income was $4.4M [R]. It will shrink if cash goes to purchases.
- Federal tax losses are about $134M; $6.0M start to expire in 2035 [R]. (Q3 10-Q R20)
- The CFO said about 70% of extra sales reached EBITDA in the raised guide, and that spending will rise from Q4 [G]. (Q3 call)

## G. Concentration, budget and compliance

**Customers, share of sales** [R]; dollars and names are [I]. (Q1, Q2, Q3 10-Q)

| | Q1 25 | Q2 25 | Q3 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|
| A (very likely NRO) | 40% | 43% | 34% | 14% | 15% | 14% |
| A in $M | 9.2 | 11.4 | 10.9 | 7.0 | 7.5 | 8.3 |
| B (very likely the Japan reseller) | 22% | 13% | 15% | under 10% | under 10% | under 10% |
| C | 11% | 10% | 14% | under 10% | under 10% | 12% |
| G (probably ISA) | | | | 14% | 14% | 11% |
| H (probably ISA) | | | | 15% | 15% | 16% |

- **Why A is probably the NRO.** The prospectus names the NRO as the largest customer: 24% of 2024 sales and 39% of 2025. That is about $16M, then $46M [I]. The 10-Q gives A 39% for nine months of 2025.
- **Why it fell.** It nearly tripled in 2025 and then gave part of that back. The CFO blamed the shutdown and stopgap budgets, and a hard comparison after growth of over 70% in 2025 [G]. (Q2 and Q3 call) Part of the drop in share, from 39% to 14%, is simply ISA making the total bigger.
- **ISA leans on two customers.** G and H together were about $44.5M in nine months. ISA's sales were $48.8M [I].

**NRO contracts**
- December 2025: 23 more months of funding, focused on the US command in Europe. No value given. That runs to about November 2027 [I]. (https://breakingdefense.com/2025/12/nro-extends-contracts-for-4-providers-readies-new-acquisition-approach/)
- 17 August 2026: a new contract for day-to-day use, not study. HawkEye is the only winner so far. It has no ceiling, and no value or term was given [S]. (https://www.militaryaerospace.com/rf-analog/article/55399280/nro-moves-commercial-rf-sensing-into-operational-augmentation ; https://spacenews.com/nro-to-expand-use-of-hawkeye-360s-satellite-intelligence/)
- Spire and Umbra also hold NRO radio-data study contracts [S]. (Breaking Defense, above)

**Budget.** US funding is on a stopgap to 19 March 2027 [R] (https://www.appropriations.senate.gov/imo/media/doc/further_continuing_appropriations_act_2027_section_by_section.pdf). The CEO said most of the US sales expected in 2027 rest on programs already set up [G]. An analyst asked about a second US intelligence customer on a bridge contract; the answer did not address it. (Q3 call)

**Two compliance reviews** (prospectus; Q3 10-Q R22)

| Review | Status | What similar cases cost |
|---|---|---|
| Justice Department, civil. In September 2025 it asked ISA for information on its cybersecurity compliance under the False Claims Act | Open. The company says it is cooperating. No finding has been made | The largest cybersecurity settlement so far is $13M, in November 2026 [S] (https://www.arnoldporter.com/en/perspectives/blogs/fca-qui-notes/posts/2026/11/doj-secures-settlement-from-dod-contractor-in-largest-cybersecurity-fca-resolution). Others ran from about $0.5M to $4.6M (search summary) |
| State Department, export rules. The company reported matters itself in March 2022 and June 2025 | The first closed in March 2025 with no penalty. The second is open | 8,547 such reports in fiscal 2013 to 2021 led to 16 civil actions, about 0.2% [S, ratio I]. Fines totaled $0.1M to $41M a year (https://www.gao.gov/products/GAO-23-106379) |

No source gives odds for these cases. A cost under $15M looks like the usual range, under 1% of the company's value [I]. The $17.5M still held back from ISA's sellers may cover some of it [I]. The larger but unlikely risk is a limit on government work.

## H. Management and insiders

- **Chief executive:** John Serafini, who has led the firm for about a decade [S]. (https://simplywall.st/stocks/us/capital-goods/nyse-hawk/hawkeye-360/management , search summary)
- **Finance chief:** Craig Searle, since September 2025. They were on the board from 2019 to 2023. (https://virginiabusiness.com/hawkeye-360-announces-new-cfo/)
- **Operations chief:** Todd Probert, who joined from CACI in April 2025 (search summary).
- **Board:** former CIA director William Burns joined on 10 November 2026 [R]. (SEC/000175070426000029/hawk-20261110.htm)

**Record against plans**

| Plan | Result |
|---|---|
| October 2022: 60 satellites by 2025, one cluster a quarter [G] (https://www.satellitetoday.com/imagery-and-sensing/2022/10/05/hawkeye-360-plans-to-have-60-satellites-on-orbit-by-2025/) | Missed by far. Over 30 in orbit in late 2026 |
| Block 3 from Cluster 14 (2023 plan, search summary) | Now from Cluster 17, Q1 2027 |
| Cluster 15 in July 2026 | Flew on 20 October 2026 |
| First 2026 guide as a listed firm: $215M to $220M | Raised to $225M to $227M after one quarter |

The satellite plans ran years late. The sales guide has been good, but the record is only two quarters long.

**Insider trades, September to December 2026** (FMP; Forms 144 and 4)
- Sales of about 224,900 shares. The CEO sold 92,329 at about $14.78 on 1 October under a plan set in May 2026. Director Money sold 73,000 at $16.41 and $18.55. The legal chief sold 26,506 at about $16.25. Director Winnefeld sold 20,000 at $20.04.
- Eight insiders bought about 9,461 shares in the open market on 16 and 17 November at $17.80 to $18.67. These buys are small.
- Another officer has a plan to sell up to 220,000 shares [R]. (Form 144, 9 December 2026)
- I found no statement of a material weakness in the parts of the filings I could read.

## I. Industry, rivals and market size

**Who else sells radio-signal data**

| Firm | Facts | Source |
|---|---|---|
| Unseenlabs, France | 22 satellites in July 2026. Raised €85M in 2024. Won, with Airbus, the French program below | https://www.satellitetoday.com/manufacturing/2026/07/01/unseenlabs-orders-2-cubesats-from-gomspace/ [S] |
| Spire, US | Five radio-location awards in Q3 2026, two US and three foreign. Sales of $18.0M in Q3, all lines; 2027 first view of $96M to $106M | https://www.sec.gov/Archives/edgar/data/0001816017/000162828026072744/spir-20260930xexx991.htm [R, G] |
| Umbra, US | Holds an NRO radio study contract | Breaking Defense, above [S] |
| Kleos, Luxembourg | Failed in July 2023 | satellitetoday.com, 27 July 2023 (search summary) |
| StarRF, China | First three satellites flew in September 2026; 60 planned | https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/25/china-launches-its-first-commercial-radio-tracking-satellites-in-electronic-warfare-leap [S] |

HawkEye has the largest known commercial fleet for this job [I]. StarRF will not win Western buyers, but it can compete in Asia, the Middle East and Africa [I].

**Will governments build their own?** Yes, in part.
- France picked Airbus and Unseenlabs on 11 September 2026 to build CASSIOPÉE, which replaces its three-satellite CERES system by 2032. Value not given [S]. (https://indefencemag.com/airbus-and-unseenlabs-win-french-sigint-satellite-contract/)
- European ministries want less reliance on US suppliers. Germany plans €35B of military space spending by 2030. HawkEye answers with a Luxembourg unit and European partners [S]. (https://www.c4isrnet.com/global/europe/2026/09/23/europes-push-to-reduce-us-reliance-is-reshaping-the-defense-space-market/)
- The prospectus lists customers' own satellites as a risk.
- For now both happen together. Europe gave HawkEye over $70M of orders within weeks of the French award. A NATO space unit chose it through Luxembourg in November 2026; no value given (https://finviz.com/news/424255/hawkeye-360-announces-agreement-to-support-nato-space-operations).
- Japan's $100M deal shows a middle road: HawkEye runs clusters for one country [I]. This could turn a threat into a product.

**Market size in ten years**

| Study | Now | Later | Growth a year |
|---|---|---|---|
| Global Market Insights, all signals intelligence | $30.4B (2025) | $60.9B (2035) | 7% [I] |
| same, space part | $2.97B (2025) | $6.8B (2035) | 9% [I] |
| Renaissance, paid for by the company | $24B (2025) | $34B (2030) | 7% [I] |
| Spherical Insights, all | $18.4B | $33.4B (2035) | about 6% [I] |

(https://www.gminsights.com/industry-analysis/signals-intelligence-sigint-market ; prospectus ; https://www.sphericalinsights.com/reports/signals-intelligence-sigint-market) [S]. These are paid market studies with thin methods. Most of the space part is satellites that states own, not data for sale [I].

**Peers.** Chosen on business grounds before reading ratios for this file; `raw/peers_chosen.txt` explains which had been seen elsewhere. (stockanalysis.com, 26 December 2026; links in `industry_peers.csv`)

| | EV/sales | Growth 2026 | Growth 2027 | Gross margin | Operating margin |
|---|---|---|---|---|---|
| Planet Labs | 10.7 | 41% | 32% | 56% | -22% |
| BlackSky | 5.7 | 36% | 38% | 73% | -24% |
| Satellogic | 9.1 | 186% | 37% | 79% | -35% |
| Spire | 3.7 | 7% | 31% | 40% | -120% |
| Synspective | 34.1 | 154% | 158% | -15% | -154% |
| iQPS | 16.2 | 169% | 59% | 9% | -22% |
| Mercury Systems | 5.6 | 11% | 12% | 30% | 3% |
| CACI | 2.1 | 13% | 7% | 34% | 10% |
| HENSOLDT | 4.4 | 15% | 18% | 22% | 11% |
| *HawkEye, same source* | *8.8* | *92%* | *24%* | *72%* | *-15%* |

The project formula gives a middle peer ratio of 1.51, so it would multiply the formula by 1.15 [I]. Two warnings. The two Japanese radar firms pull it up. Some firms leave depreciation out of gross margin and some do not.

## J. For, against, and what the price needs

**Strongest case for**
- HawkEye leads a small field, and one rival has already failed.
- The NRO moved it from study money to a working contract, the first for any radio-data firm [G].
- Foreign sales more than doubled in the first half of 2026 and rose 76% in Q3.
- Orders since September equal 69% of twelve-month sales [I].
- Data sales carry high margins, and a satellite that is 75% cheaper would lift returns.
- It has nearly $500M, no debt and is near break-even in cash.

**Strongest case against**
- Without ISA, growth fell from 51% to 24% in two quarters. The US part shrank all year.
- Little is binding. Outside the $100M agreement, binding work is $32.8M.
- ISA brings contractor margins and two customers. Buying more such firms at 2 to 4 times sales with stock valued at 10 adds size, not a frontier.
- The paying market is small. The whole space part is put at $6.8B in 2035, mostly state-owned systems.
- Friendly states are beginning to fund their own systems and local firms.
- Satellites wear out in years, so depreciation is a real cost. After it, gross margin is 48%.
- The cash purchases of similar firms in section E were at 2 to 6 times sales, against 10 here.

**What the price needs.** For 10% a year over ten years, with 2% a year of new shares, enterprise value must reach about $6.3B in 2036 [I]. At 20 times earnings and a 20% net margin that takes about $1.6B of sales, or 8 times today and 23% a year. That is 23% of the 2035 space market above. The earlier page reached the same answer.

| Result in ten years [I] | Equity value needed | Sales needed at 5 times sales | Share of the $6.8B |
|---|---|---|---|
| 3 times the money | $9.0B | $1.8B | 26% |
| 5 times | $15.0B | $3.0B | 44% |
| 10 times | $30.1B | $6.0B | 88% |

(2% a year of new shares; cash ignored.) Sales could also come from ground, air and sea work, where the market is larger but margins are lower and rivals are stronger.

**Is it a frontier company?** In part. The product is new and useful. But the customers are a few dozen agencies, and the market grows 7% to 9% a year in the studies. A three-fold gain is possible. A ten-fold gain needs a market that no source I found describes.

**The five facts that would change the value most**

1. **The 2027 sales guide**, against consensus of $283M. Below $265M would confirm the slowdown. Above $300M would break the case against.
2. **How much of the $135M becomes binding.** Look at obligations at year end without the $100M agreement: $32.8M in September.
3. **NRO dollars.** Customer A at $8.3M a quarter, the size of the new contract, and funding after about November 2027.
4. **Block 3.** A launch in Q1 2027 and a cost truly 75% lower. This sets the yearly upkeep bill.
5. **Whether allies buy data or satellites.** More awards like CASSIOPÉE lower the ceiling. More deals like Japan's raise it. The use of the cash belongs here too: price paid and growth bought.

## K. Dates

| When | Event | What it could change |
|---|---|---|
| Late February to March 2027 [I] | Q4 results, 2027 guide, year-end binding orders. Date not announced | Most of the case |
| 19 March 2027 | US stopgap funding ends [R] | Timing of US orders |
| Q1 2027 | First Kestrel cluster [G] | Cost and delay |
| Q2 2027 | $5.0M a quarter begins under the $100M agreement [R] | Sales base |
| Mid-2027 | Second Kestrel cluster [G] | Capacity |
| Late 2027 | Block 4 trial [G] | New frequencies |
| About November 2027 [I] | 23-month NRO funding ends | Largest customer |
| Open | Justice and State Department reviews | Small in the usual case |

## L. Unit economics

All [I] unless marked. The company gives no dollar figures per satellite.

- **Cost per satellite.** Satellites in service rose from $151.4M in December 2025 to $173.3M in June 2026 [R], as two clusters of three entered service. That is about $3.7M each with launch, if nothing was retired from the books. (Q1, Q2 10-Q)
- **Block 3.** At 75% less, about $0.9M each. It is not clear if the claim covers launch, so $1M to $2M is safer.
- **Life.** Depreciated over 2 to 5 years [R] (S-1, search extract).
- **Upkeep.** About 33 satellites at $3.7M over four years is roughly $30M a year. That matches Q3 depreciation of $7.4M a quarter. With Block 3 at $1M to $2M it would be $8M to $17M a year.
- **Sales per satellite.** Own sales of $146M over twelve months, on about 30 satellites, is $4.9M a year each. That covers the $3.7M in under a year, before other costs. The heavy costs are people and research, not satellites.
- **Being built.** $50.0M at 30 September 2026, up from $29.9M in December [R]. (Q3 10-Q)

## Bottom line for the project

**The earlier pass still holds at $21.97, by a smaller margin.** The figures on the earlier page check out. Three things are better than it showed: the NRO contract moved to daily use, Customer A has risen for two quarters, and binding orders outside Japan grew six-fold in Q3. But the main reason stands. The price is 10 times sales for a business whose own growth has halved in two quarters. The needed $1.6B of sales would be about a quarter of the whole space market in 2035.

**My view: wait for the 2027 guide, likely in late February or March 2027.** That one report brings the guide, year-end binding orders and Customer A's trend. A model built now would rest on guesses for all three. The rough buying range in `screen/frontier/famous.md` is $13.50 to $19.50, and the stock closed at $11.67 as recently as 22 October. I did not build a new range here.
