# PL spot check, 24 December 2026

Model values read from `model.xlsx`. Filing values read straight from the raw XBRL file (`shared/data/raw/facts_PL.json`), not through the shared loader, or from the cited page. US$ millions unless stated.
10-K = accession 0001193125-26-119957 (year to 31 Jan 2026). 10-Q = accession 0001193125-26-493236 (quarter to 31 Oct 2026).

| # | Input | Model | Filing | Where | Match |
|---|---|---|---|---|---|
| 1 | Revenue, FY26 | 307.727 | 307.727 | 10-K, RevenueFromContractWithCustomerExcludingAssessedTax | Yes |
| 2 | Operating loss, FY26 | -95.073 | -95.073 | 10-K, OperatingIncomeLoss | Yes |
| 3 | Cash from operations, FY26 | 134.362 | 134.362 | 10-K, NetCashProvidedByUsedInOperatingActivities | Yes |
| 4 | Capex incl. software, FY26 | 81.497 | 76.714 + 4.783 = 81.497 | 10-K, PaymentsToAcquirePropertyPlantAndEquipment + PaymentsForSoftware | Yes |
| 5 | Revenue, Q3 FY27 | 107.070 | 107.070 | 10-Q, same tag as 1 | Yes |
| 6 | Net loss, Q3 FY27 | -16.827 | -16.827 | 10-Q, NetIncomeLoss | Yes |
| 7 | Convertible notes, carrying value, 31 Oct 2026 | 448.944 | 448.944 | 10-Q, ConvertibleNotesPayable | Yes |
| 8 | Customer advances, 31 Oct 2026 | 269.334 | 236.647 + 32.687 = 269.334 | 10-Q, ContractWithCustomerLiabilityCurrent + Noncurrent | Yes |
| 9 | Total assets / equity, 31 Oct 2026 | 1,377.015 / 560.871 | 1,377.015 / 560.871 | 10-Q, Assets / StockholdersEquity | Yes |
| 10 | Fixed assets incl. software, 31 Oct 2026 | 217.766 | 193.266 + 24.500 = 217.766 | 10-Q, PropertyPlantAndEquipmentNet + CapitalizedComputerSoftwareNet | Yes |
| 11 | Ukraine revenue, FY26 | 35.9 (memo; base for `ukr`) | 35.9 | [10-K R51](https://www.sec.gov/Archives/edgar/data/1836833/000119312526119957/R51.htm), EMEA footnote | Yes |
| 12 | Convertible: principal, price, maturity, capped call | 460.0; 11.95; 15 Oct 2030; 11.95 / 18.04 | 460.0; 11.95; 15 Oct 2030; 11.95 / 18.04 | [10-Q R20](https://www.sec.gov/Archives/edgar/data/1836833/000119312526493236/R20.htm) | Yes |
| 13 | At-the-market programme left | 1,377.6 | 1,500.0 less 122.4 sold = 1,377.6 | 10-Q R20 (arithmetic) | Yes |
| 14 | Q4 FY27 guidance: revenue; adjusted EBITDA; capex | 113-118; 1-6; 23-38 | 113-118; 1-6; 23-38 | [Q3 release](https://www.sec.gov/Archives/edgar/data/1836833/000119312526493171/pl-ex99_1.htm) | Yes |

**Convertible as debt.** It first appears at 31 October 2025 (446.201) and is debt in every period since: 446.884, 447.569, 448.255, 448.944. Earlier periods had no debt. The model asserts this against XBRL on every build, and `open_debt_cv` equals the 31 October 2026 balance. My own override is inactive because the shared mapping now has the tag, so it is counted once.

**Moves I made in the history (totals unchanged).** Capitalized software sits in fixed assets. Current restricted cash is taken out of other current assets because the cash line already has it. Stock sales, warrants and option money sit in "Common stock issued".

**Estimated, not reported.** The split between data licences and sovereign capacity. The rule and its sensitivity are on the Contracts tab.
