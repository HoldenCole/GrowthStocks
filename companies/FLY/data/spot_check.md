# FLY spot check, 24 December 2026

Inputs that matter, read again after the model was built. US$ millions unless stated. "Company facts" is the SEC XBRL file for the Q3 2026 10-Q (accession 0001860160-26-000031), downloaded again today. R pages are the same filing as shown on sec.gov.

| # | Input | In the model | In the filing | Match | Source |
|---|---|---|---|---|---|
| 1 | Revenue, Q3 / nine months 2026 | 110.682 / 309.244 | 110,682 / 309,244 (thousands) | yes | Company facts |
| 2 | Launch and spacecraft revenue, Q3 2026 | 4.724 / 105.958 | 4,724 / 105,958 | yes | [R12](https://www.sec.gov/Archives/edgar/data/1860160/000186016026000031/R12.htm) |
| 3 | R&D / overhead, Q3 2026 | 75.99 / 50.88 | 75,991 / 50,884 | yes | Company facts |
| 4 | Cash and deposits, 30 Sep 2026 | 534.732 | 409,285 + 125,447 | yes | Company facts |
| 5 | Debt, carrying value | 25.1 | 25,104 (face 25,304) | yes | Company facts |
| 6 | Customer advances | 217.176 | 171,172 + 46,004 | yes | Company facts |
| 7 | Operating cash flow / capex, nine months | -213.8 / 56.6 | -213,810 / 56,648 | yes | Company facts |
| 8 | Shares, 4 Nov 2026 | 171.755841m | 171,755,841 | yes | Company facts, cover page |
| 9 | Options and price; stock units | 7.597m at 1.47; 5.164m | 7,597 at $1.47; 5,164 | yes | [R22](https://www.sec.gov/Archives/edgar/data/1860160/000186016026000031/R22.htm) |
| 10 | Firm contracts and timing | 549.3; 205, 124, 220 | 549.3; 37.4%, 22.6%, 40.0% | yes | R12 |
| 11 | Amortization: rest of 2026, then years 2 to 4 | 6.745; 23.3, 17.1, 16.3 | 6,745; 23,304, 17,109, 16,315 | yes | Company facts |
| 12 | Revenue with SciTec, Q3 / nine months 2025 | 89.5 / 248.8 | 89,478 / 248,792 | yes | [R11](https://www.sec.gov/Archives/edgar/data/1860160/000186016026000031/R11.htm) |
| 13 | AST: cash, shares, services, engines | 400; 12.0m counted; 250; 250 | 400.0; 10 to 14 million; 250.0; 250.0 | yes; 10.0m issued plus 2.0m, the middle of the 0 to 4.0m top-up | [AST 10-Q R27](https://www.sec.gov/Archives/edgar/data/1780312/000119312526453759/R27.htm) |

## History corrections made in model.py

| What | Why | Size |
|---|---|---|
| Customer advances moved out of other liabilities, all dates | The standard tag list looks for another XBRL tag | 124 to 217 |
| Balance sheets for December 2023 and March 2025 | Not in SEC data because the company was private. Taken from the FMP service. Equity (-504.5 and -838.7 before preferred stock) matches SEC data. Fixed assets on these two dates include leased assets. The split of preferred stock from other liabilities is mine | Total assets 321.2 and 439.2 |
| June 2026 share issue moved out of other financing | Standard list missed the tag | 184.1 |
| Space-ng purchase, June 2026 | Same | 3.7 |
| Q4 2025 interest expense is negative | Full-year tag (15.9) differs from the quarterly tag (17.1 for nine months). Pretax income ties | -1.2 |
| Q4 2024 revenue split | Not published. Left blank | 9.0 total |
| SciTec revenue, Q1 to Q3 2026 | Not disclosed. My estimate: 52, 58, 66 | See Quality tab |

Statements balance in all three years and all eight quarters.

Checked again in a second pass on 24 December 2026: rows 1, 3, 4, 6, 7 and 10 against the same SEC file, all equal. Also stock pay for nine months (44.831) and fixed assets (197.397). The SEC filing lists of Firefly and AST show no filing after 18 November that mentions the $400M; the latest entries are a Form 4 (Firefly, 27 November) and an 8-K on directors or officers (AST, 18 December).

## Third pass, after the skeptic review, 24 December 2026

| What | Read at source | Result |
|---|---|---|
| AST share count | [424B5, 17 November](https://www.sec.gov/Archives/edgar/data/1780312/000149315226052716/form424b5.htm) and [10-Q R27](https://www.sec.gov/Archives/edgar/data/1780312/000119312526453759/R27.htm) | 10,000,000 issued; total "estimated" at 10 to 14 million, set by a forward average price. No formula, cap or date given |
| AST payment timing | [AST Q3 call, secondary](https://www.webull.com/news/15896365051724800) | Upfront cash and stock "within days", some shares held back to true up; services over three years, about evenly; engines a little upfront, then on delivery |
| Two chief executive remarks | [Firefly Q3 call, secondary](https://www.fool.com/earnings/call-transcripts/2026/11/11/firefly-aerospace-fly-q3-2026-earnings-call-transcript/) | Both quotes confirmed: medium-lift pricing, and ground-radar upside of $400M to $500M |
| Fourth-quarter amortization | Row 11 above | The model held 26.98, an annual rate, in a one-quarter column. Now 6.745. No effect on cash or value |
