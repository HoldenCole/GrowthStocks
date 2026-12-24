# ILMN spot check: 11 key inputs against filings

US$ millions. Filing values are XBRL facts from data.sec.gov for CIK 1110803 (`shared/data/raw/facts_ILMN.json`). Model values are read from the built workbook.

| Input | Model | Filing | Match | XBRL tag | Filing number |
|---|---|---|---|---|---|
| Revenue, Q3 2026 | 1,129 | 1,129 | yes | RevenueFromContractWithCustomerExcludingAssessedTax | 0001110803-26-000207 |
| Cost of revenue, Q3 2026 | 299 | 299 | yes | CostOfRevenue | 0001110803-26-000207 |
| Operating income, Q3 2026 | 305 | 305 | yes | OperatingIncomeLoss | 0001110803-26-000207 |
| Revenue, FY2025 | 4,343 | 4,343 | yes | RevenueFromContractWithCustomerExcludingAssessedTax | 0001110803-26-000024 |
| Operating cash flow, FY2025 | 1,079 | 1,079 | yes | NetCashProvidedByUsedInOperatingActivities | 0001110803-26-000024 |
| Cash (without 48 of short-term investments), 27 Sep 2026 | 1,289 | 1,289 | yes | CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents | 0001110803-26-000207 |
| Notes payable, 27 Sep 2026 | 1,789 | 1,789 | yes | LongTermNotesPayable | 0001110803-26-000207 |
| Inventory, 27 Sep 2026 | 667 | 667 | yes | InventoryNet | 0001110803-26-000207 |
| Other current assets, 27 Sep 2026 | 293 | 293 | yes | PrepaidExpenseAndOtherAssetsCurrent | 0001110803-26-000207 |
| Plant and equipment, 27 Sep 2026 | 731 | 731 | yes | PropertyPlantAndEquipmentNet | 0001110803-26-000207 |
| Stock compensation, FY2025 | 275 | 275 | yes | ShareBasedCompensation | 0001110803-26-000024 |

Also checked: common shares on the 10-Q cover, model 151.2m, filing 151.2m at 2026-10-23 (0001110803-26-000207).

Debt: opening notes in the model are 499 + 297 + 497 + 496 = 1,789, equal to the carrying value above. Only the total is reported by the company; the split of the 11 discount is my estimate.
