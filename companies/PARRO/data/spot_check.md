# PARRO spot check, 26 December 2026

Each figure was read again in the company's own document (`data/raw/pdf/`, `data/raw/text/`) or the regulator's text, and compared with the model input. The half-year and annual reports are in French. € unless stated.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Sales, first half 2026: drones, Pix4D, group | 42.10M, 15.08M, 57.29M | 42,100K, 15,081K, 57,294K | Yes | Half-year report 2026, segment table |
| 2 | Research cost, first half 2026 / 2025 | 23.8M / 22.7M | 23,774K / 22,662K | Yes | Same, income statement |
| 3 | Operating profit, first half 2026 | 2.6M | 2,603K | Yes | Same |
| 4 | Insurance money inside it | 2.5M, one-off | "un produit d'assurance net non récurrent de 2,5 M€" | Yes | Same, business review |
| 5 | Cash, June 2026 / December 2025 | 18.8M / 23.0M | 18,801K / 22,980K | Yes | Same, balance sheet |
| 6 | Stock; customer credit; other debtors, June 2026 | 9.5M; 7.2M; 18.1M | 9,544K; 7,202K; 18,141K | Yes | Same. The report's note says the other debtors are mostly the Korean assembler |
| 7 | Firm orders placed with suppliers | 28.5M, from 7.4M | "28 472 k€ (contre 7 447 k€)" | Yes | Same |
| 8 | Founder's credit line | 20M limit, 5M drawn, due end of February 2028 | "20 M€ avec une maturité à fin février 2028. 5,0 M€ ont été" drawn | Yes | Same |
| 9 | Its interest rate | Euribor 12 months plus 0.40% | "ajoutant 40 points de base au taux EURIBOR 12 mois" | Yes | 2025 annual report |
| 10 | Free shares due 15 September 2027 | 422,500 | 422 500 | Yes | Half-year report 2026 |
| 11 | Shares on issue | 31,157,845 | 31 157 845 | Yes | Company share page, 30 November 2026 |
| 12 | Sales 2025: group, drones, Pix4D | 79.8M, 47.9M, 31.8M | 79,776K, 47,878K, 31,774K | Yes | 2025 annual report |
| 13 | Research cost 2025 / 2024 | 44.8M / 39.7M | 44,817K / 39,674K | Yes | Same |
| 14 | Drones sold in 2025 | 4,000 (was 3,990) | "Plus de 4 000" | Yes, after the fix | Same. No effect on the value |
| 15 | Dollar share of sales / cost of sales | 41% / 77% | 41% / 77% | Yes | Same |
| 16 | Old tax losses in France | 413M | 374.6M for the tax group plus 38.8M for Parrot Drones | Yes | Same |
| 17 | Sweden, 2024 / 2025 | 7.6M / 4.3M | 7,558K / 4,286K | Yes | Same. Group sales, not drones alone |
| 18 | Drones Q1, Q3 2026 | 21.3M, 16.6M. Q2 is 20.8M by subtraction, so Q3 fell 20% | 21.3M, 16.6M | Yes | Q1 and Q3 releases |
| 19 | 2026 goal | Drones above 27M in Q4, group above 115M, about +44% | Same | Yes | Release of 10 December 2026 |
| 20 | US duty | 100%, 25%, and at most 15% for Korea and the European Union | "100 percent ad valorem", "25 percent", "no higher than 15 percent" | Yes | Federal Register text |
| 21 | US exemption for drones on the approved list | Until 1 January 2028 | "until January 1, 2028" | Yes | FCC notice DA 26-761 |
| 22 | Vote on the founder's deals, June 2026 | 52.08% for | 52,08% for, 47,92% against, 19,355,082 votes left out | Yes | Vote results, resolution 4 |

| 23 | Selling cost, 12 months to June 2026 | 10.3M | 11,724K less 6,392K plus 4,954K = 10,286K | Yes | 2025 annual report and half-year report 2026 |
| 24 | Drone result: H1 2026, H1 2025, year 2025 | 5.5M, -9.7M, -9.0M | 5,514K, (9,653)K, (8,981)K | Yes | Segment tables. The second half of 2025 is +0.7M by subtraction |
| 25 | Bear record, worst 35% of loss-makers with sales over US$100M | average 0.59, middle 0.65; under 4 times sales 0.54 and 0.80 | Same | Yes | `screen/frontier/multiples_v2.csv` and `multiples.md` |
| 26 | The 84 companies without chips, chip tools, solar and Tesla | 52: 35 / 50 / 15 | 18, 26 and 8 of 52 | Yes | Counted again from `data/processed/base_rates_after_jump.csv` |

**One thing this check changed.** The March 2026 release says orders in hand for 2026 were "close to" 2025 drone sales. My first memo said only that no order book exists. The memo, the Orders tab and the March 2027 test now use that line. No value input changed.

**Not checked again:** British sales for 2022 to 2024 (from the annual reports, through `data/processed/segments.csv`), the peers' multiples, rivals' contracts, and the 84 companies in the base-rate list.
