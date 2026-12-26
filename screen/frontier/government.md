# Follow the government's money (26 December 2026)

**Answer: the idea fails its own test, so rising awards are not a reason to buy.** Small companies whose awards jumped did no better than like companies over three years, and worse over five.

It still turned up one new name worth a full study: **Rank One Computing**, a tiny face-matching firm. Its money from Washington went from $3.3M to $12.3M in a year, while the shares fell 38%. The price is inside my rough range, but only if I trust my odds. Cerus is also inside its range, but it is not a "many times larger" company. The other three are too dear or just above.

These are quick sums, not models. Later sales, margins and odds are my guesses. Inputs are in [government.csv](government.csv).

## Does following the money work?

I took the past companies in [calibration.csv](calibration.csv) and looked up their awards before each start date, 2012 to 2023. "Jump" means the last year was at least 1.5 times the two years before, and the rise was at least 2% of market value.

| Test | Cases | Middle return | Like companies | Average return | Like companies | Beat them |
|---|---|---|---|---|---|---|
| Jump, 3 years | 25 (19 companies) | −27% | −30% | +5% | +19% | 48% |
| Jump, 5 years | 23 | −45% | −35% | −13% | +44% | 39% |
| Jump, and price not yet up, 3 years | 11 | −32% | −33% | −12% | +20% | 55% |
| Awards 10% or more of value, 3 years | 12 (11 companies) | +47% | −15% | +80% | +46% | 83% |

- **It fails.** About half beat their group, like a coin toss. One in 25 tripled in three years. One in three lost half.
- **One hint:** awards that are large against value did better. But 12 cases is too few, and the edge in the average was gone after five years.
- **A looser test was worse.** With a rise of only 1% of value, 32% beat their group (37 cases). I tried this after seeing the first result.
- **Limits:** most cases are drug makers. Two-year returns are not in our file. The past awards miss money paid through industry groups.

## How many I looked at

I wrote the rule down before I read any award total. Awards are money actually obligated, for the government year from October to September. FY2026 ended on 30 September 2026. Sources: [USAspending](https://www.usaspending.gov/search), plus [an open copy of Pentagon "other transaction" deals](https://huggingface.co/datasets/abigailhaddad/ota-watch), which USAspending leaves out.

| Step | Number |
|---|---|
| [US-listed shares](https://stockanalysis.com/stocks/) | 5,300 |
| Worth about $55M to $20.5B | 3,682 |
| Dropped: banks, property, shells | 1,101 |
| Dropped: run from other countries | 458 |
| Dropped: ordinary industries | 856 |
| **Left; a program searched each name in the award data** | **1,267** |
| With awards of note | 345 |
| Large enough against value; read by eye | 196 |
| Passed on a jump, or on size | 24 and 8 |
| Shown below | 13 |

**Why the rest fell out:** no awards (922), awards too small to matter (149), mature firms, ordinary goods and services, drug and vaccine stockpiles that come and go, a price that already doubled, or a wrong match. Wrong matches were common: "Orion", "Eastern" and "Merlin" each caught another company's money.

## The names

Prices are the close of 24 December. Awards are in $M for FY2023 / 2024 / 2025 / 2026. The rise compares FY2026 with the average of the two years before.

| Name | Price; past year | Market value | Awards, $M | Rise, and share of value |
|---|---|---|---|---|
| [Rank One Computing](https://stockanalysis.com/stocks/roc/statistics/) (ROC): software that matches faces and fingerprints, and sorts video evidence | [$3.80](https://stockanalysis.com/api/symbol/s/roc/history?range=1Y&period=Daily); -38% since its February listing | $92M (my estimate) | 6.6 / 3.1 / 3.3 / 12.3 | +9.1 = +9.9% |
| [Spire Global](https://stockanalysis.com/stocks/spir/statistics/) (SPIR): small satellites that measure weather with radio signals | [$8.12](https://stockanalysis.com/api/symbol/s/spir/history?range=1Y&period=Daily); -1% | $342M (with stock awards) | 11.2 / 33.6 / 15.9 / 23.8 | -1.0 = -0.3% |
| [Cerus](https://stockanalysis.com/stocks/cers/statistics/) (CERS): a light treatment that kills germs in donated blood | [$2.46](https://stockanalysis.com/api/symbol/s/cers/history?range=1Y&period=Daily); +19% | $534M (my estimate) | 45.6 / 32.5 / 7.8 / 33.7 | +13.5 = +2.5% |
| [Redwire](https://stockanalysis.com/stocks/rdw/statistics/) (RDW): drones, solar wings and parts for spacecraft | [$6.32](https://stockanalysis.com/api/symbol/s/rdw/history?range=1Y&period=Daily); -19% | $1,605M (stock awards MISSING) | 18.6 / 19.0 / 28.1 / 58.5 | +35.0 = +2.2% |
| [Kopin](https://stockanalysis.com/stocks/kopn/statistics/) (KOPN): tiny screens for soldiers' sights and helmets | [$2.80](https://stockanalysis.com/api/symbol/s/kopn/history?range=1Y&period=Daily); +14% | $536M (with stock awards) | 0.1 / 0.4 / 17.4 / 18.9 | +10.0 = +1.9% |
| [Cognition Therapeutics](https://stockanalysis.com/stocks/cgtx/statistics/) (CGTX): a pill for dementia | [$0.681](https://stockanalysis.com/api/symbol/s/cgtx/history?range=1Y&period=Daily); -53% | $68M (my estimate) | 8.5 / 13.1 / 12.0 / 16.5 | +4.0 = +5.8% |
| [Palladyne AI](https://stockanalysis.com/stocks/pdyn/statistics/) (PDYN): software that lets robots and drones work together | [$3.07](https://stockanalysis.com/api/symbol/s/pdyn/history?range=1Y&period=Daily); -37% | $187M (at most) | 4.7 / 4.0 / 2.2 / 5.3 | +2.2 = +1.2% |
| [QuickLogic](https://stockanalysis.com/stocks/quik/statistics/) (QUIK): chips that can be rewired after they are made | [$13.25](https://stockanalysis.com/api/symbol/s/quik/history?range=1Y&period=Daily); +107% | $249M (basic) | 14.9 / 5.3 / 8.0 / 13.0 | +6.4 = +2.6% |
| [Velo3D](https://stockanalysis.com/stocks/velo/statistics/) (VELO): 3D printers for metal rocket parts | [$2.50](https://stockanalysis.com/api/symbol/s/velo/history?range=1Y&period=Daily); -83% | $81M (basic) | 0.7 / 0.0 / 0.0 / 5.2 | +5.2 = +6.4% |
| [Amaero](https://stockanalysis.com/stocks/amro/statistics/) (AMRO): metal powders for very hot parts | [$6.24](https://stockanalysis.com/api/symbol/s/amro/history?range=1Y&period=Daily); +41% since October | $184M (basic) | 0.0 / 0.1 / 0.0 / 4.5 | +4.5 = +2.4% |
| [Elroy Air](https://stockanalysis.com/stocks/elry/statistics/) (ELRY): large cargo drones | [$2.62](https://stockanalysis.com/api/symbol/s/elry/history?range=1Y&period=Daily); -73% since February | $304M (basic) | 1.2 / 1.8 / -0.2 / 5.1 | +4.3 = +1.4% |
| [Aeluma](https://stockanalysis.com/stocks/almu/statistics/) (ALMU): light chips made on large wafers | [$4.92](https://stockanalysis.com/api/symbol/s/almu/history?range=1Y&period=Daily); -69% | $95M (basic) | 0.0 / 3.0 / 5.5 / 4.8 | +0.6 = +0.6% |
| [Nth Cycle](https://stockanalysis.com/stocks/nth/statistics/) (NTH): recovers battery metals with electricity | [$3.23](https://stockanalysis.com/api/symbol/s/nth/history?range=1Y&period=Daily); -69% since 4 December | $272M (basic) | 2.0 / 0.3 / 0.0 / 0.0 | -0.1 = -0.1% |

Eight of the 13 do not pass the rule in full. Spire comes in on new contracts not yet booked. Cognition, Palladyne, Elroy, Aeluma and Nth Cycle miss the size or the jump. QuickLogic and Amaero have a price that already rose. I show them because they came close. Kopin passes only by a hair.

| Name | Cash and use | Sales, last 12 months | What the awards hang on | Next dated event |
|---|---|---|---|---|
| Rank One Computing | [$7.5M; used $9.5M in 9 months](https://finviz.com/news/422139/roc-delivers-record-quarterly-revenue-of-80-million-in-the-third-quarter-2026-up-50-yoy-achieves-quarterly-profitability) | [$19.1M](https://stockanalysis.com/stocks/roc/statistics/); [9 months +16%](https://finviz.com/news/422139/roc-delivers-record-quarterly-revenue-of-80-million-in-the-third-quarter-2026-up-50-yoy-achieves-quarterly-profitability) | Two contracts: [Justice $7.4M](https://www.usaspending.gov/award/CONT_AWD_15JPSS26F00001694_1501_47QTCA26D003Z_4732), [Navy $4.9M](https://www.usaspending.gov/award/CONT_AWD_N0001425C1111_9700_-NONE-_-NONE-) | Justice option year, 22 September 2027 |
| Spire Global | [$78M; used $77M in 9 months](https://www.sec.gov/Archives/edgar/data/0001816017/000162828026072744/spir-20260930xexx991.htm) | [$67.7M](https://stockanalysis.com/stocks/spir/statistics/); [Q3 +42%](https://www.sec.gov/Archives/edgar/data/0001816017/000162828026072744/spir-20260930xexx991.htm) | Nearly all one agency, [NOAA](https://www.usaspending.gov/award/CONT_AWD_1332KP26F0082_1330_1305M426D0017_1330) | [Adjusted profit goal, first half 2027](https://finviz.com/news/420760/spire-global-misses-q3-estimates-and-delays-profitability-target-as-noaa-contract-wins-support-a-2027-growth-outlook) |
| Cerus | [$57M, debt $63.5M; about break-even](https://www.sec.gov/Archives/edgar/data/0001020214/000119312526443646/cers-ex99_1.htm) | [$226.6M](https://stockanalysis.com/stocks/cers/statistics/); [9 months +11%](https://www.sec.gov/Archives/edgar/data/0001020214/000119312526443646/cers-ex99_1.htm) | [One health-reserve (BARDA) contract](https://www.usaspending.gov/award/CONT_AWD_75A50124C00046_7505_-NONE-_-NONE-), but only about 10% of sales | [Red cell report about first half 2027; Europe late 2027](https://finviz.com/news/413761/cerus-beats-on-breakeven-quarter-and-lands-redes-win-but-slowing-growth-and-two-regulatory-slips-muddy-the-story) |
| Redwire | [$489M](https://www.sec.gov/Archives/edgar/data/0001819810/000181981026000142/rdw-20260930.htm); [used $137M in a year](https://stockanalysis.com/stocks/rdw/statistics/) | [$431.9M](https://stockanalysis.com/stocks/rdw/statistics/); [9 months +43%, partly bought](https://www.sec.gov/Archives/edgar/data/0001819810/000181981026000142/rdw-20260930.htm) | [DARPA low-orbit satellite](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HR00112490354+9700+) and [Army drones](https://www.usaspending.gov/award/CONT_AWD_W58RGZ26F0333_9700_W58RGZ26G0006_9700): two thirds | [NASA moon base work to January 2028](https://www.usaspending.gov/award/CONT_AWD_80MSFC27F0007_8000_80MSFC27D0001_8000) |
| Kopin | [$51M, half locked for a lawsuit; about break-even before capex](https://www.sec.gov/Archives/edgar/data/0000771266/000149315226050970/ex99-1.htm) | [$49.8M](https://stockanalysis.com/stocks/kopn/statistics/); [Q3 +52%](https://www.sec.gov/Archives/edgar/data/0000771266/000149315226050970/ex99-1.htm) | [One Army screen program](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=W519TC2592017+9700+) | [Color screen production, mid-2027](https://www.sec.gov/Archives/edgar/data/0000771266/000149315226050970/ex99-1.htm) |
| Cognition Therapeutics | [$31.5M, lasts into Q4 2027](https://finviz.com/news/416554/cognition-therapeutics-reports-financial-results-for-the-third-quarter-2026-and-provides-business-update) | none | [One NIH grant](https://www.usaspending.gov/award/ASST_NON_R01AG065248_075), ends 31 May 2027 | [Early Alzheimer's trial, second half 2027](https://finviz.com/news/416554/cognition-therapeutics-reports-financial-results-for-the-third-quarter-2026-and-provides-business-update) |
| Palladyne AI | [$47M; will use about $36M in 2026](https://www.sec.gov/Archives/edgar/data/0001826681/000119312526454410/pdyn-ex99_1.htm) | [$19.5M](https://stockanalysis.com/stocks/pdyn/statistics/); [2026 guide $25M to 27M, mostly bought](https://www.sec.gov/Archives/edgar/data/0001826681/000119312526454410/pdyn-ex99_1.htm) | [One Air Force contract](https://www.usaspending.gov/award/CONT_AWD_FA857123C0042_9700_-NONE-_-NONE-): over half | That contract ends 26 September 2027 |
| QuickLogic | [$19.2M; about break-even](https://stockanalysis.com/stocks/quik/statistics/) | [$19.4M](https://stockanalysis.com/stocks/quik/statistics/); [Q3 +153%](https://stockanalysis.com/stocks/quik/revenue/) | [One radiation-proof chip program](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=W52P1J2293010+9700+) | That program ends 28 July 2028 |
| Velo3D | [$76M, debt $89M; used $67M in a year](https://stockanalysis.com/stocks/velo/statistics/) | [$64.4M](https://stockanalysis.com/stocks/velo/statistics/); [Q3 +50%](https://stockanalysis.com/stocks/velo/revenue/) | [One Pentagon program](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HQ0845269E002+9700+) | Program step ends 30 June 2027 |
| Amaero | [$13M, debt $31M; used $44M in a year](https://stockanalysis.com/stocks/amro/statistics/) | [$12.6M](https://stockanalysis.com/stocks/amro/statistics/); [Q3 +52%](https://stockanalysis.com/stocks/amro/revenue/) | [One contract](https://www.usaspending.gov/award/CONT_AWD_SP470126C0080_9700_-NONE-_-NONE-) | It ends 31 August 2027 |
| Elroy Air | [$65M; used $8M in a year](https://stockanalysis.com/stocks/elry/statistics/) | [$5.5M](https://stockanalysis.com/stocks/elry/statistics/); growth MISSING | [One Army contract](https://www.usaspending.gov/award/CONT_AWD_W911QX26CA016_9700_-NONE-_-NONE-) | It ends 18 August 2027 |
| Aeluma | [$54M; used $5M in a year](https://stockanalysis.com/stocks/almu/statistics/) | [$3.6M](https://stockanalysis.com/stocks/almu/statistics/); [last quarter -59%](https://stockanalysis.com/stocks/almu/revenue/) | Several small research contracts | No date found: MISSING |
| Nth Cycle | [$11M, debt $42M; used $14M in a year](https://stockanalysis.com/stocks/nth/statistics/) | [$0.8M](https://stockanalysis.com/stocks/nth/statistics/); growth MISSING | [Chosen for $100M](https://www.energy.gov/cmei/manufacturing/battery-manufacturing-and-recycling-grants) by the Energy Department on 20 August. Nothing obligated | Signing of that grant: no date |

## The best five

Values are per share, in today's money. The odds are my guess that the business works at all. I gave no bonus for rising awards, because the test failed.

| Name | Price | If it fails | Works, stays small | Works, gets big | Odds it works | Start-buying range | Price against top | Result |
|---|---|---|---|---|---|---|---|---|
| Rank One Computing | $3.80 | $0.80 | $5.17 | $15.87 | 40% | **$3.02 to 4.40** | −14% | Inside |
| Cerus | $2.46 | $0.80 | $2.45 | $4.89 | 75% | **$1.99 to 2.97** | −17% | Inside |
| Spire Global | $8.12 | $1.50 | $7.75 | $20.69 | 50% | **$5.11 to 7.54** | +8% | Just above |
| Redwire | $6.32 | $1.90 | $4.30 | $10.33 | 50% | **$3.15 to 4.42** | +43% | Too dear |
| Kopin | $2.80 | $0.40 | $0.87 | $3.60 | 35% | **$0.70 to 0.98** | +187% | Too dear |

**1. Rank One Computing. Worth a full study, as a small bet.** In September the Justice Department picked it to sort digital evidence for prosecutors: [$7.4M booked, $64.3M if every option to 2034 is used](https://www.usaspending.gov/award/CONT_AWD_15JPSS26F00001694_1501_47QTCA26D003Z_4732). It also has [$7.9M of Navy work](https://www.usaspending.gov/award/CONT_AWD_N0001425C1111_9700_-NONE-_-NONE-). Last quarter was [its first profit since listing](https://finviz.com/news/422390/roc-posts-record-quarter-and-a-profit-on-federal-wins-but-a-lumpy-license-rising-costs-and-falling-cash-test-the-inflection-story). The big case needs $120M of sales in 2031, six times today.
- **Strongest reason against:** money. It has [$7.5M of cash and used $9.5M in nine months](https://finviz.com/news/422139/roc-delivers-record-quarterly-revenue-of-80-million-in-the-third-quarter-2026-up-50-yoy-achieves-quarterly-profitability), and much of its profit came from [one license of about $2M](https://finviz.com/news/422390/roc-posts-record-quarter-and-a-profit-on-federal-wins-but-a-lumpy-license-rising-costs-and-falling-cash-test-the-inflection-story). The Justice work earns [about 56% gross margin, not 90%](https://finviz.com/news/422390/roc-posts-record-quarter-and-a-profit-on-federal-wins-but-a-lumpy-license-rising-costs-and-falling-cash-test-the-inflection-story). It will probably sell shares.
- A press report says one contract is worth $51M. [The company says $5.1M](https://finviz.com/news/422139/roc-delivers-record-quarterly-revenue-of-80-million-in-the-third-quarter-2026-up-50-yoy-achieves-quarterly-profitability).

**2. Cerus. Inside the range, but no full study for this list.** The government is paying for its next product, clean red blood cells: [$65.4M booked of up to $209M](https://www.usaspending.gov/award/CONT_AWD_75A50124C00046_7505_-NONE-_-NONE-). The main trial [worked](https://www.sec.gov/Archives/edgar/data/0001020214/000119312526443646/cers-ex99_1.htm). But I need $480M of sales in 2031 to double the price. That is a decent company, not a many-times one.
- **Strongest reason against:** growth has [slowed from 24% to 10% in three quarters](https://finviz.com/news/413761/cerus-beats-on-breakeven-quarter-and-lands-redes-win-but-slowing-growth-and-two-regulatory-slips-muddy-the-story), and both key approvals slipped.

**3. Spire Global. Look again below $7.50.** The weather agency NOAA gave it a [$33.2M data order](https://www.sec.gov/Archives/edgar/data/0001816017/000162828026072744/spir-20260930xexx991.htm) and a [$27.9M sensor contract](https://www.satellitetoday.com/government-military/2026/08/26/noaa-contracts-muon-space-weather-stream-and-spire-for-tmate-project/). Only [$16.6M of the first](https://www.usaspending.gov/award/CONT_AWD_1332KP26F0082_1330_1305M426D0017_1330) is booked, and I found nothing booked for the second. Together they are 18% of its value. It guides to [$96M to $106M of sales in 2027](https://www.sec.gov/Archives/edgar/data/0001816017/000162828026072744/spir-20260930xexx991.htm), up from $75M to $80M.
- **Strongest reason against:** it [used $77M in nine months and has $78M](https://www.sec.gov/Archives/edgar/data/0001816017/000162828026072744/spir-20260930xexx991.htm). It has [missed its break-even date, and faces a subpoena from the market regulator](https://finviz.com/news/420760/spire-global-misses-q3-estimates-and-delays-profitability-target-as-noaa-contract-wins-support-a-2027-growth-outlook).

**4. Redwire. No.** Awards more than doubled to $58.5M, and [orders in hand reached $620M](https://finviz.com/news/416076/redwire-corporation-reports-third-quarter-2026-financial-results-expands-backlog-achieves-record-gross-margins). But the rise is only 2% of its value.
- **Strongest reason against:** share sales. It [sold 40 million new shares in nine months](https://www.sec.gov/Archives/edgar/data/0001819810/000181981026000142/rdw-20260930.htm), and still loses money.

**5. Kopin. No.** The Army has now put [$34.0M](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=W519TC2592017+9700+) into its color screens. Without that money, [product sales fell](https://www.sec.gov/Archives/edgar/data/0000771266/000149315226050970/ex99-1.htm) from $10.7M to $8.8M last quarter.
- **Strongest reason against:** price. Even odds of 70% leave it 88% above the range.

## How far the answer bends

| Change | Rank One | Cerus | Spire | Redwire | Kopin |
|---|---|---|---|---|---|
| Base: price against range top | −14% | −17% | +8% | +43% | +187% |
| Odds halved | +43% | +27% | +75% | +91% | +290% |
| Big case half as likely | +4% | −7% | +26% | +58% | +245% |

For Rank One, odds of 30% in place of 40% put the price 8% above the range. Sales 20% lower put it 4% above. So it is a fair price, not a bargain.

## New facts on names we follow

Awards in $M for FY2023 / 2024 / 2025 / 2026, with owned companies added for every year, also before they were bought. "Share" is FY2026 against market value.

| Name | Awards | Share | What the data shows | Changes a model? |
|---|---|---|---|---|
| Centrus | 50.0 / 85.0 / 198.3 / 915.9 | 55.8% | [The whole $900M plant award](https://www.usaspending.gov/award/CONT_AWD_89243226FNE400212_8900_89243225DNE000022_8900) was booked on 1 July. It no longer waits on yearly budgets, though it is still paid by milestone. That is 55% of market value. Our idea page knew the award, not this | Raises the case for a study, once the lease and total cost are known |
| Silex (laser uranium) | 0.4 / 0.1 / 0.5 / 28.4 | MISSING | [The US$28.4M grant to its venture is signed](https://www.usaspending.gov/award/ASST_NON_DENE0009559_089): 29 June 2026 to 28 June 2029. Our research file says it found no signed contract | **Yes: a fact to update** |
| HawkEye 360 | 13.2 / 10.8 / 7.1 / 38.3 | 1.8% | Up more than fivefold on Navy data orders. But two yearly orders of about $10M fell in one government year (1 October and 14 September), so the true rise is smaller: [a new $12.5M order in May](https://www.usaspending.gov/award/CONT_AWD_N6600126F8825_9700_N6600125D0065_9700), [$10.8M in September](https://www.usaspending.gov/award/CONT_AWD_N6600126F9286_9700_N6600125D0065_9700). Our page says the US core is shrinking | **Look again** at the US sales line |
| Amprius | -0.1 / 1.4 / 12.0 / 28.3 | 2.3% | [$22.3M Army grant, September](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=W519TC269A416+9700+) | No. The model has it |
| Rocket Lab (with units bought) | 52.4 / 220.5 / 192.6 / 579.9 | 1.6% | [$109.9M on a $397M satellite order](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=FA24012690020+9700+) in July; the tracking satellites add more | No. Orders known; most of the money is now arriving |
| Voyager | 42.9 / 34.3 / 18.8 / 64.9 | 4.5% | [A $22.4M Pentagon order in August](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HY02332690030+9700+) to its Nanoracks unit, named only "Birdcage and Waldos", and [a DARPA rocket motor program](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HR00112590239+9700+). NASA station money paid through partnership deals is not in this data | **Check:** I found no mention of the $22.4M order in our files |
| Hyliion | 0.0 / 14.1 / 8.2 / 45.1 | 12.2% | [$41.7M Navy contract](https://www.usaspending.gov/award/CONT_AWD_N0001426C1309_9700_-NONE-_-NONE-), 12% of market value | No. The model has it |
| Firefly (with units bought) | 164.3 / 164.4 / 246.0 / 327.2 | 9.5% | Up a third, on NASA Moon cargo and Pentagon work | Small |
| Intuitive Machines (with units bought) | 98.3 / 267.5 / 132.9 / 200.3 | 8.6% | Back to the 2024 level, not above it | Small |
| Infleqtion | 7.2 / 15.1 / 23.6 / 28.0 | 1.3% | [One NASA contract](https://www.usaspending.gov/award/CONT_AWD_80NSSC24CA177_8000_-NONE-_-NONE-) gave $20M of it | No. The model names this risk |
| Quantinuum | 0.0 / 0.0 / 3.0 / 15.3 | 0.1% | [$8.35M more from DARPA in September](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HR00112590127+9700+). Tiny against its value | No |
| AST SpaceMobile | 0.0 / 0.0 / 0.0 / 18.5 | 0.2% | [First direct Pentagon money, $18.5M](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=FA24012490079+9700+). Tiny against its value | No |
| BWX Technologies | 228.3 / 196.4 / 306.3 / 637.4 | 4.9% | [The defense enrichment pilot plant](https://www.usaspending.gov/award/CONT_AWD_89233125FNA400743_8900_89233125DNA000068_8900) took $200M in the year. Navy reactor work seems not to show here | No |
| Karman | 62.7 / 99.9 / 77.9 / 97.4 | 1.9% | Up a quarter, on one $21.0M Air Force order | No |
| Ondas (with Mistral, bought) | -0.1 / 0.7 / 59.7 / 278.7 | 9.1% | [$190.8M Army order for attack drones](https://www.usaspending.gov/award/CONT_AWD_W91CRB26FA027_9700_W91CRB25DA009_9700), won by the bought firm. [Another firm, UVision, designs those drones](https://defence-industry.eu/u-s-army-awards-982-million-multi-year-contract-to-mistral-and-uvision-for-hero-120-systems/), so the profit is shared | Judged before; award is new here |
| Novocure | 6.4 / 8.7 / 8.2 / 12.8 | 0.8% | Purchases by veterans' hospitals, up by half | Small |
| Tempus AI | 1.4 / 10.1 / 18.5 / 30.6 | 0.3% | Veterans and health-institute testing, up two thirds | Small |
| IperionX | 0.0 / 12.7 / 43.8 / 16.1 | 3.6% | Peak was 2025 | No |
| Planet Labs | 25.4 / 7.1 / 60.0 / 21.8 | 0.5% | **Fell by almost two thirds** after a big 2025. The new year has $14.6M so far | **Check** US government growth |
| Joby | 42.6 / 25.0 / 11.2 / 11.8 | 0.3% | Flat and tiny. Not a business yet | No |
| BlackSky | 3.5 / 5.0 / 7.5 / 8.1 | 1.1% | Slow growth. Spy-agency contracts may be hidden | No |
| York Space Systems | 216.5 / 472.7 / 286.6 / 214.8 | 38.3% | **Falling for two years**: 473, 287, 215 | A warning for the in-range call in famous.md |
| Aevex | 457.8 / 151.7 / 676.9 / 181.3 | 7.4% | **Fell by nearly three quarters** | Fits our pass |

- **Elmet:** $450M of its $485.6M is [marked as a purchase of shares by the government](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HQ0034269E121+9700+), not sales.
- **NuScale, Lightbridge, ASP Isotopes, Eos, Standard Nuclear and Unusual Machines:** nothing booked in FY2026.

## Why not others

- **Cognition:** the grant pays for one trial and ends in May 2027. [The next trial has no money yet](https://finviz.com/news/417182/cognition-therapeutics-narrows-loss-and-lands-fda-alignment-on-a-leaner-dlb-phase-3-but-the-pivotal-trial-is-still-unfunded).
- **Velo3D** passed the rule. But it keeps 12 cents of each sales dollar, and used $67M in a year.
- **Nth Cycle:** being chosen is not being paid. Look again when the grant is signed.
- **Avita and Vericel** (skin for burns) had large stockpile orders. Avita's price is already up more than fivefold. Vericel is mature.
- **Scynexis** (a drug against resistant fungus) won a large contract in September, but is worth less than $60M.

## Weak spots

- **Pentagon data comes about 90 days late.** July to September may still rise.
- **Not covered:** secret contracts, work done under a bigger contractor, NASA partnership deals, and health-agency "other transactions". Pentagon money paid through industry groups is often booked under the group's name. A company can look poor here and not be.
- **Energy Department loans** are not in the totals. I checked grants and named selections, not each loan.
- **Awards are matched by name.** I read the finalists' awards one by one, but not all 345. A missed subsidiary makes a total too low.
- **Share counts:** option prices for Rank One and Cerus are my estimates. Redwire's stock awards are MISSING. For Palladyne I counted every award.
- **Rank One's quarterly report** was cut short when I read it. I did not see its statement on how long cash lasts.
- Eight names in the full list still have totals that do not match between two ways of counting. All are large and mature, such as Parsons and Lumen.
