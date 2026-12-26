# Spot check: ten inputs against the filings, 26 December 2026

| Input | In the model | In the source | Same? |
|---|---|---|---|
| Product sales, Q3 2026 | 15.740 | 10-Q, R4.htm: 15,740 | Yes |
| Total sales, nine months of 2026 | 49.426 | 10-Q: 49,426; regions in R11.htm add to the same | Yes |
| Customer A, share of sales, nine months of 2026 and 2025 | 33%, 11% | 10-Q note 20, R20.htm: 33%, 11% | Yes |
| Cash, investments and restricted cash | 74.271 | R2.htm: 29,213 + 43,446 + 1,612 | Yes |
| Receivables and contract assets | 15.650 | R2.htm: 15,650. The shared script had them in other current assets, so I moved them | Yes, after the fix |
| Debt on the books | 41.278 | R2.htm: 11,793 + 29,485 | Yes |
| New loan, minimum cash, market value limit | 42.5, equal to the loan, 400 | 8-K of 5 November 2026: liquidity at least equal to principal while market value is under $400.0 million | Yes |
| Shares, 9 November 2026 | 109.598 million | 10-Q cover: 109,597,529 | Yes |
| Merck payment | 31.5 in Q4 2025, 6.3 in Q1 2026 | 10-K 2025; 10-Q: 6.3 of licence sales out of deferred revenue | Yes, and in no forecast |
| Old enzyme unit, selling and administration | 9.6 in 2020, 14.7 in 2022 | 10-K 2022, R25.htm: 9,597 and 14,724 | Yes |

**Not matched to a filing.** The c-LEcta sales of about 20 come from a search summary. The CleanCap and DNA Script lines in `technologies.csv` too. GSK's 25 comes from press coverage; the 10-K gives only the payments for each product.

**Added after the review.** Contract assets 0.492 in December, 4.340 in June, 8.590 in September (R2.htm and the June 10-Q). July 2026 sale: 18.0M shares, $24.9M net, last price $1.99 (prospectus, 10-Q). Open program 2025: 7,244,966 shares, $17.3M gross, $16.4M net (10-K). Customer A: 10% of 2024 sales as customer D (10-K, R25.htm). Regions and the $2.75M milestone are on page R11, customer shares on R20.

**Second calculation** (`independent_check.py`, plain yearly steps, same inputs, so it tests the sums and not the judgment): bear $0.17, base $0.43, bull $2.59, weighted $0.62. The model has $0.18, $0.43, $2.57 and $0.62.
