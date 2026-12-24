# VOYG spot check, 24 December 2026

Inputs that matter, read again after the model was built. US$ millions unless stated. "Company facts" is the SEC XBRL file for the Q3 2026 10-Q (accession 0001628280-26-069548). R pages are the same filing as shown on sec.gov, opened again today.

| # | Input | In the model | In the filing | Match | Source |
|---|---|---|---|---|---|
| 1 | Revenue, Q3 / nine months 2026 | 88.715 / 176.707 | 88,715 / 176,707 (thousands) | yes | Company facts |
| 2 | Gross profit, Q3 / nine months | 10.231 / 13.142 | 10,231 / 13,142 | yes | Company facts |
| 3 | R&D / SG&A as reported, Q3 | 16.347 / 47.846 (before I move amortization) | 16,347 / 47,846 | yes | Company facts |
| 4 | Operating loss, Q3 / nine months | -61.903 / -157.958 | -61,903 / -157,958 | yes | Company facts |
| 5 | Cash, 30 Sep 2026 | 553.613 | 553,613 | yes | Company facts |
| 6 | Convertible notes, carrying value and face | 841.070; 460.0 + 402.5 | 841,070; $460.0 million and $402.5 million | yes | Company facts; [R16](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R16.htm) |
| 7 | Conversion prices and capped-call caps | 30.98 and 59.58; 40.82 and 78.50 | same | yes | R16 |
| 8 | Prepaid forward: shares paid for, delivered, still due | 5.503m, 0.845m, 4.658364m | 5,503,464; 845,100; difference 4,658,364 | yes | R16 |
| 9 | Options, vested and not vested; units | 2.860434m at 13.33; 1.178449m at 27.13; 0.596394m | 2,860,434 at $13.33; 1,178,449 at $27.13; 596,394 | yes | [R18](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R18.htm) |
| 10 | Station venture: cash, plant, payables, partner advances; ownership | 45.335; 159.377; 28.884 + 5.261; 9.018; 61.1% | 45,335; 159,377; 28,884 + 5,261; 9,018; 61.1% | yes | [R23](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R23.htm) |
| 11 | Astrobotic: sales since purchase, intangibles, loss provision, earn-out left | 31.204; 42.8 over 9 years + 78.6 over 10; 53.9; 59.3 | 31,204; 42,800 (9 years) and 78,600 (10 years); $53.9 million; $59.3 million | yes | [R11](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R11.htm) |
| 12 | Customer advances | 113.975 | 74,233 + 39,742 | yes | Company facts |
| 13 | Operating cash flow / capex, nine months | -113.731 / 114.839 | -113,731 / 114,839 | yes | Company facts |
| 14 | Firm contracts | 608.0 | 608,000 | yes | Company facts |
| 15 | Firm contracts by year: rest of 2026, 2027, later | 93.8; 335.3; 178.9 | same | yes. No split between Astrobotic and the rest | [R19](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R19.htm) |
| 16 | Earn-out at purchase; settled in Q3; most still payable | 116.2; 69.5 (38.2 cash, 31.3 stock); 59.3 | same | yes. The 46.7 left at fair value is my subtraction | [R11](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R11.htm) |
| 17 | Earn-outs in current payables | 24.507, of which ExoTerra 7.395 | 24,507; 7,395 in June | yes. The split is my inference | [R15](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R15.htm) |
| 18 | Other long-term liabilities, June and September | 3.633; 66.144 | 3,633; 66,144 | yes. 29.6 of earn-out and 32.9 of contract losses is my split | [R2](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R2.htm) |
| 19 | Outside money into the station venture: 2025, Q1, Q2, Q3 2026 | 81.72; 7.039; 12.028; 2.011 | same (quarters by subtraction) | yes. The price per stake is my arithmetic | Cash flow statements |
| 20 | Voyager's stake: Dec 2024, Dec 2025, Mar, Jun, Sep 2026 | 66.9%, 61.9%, 61.8%, 61.2%, 61.1% | same | yes, but June was read only in a search extract | 10-K and 10-Q notes; [R23](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R23.htm) |

## History corrections made in model.py

| What | Why | Size |
|---|---|---|
| R&D for 2023, 2024, 2025 and two quarters | The standard tag list picks a gross footnote figure. I use the income statement line, net of NASA grants | -18.5 (2023), 7.6, 12.8 |
| Amortization moved from its own line into SG&A | The forecast puts it there. Operating income still ties | 6.5 to 8.5 a year |
| Debt at December 2024 | The standard list missed the term loan and preferred-linked notes | 89.0 instead of 8.1 |
| Balance sheets for December 2023 and March 2025 | Not in SEC data because the company was private. From the FMP service | Total assets 188.9 and 365.5 |
| June 2025 listing proceeds moved out of other financing | Separate XBRL tag | 409.4 |
| Station venture taken out in Q4 2026 | It has its own owners and cash, and I value it separately. All lines sum to zero | Cash 45.3, plant 159.4, equity 171.8 of which 49.1 belongs to others |
| Long-dated contract losses moved to current liabilities in Q4 2026 | So that using them costs cash in the cash flow model | 32.9, my estimate |
