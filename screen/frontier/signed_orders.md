# Signed work not yet delivered (26 December 2026)

**Answer: nothing here to buy, and signed work alone is not proven as a sign.** In the past it beat like companies on average, but only 47% of the cases beat their group after three years. Most of the extra came from a few winners, above all Rocket Lab.

Today the sign points mostly at one theme: firms that build power or rent out chips for AI data centers. Their signed work has jumped, and their shares have fallen by half or more. That is a real gap, but the orders come from a few customers, earn thin margins or need heavy borrowing. **None is a true "sci-fi" company. I would give none a place today.** Fluence is the one to look at again, after its first 2027 sales goal on 3 February.

US rules make companies report "remaining performance obligations": signed contracts still to be turned into sales. I call it signed work. The values below are quick sums, not models. Later sales, margins and odds are my guesses. All inputs are in [signed_orders.csv](signed_orders.csv).

## Does signed work predict the share price?

The rule, fixed before I read any number: sales of $5M to $500M, signed work up 50% or more in a year, and signed work at least equal to a year of sales. Starts are 31 March.

**First test, on the past companies in [calibration.csv](calibration.csv): cannot be decided.** Only 6 cases (5 companies) fit. All 6 beat their group's middle after three years, but Rocket Lab is two of them. The only case old enough for five years, Plug Power, lost 62%.

**Second test, on companies from all industries.** I added it after seeing how few cases the first had. It covers starts in 2020 to 2025, against 276 randomly drawn cases that also report signed work, matched by start year and by software or not.

| After | Cases | Middle return | Like companies | Average | Like companies | Average without the best one | Beat their group | Beat the small-stock index |
|---|---|---|---|---|---|---|---|---|
| 1 year | 49 | +9% | −3% | +47% | +11% | +29% | 59% | 51% |
| 2 years | 43 | +11% | +2% | +69% | +15% | +36% | 56% | 51% |
| 3 years | 38 | +2% | −7% | +66% | +27% | +27% | 47% | 47% |

- **It fails my own bar.** I asked for a better average, a better middle, and half of the cases ahead, in both halves of the period. After three years fewer than half were ahead. In 2020 and 2021 the average was worse than the group (+35% against +71%).
- **One hint, found afterward:** outside software it looked better. After three years, 21 cases had a middle return of +66% against 0%, and 62% beat their group. Software did worse than its group. I did not plan this split, so it needs new data.
- **Space did best:** 5 cases, 4 companies, all ahead. That is mostly the 2023 to 2026 space boom.
- **Bad losses still happen:** 18% lost half or more in three years.
- **Your 5 to 10 years are not tested.** Fast growth in signed work alone, whatever its size, had 11 five-year cases. Their middle loss was 79%, against 54% for the group.
- **Dead companies are partly missing.** Of 56 signal cases, 4 have no price and 3 cost under $1 at the start, so I left them out. In the control group 32 have no usable price. The bankrupt and bought ones I found are in, through the SEC's [failed-delivery price files](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data).
- The SEC file keeps the last reported number for each date, so a few past figures may have been corrected later.

## How many I read

Source: the SEC's [file for all companies at once](https://data.sec.gov/api/xbrl/frames/us-gaap/RevenueRemainingPerformanceObligation/USD/CY2026Q3I.json).

| Step | Number |
|---|---|
| US-listed shares worth about $55M to $20.5B | 3,682 |
| Of these, report signed work as one plain total | 476 |
| Of these, in a frontier industry or with frontier words in the description | 242 |
| Dropped: grew under 50% in a year | 164 |
| Dropped: small against both sales and value | 37 |
| **Left** | **41** |
| Also read by eye: 9 near misses, 12 from other industries, 32 with a jump in customer prepayments only | 53 |
| Filings or company reports opened | about 17 |
| Shown below | 11 |

**So I read 94 names one by one.** Of the 41, 6 had a share price up 25% or more, 23 did not, and 12 have been listed for under a year. Four things threw names out:

- **A new way of counting.** [Karman's](https://www.sec.gov/Archives/edgar/data/2040127/000119312526450476/R11.htm) signed work seems to rise from $536M to $1.5B. But it now also counts contracts under a year. On the new count it was already $668M in December, and it bought a company in August.
- **Bought work.** Intuitive Machines, Terex and in part IonQ and Voyager.
- **A wrong label.** Super Micro's figure is only customer prepayments.
- **Ordinary or mature:** shipbuilders, builders, generators, phone and software firms.

**A large gap:** 1,025 of the 1,267 frontier names give no plain total. Many have no contracts at all. Others split the number by year, or report under foreign rules. Names such as AST SpaceMobile and Ouster are therefore not judged here. For them the figure is MISSING, not zero.

## The names

Prices are the close of 24 December. Value is times the count of shares named.

| Name | Price; past year | Market value | Signed work, $M: Dec 2024 / Dec 2025 / Sep 2025 / Sep 2026 | Times sales; times value |
|---|---|---|---|---|
| Energy Vault (NRGV): builds battery sites and power systems, now mostly for AI data centers | [$3.34](https://stockanalysis.com/api/symbol/s/nrgv/history?range=1Y&period=Daily); -33% | $753M (full, my count) | [42 / 145 / 280 / 670](https://data.sec.gov/api/xbrl/companyconcept/CIK0001828536/us-gaap/RevenueRemainingPerformanceObligation.json) | 3.3; 0.9 |
| Fluence (FLNC): sells giant batteries that steady the power grid | [$6.45](https://stockanalysis.com/api/symbol/s/flnc/history?range=1Y&period=Daily); -67% | $1.2B (full, both share classes) | [5,100 / 5,500 / 5,300 / 8,900](https://data.sec.gov/api/xbrl/companyconcept/CIK0001868941/us-gaap/RevenueRemainingPerformanceObligation.json) | 3.8; 7.3 |
| WhiteFiber (WYFI): rents out AI chips and data centers | [$8.14](https://stockanalysis.com/api/symbol/s/wyfi/history?range=1Y&period=Daily); -53% | $333M (after 5.9M shares it gets back) | [MISSING / 930 / 10 / 729](https://data.sec.gov/api/xbrl/companyconcept/CIK0002042022/us-gaap/RevenueRemainingPerformanceObligation.json) | 7.5; 2.2 |
| ERock (EROC): gas generators beside data centers and shops | [$8.77](https://stockanalysis.com/api/symbol/s/eroc/history?range=1Y&period=Daily); -53% since June listing | $2.4B (with other share classes) | [MISSING / MISSING / MISSING / 1,800](https://data.sec.gov/api/xbrl/companyconcept/CIK0002110029/us-gaap/RevenueRemainingPerformanceObligation.json) | 6.5; 0.8 |
| Applied Aerospace (AADX): light structures for rockets, missiles and aircraft | [$8.57](https://stockanalysis.com/api/symbol/s/aadx/history?range=1Y&period=Daily); -55% since June listing | $1.5B (basic plus my 2% allowance) | [MISSING / MISSING / MISSING / 1,041](https://data.sec.gov/api/xbrl/companyconcept/CIK0002118195/us-gaap/RevenueRemainingPerformanceObligation.json) | 1.6; 0.7 |
| QumulusAI (QMLS): rents out AI chips, tiny | [$2.14](https://stockanalysis.com/api/symbol/s/qmls/history?range=1Y&period=Daily); -90% since July listing | $75M (basic) | [MISSING / MISSING / MISSING / 515](https://data.sec.gov/api/xbrl/companyconcept/CIK0002084026/us-gaap/RevenueRemainingPerformanceObligation.json) | 18; 6.9 |
| Babcock & Wilcox (BW): old boiler maker, now building gas power for one data center group | [$4.54](https://stockanalysis.com/api/symbol/s/bw/history?range=1Y&period=Daily); -15% | $660M (basic) | [540 / 424 / 394 / 2,500](https://data.sec.gov/api/xbrl/companyconcept/CIK0001630805/us-gaap/RevenueRemainingPerformanceObligation.json) | 2.5; 3.8 |
| Kratos (KTOS): target and combat drones, small jet engines | [$33.61](https://stockanalysis.com/api/symbol/s/ktos/history?range=1Y&period=Daily); -58% | $6.3B (basic) | [1,445 / 1,573 / 1,480 / 2,650](https://data.sec.gov/api/xbrl/companyconcept/CIK0001069258/us-gaap/RevenueRemainingPerformanceObligation.json) | 1.6; 0.4 |
| IREN (IREN): former bitcoin miner that rents out AI chips; run from Australia | [$13.74](https://stockanalysis.com/api/symbol/s/iren/history?range=1Y&period=Daily); -67% | $5.8B (basic) | [MISSING / 289 / 195 / 6,347](https://data.sec.gov/api/xbrl/companyconcept/CIK0001878848/us-gaap/RevenueRemainingPerformanceObligation.json) | 9.1; 1.1 |
| IonQ (IONQ): quantum computers, and a chip factory it bought | [$31.02](https://stockanalysis.com/api/symbol/s/ionq/history?range=1Y&period=Daily); -38% | $14.4B (basic) | [77 / 370 / 141 / 1,168](https://data.sec.gov/api/xbrl/companyconcept/CIK0001824920/us-gaap/RevenueRemainingPerformanceObligation.json) | 3.1; 0.08 |
| D-Wave (QBTS): quantum machines for planning problems | [$9.18](https://stockanalysis.com/api/symbol/s/qbts/history?range=1Y&period=Daily); -67% | $3.5B (basic) | [19 / 13 / 3 / 38](https://data.sec.gov/api/xbrl/companyconcept/CIK0001907982/us-gaap/RevenueRemainingPerformanceObligation.json) | 2.9; 0.01 |

| Name | Sales, last 12 months | Cash and use | How firm, and when | Next dated event |
|---|---|---|---|---|
| Energy Vault | [$206M](https://stockanalysis.com/stocks/nrgv/statistics/); 9 months +4% | [$236M, debt $301M](https://www.sec.gov/Archives/edgar/data/1828536/000182853626000119/R66.htm); used $63M in a year | [90% within 12 months](https://www.sec.gov/Archives/edgar/data/1828536/000182853626000119/R10.htm). Seems mostly one unnamed Texas customer | 2026 results, about March 2027 |
| Fluence | [$2,334M](https://stockanalysis.com/stocks/flnc/statistics/); +3% | [$353M, debt $525M; used $391M](https://stockanalysis.com/stocks/flnc/statistics/) | [37% within 12 months; customers may end contracts in some cases](https://www.sec.gov/Archives/edgar/data/1868941/000186894126000057/R12.htm) | First 2027 sales goal, 3 February 2027 |
| WhiteFiber | [$97M](https://stockanalysis.com/stocks/wyfi/statistics/); 9 months +34% | [$139M, debt $472M; used $391M](https://stockanalysis.com/stocks/wyfi/statistics/) | [$235M due in 2027, $207M in 2028](https://www.sec.gov/Archives/edgar/data/2042022/000121390026117728/R48.htm); right to cancel MISSING | 2026 results, about March 2027 |
| ERock | [$278M](https://stockanalysis.com/stocks/eroc/statistics/); 9 months +73% | [$549M; made $294M, from customer deposits](https://stockanalysis.com/stocks/eroc/statistics/) | ["A significant portion" in one to two years](https://www.sec.gov/Archives/edgar/data/2110029/000119312526458698/R12.htm) | 2026 results, about March 2027 |
| Applied Aerospace | [$635M](https://stockanalysis.com/stocks/aadx/statistics/); Q3 +49%, [+20% without purchases](https://www.sec.gov/Archives/edgar/data/0002118195/000162828026073095/appliedearningsrelease3q26.htm) | [$11M, debt $435M; used $127M](https://stockanalysis.com/stocks/aadx/statistics/) | [17% by year end, 58% in 2027](https://www.sec.gov/Archives/edgar/data/2118195/000162828026073170/R9.htm) | 2026 results, about March 2027 |
| QumulusAI | [$29M](https://stockanalysis.com/stocks/qmls/statistics/); 9 months +209% | [$22M, debt $250M; used $97M](https://stockanalysis.com/stocks/qmls/statistics/) | [Three-year pay-or-lose contracts](https://www.sec.gov/Archives/edgar/data/0002084026/000208402626000009/qmls-exhibit991xq32026.htm) | Next report, about 25 January 2027 |
| Babcock & Wilcox | [$986M](https://stockanalysis.com/stocks/bw/statistics/); 9 months +93% | [$75M, debt $247M; used $156M](https://stockanalysis.com/stocks/bw/statistics/) | [One $2.4B job](https://finance.yahoo.com/news/babcock-q4-earnings-call-highlights-225353463.html) looks like most of it | 2026 results, about March 2027 |
| Kratos | [$1,647M](https://stockanalysis.com/stocks/ktos/statistics/); 9 months +30% | [$1.4B, debt $246M; used $123M](https://stockanalysis.com/stocks/ktos/statistics/) | [$583M of it is not funded yet](https://finviz.com/news/417590/kratos-reports-third-quarter-2026-financial-results) | 2026 results, about February 2027 |
| IREN | [$695M](https://stockanalysis.com/stocks/iren/statistics/) | [$3.5B, debt $10.2B; used $6.4B](https://stockanalysis.com/stocks/iren/statistics/) | Timing not read: MISSING | Next report, about 4 February 2027 |
| IonQ | [$380M](https://stockanalysis.com/stocks/ionq/statistics/); mostly bought | [$1.1B; used $689M](https://stockanalysis.com/stocks/ionq/statistics/) | [Half within 12 months; how much came with the factory is not stated](https://www.sec.gov/Archives/edgar/data/1824920/000119312526449829/R25.htm) | 2026 results, about February 2027 |
| D-Wave | [$13M](https://stockanalysis.com/stocks/qbts/statistics/); 9 months -52% | [$503M; used $142M](https://stockanalysis.com/stocks/qbts/statistics/) | Timing not read: MISSING | 2026 results, about March 2027 |

Fluence's first two figures are December quarters; its year ends in September. WhiteFiber's September 2025 figure of $10M is from before its first big contracts. The signed work fell from [$1,008M in June](https://data.sec.gov/api/xbrl/companyconcept/CIK0002042022/us-gaap/RevenueRemainingPerformanceObligation.json), while [$421.5M of data center rent](https://finviz.com/news/419827/whitefiber-inc-reports-third-quarter-2026-results) is now reported apart from it.

## The best five

Values are per share in today's money, at 10% a year. "Odds" are my guess that the business works at all. I gave no bonus for signed work, because the test failed.

| Name | Price | If it fails | Works, stays small | Works, gets big | Odds it works | Start-buying range | Price against top | Top with odds halved | Result |
|---|---|---|---|---|---|---|---|---|---|
| Applied Aerospace | $8.57 | $2.00 | $7.71 | $19.62 | 70% | **$6.37 to 9.76** | -12% | $6.03; price +42% | Inside |
| Fluence | $6.45 | $0.80 | $6.35 | $20.42 | 55% | **$4.38 to 6.65** | -3% | $3.78; price +71% | Just inside |
| WhiteFiber | $8.14 | $0.50 | $10.06 | $35.38 | 50% | **$5.56 to 9.70** | -16% | $5.14; price +58% | Inside, on a kind multiple |
| ERock | $8.77 | $2.00 | $4.58 | $19.41 | 65% | **$4.88 to 6.99** | +25% | $4.64; price +89% | Too dear |
| Energy Vault | $3.34 | $0.30 | $1.54 | $7.98 | 50% | **$1.30 to 1.98** | +69% | $1.16; price +187% | Too dear |

**1. Applied Aerospace. The best fit for space, but no full study now.** Its parts fly on rockets and missiles. Signed work of $1,041M covers most of what I expect it to sell in 2027. The big case needs $1.9B of sales in 2031, three times today.
- **Strongest reason against:** debt and bought growth. It has [$11M of cash against $435M of debt](https://stockanalysis.com/stocks/aadx/statistics/) and [cut its yearly sales goal by $10M to $20M](https://finviz.com/news/421092/applied-aerospace-defense-doubles-eps-consensus-on-a-tax-benefit-but-a-guidance-cut-and-a-delayed-margin-recovery-define-the-quarter). It resembles Lyntris, which you left off as an ordinary supplier. How fast its signed work grew in a year is MISSING.

**2. Fluence. Look again on 3 February.** This is the cleanest case of the pattern: signed work up 68%, share price down 67%. Data centers are [10% of the order book](https://mercomindia.com/fluences-order-backlog-hits-8-9-billion-as-production-challenges-persist), and the first big ones are new.
- **Strongest reason against:** it does not earn money on the work. Gross margin was [2.8% for the year and −5.0% last quarter](https://www.sec.gov/Archives/edgar/data/0001868941/000186894126000056/flncq4andfullfy26earningsp.htm), partly from penalties for late delivery. Signed work was already over $5B in 2024 and 2025, and sales grew only 3%.

**3. WhiteFiber. No, for now.** Customers have [paid $306M ahead](https://finviz.com/news/419827/whitefiber-inc-reports-third-quarter-2026-results), almost as much as the company is worth. A [$200M loan](https://finviz.com/news/436096/whitefiber-announces-funding-of-200-million-initial-term-loan-from-stonepeak-credit-for-nc-1-data-center) arrived on 22 December.
- **Strongest reason against:** debt, in a business anyone with money can enter. Chips wear out in about five years, by my estimate. With a multiple nearer to that kind of business, the range falls to $2.66 to 5.36 and the price is 52% too high. A parent, Bit Digital, [owns about 60%](https://www.sec.gov/Archives/edgar/data/2042022/000121390026117728/ea0310427-10q_whitefiber.htm).

**4. ERock. No.** Backlog went from [$0.1B to $1.6B in a year](https://www.sec.gov/Archives/edgar/data/0002110029/000119312526456998/eroc-ex99_1.htm), and it had its first profitable quarter as a listed company.
- **Strongest reason against:** these are gas engines, not a frontier product. A few data centers may buy once. Much of its cash is [customer deposits](https://finviz.com/news/421909/erock-delivers-its-profit-inflection-but-a-revenue-miss-lower-backlog-and-no-guidance-raise-keep-the-rebuilt-stock-in-prove-it-mode).

**5. Energy Vault. No.** Signed work more than doubled, and it [expects $600M to $700M of sales in 2027](https://www.sec.gov/Archives/edgar/data/0001828536/000182853626000116/ex991_evpressreleasex2026q.htm), against about $300M this year.
- **Strongest reason against:** one order. A Texas data center deal is expected to bring [$500M to $600M](https://finviz.com/news/379503/energy-vault-announces-strategic-agreement-to-deploy-125-gw-of-integrated-power-infrastructure-for-hyperscaler-ai-data-center-with-leading-power-generation-epc-deploying-caterpillar-gensets), which looks like most of the signed work. The buyer is not named. About [$250M must be delivered this quarter](https://finviz.com/news/420744/energy-vault-beats-on-eps-but-a-13-million-quarter-leaves-its-year-riding-on-q4-deliveries-and-a-bold-2027-outlook). Possible new shares equal [almost half of today's count](https://www.sec.gov/Archives/edgar/data/1828536/000182853626000119/R97.htm). Its "$2.3B backlog" also counts projects it may choose not to buy.

## How far the answer bends

Price against the top of the range:

| Change | Applied Aerospace | Fluence | WhiteFiber | ERock | Energy Vault |
|---|---|---|---|---|---|
| Base | −12% | −3% | −16% | +25% | +69% |
| Odds halved | +42% | +71% | +58% | +89% | +187% |
| Big case half as likely | +3% | +17% | +3% | +56% | +120% |
| Sales 20% lower | +10% | +20% | +14% | +49% | +110% |
| Odds 15 points higher | −25% | −21% | −35% | +9% | +35% |

Three are inside their range, but small changes push each one out.

**Multiples.** I used the [guide's formula](../../shared/MODEL_GUIDE.md) with its industry ratio. I switched to that ratio after reading the names but before any value was worked out. Fluence, and Energy Vault's small case, are exceptions. The formula has no room for such thin margins, so I set 0.6 to 1.1 times sales by judgment, near what named builders sell for today (0.4 to 1.2). WhiteFiber got the plain formula, which is kind to it.

## What it shows for names we follow

Signed work in $M. "MISSING" means no plain total on file.

| Name | A year ago | Now | What it says | Changes a model? |
|---|---|---|---|---|
| Rocket Lab | 1,096 | [3,573](https://data.sec.gov/api/xbrl/companyconcept/CIK0001819994/us-gaap/RevenueRemainingPerformanceObligation.json) | More than tripled; the strongest of all we follow | No. The memo has it, and only a third is due within a year |
| Intuitive Machines | 119 | [1,000](https://data.sec.gov/api/xbrl/companyconcept/CIK0001844452/us-gaap/RevenueRemainingPerformanceObligation.json) | Mostly came with a purchase. But up from 815 to 1,000 in one quarter | No. Known |
| Voyager | 88 | [608](https://www.sec.gov/Archives/edgar/data/1788060/000162828026069548/R19.htm) | $335M due in 2027. Part came with Astrobotic; the filing does not say how much | No. Known |
| Quantinuum | MISSING | [149](https://data.sec.gov/api/xbrl/companyconcept/CIK0002110105/us-gaap/RevenueRemainingPerformanceObligation.json) | Doubled in one quarter, from 74 | No. Known |
| Kodiak | 11 | [88](https://www.sec.gov/Archives/edgar/data/1853138/000162828026071686/R20.htm) | Up eightfold and 30% of its value, but one customer, spread to 2031 | No. Known. It still needs money |
| BWX Technologies | 7,389 | [8,556](https://data.sec.gov/api/xbrl/companyconcept/CIK0001486957/us-gaap/RevenueRemainingPerformanceObligation.json) | Up 16%, partly bought | No |
| BlackSky | 323 | [355](https://data.sec.gov/api/xbrl/companyconcept/CIK0001753539/us-gaap/RevenueRemainingPerformanceObligation.json) | Up 10% | No |
| Planet Labs | 673 | [715](https://data.sec.gov/api/xbrl/companyconcept/CIK0001836833/us-gaap/RevenueRemainingPerformanceObligation.json) | **Down three quarters in a row**, from 852 in January | No. Known, and still a warning |
| Firefly | 723 | [549](https://data.sec.gov/api/xbrl/companyconcept/CIK0001860160/us-gaap/RevenueRemainingPerformanceObligation.json) | **Down four quarters in a row** | No. Known, and still a warning |
| Amprius | 53 | [46](https://data.sec.gov/api/xbrl/companyconcept/CIK0001899287/us-gaap/RevenueRemainingPerformanceObligation.json) | Down while sales nearly doubled | No. Known |
| York Space Systems (set aside) | MISSING | [581](https://www.sec.gov/Archives/edgar/data/2086587/000162828026073533/yss-20260930.htm) | About equal to its whole value, but **down from 642 in March**; one customer is 91% of nine-month sales | A second warning, next to its falling awards |
| Spire (set aside) | 223 | [175](https://data.sec.gov/api/xbrl/companyconcept/CIK0001816017/us-gaap/RevenueRemainingPerformanceObligation.json) | Down a fifth in a year, but up from 135 in June | No |
| Redwire (set aside) | 263 | [502](https://data.sec.gov/api/xbrl/companyconcept/CIK0001819810/us-gaap/RevenueRemainingPerformanceObligation.json) | Up five quarters in a row | No. Price is still too high |
| Centrus (not modeled) | 700 | [800](https://data.sec.gov/api/xbrl/companyconcept/CIK0001065059/us-gaap/RevenueRemainingPerformanceObligation.json) | Flat for two years. I did not check why the $900M plant award does not show | Check in a study |

I found no number that changes a model.

## Why not others

- **QumulusAI:** signed work is seven times its value, the most extreme case. But it has $250M of debt, and [raises "substantial doubt" about its survival](https://www.sec.gov/Archives/edgar/data/2084026/000208402626000010/R7.htm), which it says its plans remove.
- **Kratos:** orders up 79% and the price down 58%. Judged mature in [famous.md](famous.md), and still $6.3B.
- **Babcock & Wilcox:** an old boiler maker with one giant customer.
- **IonQ, D-Wave:** real jumps, but tiny against their value. Both stay far too dear.
- **FuelCell Energy** has no plain total. Its firm orders are [$1.18B and did not grow](https://finviz.com/news/434617/fuelcell-energy-reports-full-year-and-fourth-fiscal-quarter-2026-results-advances-data-center-deliveries-and-manufacturing-scale), and it loses money on each sale.

## Weak spots

- **Signed is not safe.** Only Fluence's filing told me about a right to cancel. For the other four it is MISSING.
- **Share counts:** staff stock awards at Applied Aerospace are MISSING. One Energy Vault warrant has no price on file, so I assumed today's.
- **Energy Vault and WhiteFiber** need new money. I assumed $150M and $300M more debt. More stock instead would lower both ranges.
- **The second test** draws its control group at random once. Another draw would move the numbers a little.
- **"About March" dates** are my guess from past years. Fluence's date is from [StockAnalysis](https://stockanalysis.com/stocks/flnc/).
- I did not read the 25% to 50% growers or the 1,025 names without a total one by one.
