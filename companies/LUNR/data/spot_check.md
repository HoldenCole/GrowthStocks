# LUNR spot check, 24 December 2026

Inputs that matter, read again after the model was built. US$ millions unless stated. "10-Q copy" is the full Q3 2026 10-Q in structured form from the FMP data service; "company facts" is the SEC XBRL file (accession 0001628280-26-073512).

| # | Input | In the model | In the filing | Match | Source |
|---|---|---|---|---|---|
| 1 | Revenue, Q3 2026 / nine months | 269.348 / 662.246 | 269,348 / 662,246 (thousands) | yes | Company facts |
| 2 | Lanteris revenue, Q3 / nine months | 215.118 / 523.407 | Product revenue 215,118 / 523,407 | yes | 10-Q copy, statement of operations |
| 3 | Cost of revenue before D&A, Q3 | 200.046 | 200,046 | yes | 10-Q copy |
| 4 | G&A, Q3 / R&D, Q3 | 82.913 / 7.458 | 82,913 / 7,458 | yes | 10-Q copy |
| 5 | Cash / cash with restricted | 463.810 / 476.981 | 463,810 / 476,981 | yes | Company facts |
| 6 | Convertible notes: carrying value, face, conversion price | 336.860; 345.0; 13.1125 | 336,860; 345,000; $13.1125 | yes | Company facts; 10-Q copy, debt note |
| 7 | Operating cash flow / capex, nine months | -45.706 / 66.641 | -45,706 / 66,641 | yes | Company facts |
| 8 | Class C shares; warrants at $2.57 | 55.037064m; 4.15078m | 55,037,064; 4,150,780 | yes | 10-Q copy |
| 9 | Contract liabilities, current / plant | 293.506 / 326.732 | 293,506 / 326,732 | yes | Company facts |
| 10 | Firm obligations and share due in 2027 | 1,004.3; 45% to 50% | "$1.0 billion"; "45-50% in 2027" | yes, to rounding | 10-Q copy, revenue note |
| 11 | Amortization, rest of 2026 / each year 2027 to 2030 | 6.14 / 19.562 | 6,140 / 19,562 | yes | 10-Q copy, intangibles note |
| 12 | ING borrowings | 44.332 | 44,332 | yes | 10-Q copy, debt note |

## Added in the revision round (24 December)

| Input | In the model | In the source | Source |
|---|---|---|---|
| G&A, stock comp and deal costs, Q2 2026 | 60.346; 10.491; 7.919 | $60,346; $10,491; $7,919 thousand | [Q2 release](https://www.sec.gov/Archives/edgar/data/1844452/000162828026056476/lunr-20260630xexx991.htm) |
| Same, Q1 2026 | 50.7; 8.8; 20.0 | $50,671; $8,842; $19,978 thousand | [Q1 release](https://www.sec.gov/Archives/edgar/data/1844452/000162828026034807/lunr-20260331xexx991.htm); [Q1 call](https://www.fool.com/earnings/call-transcripts/2026/06/02/lunr-q1-2026-earnings-transcript/) |
| Lanteris stock grant | 6.3 a quarter in 2026 | 1,518,163 shares at $19.76, one-year vesting; $6.3 million a quarter | [10-Q stock comp note](https://www.sec.gov/Archives/edgar/data/1844452/000162828026073512/R22.htm); Q1 call |
| Relay minutes at NASA's minimum | 0.5 million a year | "roughly the bottom end at about 0.5 million minutes" | [Q2 call](https://www.fool.com/earnings/call-transcripts/2026/08/20/intuitive-machines-lunr-q2-2026-earnings-call-transcript/) |
| Relay price per minute | 155 | Not disclosed. Worked out outside the workbook, before tax: base minutes to FY35, less running cost, repay the spending to end 2028 at 11%. The same sum gives about 215 at a flat 0.5 million minutes and 110 at 1 million | My arithmetic |
| Tax agreement | 100.4 on a sale | $170.4M savings, $148.2M payments over 20 years, $100.4M on early termination, at a $10.00 share price | [February 2024 prospectus](https://www.sec.gov/Archives/edgar/data/1844452/000121390024010145/f424b30224_intuitive.htm); [agreement, 4.1(b)](https://www.sec.gov/Archives/edgar/data/1844452/000121390023011809/ea173674ex10-1_intuitive.htm) |
| Three-satellite contract | 586.8 left | "Signed $600+ million contract"; $45.0 million authority to proceed; "estimated total program value" | Q2 release |
| Revenue level | Base steps down, bull does not | "we are probably getting to a new level of revenue going forward versus seeing a decline over time" | [Q3 call](https://singjupost.com/?p=65204) |
| Lunar market, present value to 2050 | 209 / 282 billion | Core lunar activity $209 to $282 billion at 7% real; $46 billion a year by 2050 (conservative case) | [Deloitte, August 2026](https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/services/consulting/2026/deloitte-lunar-economy-report.pdf) |
| Lunar market in 2036 | about 16 and 22 billion | Not published. I assume even growth to 46 in 2050 that adds up to 209 at 7% (growth 7.7% a year), then scale by 282/209 | My arithmetic |
| Lunar communication revenue, 2036 to 2040 | 1.5 to 1.9 billion in total | Same | [PwC, January 2026, page 18](https://images.content.pwc.com/Web/PwCGlobal/%7Bfe86e29b-7590-4a9e-acf9-d7fdb3c55ba6%7D_FR_FY26_Lunar_Market_Assessment_Edition2_Download.pdf) |

## Facts taken from the third-party digest of the 10-Q

34 facts in the dossier rest on this digest. I tested the ones that drive the model.

| Digest figure | Test | Result |
|---|---|---|
| Lanteris revenue by market in Q3: 92.9, 67.6, 54.5 | Sum 215.0 against 215.118 in the filing | Ties |
| Same, nine months: 220.6, 172.9, 130.0 | Sum 523.5 against 523.407 | Ties |
| Lanteris cost by market: 74.6, 53.8, 24.2 | Sum 152.6 against product cost of 152.588 | Ties |
| IM-3 94% complete, IM-4 53% complete to August 2028 | Filing text | Ties |
| Backlog less 586.8, 226.8 and 48.9 = 1,004.3 | Filing says 1.0 billion and explains that cost-type and constrained amounts are left out. The Q2 release confirms an order above 600 with 45.0 authorised | Total ties. The three separate amounts are not in the text I could read |
| Values of missions IM-3 to IM-6 | Not in the text I could read | Not verified |
| ING facility up to 250 to 1 December 2026 | 10-K 2025 wording, found through search | Ties. No renewal found in 8-K filings to 24 December |

## History ties and balancing lines

- All three statements balance for 2023 to 2025 and for nine quarters to 30 September 2026.
- **Cost of revenue.** The company uses its own tag, so I entered it from the releases. For Q3 2024 and 2023 it is total operating expenses less G&A and D&A. The 2023 figure may include a small impairment.
- **Other operating items** hold D&A, which the company reports on its own line, and a 5.0 impairment in 2024.
- **Q4 2025 G&A** is 5.3 lower than annual less nine months. The annual figure includes R&D that the nine-month reports show separately.
- **Interest income and other, net** is a balancing line. It holds changes in the value of warrants and earn-outs, including the 30.0 gain in Q3 2026.
- **Payables** use tags by type of counterparty. I took totals from the data service and matched December 2025, March 2026 and September 2026 to filings.
- **Restricted cash** is included in cash. I moved it out of other current assets.

## Things to know about the engine for this company

- The year-5 and year-10 prices do not add the convertible shares above $20.98. Bull only, and under 1% at year 5 but about 4% at year 10.
- In the bear case, shares are issued at no less than 8% of today's price, although the bear value is lower. Below that the share count has no stable answer.
- Sensitivity figures in the memo table were run separately on 24 December and do not refresh with the model.
