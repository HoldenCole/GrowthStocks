# CAI spot check: twelve key inputs against the filings

Filings and the SEC's company facts file for CIK 2019410 were opened on 2026-12-24. US$ millions unless shown. "10-Q" is the report for 30 September 2026.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Revenue, Q3 2026 | 275.358 | $275,358,000 | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 2 | Operating income, Q3 2026 | 19.316 | $19,316,000 | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 3 | Stock compensation, Q3 2026 | 18.498 | $18,498,000 | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 4 | Payments for older tests, Q3 2026 | 17.2 | $17.2 million | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 5 | Cash, restricted cash and securities | 769.210 | $667,151,000 + $102,059,000 = $769,210,000 | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 6 | Loan and finance leases in the books | 393.267 | $393,178,000 + $89,000 = $393,267,000. The amount owed is $400 million | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 7 | Supplies in stock | 138.372 | $138,372,000 | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 8 | Common shares, 2 November 2026 | 286.784504 | 286,784,504 | Yes | [10-Q cover](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 9 | Options and stock units | Vested 13.042687 at $9.72; unvested 3.214511 at $17.86; stock units 8.072913 | 16,257,198 at $11.33, of which 13,042,687 at $9.72 can be exercised; 8,072,913. The unvested line is the difference | Yes | [10-Q](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| 10 | Federal tax losses, end of 2025 | 1,300 | $1.3 billion, mostly limited to 80% of income | Yes | [10-K tax note](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/R74.htm) |
| 11 | Medicare blood test rate, 2027 (preliminary) | 5,250 from 3,649.48 | 0485U: $5,250.00 from $3,649.48; private median $5,250.00 | Yes | Medicare's preliminary 2027 file, dated 21 September 2026, from the PAMA pages on cms.gov |
| 12 | Medicare tissue test rate, 2027 (preliminary) | 8,455, no change | 0211U: $8,455 in both years; private median $8,455.00 | Yes | Same file |

**Weaker inputs, not checked against a filing.**

- The $90 million of older payments in Q4 2025 is the company's rounded figure, from a call transcript.
- The $5,250 blood test rate for 2027 is preliminary. Medicare had not posted the final list on 24 December 2026.
- The tissue and blood split since the June quarter of 2026 is my estimate. The company gives total cases only. For Q3 I use 50.0 thousand tissue and 11.5 thousand blood.
- The settlement ($15 million base, $60 million bear) and breach costs are placeholders.

## Cost per test, sale multiples and shares, 26 December 2026

Written before the run: `data/processed/cost_and_peers.json`, `data/processed/multiple_inputs.json`, `data/processed/industry_peers.csv`.

| Read again in the filings on 26 December | Figure | Source |
|---|---|---|
| Blood laboratory cost, first half 2026 against 2025 | +$19.0M, materials $16.8M, labor $1.9M, rent and overhead $1.6M | [10-Q, June 2026](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000055/0002019410-26-000055.txt) |
| Tissue laboratory cost, same periods | +$8.8M, materials $4.2M, labor $6.2M | Same |
| Cost of tests, Q3 2026 | $89.2M, +$22.2M; materials $17.0M, labor $3.4M, overhead $1.4M | [10-Q, September 2026](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/0002019410-26-000069.txt) |
| Payments for earlier tests, Q3 2026 | $17.2M (nine months $46.1M) | Same |
| Justice Department demand | Received March 2025, "in too early a stage to assess potential outcomes" | Same, Part II, item 1 |
| Final 2027 Medicare rates | None shown | [Medicare's page](https://www.cms.gov/medicare/payment/fee-schedules/clinical-laboratory-fee-schedule-clfs) |
| Company reports after 4 November | None on a breach | SEC filing list, data.sec.gov |

**The 10% rise in cost per test.** Seven quarters of totals (Q3 2024 to Q2 2026) fit a tissue test at $1,146 and a blood test at $2,372, with misses of up to 2.6%. At those costs the change of mix from Q3 2025 to Q3 2026 explains 3.7%. The other 6% is like for like. A fit that also allows a rising cost cannot tell the two apart, so the laboratory split above carries the argument. The split of Q3 2026 cases is my estimate.

| 2031 | Bear | Base | Bull |
|---|---|---|---|
| Sales growth, 2031 and 2032 | -6.9%, -5.9% | 9.3%, 8.3% | 15.7%, 13.3% |
| Gross margin | 52% | 60% | 65% |
| Operating margin after stock pay | 1.9% | 4.5% | 14.9% |
| The formula alone | 2.24 | 3.75 | 5.57 |
| With the industry ratio (1.36, counts as 1.11) | 2.48 | 4.16 | 6.17 |
| Used (bear: 0.8 of it) | 1.98 | 4.16 | 6.17 |

New shares a year, 2029 to 2031: bear 6.516, base 10.376, bull 12.0 million. Result: $12.44, start buying $11.48 to $16.96, buy more $8.61 to $11.48.
