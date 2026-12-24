# CRSP spot check, 2026-12-24

Fourteen key inputs, read back from the finished workbook and compared with the filing. US$ millions unless stated. All match, allowing for rounding.

| Input | In the model | In the source | Source |
|---|---|---|---|
| Shares outstanding, 30 Oct 2026 (m) | 97.000813 | 97.000813 | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R1.htm |
| Options (m) and average strike | 6.647199 at 56.07 | 6.647199 at 56.07 | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R20.htm |
| Convertible principal and conversion price | 600.0 at 76.56 | 600.0 at about 76.56 | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R18.htm |
| Convertible carrying value, 30 Sep 2026 | 586.934 | 586.934 | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R18.htm and XBRL tag LongTermDebt |
| Cash and securities, 30 Sep 2026 | 2276.6 | 2,276.6 (192.0 + 2,080.5 + 4.0) | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443644/crsp-ex99_1.htm |
| Operating loss, 3Q26 | -130.045 | -130.045 | XBRL, 10-Q 0001193125-26-443665, OperatingIncomeLoss |
| Total equity, 30 Sep 2026 | 1648.068 | 1,648.068 | XBRL, 10-Q 0001193125-26-443665, StockholdersEquity |
| Net property and equipment, 30 Sep 2026 | 104.295 | 104.295 | XBRL, 10-Q 0001193125-26-443665, PropertyPlantAndEquipmentNet |
| Stock compensation, 3Q26 | 17.961 | 17.961 (8.118 R&D, 9.843 G&A) | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R20.htm |
| Casgevy sales, 3Q26 | 99.2 | 99.2 | https://www.sec.gov/Archives/edgar/data/875320/000087532026000287/ex-991_q32026.htm |
| CRSP share of Casgevy loss, 3Q26 | 41.3 | 41.284 | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443644/crsp-ex99_1.htm |
| Unbooked cost of unvested units | 74.0 | 74.0 (over 2.4 years) | https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R20.htm |
| Swiss tax losses, end 2025 | 2017.4 | 2,017.4 | FY2025 10-K, page F-29 |
| Deferred costs owed to Vertex | 221.8 | 221.8 | FY2025 10-K, https://www.sec.gov/Archives/edgar/data/1674416/000119312526165183/2025_ars_for_2026_proxy.pdf (read from the decoded PDF text, not re-fetched) |

## Convertible notes and the history mapping

XBRL reports the notes under `LongTermDebt`. The shared mapping once missed that tag. After the fix, Hist_Q shows debt of 585.5, 586.2 and 586.9 for the first three quarters of 2026. The opening balance ties and no debt warning prints. `model.py` uses no override of its own, so the notes are counted once.

## Independent recalculation

I recomputed the whole rNPV in a separate Python script that reads only the inputs: Casgevy, all seven programmes, the decision to start Phase 3, company costs, tax with ten-year losses, working capital, the choice to close the company, and the value after 2050. The three values per share and all 21 go-or-stop figures matched. I took capital spending and the fourth quarter of 2026 working capital from the workbook. This was repeated after each round of changes. The same script raised each drug's odds, price and patients, and Casgevy's sales, step by step. No step lowered the value. It checks the arithmetic, not the assumptions.

## Plugs in the history

- **Other operating items** = revenue less R&D, G&A and operating income. It holds the Casgevy loss share plus acquired research (96.3 for Sirius in 2Q25, 11.7 in 3Q26).
- **Interest income and other** = pretax income less operating income plus interest expense. It includes gains and losses on an equity stake, which is why 1Q26 shows only 8.7.
- **Other non-current liabilities** is mainly the 174.2 non-current lease liability.
