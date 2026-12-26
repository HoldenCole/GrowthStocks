# Park Systems (140860): second reader's independent valuation

26 December 2026. Price ₩162,800 (24 December close). ₩ in billions (B) unless marked. I did not open the other valuation, model, memo or any skeptic file, and saw no value for the company by accident. I did see brokers' price targets (public). Scripts: `/tmp/claude-0/s/003028839919/scratchpad/park_second/scripts/` (`base.py`, `mult.py`, `model.py`, `tests.py`, and `decisions_before_model.txt`, written before the first run).

## Answer

| 2031 case | Odds | Sales | Operating margin | Share price 2031 | Value today at 10% |
|---|---|---|---|---|---|
| Bear | 40% | 222 | 11% | ₩73,600 | **₩47,000** |
| Base | 30% | 388 | 22% | ₩243,500 | **₩153,000** |
| Bull | 30% | 540 | 27% | ₩579,000 | **₩361,000** |
| **Weighted** | | | | ₩276,200 | **₩173,000** |

- **Start-buying range: ₩131,000 to ₩197,000**, middle ₩173,000. The top is set by the 7% a year rule. Without that rule it would be ₩255,000.
- **Would I buy at ₩162,800? Yes, but only a small first position: at most 1% of a portfolio now, and 2% in all.** The price is 6% below my middle value. That is a fair price, not a bargain.
- **Confidence: low to medium.** The bull case supplies ₩108,000 of the ₩173,000. The base case alone is worth less than the price.
- **Expected return from here:** about 11% a year on the weighted 2031 price. By case: bear -14%, base +9%, bull +29% a year.
- **The one fact that would change my mind:** fourth-quarter sales of about ₩65B or less in the February report, with no rise in the backlog. That would mean the "late" orders were not just late.

## 1. Facts checked at the source

| Fact | Finding | Source |
|---|---|---|
| Last four quarters, sales | Q4 2025 56.8 (year less nine months), Q1 39.4, Q2 53.0, Q3 62.0 | [Q3 report](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261113001327), [company deck](https://www.parksystems.com/content/dam/parksystems/investor/pdf/IR%20Presentation/ENG/2026_3Q_IR%20Presentation_261116%28ENG%29.pdf), `accounts.csv` |
| Same, operating profit | 8.4, 2.1, 4.2, 12.1. Twelve months: 26.8 | same |
| Same, operating cost | 27.6, 25.4, 31.6, 29.2 | same |
| Orders, nine months | 200.1, against 152.1 a year before | Q3 report section II-4; [Q3 2025 report](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20251114002735) |
| Backlog | 109.3 on 30 September, about 102.9 on 13 November | Q3 report section II-4 |
| Cash, deposits, borrowings | 83.3, 36.0, 82.3. Leases 6.8, unpaid purchase price 1.8. Net cash 28.3 before the bond | Q3 report, note 4 and balance sheet |
| Late customer payments (up to three months) | 16.9, from 6.9 at year end | Q3 report, note 9 |
| Factory | 66 industrial tools made against capacity for 67 | Q3 report section II-3 |
| Bond | ₩100B, 8 June 2026, due 2056, 0% for three years, then 3% a year counted back to day one, plus 1 point each year. No right for holders to ask for repayment. Warrant price ₩267,747, no change if the shares fall | [bond notice](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260521000491), Q3 report note 25 |
| Shares | 7,002,469 issued, 42,595 held by Park, 86,490 options, 373,486 from the bond | Q3 report section I-4, notes 24, 34 |
| Own-share trust | ₩5.0B, 17 December 2026 to 16 June 2027, about 28,968 shares | [notice](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261216000451) |
| Brokers | Meritz: Q4 sales 82.3, profit 25.3; 2027 293.7 and 64.0. Kiwoom: Q4 81.0 and 22.5; 2027 292.5 and 64.5. Average of analysts: 2026 239.7, 2027 288.3 | [Meritz](https://t.me/s/meritz_research?before=45202), [Kiwoom through Vegan News](https://www.vegannews.co.kr/news/article.html?no=415290), saved StockAnalysis page (24 to 26 December) |
| Greater China sales | 84.2 of 205.6 in 2025 (41%); 13.3 of 39.4 in Q1 2026 | [2025 report](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260319000022) note on regions, [Q1 report](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260514001410) |
| Factory equipment spending | +34.1% in 2026, +32.0% in 2027, +15.8% in 2028 | [SEMI release, 9 December 2026](https://technode.global/prnasia/global-semiconductor-equipment-sales-projected-to-reach-a-record-of-279-billion-in-2028-semi-reports/) |
| Export law | Passed 20 and 21 December. No signing found up to 26 December | [Greenberg Traurig](https://www.gtlaw.com/en/insights/2026/12/us-congress-passes-sweeping-export-controls-modernization-act-of-2026-targeting-ai-chips-and-compute-but-impacting-all-exporters) |

### Three things that change the picture

**1. The strong won hid good third-quarter orders.** Park restates its backlog at the exchange rate on the last day of the period (Q3 report, footnote 2 to the order table). The backlog table must add up, so the restatement falls into "new orders". The dollar went from ₩1,551 on 30 June to ₩1,355 on 30 September ([European Central Bank rates](https://data-api.ecb.europa.eu/service/data/EXR/D.USD+KRW+CHF.EUR.SP00.A?startPeriod=2025-01-01&format=csvdata)).
- Reported Q3 orders: 58.8. My estimate without the restatement: **67 to 72**, if 60% to 90% of the backlog is priced in dollars (that share is not published).
- The reported fall in "sales over opening backlog" from 66% to 55% is partly the same effect.
- This makes the reported picture too harsh on orders.

**2. The same won hurts from here.** The average dollar was ₩1,462 in the nine months, and is ₩1,336 in Q4. At today's rate 2026 sales would be about ₩218B, not ₩231B. Growth forecasts for 2027 must first make up about 6%. Overseas sales are 92% of the total, while most staff costs are in won. I have not seen a broker say this for 2027.

**3. Costs have never grown slower than sales.** From 2021 to 2025 sales rose 141% and operating cost 151%. The operating margin was 20.6% at both ends. A forecast of a much higher margin needs a break with that record.

### The export law

- "Key chokepoint" tools include items under export codes 3B001, 3B002 and 3B993.f.1 ([Steptoe](https://www.steptoe.com/en/news-publications/international-compliance-blog/congress-passes-sweeping-export-controls-package-with-key-details-to-follow-in-bis-rulemaking.html), [International Trade Insights](https://www.internationaltradeinsights.com/2026/12/congress-unanimously-passes-comprehensive-export-controls-modernization-act/)).
- I found no atomic force microscope in the measuring-tool entries added in [December 2024](https://www.govinfo.gov/content/pkg/FR-2024-12-05/html/2024-28270.htm). They name optical, electron-beam and overlay tools. I could not open the whole current list, so this stays open.
- A second route matters more. Tools with any US content, and their servicing, can be barred at advanced Chinese factories if Seoul does not match the rules in 150 days. A tool need not be named for that. Park's US content: MISSING.

## 2. Odds, from counted records

I took US-filed yearly sales of 25 chip-tool companies with $50M to $1,000M of sales, for every five-year window starting 2010 to 2020 ([SEC data files](https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2015.json), same address for other years and lines).

| Group | Windows (companies) | Under 8% a year | 8% to 18% | 18% or more |
|---|---|---|---|---|
| All | 187 (25) | 44% | 32% | 24% |
| Operating margin 10% or more at the start | 68 (19) | 44% | 24% | 32% |
| Measuring-tool makers only | 38 (5) | 29% | 32% | 39% |
| **Mean, rounded: used as odds** | | **40%** | **30%** | **30%** |

- Middle growth inside each band: about -1% to +3%, 13%, and 24% a year.
- In 61% of windows sales fell more than 10% in at least one year; in 41%, more than 20%.
- Final operating margin of the measuring-tool makers: middle 19%; 26% of windows reached 25%.
- **Weak points:** windows overlap, five companies are not many, and companies that were bought or failed drop out.

## 3. Yearly model

Sales = opening backlog + orders - closing backlog. Closing backlog is 32% to 35% of the year's orders (31% to 34% in 2023 to 2025). Dollar at ₩1,335 throughout. For 2026 I use Q4 orders of 62, sales of 77 and profit of 17, below the brokers, because sales missed forecasts by about 7% on average in the last five quarters. That gives 2026 sales of 231, profit of 35 and a year-end backlog of 94.

| | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|
| **Bear** orders | 250 | 195 | 175 | 212 | 227 |
| sales | 256 | 218 | 183 | 200 | 222 |
| operating profit | 36 | 9 | -5 | 10 | 25 |
| **Base** orders | 272 | 301 | 302 | 350 | 406 |
| sales | 271 | 294 | 305 | 334 | 388 |
| operating profit | 48 | 53 | 55 | 68 | 84 |
| **Bull** orders | 298 | 359 | 396 | 477 | 569 |
| sales | 291 | 342 | 388 | 451 | 540 |
| operating profit | 63 | 80 | 92 | 114 | 146 |

- **Bear:** chip spending turns down in 2028 and 2029. Sales fall 29% from the 2027 peak over two years. In a quarter of past windows sales fell 30% or more in a single year. China orders halve. Costs are cut by 12%.
- **Base:** a pause in 2029, then recovery. The 2031 margin equals Park's 2021 to 2025 average (21.6%).
- **Bull:** management delivers. 2027 matches the brokers' sales. Growth is 20% a year, not the 24% of the record, because sales of $404M would already equal about 40% of a market that [QY Research](https://iconnect007.com/article/151902/park-systems-leads-global-afm-market-for-fourth-consecutive-year/151899/) puts near $1.0B in 2032 (about a third, if I leave out optical tools and service, my estimate).
- **2031 is not a boom year, but it is a good one:** base growth is 16% and bull 20% that year. With 12% to 13% and 14% instead, the weighted value is about ₩163,000.
- Other inputs: tax 17% (paid rates were 9% to 16% in 2022 to 2025, so slightly cautious; my judgment), working capital 45% of added sales, plant spending of 131 in the base case over five years, including the Uiwang land.
- **Bond:** in each case the holder takes the better of ₩100B or 373,486 shares. Shares otherwise grow 0.2% a year, Park's own record.

## 4. The 2031 multiple, fixed before the value

Year-end prices of Camtek, Nova, Onto, KLA and Bruker for 2015 to 2025 (KLA: June years 2016 to 2026), from Financial Modeling Prep. This spans the falls of 2018 and 2022 and two booms.

| | Low quarter | Middle | Top quarter |
|---|---|---|---|
| Company value over EBITDA (operating profit before depreciation) | 13 | 20.5 | 26 |
| Company value over sales | 2.9 | 3.6 | 7.5 |
| Used for | bear | base | bull |
| Average of the two gives, times sales | 2.5 | **4.4** | 7.7 |
| Same, times operating profit | 22 | **20** | 28 |

- **Why two measures:** the profit multiple credits Park's margin. The sales multiple does not trust it yet. I weigh them equally.
- **The gap:** in the base case profit says 5.2 times sales and sales says 3.6. Park's EBITDA margin (25%) is above what the two rival middles imply (18%). Profit only gives a weighted ₩180,000; sales only gives ₩166,000.
- **Against the house formula** (`fair_multiple.py`, with the seven-peer ratio of 0.95): 3.3, 6.1 and 7.2 times sales, or ₩190,000 weighted. It is higher mainly in the base case, because it rests on 2013 to 2025 prices of all US industries and credits Park's high gross margin.
- **Not used:** Park's own past (6 to 12 times sales at year ends 2021 to 2025). It fell in 2026 because growth disappointed.
- **Discount rate:** 10%, the guide's start for a profitable, moderate-risk business. At 9% the value is ₩181,000, at 11% ₩165,000, at 12% ₩158,000.

## 5. After the February report (about 4 February 2027)

| Report | What I would see | My odds after it (bear/base/bull) | Middle | Start-buying range |
|---|---|---|---|---|
| **Strong** (about 32%) | Q4 sales 85 or more, profit 22 or more, orders 70 or more | 25/28/47 | ₩224,000 | **₩170,000 to ₩255,000** |
| **Weak** (about 33%) | Q4 sales 65 or less, profit 8 or less, orders 50 or less | 55/27/18 | ₩132,000 | **₩100,000 to ₩150,000** |

The size of the shift is my judgment: a strong report is 2.5 times as likely in the bull as in the bear, and a weak one 2.25 times as likely in the bear. After a weak report today's price would sit above the range.

## 6. Tests

| Test | Weighted value |
|---|---|
| As built | **₩173,000** |
| Rivals' forward price-to-earnings today (middle of seven, 22.3) put on 2031 | ₩138,000 |
| Same on my 2027 profit per share, no waiting | ₩128,000 (₩192,000 on brokers' ₩8,630) |
| Costs grow one for one with sales from 2026's high level | ₩139,000 |
| Margin 3 points lower in base and bull | ₩162,000 |
| China orders stop from mid-2027 in every case | ₩134,000 |
| Won 10% stronger (₩1,202), no reaction by Park | ₩135,000 |
| Won 10% weaker | ₩211,000 |
| Orders outside China 5 points a year lower, costs not cut | ₩123,000 |
| Middle multiple in every case | ₩143,000 |
| All multiples 0.75 times / 1.5 times | ₩131,000 / ₩255,000 |
| Stronger bull: 24% a year, sales 642, margin 28% | ₩195,000 |
| Odds 50/30/20 | ₩142,000 |
| Odds 30/30/40 | ₩204,000 |

**What today's price assumes.** At 10% a year the shares must reach about ₩260,000 by the end of 2031. With base margins and multiples that needs sales of about ₩414B, or 14% growth a year at today's exchange rate, and operating profit near ₩90B. That is about 3.3 times the last twelve months. The record shows growth of 18% or more in 24% to 39% of windows, so this is demanding but not absurd. The price is fair only if the bull case has odds near 27% or more.

## 7. Errors looked for in both directions

**Where I may be too kind**
- A top-quarter multiple in the bull case (33 times profit). Fast growers of the record ended in 2021 to 2025, when chip shares were dear. With the middle multiple the bull is worth ₩236,000, not ₩361,000. **This is my largest doubt.**
- Four different single shocks (China, won, costs, rivals' multiple) each take the value to ₩134,000 to ₩139,000, below the price.
- Past growers were counted from survivors.

**Where I may be too harsh**
- My bear price is 0.45 times today's. In the [calibration file](../../../screen/frontier/calibration.csv), 17 chip-tool cases that I picked by name have a five-year result; the worst 40% ended at a middle of 0.73. With the middle multiple in the bear, the weighted value is ₩180,000.
- My weighted 2031 price is 1.7 times today's. Those 17 cases averaged 2.5 times, in a strong market.
- I give no value to Park's right to buy back 20% of the bonds at cost (booked at ₩6.6B), to purchases with the bond money, or to a bid for the company.
- Orders without the currency effect look strong, and [Bruker](https://finviz.com/news/415645/brukers-margin-led-beat-outruns-a-flat-top-line-as-bookings-recovery-broadens) also reported delayed chip-tool deliveries, so late shipments may be an industry matter.

## 8. research.md: what I found wrong or thin

1. **Q3 orders "0.95 of sales" and slower conversion** leave out the currency restatement (section 1 above). Too harsh.
2. **"Backlog is a steady 0.30 of next year's sales"** holds only for three year ends (2022 to 2024). From 2018 to 2021 it was 0.17 to 0.25 (`backlog_history.csv`). The 2025 year end gives about 0.27.
3. **"7.36M shares if the warrants are used"** misses that holders pay with the bond itself (the notice says payment in kind, not separable). Then the ₩100B claim disappears. Never count both.
4. **"Mainland China about 30%"** rests on a KIRS note that puts Greater China at 47.2%. That is the share of overseas sales (84.2 of 178.6). Of all sales it is 41.0%. If the 30% uses the same base, mainland China is nearer 26%. I use 28%.
5. **"AFM is not named"** in the law is right as far as I can see, but misses the export codes and the route through US content.
6. **Park's market share** is given as 23.8% in one place and 23.4% in another. The press release and the deck differ; no reason is given.
7. The effect of the won on 2027 sales and margins is not worked out.

All other figures I checked in the reports match: sales, orders, backlog, debt, bond terms, shares, options, own-share trust and capacity.

## 9. Could not check

- Tools per factory, now or later; mainland China sales; which orders were late: MISSING.
- Currency mix of the backlog, and Park's US content: MISSING.
- Whether the export act was signed after 24 December, and the full current US control list (the government site refused the request).
- Korean and Japanese chip-tool makers' long record: not collected. My odds and multiples rest on US-filed companies.
- Uiwang land notice: the page came back empty. I used the figure in research.md.
- Kiwoom's figures come from a press report, not its note. Kiwoom owns half of the bond.
- The miss record against forecasts and the holdings of Capital Research and Norges Bank: taken from research.md.
- Infinitesima's speed (60 to 100 wafers an hour) is [its own claim](https://events.bits-chips.com/wp-content/uploads/2026/05/James-Robinson-Presentatie.pdf). I found no order numbers.
