# TWST spot check, 24 December 2026

Each figure was read again from the filing, its XBRL data or the cited page. Row 8's final net figure and row 12 are cross-checked, not read from a filing page: 424.83M of FY26 share issues in XBRL equals 327.7M plus 97.1M, and AI revenue is not in any filing.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | FY26 revenue ($K) | 459,433 | 459,433 | Yes | 10-K R48; XBRL RevenueFromContractWithCustomerIncludingAssessedTax |
| 2 | DNA synthesis / NGS revenue FY26 ($K) | 221,892 / 237,541 | 221,892 / 237,541 | Yes | 10-K R48 |
| 3 | Diagnostics / therapeutics revenue FY26 ($K) | 164,311 / 162,297 | 164,311 / 162,297 | Yes. The call transcript says 154.3M for diagnostics; the 10-K is used | 10-K R49 |
| 4 | Cash costs: cost of revenue / R&D / SG&A ($K) | 194,168 / 63,060 / 238,117 | 194,168 / 63,060 / 238,117 | Yes | 10-K R90 |
| 5 | Stock compensation / D&A FY26 ($K) | 69,856 / 26,482 | 69,856 / 26,482 | Yes | 10-K R90, Q4 release |
| 6 | Shares outstanding, 11 Nov 2026 | 68,178,692 | 68,178,692 | Yes | XBRL dei:EntityCommonStockSharesOutstanding |
| 7 | Cash, restricted cash and short-term investments ($K) | 585,523 | 537,608 + 47,915 = 585,523 | Yes. The 581.9M headline leaves out 3.6M of restricted cash | XBRL, 10-K |
| 8 | August offering | 3,593,750 shares at 96.00; 345.0M gross; 327.7M net | 3,125,000 + 468,750 option at 96.00; about 327.1M net estimated with full option | Yes. The final 10-K net figure is 0.6M above the prospectus estimate | 424B5 |
| 9 | Options / unvested stock units / performance units (K) | 552 at 38.80 / 2,363 / 2,366 | 552 at 38.80 / 2,363 / 2,366 | Yes. The model takes 366 off stock units for shares issued by 11 Nov | 10-K R85, R84 |
| 10 | Federal losses ($M) | 1,139.2 reported, 1,050 used | 1,139.2 | Yes; the cut is my judgment | 10-K R73 |
| 11 | FY27 guidance | 550-560 revenue, 100 AI, 52.5-53% gross margin, about 75 capex | Same | Yes | Q4 FY26 release |
| 12 | AI revenue FY25 / FY26 ($M) | 21.5 / 59.1 | 21.5 / 59.1 | Yes, but only in a secondary transcript | Q4 FY26 call |
| 13 | GenScript life science H1 2026 ($K) | 318,979 revenue, 184,514 adjusted gross profit | 318,979 / 184,514 | Yes | HKEX interim results, page 4 |

| 14 | Unvested awards: cost not yet charged | 33.98 and 12.09 a unit (80.3 / 2.363 and 28.6 / 2.366) | 80.3M and 28.6M | Yes | 10-K R82 |
| 15 | DexCom revenue 2015 / 2025 ($M) | 402.0 / 4,662.0 | 402.0 / 4,662.0; operating income 911.8 in 2025 | Yes | XBRL company facts, CIK 1093557 |
| 16 | WuXi AppTec 2025 revenue (frontier case) | US$6,777M | RMB 45.46B at 0.2139 / 1.4347 | Yes | Company release on BioSpace; Bank of Canada rates, 22 Dec 2026 |
| 17 | Management quotes on AI | "guaranteed, is $100 million"; "triple-digit percentage growth in orders and revenue"; "majority of revenue from some of the larger accounts" | Same words | Yes, but read through a summarising tool, twice | Q4 FY26 call and Evercore transcripts (secondary) |

## Correction to the dossier

The dossier says management talks of doubling revenue by FY2031. In the transcripts I read, that phrase came from analysts. The chief executive did not confirm it, and later called the five-year view "kind of the floor for us". The model does not use it.

## History check and plugs

- Income statement, balance sheet and cash flow tie to the filings for FY23 to FY26 and for the last nine quarter ends (Checks tab).
- `other_opex` holds the 44.9M impairment in FY24 and 7.2M of lawsuit cost in the second quarter of FY26.
- `int_inc` holds the 48.8M Atlas gain in the third quarter of FY25.
- Share sales sit under an XBRL tag the shared loader does not read. I moved 424.8M (plus 17.6M of option exercises for the year) from "other financing" to "common stock issued". The September quarter line leaves its option proceeds in "other financing".
- Customer advances use a different tag in most quarters. I moved them out of "other current liabilities". Totals do not change.
- The 15.0M owed to XOMA is shown as debt. It has no fixed repayment.
- Fourth-quarter flows are the full year less nine months. Weighted shares for the fourth quarter of FY25 are derived the same way.
