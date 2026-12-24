# LASR spot check of key inputs (24 December 2026)

XBRL rows were read from `shared/data/raw/facts_LASR.json`. Other rows were read on the cited SEC page. US$ millions unless stated.

| # | Input | Model | Filing | Source | Match |
|---|---|---|---|---|---|
| 1 | Revenue, FY25 | 261.330 | 261.330 | XBRL RevenueFromContractWithCustomerExcludingAssessedTax | Yes |
| 2 | Revenue, Q3 26 | 73.763 | 73.763 | Same tag, 1 July to 30 Sept 2026 | Yes |
| 3 | Gross profit, Q3 26 | 24.431 | 24.431 | XBRL GrossProfit | Yes |
| 4 | Operating loss, Q3 26 | -9.219 | -9.219 | XBRL OperatingIncomeLoss | Yes |
| 5 | Stock compensation, nine months 2026 | 31.764 | 31.764 | XBRL ShareBasedCompensation. Model value is the sum of three derived quarters | Yes |
| 6 | Operating cash flow, Q3 26 | -13.134 | 17.282 less 30.416 = -13.134 | XBRL, nine months less six months | Yes |
| 7 | Cash, restricted cash and securities, 30 Sept 2026 | 314.525 | 279.693 cash and restricted cash (XBRL) plus 34.8 securities (10-Q) = 314.5 | 10-Q lasr-20260930.htm | Yes. The memo's $314M leaves out 0.3 of restricted cash |
| 8 | Inventory, 30 Sept 2026 | 59.840 | 59.840 | XBRL InventoryNet | Yes |
| 9 | Equity, 30 Sept 2026 | 443.338 | 443.338 | XBRL StockholdersEquity | Yes |
| 10 | Contract liabilities, 30 Sept 2026 | 14.709 | 14.709 (of which 9.880 current) | XBRL ContractWithCustomerLiability | Yes |
| 11 | Common shares (millions) | 58.234 | 58.234103 at 4 Nov 2026 | 10-Q cover page | Yes |
| 12 | Capital expenditure, FY25 | 9.032 | 9.032 | XBRL PaymentsToAcquirePropertyPlantAndEquipment | Yes |
| 13 | Q4 26 revenue guidance | 84 to 90 | 84 to 90 | Q3 26 release, exhibit991-q32026.htm | Yes |

## History adjustments

- **Contract assets** are moved out of prepaids and shown with receivables, using the company's own tag.
- **Contract liabilities** are the full tagged total. The current part was counted twice by the raw script. The rest is moved out of other non-current liabilities.
- **D&A** is depreciation plus amortization. The company tags them separately.
- **Other operating items** are restructuring charges.
- **Interest income and other** is one line because the company does not split it in every period.
- The three statements balance in all periods shown. No unexplained plug is left.

## Not checked against a primary source

Pentagon budget lines (aggregator and press), JLWS award terms (press), call comments (third-party transcripts) and consensus (FMP).

## Added in the revision round

- **Diluted shares, 62.0M at the 23 December price.** 58.234M on the filing cover, plus options and 5.18M unvested awards. The awards are reduced by the treasury stock method for the $61.4M of cost still to be charged (10-Q). The split of performance units by grant comes from the proxy and was not confirmed line by line.
- **E-HEL, 26 systems over five years.** Secondary source only (Defence Blog, citing Laser Wars), read as a search extract because the page refuses robots. Other reports say "dozens".
