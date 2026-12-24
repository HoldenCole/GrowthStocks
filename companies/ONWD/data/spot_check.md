# ONWD spot check, 2026-12-24

Twenty-three key inputs, read back from the finished workbook and compared with the source document. EUR millions unless stated. All match, allowing for rounding. HY 2026 is the half-year report filed with the AFM (id A2510-03935). It is neither audited nor reviewed.

| Input | In the model | In the source | Source |
|---|---|---|---|
| Share price, 24 Dec 2026 (EUR) | 2.00 | 2.00 | shared/data/raw/px_ONWD.json |
| Ordinary shares (m) | 69.52878 | 69,528,780 | https://www.afm.nl/en/sector/registers/meldingenregisters/geplaatst-kapitaal/details?id=192037 |
| Options at end 2025 (m) and average strike | 3.558637 at 5.20 | 3,558,637 at 5.20 | Annual report 2025, note 12, AFM id A2510-03653 |
| Options granted in 2026 (m) and strikes | 1.3025 at 4.37; 0.883293 at 2.55 | 1,302,500 at 4.37; 883,293 at 2.55 | HY 2026, share plan note and events after the period |
| Product sales, first half 2026 | 3.419 | 3,419 thousand | HY 2026, income statement |
| Cost of goods, first half 2026 | 1.268 | 1,268 thousand | same |
| Operating loss, first half 2026 | -23.335 | (23,335) thousand | same |
| Net loss, first half 2026 | -24.662 | (24,662) thousand | same |
| Cash used in operations, first half 2026 | -25.737 | (25,737) thousand | HY 2026, cash flow statement |
| Cash and term deposits, 30 Jun 2026 | 81.505 | 28,730 + 52,775 = 81,505 thousand | HY 2026, balance sheet |
| Old loan, 30 Jun 2026 | 13.511 | 13,511 thousand | same |
| New loan | 10.0 at 10% added monthly, 10.0 at 9.75% paid in cash | "€10 million at 10% per annum PIK interest capitalizing monthly and €10 million at 9.75% per annum cash interest" | HY 2026, events after the period |
| Cash, 30 Sep 2026 | 73.4 | 73.4 | Q3 2026 release, AFM id C2611-00104 |
| ARC-EX units | 117 in 2025, 159 in first half 2026 | 117; 70 + 89 = 159 | FY 2025 and H1 2026 releases |
| Medicare proposal, 13 months (USD) | 542.70 | 542.70 | https://www.cms.gov/files/document/b2-2026-public-meeting-agenda-november-2-3-2026.pdf, pages 10 to 15 |
| FSYX final price, 13 months (USD), basis for the "workable price" of EUR 13,300 | 14,202 | 14,202.09 | https://www.cms.gov/files/document/2026-hcpcs-application-summary-biannual-1-2026-non-drug-non-biological-items-services.pdf |
| Medicare payment for the implant step, 2026 (USD) | 31,526 | 31,526.06, APC 5465, code 63685 | CMS 2026 final rule, Addendum A of 11 Dec 2025, https://www.cms.gov/files/zip/2026-nfrm-opps-addenda.zip |
| Part of it for the device (USD) | 25,551.87 | $25,551.87, 81.05% | same file, Addendum P |
| Extra payment for Barostim, 2021 to 2023 (USD) | up to 35,000 | "included up to $35,000" | CVRx 10-K for 2023 |
| Endotronix price (USD m) | 798.8 | $798.8 million, net of cash | Edwards 10-K for 2024 |
| CardioMEMS, paid for 81% (USD m) | 344 | "$344 million to shareholders" | St. Jude 10-Q, June 2014 |
| Spinal Modulation, paid for 81% (USD m) | 173, plus 155 for later | 173 paid, 155 accrued | St. Jude 10-K for 2015 |
| ImThera, paid for 86% (USD m) | 78.3; 216.7 in all | $78.3 million; $216,656 thousand | LivaNova 10-K for 2018 |

## Second calculation

`independent_check.py` works out the value in plain Python from `inputs.py`, without the workbook. It gives the same value in all three cases to within EUR 0.0005. The workbook tests this on its Checks tab.

## Not in any source I found

The loan's conversion price (I use EUR 3.90) and any lender warrants. The final Medicare decision. Units by payer.
