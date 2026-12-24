# BWXT spot check, 24 December 2026

Ten inputs that matter, checked again against the filing after the model was built. US$ millions unless stated.

| # | Input | In the model | In the filing | Match | Source |
|---|---|---|---|---|---|
| 1 | Revenue, Q3 2026 | 953.0 | 952.972 | yes | SEC company facts, 10-Q 0001486957-26-000051; R47 |
| 2 | Operating income, Q3 2026 | 132.1 | 132.077 | yes | SEC company facts, same 10-Q |
| 3 | Nuclear Components and Fuel, Q3 2026 | 476.7 | 476.652 | yes | [10-Q R47](https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/R47.htm) |
| 4 | Net plant, 30 Sep 2026 | 1,265.344 | 1,265.344 | yes | SEC company facts, same 10-Q |
| 5 | Debt, 30 Sep 2026 | 2,021.883 | 2,021.883 | yes | SEC company facts, same 10-Q |
| 6 | Cash including restricted, 30 Sep 2026 | 576.803 | 576.803 | yes | SEC company facts, same 10-Q |
| 7 | Backlog, 30 Sep 2026 | 8,556.2 | 8,556.2 | yes | SEC company facts, same 10-Q |
| 8 | Shares on the cover, 30 Oct 2026 | 91.625197m | 91,625,197 | yes | [10-Q R1](https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/R1.htm) |
| 9 | Convertible notes: principal, conversion price, cap | 1,250 face (998 present value in the cash flow bridge); $262.51; $396.24 | $1.25 billion; about $262.51; $396.24 | yes | [8-K, Nov 2025](https://www.sec.gov/Archives/edgar/data/1486957/000110465925109152/tm2530675d1_8k.htm) |
| 10 | Notes tendered and cash paid | 726.2 | 370.591 x 0.98315 + 371.309 x 0.97444 = 726.2 | yes | [Tender results](https://www.sec.gov/Archives/edgar/data/1486957/000110465926127049/tm2629729d1_ex99-1.htm) |
| 11 | Shares bought, Nov to Dec 2026 | 347.6 | $347.6 million | yes | [Release](https://www.sec.gov/Archives/edgar/data/1486957/000110465926140084/tm2632523d1_ex99-1.htm) |
| 12 | Medical net assets held for sale | 654.6 | 482.1 + 86.7 + 73.0 + 40.8 + 17.7 - 45.7 = 654.6 | yes | [10-Q R11](https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/R11.htm) |

Not checkable because the company does not disclose it: medical sale cash (600), medical revenue history, shares bought (2.81m), revenue per naval reactor set.

## History ties

- All three statements balance for 2023 to 2025 and for the last eight quarters. Segment lines add up to reported revenue.
- "Other operating items" is a balancing line. It holds joint venture profit (income) less restructuring and asset losses.
- "Interest income and other, net" is a balancing line. It holds pension income outside operating profit.
- Contracts in progress and retainages use company-specific tags that SEC company facts does not carry. I took them from the balance sheets (`data/raw/contract_assets.csv`) and moved them from "Other current assets" to "Receivables and contract assets". Totals do not change.
- "Other current assets" at 30 Sep 2026 includes 40.8 held for sale, and "Other non-current assets" includes 659.5. Both leave in the fourth quarter.
- Medical revenue is my estimate, taken out of Nuclear Manufacturing.
