# DUG spot check, 26 December 2026

Key inputs, read back from the finished workbook and compared with the source text in US dollars before translation. The model holds A$ at A$1 = US$0.6519, so model figure = source figure / 0.6519. "AR" is the [annual report of 27 August 2026](https://dug.com/wp-content/uploads/2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf). "Update" is the [trading update of 16 November 2026](https://dug.com/wp-content/uploads/2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf).

| Input | Source, US$M | Model, A$M | Model back in US$M | Where | Match |
|---|---|---|---|---|---|
| FY26 sales | 86.387 | 132.516 | 86.387 | AR, income statement | Yes |
| FY25 sales | 62.577 | 95.992 | 62.577 | AR, income statement | Yes |
| Cash, 30 June 2026 | 10.501 | 16.108 | 10.501 | AR, note 10 | Yes |
| Computer leases and loans, plus machines received and not paid for | 36.365 | 55.783 | 36.365 | AR, notes 19 (10.969 + 12.521) and 17 (12.875) | Yes |
| Property and network leases | 19.212 | 29.471 | 19.212 | AR, note 19 | Yes |
| Wear and amortization, FY26 | 13.710 | 21.031 | 13.710 | AR, income statement | Yes |

Inputs that the model holds in US$ or in plain numbers:

| Input | Source | Model | Where | Match |
|---|---|---|---|---|
| Imaging orders in hand, 30 June 2026 | US$33.6M | 33.6 | Update | Yes |
| Contracted, software and computing | US$67.6M | 67.8 | Update. My spread over years, tab Contracts. The gap is rounding of yearly rates | Yes, within 0.3% |
| Total contracted, 12 November 2026 | US$103.4M | 103.6 | Update, tab Contracts | Yes, within 0.2% |
| Cegal's share of the PETRONAS contract | 13.2 of 43.3 in all; 4.3 of 14.2 a year | 30.3% | [Award, 16 September 2025](https://dug.com/wp-content/uploads/2025/09/250916_DUG_First_year_purchase_order_received_with_material_upgrade_to_contract_value_ASX.pdf) | Yes |
| Shares on issue | 135,706,722 | 135.706722M | [Notice, 12 October 2026](https://dug.com/wp-content/uploads/2026/10/261012_DUG_Appendix_3H_ASX.pdf) | Yes |
| Exchange rate | 0.6519 | 0.6519 | [RBA](https://www.rba.gov.au/statistics/tables/csv/f11.1-data.csv), 24 December 2026 | Yes |
| Interest rate on computer finance | 9.65% | 9.65% in FY27 | AR, note 19 | Yes |

History: seven full years and eight half years tie to the filings (tab HistTies). Three choices are mine. The unpaid machines move from payables to debt. Other income, with the research credit, stays in past operating profit but not in the forecast. Staff and other costs are split between cost of sales, research and overhead by my own shares, because DUG reports by type of cost.

Second calculation: `independent_check.py` works the three cases out again from the input cells alone. The largest gap to the workbook is under one cent.
