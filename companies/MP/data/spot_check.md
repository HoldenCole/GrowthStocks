# Spot check of key inputs, 24 December 2026

"Model" is the value used in model.py or the history tabs. "Source" was read again from the SEC's XBRL data file (accession 0001801368-26-000057) or from the filing page named.

| # | Input | Model | Source value | Where | Match |
|---|---|---|---|---|---|
| 1 | Revenue, Q3 2026, $m | 147.655 | 147.655 | XBRL, 10-Q; also the Q3 release | Yes |
| 2 | Net loss, Q3 2026, $m | (20.710) | (20.710) | XBRL, 10-Q | Yes |
| 3 | Cash plus short-term investments, 30 Sep 2026, $m | 1,338.4 (includes 0.5 restricted) | 260.336 + 1,077.575 = 1,337.911 | XBRL, 10-Q | Yes, with restricted cash |
| 4 | Plant, 30 Sep 2026, $m | 1,757.949 | 1,757.949 | XBRL, 10-Q | Yes |
| 5 | Long-term debt, 30 Sep 2026, $m | 936.253 | 936.253 | XBRL, 10-Q | Yes |
| 6 | Common shares, 30 Oct 2026 | 178,267,976 | 178,267,976 | XBRL, cover page | Yes |
| 7 | Capex, nine months 2026, $m | 420.250 | 420.250 | XBRL, 10-Q; also the Q3 release | Yes |
| 8 | NdPr sold, Q3 2026, t; NdPr revenue, $m | 1,020; 100.961 | 1,020; 100.961 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000056/mpmcq32026er.htm | Yes |
| 9 | Floor and its contract asset | $110 to 31 Dec 2035; 176.759 | $110 to 31 Dec 2035; 176.759 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/R10.htm | Yes |
| 10 | Shares from notes, preferred, warrant, stock units | 39,683,215; 13,320,013; 11,201,659; 2,152,845 | 39,683,215; 13,320,013; 11,201,659; 1,668,607 + 484,238 | https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/R25.htm | Yes |

## Lines in the history that are derived, not reported

- **Other operating items** = everything between gross profit less SG&A and reported operating income: start-up costs, advanced projects and other costs, less floor payments. It is negative in Q4 2025 to Q2 2026 because floor payments were larger than those costs.
- **Cost of revenue** includes depreciation and amortization, which the filing shows on its own line.
- **Interest income and other** = pretax income plus interest expense less operating income.
- **Securities and other investing** and **Debt and other financing** = reported investing and financing cash flow less the lines shown. Q3 2025 holds the share sale and the government preferred.
- **Other non-current assets and liabilities** = reported totals less the lines shown. The floor contract asset is moved to intangibles, except at 30 September 2025, where I did not find the balance and it stays in other non-current assets. That is why the line reads 310.0 then.
- **Equity** includes the government preferred, which the filing shows outside equity.
- **NdPr revenue for 2023 and 2024** = tonnes sold times the reported realized price. The rest of revenue sits in heavies, concentrate and other.

## Source conflicts found

- `facts.csv` cited filing page R25 of the 10-K for a $58.5M 48C tax credit. That page does not mention it. The full 10-K does (income tax note): $58.5M awarded, $27.8M recorded in 2024 and $3.4M in 2025, and $17.2M of all tax credits unused at the end of 2025. The model counts 35.
- StockAnalysis shows A$278.6M of EBITDA for Lynas. Press reports of its results give A$386.0M for the year to June 2026. The Comps tab uses the StockAnalysis figure, so the Lynas EBITDA multiple there may be too high.
