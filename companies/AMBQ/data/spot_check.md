# AMBQ inputs settled before the revision run (25 December 2026)

Written before any revised model was run. Where a value depends on the run, the rule is fixed here and the number follows from it. The evidence below comes from one sample wherever that is possible.

## The sample

41 chip companies: every SEC filer with industry code 3674 whose yearly sales first showed at $80M to $220M in the XBRL yearly tables, 2009 to 2020, less 24 makers of solar gear, equipment, wafers, lasers, optical modules, displays and materials (the 41 are in `data/sample.csv`; the 24 are SolarEdge, IPG Photonics, Ultra Clean, Acacia, SkyWater, Shoals, nLight, API Technologies, Enphase, NeoPhotonics, FormFactor, Daqo, Applied Optoelectronics, Tower US, SUNation, SPI Energy, MRV, FTC Solar, Emcore, Rubicon, Alliance Fiber Optic, Satcon, AXT, Kopin). I rebuilt the reviewer's list from data.sec.gov and got the same 41. Their count of fast growers is short by two (7, not 5): Quantenna (38% a year) and Adesto (41%, one year) also beat 32% before they were bought.

## Rules and values

| # | Input | Old | New | Why |
|---|---|---|---|---|
| 1a | Year-5 and year-10 exit multiple, base and bull | 4.0x / 6.5x, 3.5x / 5.5x | Rule: 65% x (value that year of the case's own later cash flows, divided by sales) + 35% x (sale multiple x sales growth over two and a half years, discounted at 11.5%) | No growth I can show supports 4.0x. A stock is worth its own cash flows, plus the chance that a buyer pays more. 35% is the sample's rate of sale within five years |
| 1b | Sale multiple, bear / base / bull | 1.0x / 4.8x / 6.5x | 0.8x / 2.9x / 5.7x trailing sales | Low, median and high of 26 chip takeovers from 2014 to 2019 (Cowen, Adesto proxy). An earlier list of 29 deals from 2009 to 2015 (Cowen, Pericom proxy) has 0.4x, 1.8x and 4.3x, so 2.9x is the kinder of the two |
| 1c | Bear exit multiple | 1.0x | 0.8x | Same list, low |
| 1d | Odds of a sale by end FY28 (stands for the next five years) | 50% / 15% / 0% | 50% / 35% / 0% | 15 of the 41 were bought within about five years, and I confirmed each buyer in a proxy, release or press report: 37%. Bear stays at 50% because a sale beats going on. Bull holders do better alone, but its exit multiple includes the 35% |
| 2 | Scenario odds | 35 / 50 / 15 | Rule: each company goes to the case whose growth from FY26 to FY31 is nearest (cut at the midpoints). Growth is measured over five years, or to the last year before it left. The 2009 starters are measured from the average of 2009 and 2010, because 2009 was a slump and 2010 a rebound. Vimicro has one year of data and cannot be placed | Losers and companies that left are in |
| 3 | Bull chips in wearables | 88M in FY31, 111M in FY36 (43%, 54%) | about 67M and 70M (33%, 34%) | Huawei, Xiaomi, Apple and Samsung ship 57% of all bands (Omdia, Q2 2026) and use their own chips in many of them. That leaves 43%. Ambiq had 20.5% in 2024, 12.7% in 2025 and about 22.6% in 2026, or 18% without Whoop's extra chips. That jump is the fastest I can find for any chip maker here, and it only regained lost ground. I found no published chip share for rivals. 34% is four fifths of the open market |
| 3b | Base chips in wearables | 63M in FY31 | about 58M (28%) | About 2 points a year from 18% |
| 4a | Base FY27, by customer, from the Q4 2026 rate | $189M | Garmin 35 (rate 30: Fenix 9 for a full year, next Forerunner). Google 51 (rate 47: demand not met in Q4). China 32 (rate 32). Others 34 (rate 28: fourth customer ramping, new devices early 2027). Outside wearables 10. Glasses 2. Whoop as in line 5 | Without Whoop's run-down this gives about $197M, inside the analysts' $196M to $204M |
| 4b | Outside wearables in FY27 | 8% of sales | about 5.5% | The company said "mid-single digits" for 2027 on the Q3 call. My first draft missed that |
| 4c | Base FY28 | $220M | about $205M | Below the lowest analyst ($250M). About half of the gap is Whoop. The rest is that only three analysts give a number, and they need 28% growth. My other customers grow 20%, against 12% a year for the middle company of the sample |
| 5 | Whoop | -10%, -5%, then growth | A stock count in each case. Bands: 2.8M in 2026; 3.9M in 2027 in the base (Whoop had about 37% of the screenless bands that Omdia counts, on 10M in 2027). Purchases stay at today's rate to mid-2027, because orders are placed 16 to 36 weeks ahead. Then stock falls to half a year of use by the end of 2030 in base and bull, and from January 2027 in the bear | I found no evidence that four chips a band is real use |
| 6a | R&D and SG&A, base | 49% of sales in FY31, 44% in FY36 | 53% and 47%, all costs counted | At $300M to $400M of sales the middle company-year in the sample spends 47%. Companies that began at 55% or more were at 60% five years later. FY31 takes the middle of the two, FY36 the level |
| 6b | R&D and SG&A, bull | 43% and 35% | 52% and 39% | Same rule: 45% at $400M to $600M, 39% at $600M to $1B |
| 6c | Long-run operating margin, base / bull | 12% / 20% | 10% / 19% | Sample medians: 6% at $300M to $400M, 13% at $400M to $600M. Bull: middle of the median (13%) and the top quarter (25%) at $600M to $1B |
| 7 | Growth after FY31, base | 4.7% a year | about 6% | The sample's middle company grew 6.7% a year in the five years after passing $280M (20 companies) |
| 8 | Big idea | 4%, taken from all cases | 3%, taken from the bull only | Two steps of one in five give 4%. None of the 41 reached $2.0B within ten years, which points to about 2%. The three case odds are shown as "if the big idea does not happen": bear p/0.97, base p/0.97, bull (p - 3%)/0.97. The idea has 90M wearable chips, above the bull's 70M |
| 9 | Share price path | Bear path at end 2028 above the buyer's price | Each path follows its own case. In the bear it never exceeds what the buyer pays | One price path per case |

Not changed: chip prices and the mix by family, price cuts, variable cost, stock pay, capital spending, discount rate (11.5%).

## What the run gave, and what changed after it

- **By rule.** Growth from FY26 to FY31 is -14.4% / 15.5% / 27.3%. The cut points are 0.6% and 21.4%, so the 40 placed companies split 11 / 17 / 12 and the odds are 27.5% / 42.5% / 30%. The exit rule gives 1.43x and 3.46x for year 5, and 1.49x and 3.04x for year 10. I use 1.4x, 3.5x, 1.5x and 3.0x. The `ExitTest` tab shows the sum, live.
- **To hit targets written above.** Yearly cost growth for 2032 to 2036 was set so that costs end at 47% (base) and 39% (bull) of sales in 2036. This was done before the full build.
- **Price paths.** Bear and base follow the buyer's price per share at the end of 2028 ($11.65 and $32.82), then each case's own year-5 and year-10 price.
- **One input changed after the first full build.** Line 1d gave the bull no sale, because "holders do better alone". The build showed the opposite: a sale is worth $53.52 a share, and going alone $37.45. In the sample, 6 of the 12 fast growers were bought within about five years. So the bull now has the same 35% as the base. Bull $37.45 to $43.07, weighted $20.36 to $21.93, top of the start range $26.51 to $27.21. The signal does not change.
- **Two facts found after the run.** (a) MIPS sold its operating business to Imagination in February 2013 ([announcement](https://www.lse.co.uk/rns/acquisition-completed-6dd67i0ra2lyv8l.html)), so 16 of the 41 were bought, or 39%, not 37%. I left the odds at 35%. At 40%, with the exit rule redone, the start range tops out at $27.76, not $27.21. (b) Samsung moved its new watches from its own chip to Qualcomm in July 2026 ([Korea Times](https://koreatimes.co.kr/business/tech-science/20260723/samsung-drops-exynos-for-galaxy-watch-turns-to-qualcomm)). Row 3 above still says the four brands use their own chips. For Samsung that is no longer right, but Ambiq did not win the place, so the open part stays at 43%.
- **Built values.** Sales FY27 $186.1M and FY28 $205.4M. FY26 profit per share before stock pay and depreciation: -$0.35 (consensus -$0.43). R&D and SG&A in FY31 are 53.2% of sales in the base and 51.2% in the bull; in FY36 46.9% and 39.0%. Bull chips 67.1M in FY31 and 69.5M in FY36. 113 of 113 checks pass, no formula errors.

---

# AMBQ spot check of key inputs (24 December 2026)

XBRL rows were read from `shared/data/raw/facts_AMBQ.json`. I opened the pages cited in rows 12, 13, 15 and 16 myself, through a web reader that returns text, not the original file. US$ millions unless stated.

| # | Input | Model | Filing | Source | Match |
|---|---|---|---|---|---|
| 1 | Sales, Q3 26 | 38.138 | 38.138 | XBRL RevenueFromContractWithCustomerExcludingAssessedTax, 10-Q 0001193125-26-455152 | Yes |
| 2 | Sales, nine months 2026 | 25.060 + 33.901 + 38.138 = 97.099 | 97.099 | Same tag, year to date | Yes |
| 3 | Gross profit, Q3 26 | 17.823 | 17.823 | XBRL GrossProfit | Yes |
| 4 | Operating loss, Q3 26 | -10.028 | -10.028 | XBRL OperatingIncomeLoss | Yes |
| 5 | Stock compensation, nine months 2026 | 3.362 + 3.557 + 4.017 = 10.936 | 10.936 | XBRL ShareBasedCompensation | Yes |
| 6 | Operating cash flow, Q3 26 | -4.704 | -25.382 less -20.678 = -4.704 | XBRL, nine months less six months | Yes |
| 7 | Cash, 30 Sept 2026 | 363.452 | 363.452 | XBRL CashAndCashEquivalentsAtCarryingValue | Yes |
| 8 | Inventory, 30 Sept 2026 | 30.051 | 30.051 | XBRL InventoryNet | Yes |
| 9 | Equity, 30 Sept 2026 | 405.377 | 405.377 | XBRL StockholdersEquity | Yes |
| 10 | Plant plus licences, 30 Sept 2026 | 13.325 | 4.497 + 8.828 = 13.325 | XBRL PropertyPlantAndEquipmentNet and IntangibleAssetsNetIncludingGoodwill | Yes. The model holds them as two classes |
| 11 | Capital spending, FY25 (plant plus licences) | 7.443 | 7.443 used in investing | XBRL NetCashProvidedByUsedInInvestingActivities. Plant spending alone is not tagged | Yes, by construction |
| 12 | China sales, Q3 26 | 6.61 | 6.606 | 10-Q customer note, R9.htm | Yes |
| 13 | Customer shares, Q3 26 | 27.1%, 19.8%, 16.2%, 16.1% | 27.1%, 19.8%, 16.2%, 16.1% | R9.htm. The filing gives no names | Yes |
| 14 | Common shares (millions) | 24.517 at 30 Sept 2026 | 24.516643 | 10-Q. The cover shows 24.880872 at 6 Nov 2026; see the Shares tab for why I use September | Yes |
| 15 | Q4 26 sales guidance | 43.5 to 44.5 | 43.5 to 44.5 | Q3 26 release, ambq-ex99_1.htm | Yes |
| 16 | Insider sales, 2026 | 774,296 shares, 46.84 | 774,296 shares, 46.84 | FMP insider data (secondary); 27 of 32 Form 4s read on sec.gov for plan and tax notes | Yes |

## Plugs and fixes in the history

- **Capital spending.** XBRL tags only licence purchases, so the standard history showed zero. Investing cash flow holds nothing except plant and licences, so I use it with the sign changed.
- **IPO cash.** The $102.672M came in during Q3 2025. The tag appears only in the full-year filing, so the standard history put it in Q4. I moved it. Financing cash flow is unchanged in both quarters.
- **March 2025 balance sheet.** Never in a 10-Q. The figures come from FMP (secondary). Cash (61.418) agrees with XBRL. So does equity (78.433), which is common equity of -299.717 plus preferred stock of 378.150 as tagged at December 2024.
- **FY2023.** No XBRL. Income statement from the prospectus through the dossier; balance sheet and cash flow from FMP (secondary). They balance and the cash movement ties.
- **"Debt and other financing"** in FY2023 and FY2024 is almost all preferred stock.
- **Country split, Q2 2026.** The Q2 filing showed US 26.39 and other 2.88. The nine-month table less Q1 and Q3 gives US 28.92 and other 0.35. About 2.5 moved to the US. China did not change.
