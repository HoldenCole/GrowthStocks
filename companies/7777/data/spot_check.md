# 3-D Matrix spot check, 26 December 2026

Key inputs, read back from the finished workbook and compared with the text of the filings. Millions of yen unless marked. "H1" is the [half-year report of 10 December 2026](https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf). "Annual" is the [annual report for FY26](https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YR3G.pdf). "Plan" is the [growth plan of 30 July 2026](https://www2.jpx.co.jp/disc/77770/140120260730502859.pdf).

| Input | Filing | Model | Where | Match |
|---|---|---|---|---|
| Sales, H1 FY27 | 6,712 | 6,712.2 | H1, table 1 | Yes |
| Sales, FY26 | 10,886 | 10,886.3 | Plan, table of results | Yes |
| US sales, H1 FY27 | 4,525 | 4,525 | H1, table 2 | Yes |
| Europe, H1 FY27 | 1,192 | 1,192 | H1, table 2 | Yes |
| Japan, H1 FY27 | 567 | 567 | H1, table 2 | Yes |
| Other, H1 FY27 | 426 | 428.2 | H1, table 2 | 2 higher. The four printed areas add to 6,710, so the rounding gap goes here |
| Research, H1 FY27 | 435.088 | 435.088 | H1, income statement | Yes |
| Selling and administration, H1 FY27 | 3,734.649 | 3,734.6 | H1, income statement | Yes |
| Currency loss, H1 FY27 | 844.772 | 844.772 | H1, income statement | Yes |
| Cash from operations, H1 FY27 | -648.511 | -648.511 | H1, cash flow | Yes |
| Stock built up | -1,328.454 | -1,328.454 | H1, cash flow | Yes |
| Income tax paid | -564.011 | -564.011 | H1, cash flow | Yes |
| Cash, 31 October 2026 | 2,111.008 | 2,111.008 | H1, balance sheet | Yes |
| Receivables less bad debts | 2,967.349 - 48.352 | 2,918.997 | H1, balance sheet | Yes |
| Bank loans | 600.000 | 600 | H1, balance sheet | Yes |
| Net assets | 7,829.379 | 7,829.379 | H1, balance sheet | Yes |
| Shares issued | 127,998,181 | 127.997935M | [Half-year securities report](https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ZM99.pdf) | Yes, after treasury shares |
| Warrant shares | 8,622,600 | 8.6226M | Annual, table of warrants | Yes |
| Tax value of old losses | 5,382.199 | 5,382 (basis for the 4,000 / 6,000 / 9,000 I count) | Annual, tax note | Yes |
| Plan, FY27 sales and operating profit | 13,422 and 1,652 | same | H1, first page | Yes |
| Plan, FY28 and FY29 sales | 16,143 and 18,792 | same | Plan | Yes |
| Plan, US sales FY27 and FY29 | 8,590 and 12,666 | 8,590 (FY29 only in the memo) | Plan | Yes |
| User hospitals | about 880 of about 4,500 | 880 and 4,500 | H1, US section | Yes |

## Added after the two reviews

| Fact | Source, opened 26 December 2026 | Used for |
|---|---|---|
| US look-back study: late bleeding 11 of 94 with the gel, 3 of 91 without (11.7% and 3.3%, p = 0.03), 176 patients | [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12914181/) | Use per hospital |
| Italian registry: 310 of 401 uses preventive | [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11518632/) | Use per hospital |
| UK trial: 540 patients, completion 8 December 2024, paid for by 3-D Matrix | [WHO copy of the registry](https://trialsearch.who.int/Trial2.aspx?TrialID=ISRCTN14491102), last refreshed January 2024. It says "Results available: Yes" but gives no link or result | Memo |
| FY26 plan: US 4,897, Europe 2,496, Japan 1,339, at 145 yen a dollar and 160 a euro | [Plan, June 2025](https://www2.jpx.co.jp/disc/77770/140120250612587965.pdf) | Beats at plan rates: 6,249 x 145/160.40 = 5,649 (US +15%); 2,595 x 160/187.36 = 2,216 (Europe -11%, as if all in euros) |
| US plan 773 for FY24 and 2,060 for FY25; actual 1,527 and 3,152 | Plans of [June 2023](https://www2.jpx.co.jp/disc/77770/140120230614502937.pdf) and [June 2024](https://www2.jpx.co.jp/disc/77770/140120240613527779.pdf) | Beats of 98% and 53%, in yen |
| About 1,000 contract sites without the gel | [H1 report](https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf). The first memo linked the wrong paper | US hospitals |
| Parent's operating loss: 698 in FY25, 343 in FY26 | Annual, parent accounts | Old tax losses |
| MIRX002: nine patients, single dose; four of them again; safety goal met | [Notice, 8 June 2026](https://www2.jpx.co.jp/disc/77770/140120260608565378.pdf) | Memo, 0 yen |
| Nexpowder sales up about 10% in nine months of 2026 | [Korea Biomedical Review](https://www.koreabiomed.com/news/articleView.html?idxno=33894) | US hospitals |

History: six full years and four first halves rebuild to the printed totals (tab HistTies).

**Not from a filing.** The US price per case (450 dollars), the ear-nose-throat share of US sales, the split of cost of goods between areas, and the size of the loans behind the currency loss are my estimates. Each is marked so on Inputs or on its own tab.

**Second calculation.** `independent_check.py` works out the three cases again without the engine. It reads the case inputs from the workbook, and has the opening balances typed in. The gap is 0.1 yen or less in the bear and base and 0.8 yen in the bull. A reviewer's own model, given my first inputs, came to 399 against 397.
