# 504A spot check, 2026-12-24

20 key inputs, read back from the finished workbook and compared with the source document. Yen millions unless stated. All match, allowing for rounding. The nine-month 2026 figures are not audited.

| Input | In the model | In the source | Source |
|---|---|---|---|
| Share price, 24 Dec 2026 (yen) | 420 | 420 on 2026-12-24 | shared/data/raw/px_504A.json |
| Common shares (m) | 45.152144 | 45,152,144 | https://www2.jpx.co.jp/disc/504A0/140120261111573329.pdf p.2 |
| Cash, 30 Sep 2026 | 10,014.405 | 10,014,405 thousand | https://www2.jpx.co.jp/disc/504A0/140120261111573329.pdf p.6 |
| Net loss, July to Sept 2026 | -757.929 | 2,396,294 less 1,638,365 = 757,929 thousand | https://www2.jpx.co.jp/disc/504A0/140120261111573329.pdf p.7, half-year report S100YUVV p.11 |
| Cash, 31 Dec 2025 | 4,101.476 | 4,101,476 thousand | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.71 |
| Research and development, 2025 | 1,687.279 | 1,687,279 thousand | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.73 |
| Operating loss as reported, 2025 | -2,231.686 | (2,231,686) thousand | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.73 |
| Net loss, 2025 | -2,855.122 | (2,855,124) thousand. The model is 2 thousand off from rounding of parts | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.73 |
| Interest expense, 2025 | 857.195 | 857,195 thousand | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.73 |
| Cash used in operations, 2025 | -1,995.296 | (1,995,296) thousand | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf cash flow statement |
| Options at 720 yen (m) | 1.89276 | 856,960 + 867,500 + 168,300 = 1,892,760 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf share options section |
| Options at 850 yen (m) | 0.5978 | 597,800 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.45 |
| EIB royalty, most it can cost | 6,495.375 | 37,500 thousand euro x 173.21 = 6,495.375 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.80 |
| Effective interest rate on the EIB debt | 16.25% | 16.25% | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100XUN8.pdf p.80 |
| Company forecast for 2026: operating loss, net loss | -3,000 and -3,100 | (3,000) and (3,100) | https://www2.jpx.co.jp/disc/504A0/140120261215596948.pdf |
| Phase 2, 12 months: change and spread, high dose and placebo | -5.1 (spread 9.4), -2.5 (spread 4.9) | -5.1 (9.4, 75 people), -2.5 (4.9, 79 people) | https://discovery.ucl.ac.uk/10160961/1/1-s2.0-S1542356522007297-main.pdf supplementary table of weekly episodes |
| Phase 2, 6 months: effect size | 0.26 | Cohen's d = 0.26 | Same paper, results section |
| JACC price in Japan (yen m) | 2.89 | 1,000,000 + 1,890,000 yen | https://www.mhlw.go.jp/content/12400000/001665200.pdf |
| J-TEC making cost, share of product sales | 44.4% | 721,978 / 1,627,773 thousand = 44.4% | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YDBW.pdf p.50 |
| D. Western warrants: price paid and new shares against old | 90% of last close, 67.8% | 90% of the last close, 67.85% | https://www2.jpx.co.jp/disc/45760/140120260910534125.pdf |

## Not checked against a primary document

- The MACI insurer price (about US$70,000), CO.DON's 2021 sales and the exchange's daily move limit come from search results. I did not open the pages.
- JACC sales of about 450 million yen are my sum. They rest on a company talk that called a 900 million yen plan a doubling.
- Partner terms, the EIB royalty rate and Innovacell's making cost per dose are not published. The model uses my assumptions.
- Single-quarter cash flow is worked out from the change in cash. The company does not publish it.

## Chance of a share sale before the Fidelia result: 60%, the same in every case

Written on 25 December 2026, before the model was run with it. A board does not know the case before the result, so the chance, the size and the price are the same in all three.

**What Innovacell has.** Cash of ¥10,014M on 30 September 2026. It fell ¥893M in the third quarter, so it lasts about 11 quarters, to mid-2029. The company says the listing money covers the trial and the main regulatory steps, and that cash is no worry for 2027.

**What comparable companies did.** Listed in Tokyo, with a mid-stage or late trial about to report. "Sold" means new shares sold for cash in the 18 months before the result. Staff options do not count.

| Company, trial result | Cash before, and how long it lasted at that pace | Sold before the result? | Source |
|---|---|---|---|
| Kringle, spinal injury, February 2024 | ¥2,381M, 2.9 years | Yes. Moving-price warrants, August 2023 | [Sale](https://www2.jpx.co.jp/disc/48840/140120230814542407.pdf), [result](https://www2.jpx.co.jp/disc/48840/140120240209532255.pdf) |
| Kubota, Stargardt eye disease, August 2022 | ¥6,339M, 2.8 years | Yes. Moving-price warrants, still being used in July 2022 | [2021 accounts](https://www2.jpx.co.jp/disc/45960/140120220214588985.pdf), [half-year 2022](https://www2.jpx.co.jp/disc/45960/140120220812519255.pdf), [result](https://www2.jpx.co.jp/disc/45960/140120220812519389.pdf) |
| BrightPath, prostate cancer, May 2018 | ¥4,951M, 4.6 years | Yes. ¥3.3B of warrants, December 2017 to January 2018 | [Accounts](https://www2.jpx.co.jp/disc/45940/140120180510434091.pdf), [sale](https://www2.jpx.co.jp/disc/45940/140120171122423133.pdf), [result](https://www2.jpx.co.jp/disc/45940/140120180517440951.pdf) |
| Healios, stroke, May 2022 | ¥12,279M, 1.9 years | Yes. ¥6.8B, September 2021 | [Accounts](https://www2.jpx.co.jp/disc/45930/140120210514419641.pdf), [sale](https://www2.jpx.co.jp/disc/45930/140120210914498453.pdf). Result month from a search |
| SanBio, brain injury, November 2018 | ¥4,655M, 1.1 years | Yes. ¥11B of warrants, April 2018 | [Accounts](https://www2.jpx.co.jp/disc/45920/140120180913406644.pdf), [sale](https://www2.jpx.co.jp/disc/45920/140120180313488832.pdf). Result month not checked |
| Heartseed, heart cells, June 2026 | ¥5,297M, 3.9 years | No. Staff options only. It had listed in July 2024 | [2025 accounts](https://www2.jpx.co.jp/disc/219A0/081220260212557765_tse-anedjpsm-219A0-202602133219A0-ixbrl.htm), [half-year 2026](https://www2.jpx.co.jp/disc/219A0/140120260813519885.pdf) |
| StemRIM, stroke, September 2026 | ¥7,662M, 5.4 years | No. ¥41M of small issues | [Half-year 2025](https://www2.jpx.co.jp/disc/45990/140120250312592094.pdf), [2026 accounts](https://www2.jpx.co.jp/disc/45990/081220260909533366_tse-anedjpsm-45990-20260909345990-ixbrl.htm) |
| Acucela, eye disease, May 2016 | US$166.5M, 10 years | None found | [2015 annual report](https://www.sec.gov/Archives/edgar/data/0001400482/000140048216000127/acucela2015q410k.htm), read in a search only |

**The number.** Five of eight sold, or 63%. Without SanBio, which had only about a year of cash, it is four of seven, or 57%. I use 60%.

**Why I add no further step.** Two facts pull down: the company's own statements, and a partner fee expected in 2027. Two pull up: companies with two to three years of cash all sold, and Kringle sold although it had money set aside for its trial. I treat them as even.

**Size and price.** ¥1,500M in every case, as before. The price is my own weighted worth in mid-2027, less 20%.

**Weak spots.** Eight companies, picked by me from names I could find. Sellers leave more notices, so they are easier to find. The true chance could lie anywhere from about 40% to 80%.

**Added after the run.** I was not blind to the effect. Runs on 24 December had shown a top after a win of ¥393 with a sale in every case and ¥450 with none in the bull. The run with 60% gives ¥413. A certain sale gives ¥394 and no sale ¥440. The top equals the ¥420 price at a chance of 45%. I also corrected Acucela's cash, which I had copied from the year before. No input changed.
