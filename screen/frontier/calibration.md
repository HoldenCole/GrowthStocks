# Do the models run too low as a group?

**Yes, against the average of the past, and the gap is large. $1 spread over past stocks like these was worth $1.42 on average after five years (about +7% a year), while the 57 models say $0.83 (about -4% a year), or $0.91 with the big idea counted.** But the middle past stock was worth only $0.77, the March 2021 group averaged $0.81, and the average stock still did worse than a plain index of small stocks ($1.54), so the record does not say that these stocks were cheap.

**Checked by a second reader** ([calibration_check.md](calibration_check.md)): the $1.42 stands ($1.43 with errors fixed), but it came from a strongly rising market. If markets rise 5% to 7% a year from here, the reader's figure is about $1.15 (range $0.85 to $1.45). So the models are probably too low by about 0.3, not 0.59.

Study of 26 December 2026. No model or rule was changed. One row per past case: [calibration.csv](calibration.csv).

![Worth after five years by start year](calibration.png)

## 1. What stocks like these returned

4,372 cases, 1,211 US-listed companies, bought at the end of March in 2012 to 2023. Each was in science, drugs, devices, chips, hardware, energy equipment or space, was worth $100M to $20B that day, and had a loss or a thin profit. Each was priced at 3 or more times sales, or had almost no sales. Dead and bought companies stay in.

| Start | Cases | 3 years: average | middle | tripled | lost 80% | IWM | 5 years: average | middle | tripled | lost 80% | IWM |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2012 | 175 | +86% | +24% | 17% | 9% | +57% | +79% | +10% | 17% | 18% | +79% |
| 2013 | 189 | +41% | -11% | 12% | 14% | +22% | +86% | +10% | 20% | 16% | +72% |
| 2014 | 278 | -1% | -22% | 5% | 21% | +23% | +20% | -32% | 10% | 29% | +41% |
| 2015 | 330 | -1% | -23% | 4% | 18% | +27% | -2% | -47% | 6% | 32% | -1% |
| 2016 | 285 | +55% | +7% | 13% | 15% | +44% | +132% | +17% | 22% | 18% | +114% |
| 2017 | 322 | +20% | -26% | 8% | 18% | -13% | +77% | -8% | 16% | 22% | +59% |
| 2018 | 369 | +57% | +5% | 11% | 12% | +51% | +13% | -33% | 8% | 28% | +25% |
| 2019 | 412 | +27% | -17% | 9% | 18% | +39% | +16% | -36% | 10% | 28% | +47% |
| 2020 | 373 | +18% | -15% | 9% | 21% | +62% | +22% | -39% | 10% | 33% | +86% |
| 2021 | 671 | -35% | -64% | 2% | 38% | -1% | -19% | -72% | 6% | 44% | +19% |
| 2022 | 560 | -21% | -63% | 4% | 36% | +1% | not yet | | | | |
| 2023 | 408 | +38% | -25% | 11% | 21% | +44% | not yet | | | | |
| **Mean of years** | | **+24%** | **-19%** | **9%** | **20%** | **+30%** | **+42%** | **-23%** | **13%** | **27%** | **+54%** |

IWM is the small-stock index fund, dividends in. The S&P 500 fund (SPY) made +46% and +88%.

- **A few names carry the average.** Without the best 1% of cases the five-year average is +29%. Without the best 5% it is +7%.
- **Every case counted once** (so 2021 weighs more): +31% over five years.
- **Two halves differ.** Starts in 2012 to 2016 made +63%. Starts in 2017 to 2021 made +22%.
- **By type, five years:** drug companies with no real sales +26% (middle -51%); loss-making others +52% (middle -10%); earning companies +84% (middle +33%).

## 2. The models beside the record

Worth after five years, start price = 1.

| Group | Models | Weighted price | With big idea | Record average | Record middle |
|---|---|---|---|---|---|
| All | 57 | **0.83** | 0.91 | **1.42** | 0.77 |
| Drugs, sales under $50M | 12 | 0.74 | 0.81 | 1.26 | 0.49 |
| Other, with a loss | 33 | 0.73 | 0.84 | 1.52 | 0.90 |
| Earning | 12 | 1.18 | 1.22 | 1.84 | 1.33 |

| Chance after five years | Above 3x | Above 1x | Below 0.2x |
|---|---|---|---|
| Models, three cases as they stand | 4% | 28% | 27% |
| Models, each case spread into a cloud | 5% | 26% | 33% |
| Record | 13% | 43% | 27% |

- **Size of the gap: 0.59 of the start price, or about 11 points a year.** With the big idea it is 0.51. With the record re-weighted to the mix of the 57 it is 0.70.
- **Range.** Resampling companies and years puts the record at 1.18 to 1.71, so the gap is 0.35 to 0.88. By single start year it runs from about zero (2021) to 1.49 (2016).
- **A weighted value should match an average. The models' figure sits near the middle stock instead.**
- **Rough edges.** Three cases give three points. A stock with its bull at 2.9x counts as 0% above 3x. The cloud (a spread of 0.5 around each case) softens this, but it is my choice. The big idea is not in these chances.
- The 46 models still on the dashboard give 0.78 (0.88 with the big idea).

## 3. Where the gap comes from

I cut each past group with the models' own odds (37% bear, 43% base, 20% bull).

| Part | Models | Record | Adds to the gap |
|---|---|---|---|
| Bear, bottom 37% | 0.18 | 0.16 | about 0 |
| Base, middle 43% | 0.63 | 1.10 | 0.20 |
| Bull, top 20% | 2.55 | 4.39 | 0.41 |

| Loss-making companies with sales, medians | Model base | Model bull | Record, all survivors | Record, best fifth of survivors |
|---|---|---|---|---|
| Sales after five years, times today's | 2.5 | 4.6 | 2.0 | 3.2 |
| Share count, times today's | 1.2 | 1.1 | 1.3 | 1.2 |
| **Value over sales in year five** | **3.1** | **5.5** | **5.1** | **11.6** |

- **Year-five sale multiples explain most of it.** The models let sales grow more than the record did, then pay about half the multiple. For the 57 to average 1.42, base and bull multiples would have to be about 1.8 times as high.
- **This was not one hot year.** In companies with sales, the middle multiple at year five was 4 to 9 in each year from 2017 to 2026. The best fifth had 9 to 17.
- **Bull size.** The average bull is 2.55x. The top tenth of the record averaged 6.2x. The highest bull is 7.1x.
- **Bull odds.** Odds alone would have to rise from 20% to about 47%. That is not credible. The bull is too small, not too rare.
- **Not the bear.** What is left after failure matches the record.
- **Not new shares, mostly.** Drug models have 1.8 times the shares in the base case; surviving drug companies had 2.1 times. If anything the models are a little kind here.
- **Discount rate.** It averages 11%. It does not touch the five-year price, so it causes none of the gap above. It does lower today's fair value: discounting the five-year price at 8% instead gives 0.56 of the price, not 0.49.
- **Today's prices are not unusual.** Value over sales is 7.8 for the 57 and was 5.6 to 9.2 at the past starts. Above 30 times sales the past average was only 1.19 (79 cases); the five models there average 0.44.
- **Even on the record the average stock is not a buy at the models' own hurdle.** 1.42 in five years, discounted at 11%, is 0.84 of the price. The models' average fair value is 0.48.

I read the shared rules for a cause. Several push multiples down: match a slow cash-flow value, no growth multiple on slow parts, and a list of drafts that "ran too kind". I did not test which one matters most.

## 4. How often a buying range is reached

| Fall below the start price | Within 1 year | 2 years | 3 years | 2 years, starts 2012-20 | Buyer there, next 3 years: average | middle |
|---|---|---|---|---|---|---|
| 25% | 64% | 74% | 79% | 66% | +17% | -39% |
| 33% | 56% | 68% | 74% | 59% | +21% | -41% |
| 50% | 38% | 54% | 62% | 43% | +27% | -47% |
| 65% | 22% | 40% | 48% | 29% | +28% | -55% |
| 80% | 10% | 25% | 34% | 16% | +38% | -61% |

Those who bought at once made +15% on average in three years, middle -30%, counted the same way. **So deep falls are normal, not only a crash event. Buying after one paid a bit more on average, but the middle result was worse.**

Rough chance that today's start range is touched within two years. "Fall" is the drop needed to reach the top of the range. Each chance is a span over three methods: past stocks that moved about as much (all starts), the same for starts 2012-20 only, and a plain random-walk formula. A star means the stock is off the dashboard list.

| Stock | Fall | Chance | Stock | Fall | Chance | Stock | Fall | Chance |
|---|---|---|---|---|---|---|---|---|
| ALLO | 1% | 95 to 99% | WVE | 39% | 68 to 78% | 475040 | 56% | 51 to 66% |
| NTLA | 4% | 94 to 97% | 464A | 33% | 67 to 78% | RNAC | 52% | 51 to 64% |
| KURN | 2% | 95 to 97% | FDMT | 33% | 67 to 78% | PYC | 35% | 58 to 63% |
| CAI | 9% | 89 to 92% | FLY | 44% | 61 to 74% | SEYE* | 44% | 52 to 63% |
| LPTH | 15% | 84 to 92% | AMBQ | 45% | 61 to 74% | RKLB* | 60% | 48 to 63% |
| EOS | 16% | 83 to 90% | NB* | 43% | 61 to 72% | ASTS | 62% | 45 to 61% |
| BIOA* | 16% | 83 to 93% | SLX | 43% | 60 to 72% | OCS | 56% | 44 to 61% |
| PODD* | 3% | 88 to 96% | ILMN* | 25% | 68 to 71% | CRSP | 42% | 51 to 56% |
| TMDX | 16% | 84 to 86% | FRVO | 49% | 58 to 71% | PRIUA | 22% | 51 to 59% |
| BLLN | 18% | 79 to 87% | TWST | 44% | 60 to 71% | CU6 | 60% | 43 to 56% |
| ZEAL* | 18% | 82 to 85% | VOYG | 50% | 57 to 70% | MP | 53% | 44 to 54% |
| MOBI | 22% | 75 to 83% | AIRO | 45% | 59 to 70% | IMTX | 45% | 43 to 54% |
| 368770 | 33% | 74 to 82% | PRCT* | 36% | 62 to 70% | INFQ | 77% | 28 to 45% |
| LASR | 33% | 74 to 82% | PL | 45% | 58 to 69% | ONWD | 53% | 33 to 44% |
| DTIL | 27% | 72 to 82% | LUNR | 52% | 55 to 69% | AMPX | 78% | 26 to 43% |
| NVCR* | 27% | 72 to 81% | STDN | 52% | 54 to 68% | QNT | 79% | 24 to 41% |
| BWXT* | 7% | 78 to 91% | KYTX | 49% | 54 to 67% | HYLN | 79% | 24 to 41% |
| BSL* | 15% | 78 to 84% | BEAM | 40% | 61 to 66% | IPX | 76% | 26 to 38% |
| XVIVO | 8% | 77 to 90% | 504A | 50% | 54 to 66% | 304360 | 77% | 17 to 37% |

For the 46 on the dashboard the average chance is 59% to 69%. It is 77% to 83% for the 15 on Watch and 51% to 62% for the 31 marked Too dear.

**Limits.** The chance is for today's range; a new model moves it. A stock often falls because the business got worse, and then the range falls too. Older dead companies have prices on only some days (about 130 in two years, against 504), so some touches are missed.

## 5. Simple buying rules on the past list

Five years from each start, 2012 to 2021, same end date for all.

| Rule | Average, idle money in cash | Average, idle money in IWM | Middle stock, idle in cash | Share of stocks bought |
|---|---|---|---|---|
| Buy at once | +42% | +52% | -34% | 100% |
| Wait for a fall of a third (up to 2 years) | +23% | +50% | 0% | 61% |
| Wait for a fall of a half (up to 2 years) | +18% | +51% | 0% | 46% |

- **Waiting in cash cost about half of the gain.** The stocks that never fell by a third made +133% on average, and the waiter missed them.
- **Waiting in an index fund cost almost nothing** and gave fewer very bad results (18% to 22% of cases lost 80%, against 29%).
- **Twenty random names at once:** middle result +30%, worst tenth below -27%, best tenth above +130%. This lost money 28% of the time; a single stock did 60% of the time. It beat IWM 34% of the time.
- None of this tests a rule based on value. It does not support a change to the buying rule by itself.

## What could turn this, and what I could not check

- **The windows overlap.** Ten start years hold only two or three separate five-year periods, in a mostly rising market. A flat market would shrink the gap: next to IWM, the past average was 0.91.
- **The record is US only.** At least 16 of the 57 trade in another currency. The 57 were also hand picked, which a rule-made list cannot copy.
- **Survivors.** Sales, shares and multiples in section 3 come from companies still listed after five years. Bought and dead ones are missing there, but not in the returns.
- **Companies with no price history.** I found end prices for all but one case (Trillium 2021, start price MISSING; Pfizer paid [$18.50 a share](https://www.pfizer.com/news/press-release/press-release-detail/pfizer-completes-acquisition-trillium-therapeutics)). In 170 five-year cases trading ended with no proof of what holders got; I used the last price, on average 0.13 of the start. A bad guess (all zero) gives +41%, a good guess gives +44%.
- **Bought companies** count at the last price or the deal price, then sit in cash. Moving that money to IWM gives +52%. Payments that depend on later events are left out.
- **Prices.** Start prices from the SEC file can be some days off the end of March. In eight spot checks against FMP seven were within 5% and one start price was 15% off. Dividends are estimated from cash-flow data and add under half a point. Some spin-offs are missed.
- **Rules.** I wrote them before looking at returns, but I had seen weak results for 2021-23 starts in an earlier study. While cleaning, with some results in view, I removed 28 cases that had stopped trading by the start and 7 that listed after it, and added 41 with misspelled or missing names. The five-year average stayed at +42% throughout.
- 354 yearly filings (over $30M in cash, no public float on file) had no match in the price files. From the names, most were private or not yet listed. I did not check each one.

## Sources (read 25 and 26 December 2026)

- Company data: SEC [frames](https://data.sec.gov/api/xbrl/frames/) and [submissions](https://data.sec.gov/submissions/) files. Prices for dead companies: SEC [fails-to-deliver files](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data), 2012 to 2026.
- Living and recently dead companies and index funds: StockAnalysis charts, such as [IWM](https://stockanalysis.com/api/charts/s/iwm/MAX/l). FMP daily closes and split lists for gaps and checks.
- Special payouts at mergers: [Sycamore](https://www.sec.gov/Archives/edgar/data/0001092367/000119312513403928/d540865d10k.htm), [Talaris](https://www.sec.gov/Archives/edgar/data/1827506/000119312523257860/d570836dex991.htm), [Graphite](https://www.sec.gov/Archives/edgar/data/0001815776/000162828024012633/lenz-20240321.htm), [Aerovate](https://www.sec.gov/Archives/edgar/data/1798749/000110465925036566/tm2512432d1_ex99-1.htm), [Sesen](https://www.sec.gov/Archives/edgar/data/1485003/000148500323000099/sesn-20230306.htm).
- Deal prices: [Cellular Biomedicine](https://www.sec.gov/Archives/edgar/data/1378624/000165495421001890/cbmg_ex99-1.htm), [F-star](https://www.businesswire.com/news/home/20230308005755/en/invoX-Pharma-Completes-Acquisition-of-F-star-Therapeutics-Inc.), [Astria](https://www.sec.gov/Archives/edgar/data/1454789/000110465925098998/tm2528677d1_8k.htm).
- Models: `dashboard/data.js` built 25 December 2026, 23:16 UTC, and each `companies/*/data/processed/results.json`. Rules: `shared/MODEL_GUIDE.md`, `shared/MODELER_BRIEF.md`.

## Added 26 December 2026: are recent earners safer than loss-makers?

Two readers said a 10% chance of losing half was too low for companies that have only just turned a profit. I fixed the test before counting: a profit last year, but a loss in either of the two years before. Net income comes from the same SEC frames.

| Past companies outside drugs | Cases | Lost half | Starts 2012 to 2016 | Starts 2017 to 2021 | Middle return, five years |
|---|---|---|---|---|---|
| Profit in all three years | 287 | 11% | 8% | 14% | +32% |
| Profit last year, a loss in the two years before | 159 | 15% | 11% | 19% | +4% |
| Loses money, sales of $100M or more | 489 | 22% | 17% | 28% | +6% |

Each start year counts the same. The readers were right, but the proof is thin: the pooled gap is 5 points and could be anywhere from -1 to +11 (90% range, drawing whole companies again). A stricter version, a loss in the year just before, gives 16% against 10%. Earlier years were missing for 69 earners, so I left them out.

`shared/scripts/half.py` now gives such companies their own 15% row, and places their three cases midway between the earner and loss-maker tables. Kuros, BillionToOne, Basler and Illumina each rise by five points. No rating uses this number.
