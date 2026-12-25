# 304360 spot check, 2026-12-25

## Part 1. Inputs settled before the revised run

Written on 25 December 2026 after the review and before the revised model was run. I did not know the result. Everything here changed together, in one run.

| Input | Before | Now | Reason and source |
|---|---|---|---|
| Case weights, bear / base / bull | 40 / 42 / 18 | 30 / 50 / 20 | The lost fake-surgery trials, the late filing and the missing partner already sit in the odds inside each case. I had used them again for the weights. The weights now stand only for how many people have the surgery, prices, and who pays. Bear stays above bull because no money is in place |
| TED-A9's own trial wins, after a BlueRock win | 40 / 55 / 65% | 45 / 59 / 70% | One chain, each step once. Nerve drugs pass Phase 3 at 53% (46.0% / 86.7%, BIO). But 22% of late failures are commercial, not medical (74 of 344, https://pubmed.ncbi.nlm.nih.gov/27723879/). Take those out and 59% of finished trials win. Money is now its own step |
| Test of the chain | none | 16.2% before money, 12.3% after | A typical nerve drug: Phase 2 passed at 31.7% and Phase 3 at 59.0%, both without commercial stops, then 86.7% approved = 16.2%. Money stops one in four of those, which gives back the published 12.3% |
| BlueRock wins | 25 / 36 / 50% | same | Base is the middle of one in eight (cells, genes and proteins against fake surgery) and 59% (nerve drugs in Phase 3, no commercial stops). Bayer pays, so money is not a risk there |
| US patients a year in 2036, all makers | 340 / 640 / 2,400 | 520 / 1,020 / 2,000 | Bear: Japan's 133 scaled by people with the disease (517). Bull: what DS Securities calls realistic early on. Base: the geometric middle |
| Japan, same | 133 / 200 / 400 | 133 / 282 / 600 | Same rule. DS says 600 |
| Korea, same | 30 / 60 / 150 | 62 / 136 / 300 | Same rule. DS says 300 |
| US stimulator surgery for Parkinson's, the yardstick | 3,700 | 5,092 | 7,600 in 2019 (DS, page 15) x 67% (https://pmc.ncbi.nlm.nih.gov/articles/PMC10593574/). The old number was the average of the five years to 2017 |
| Growth in 2037, fading to 2% | 20 / 13 / 13% | 12 / 17 / 25% | Eight launches of implants and cells, years 5 to about 10, growth a year: Inspire 58%, NeuroPace 18%, Vericel 15%, BrainsWay 14%, CVRx 10%, Lifeward 4%, Ekso 3%, Nevro 3%. Middle 12.3%: base averages 12.5% over its first five years. Bull averages 18%, the second best of eight. Bear: the end of its launch plus 3 to 4%. Company filings through data.sec.gov |
| Selling cost and launch team | 25 / 22 / 20%, plus 40 / 60 / 100 billion won | same | Overhead as a share of sales in the last full year: Krystal 38%, Vericel 60%, NeuroPace 66%, Inspire 68%, Nevro 76%. Bull at about US$375M of sales works out near 40%, level with the best of them. My first draft gave 26%, below all five |
| What a buyer pays | US$236M / 405M / 950M | Half of the gain over what holders can get alone | The buyer works out what TED-A9 is worth on that case's own patients, prices and odds, without a launch team or the listed company's costs. The gain is split in half, because one buyer and one seller with another route both need a reason to sign. If the drug is worth less than nothing to a buyer, no buyer comes |
| Chance of a buyer after a BlueRock win | 5 / 10 / 20% | 10 / 20 / 30% | Six followers after a leader's first big win. Three were bought (ViaCyte, Sigilon, Juno) and three were not found to be (Prothena, Acumen, Sernova). All three buyers already worked in the field, and two already held a stake. TED-A9 has no such partner, so I stay below one in two |
| Price of the 2027 share sale, times today | 0.50 / 0.85 / 1.45 | 0.50 / 0.85 / 1.00 | I found no source for buyers paying more than today, so bull comes down. I keep it above my own value for a sourced reason: Korean rules set the price from the market, with at most 10% off for a private sale and 30% off for a public one. Professional buyers paid 28,266 won in April 2026 with the same facts in hand. The value at each case's own price is shown beside it |
| Price reset after a cheap sale | left out | in the model | Both contracts cut the conversion price by {A + B x C / D} / (A + B) when new shares are sold below the market (DART 20260414002171 and 20260414002160, opened 25 December) |
| Big idea: my odds | 1.3% | one in nine of the money-counted chance of approval | Same rule as before, on the odds the value really uses |
| Big idea: shares | 30M | the bull case's 2036 count, rounded up | Bull now sells more shares |

Left alone, with the reviewer's agreement: trial cost, price per treatment, partner royalties, cash, bond repayment.

## Part 2. Inputs read back against the source

Key inputs, read back from the finished workbook and compared with the source document. Won millions unless stated. All match, allowing for rounding. "Text" means the statement text saved in `data/raw`, which was read again for this check. "Live" means the web page was opened again on 24 December. The Korean filing site (DART) did not answer that day. On 25 December it did, and I read the convertible and preferred contracts there. The other lines were compared with the dossier.

| Input | In the model | In the source | Source |
|---|---|---|---|
| Share price, close of 23 Dec 2026 (won) | 20,100 | 20,100 | shared/data/raw/px_304360.json |
| Common shares (m) | 12.493128 | 12,493,128 | https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261209000427 |
| Sales, third quarter and nine months 2026 | 3,736.1 and 12,949.4 | 3,736,117,335 and 12,949,429,393 won | Third quarter report, rcpNo 20261112000505. Text |
| Overhead, nine months 2026 | 16,242.9 | 16,242,860,961 won | Same. Text |
| Cash from operations, nine months 2026 | -8,298.2 | (8,298,227,175) won | Same. Text |
| Cash of the listed company alone | 5,845.0 | 5,844,959,984 won | Same. Text |
| Its short-term financial assets | 34,755.3, less 2,201 for a call option | 34,755,277,440 won | Same. Text. That all of the option sits in the parent is my inference |
| Equity of the owners, 30 Sep 2026 | 28,061.8 | 28,061,841,960 won | Same. Text |
| Bank loans of AestePharm | 6,935 | 6,060 + 585 + 290 | Same report, loan note |
| 7th convertible, face value and price (won) | 22,200 at 28,266 | 22.2 billion at 28,266; cash back from 22 Apr 2028 and every three months after; the company may buy back 30% from 22 Apr 2027 to 22 Apr 2028. Live, 25 December | https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260414002171 |
| Preferred, amount and price limits (won) | 17,799.8; 19,790 to 28,266 | 629,724 shares x 28,266; floor 19,790; both contracts carry the formula for cheap share sales. Live, 25 December | https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260414002160 and rcpNo=20261123900740 |
| Share of AestePharm owned | 42.43% | 42.43% | Third quarter report, subsidiary note |
| Syringes made, nine months, and capacity a year | 1.535m and 3.120m | 1,534,691 and 3,119,896 | Third quarter report, business section |
| Royalties owed on TED-A9 | 5% + 2% + up to 1% | Yonsei 5%, Jeil 2%, Seoul National 1% falling to 0.3% | Third quarter report, contracts |
| Movement score, high dose | 57.67 to 39.17 | same | https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260612901141 |
| BlueRock Phase 3, patients and first finish | 102, October 2028 | 102, 2028-10 (estimate), recruiting | https://clinicaltrials.gov/study/NCT06944522. Live |
| Amchepry price (yen) | 55,306,737, or 456m won in my bull | 55,306,737 | https://www.mhlw.go.jp/content/10808000/001699508.pdf. Live |
| Amchepry patients at the peak | 133 | 133 in year 10, 7.4 billion yen | Same. Live |
| US sorting patent filing 2021/0093673 | Abandoned | "ABANDONED -- FAILURE TO RESPOND TO AN OFFICE ACTION" | https://patents.google.com/patent/US20210093673A1/en. Live. This is a copy of the US office's record, not the office's own page |
| US patent 11,655,450 | In force to 17 Mar 2041 | Active, 2041-03-17 | https://patents.google.com/patent/US11655450B2/en. Live |
| Neurology, chance of approval from Phase 2 | 12.3% | 12.3% | BIO report 2011 to 2020 |
| Cost of the US trial | 150,000 over four years, plus 15,000 for the filing | "about 150 billion won over about four years" | DS Investment & Securities, 30 Apr 2026, https://stock.pstatic.net/stock-research/company/66/20260430_company_426292000.pdf. Read again |
| BlueRock purchase (US$ m, all of it, up front) | 405.4 | 240 for 59.2% | https://www.bayer.com/media/en-us/bayer-acquires-bluerock-therapeutics-to-build-leading-position-in-cell-therapy/ |
| Won per US dollar | 1,334.76 | 1,334.76 | ECB rates, 24 Dec 2026 |

| US stimulator operations, all diseases, 2019 | 7,600 | 7,600 | DS Investment & Securities, page 15. Read again |
| Parkinson's share of them | 67% | 67%, on 5,547 a year in the five years to 2017 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10593574/. Live, 25 December |
| Late trials that failed, and for commercial reasons | 344 and 74 | 344 and 74 (22%) | Abstract of https://pubmed.ncbi.nlm.nih.gov/27723879/, read through Europe PMC |
| ViaCyte, price paid (US$ m) | 320 | 320 in cash | https://www.biopharmadive.com/news/vertex-viacyte-acquisition-diabetes-cell-therapy/626941/ |

## Changed after the first revised run

- **Two big-idea inputs followed a rule fixed in Part 1.** Odds went from 1.3% to 1.1% (one in nine of 9.5%) and shares from 30M to 26M (the bull case's 2036 count of 25.7M). The top of the start range moved from 4,599 to 4,584 won. The value did not move.
- **A slip in the text.** Part 1 first gave the typical nerve drug as 16.4% before money. The sum is 16.2%. It is used in one what-if only.
- No other input changed.

## Second calculation

`independent_check.py` works out the value in plain Python from `inputs.py`, without the workbook. It gives the same value in all three cases to within 0.01 won, and the same top of the start-buying range. The workbook tests both on its Checks tab.

## What is newer than the dossier

- **Cost of the US trial.** The dossier says none was published. Two broker reports give about 150 billion won. The company still gives none.
- **Patents.** The sorting patent was granted in Europe on 8 July 2026 (EP3591039B1) and is also granted in Australia. The dossier listed Korea, Japan, Canada and China.

## Not in any source I found

The trial's control group and main measure. The cost of one dose. The cause of the low-dose death. The number of patients in Europe. How AestePharm's depreciation splits from the parent's. Whether royalties are owed on a partner's sales or on the company's licence income.
