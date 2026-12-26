# Socionext (6526, Tokyo Prime): research dossier

As of 26 Dec 2026. Share price ¥1,852.5 (25 Dec close). [R] [Price file][px] Accounts are in yen under Japanese GAAP. The year ends 31 March, so **FY2027 = April 2026 to March 2027**. H1 = April to September. Nothing is converted unless marked.

Labels: [R] reported by the company or a government. [G] management guidance, estimate or claim. [C] consensus. [I] my inference or sum. [S] secondary source.

Data files: `processed/accounts.csv` (all statements the company publishes in its history file, FY2020 to Q2 FY2027, by year and quarter), `processed/accounts_checks.csv` (353 checks; two gaps, both explained in section A), `processed/segments.csv` (by revenue type, use, region, chip generation, customer), `processed/facts.csv`, `processed/industry_peers.csv`, `raw/comps_stockanalysis_2026-12-26.csv`, `raw/pdf_manifest.csv` (links and hashes; PDFs stay local). Full-year accounts are audited. Quarterly results notices are not reviewed by the auditor. The half-year report is.

What it does: it designs one-off chips for a single customer, has TSMC make them, tests them and sells them. The customer pays for part of the design work first ("development income", NRE in the filings). Product sales follow about two years later.

## The 10 facts that matter most for valuation

1. **China is not one steady 40%.** It was 40% of sales in FY2026, 28% in H1 FY2027, and about 36% over the last twelve months. [R]/[I] [Q2 deck p15, p40][dk] Sales outside China were about ¥137B over twelve months, up about 15%. In H1 they grew about 31% while China fell about 14%. [I] Currency helped.
2. **One Chinese car maker is nearly half of China.** An XPeng unit paid ¥37.2B in FY2026, 18.5% of all sales, from nothing the year before. [R] [Annual report][ar] Management expected strong growth from the Chinese car chip this year. It now expects about the same as last year. [G] [Nov Q&A][qa]
3. **Design wins are ¥1,510B (March 2026), 7.1 times the last twelve months' sales. They are not orders.** The figure is the company's own estimate of lifetime sales, with no duty to buy. About 60% should turn into sales within four years, or about ¥226B a year. [R]/[G]/[I] [FY2026 deck][fd] Firm orders outstanding were ¥197B. [R] [Annual report][ar]
4. **New design wins grow slowly.** About ¥240B a year in FY2021–22, ¥300B in FY2023–24, ¥360B in FY2025, ¥310B in FY2026. [R] [FY2026 deck][fd] That is roughly 5–7% a year. [I] It does not yet support a company five times larger.
5. **Product gross margin fell from 42.3% (FY2025) to 31.4% (FY2026) and 27.2% (Q2 FY2027).** [I] [History file][x] Large car and data center chips earn less. Management does not expect a return to the old target. [G] [May Q&A][fq]
6. **The big North American data center chip starts in January–March 2027.** Demand has "increased significantly" since the win. Most sales come in FY2028 and FY2029. Its margin is below average. [G] [Nov Q&A][qa] The customer is not named by the company.
7. **The forecast raise was mostly currency.** Sales went from ¥215B to ¥225B. At ¥130 per dollar all year, sales would be slightly below the April plan. [G] [Nov Q&A][qa]
8. **Cash fell from ¥72.8B to ¥22.8B in 18 months, and the company borrowed for the first time since listing (¥8.1B).** H1 free cash flow was −¥25.3B. [R]/[I] [H1 results][h1] The bank line went up to ¥50B. More stock-building is coming. [R] [Half-year report][hr]
9. **Shares are the clean part.** About 177.9M fully diluted, 1.4% above the net count. No warrants, convertibles or preferred shares. The count is up about 7% since listing, before buybacks. [R]/[I] [H1 results][h1] [Annual report][ar] The three founding owners sold everything in July 2023. [R] [Notice][so]
10. **EV is ¥310B: 1.5 times sales, 30 times operating profit.** [I] The five peers with forecasts sell at a middle of 7.5 times sales, on much faster forecast growth. [S] [Peer table](#i-industry-rivals-and-peers) The price is 28 times this year's expected EPS and 15 times next year's. [C]/[I] [Forecasts][fc]

## MISSING

| Item | What was tried |
|---|---|
| Name of the North American data center customer | Q&As, decks, annual report, Arm launch page. Nikkei says "seen as for Meta" [S] |
| Name of the North American car customer | Decks and Q&As. Waymo names Socionext as a partner, but not its role |
| A source that says Socionext makes XPeng's Turing chip | English and Chinese searches. The link is my inference from the customer table |
| Design win balance by chip generation | Never published. Sales and development income by generation are |
| Exact split of the balance by use and region | Ring charts without numbers. I measured them |
| End customers behind KAGA FEI and CRS Technology | Annual reports name only the buyer. KAGA FEI is described as a sales agent |
| Gross margin on development income | Its cost sits in R&D, so no true margin exists |
| Whether any Chinese car chip needs a US license; whether Socionext applied for BIS "approved designer" status | Rule text, Q&As, annual report |
| Consensus after the October forecast raise | The page is dated 17 Sep 2026. Forecasts from FMP were refused on this plan |
| Growth forecasts for the three Korean peers | No forecast page exists |
| Short interest and director share trades | Searches found no number |
| Market size for car makers' own chips | S&P Global page refused, McKinsey page failed, Yole is paid. No figure used |
| How much capacity TSMC has promised | Company says only that supply is tight |

## A. Accounts

**Years (¥M).** [R] [History file][x]. Margins and cover [I].

| | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | H1 FY26 | H1 FY27 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Sales** | 117,009 | 192,767 | 221,246 | 188,535 | 200,834 | 87,209 | 99,423 |
| Growth | 17% | 65% | 15% | −15% | 7% | | 14% |
| Product sales | 84,584 | 156,751 | 182,876 | 146,578 | 161,792 | 70,357 | 77,551 |
| Development income | 28,117 | 34,867 | 37,609 | 41,019 | 38,325 | 16,428 | 21,827 |
| Gross margin, all | 57.5% | 46.1% | 49.7% | 55.1% | 44.7% | 48.1% | 45.4% |
| **Gross margin, products** | 41.2% | 33.7% | 39.2% | 42.3% | 31.4% | 35.7% | 30.1% |
| R&D | 43,177 | 49,324 | 53,279 | 59,821 | 58,508 | 28,956 | 33,825 |
| R&D paid by customers | 65% | 71% | 71% | 69% | 66% | 57% | 65% |
| **Operating profit** | 8,463 | 21,711 | 35,510 | 25,000 | 12,354 | 3,767 | 1,668 |
| Operating margin | 7.2% | 11.3% | 16.1% | 13.3% | 6.2% | 4.3% | 1.7% |
| Net profit | 7,480 | 19,763 | 26,134 | 19,600 | 8,733 | 2,058 | 1,526 |
| Operating cash flow | 16,355 | 18,019 | 52,882 | 31,866 | 7,693 | −6,603 | −4,753 |
| Free cash flow [I] | 8,417 | −1,706 | 29,727 | 17,314 | −15,191 | −17,557 | −25,308 |

**Quarters (¥B).** [R] [History file][x]

| | Q1 26 | Q2 26 | Q3 26 | Q4 26 | Q1 27 | Q2 27 |
|---|---:|---:|---:|---:|---:|---:|
| Sales | 34.6 | 52.7 | 54.9 | 58.7 | 39.0 | 60.4 |
| Product sales | 25.9 | 44.5 | 44.3 | 47.1 | 27.4 | 50.2 |
| Development income | 8.5 | 8.0 | 10.4 | 11.5 | 11.6 | 10.2 |
| Product gross margin | 44.4% | 30.6% | 29.8% | 26.4% | 35.3% | 27.2% |
| Operating profit | 1.4 | 2.3 | 3.4 | 5.2 | −0.7 | 2.3 |
| Operating margin | 4.2% | 4.4% | 6.3% | 8.8% | −1.7% | 3.9% |

About ¥10B of car chip sales slipped from Q1 to Q2 FY2027. [G] [Q1 Q&A][q1q] So read the half, not the quarter.

Checks: every balance sheet balances, quarters add up to years, and cash moves tie. Two gaps: cash in the balance sheet is ¥14.1B (FY2020) and ¥5.0B (FY2021) above cash in the cash flow statement. Time deposits over three months fit that gap. [I]

### Question 1. China

**What China buys.**

| Product | Evidence | Direction |
|---|---|---|
| Car computer chip for assisted driving | Customer named in the annual report: Zhaoqing Xiaopeng New Energy, ¥37.2B, 18.5% of sales. [R] [Annual report][ar] Production began in Q2 FY2026. [R] | Jumped, now flat. FY2027 "about the same level as, or slightly above" last year. [G] [Nov Q&A][qa] |
| Chips for phone network base stations | "Special demand" lifted FY2023 and FY2024. Sales "will gradually decrease". [G] [Feb Q&A][tq] | Falling |
| New China wins | China is about 11% of the design win balance, 15–16% in the two years before. [I] [FY2026 deck][fd] | Shrinking share |

CRS Technology fits the base station story. Its purchases went ¥35.8B, ¥60.2B, ¥30.5B, ¥24.3B from FY2023 to FY2026. [R] [FY2023 report][ar23] [FY2024 report][ar24] [Annual report][ar] The shape matches the special demand. No filing says what it buys. [I]

XPeng's own chip is called Turing: about 700–750 TOPS, first design finished August 2024, in cars from 2025. [S] [36Kr][kr] [XPeng][xp] It is made by TSMC at 5nm. [S] [Autohome][ah] The dates fit Socionext's "Chinese automotive product". [I] No source names Socionext.

**China in yen.** Shipped-to basis. FY2025 and FY2026 [R] [Annual report][ar]; others are rounded shares times sales [I] [Q2 deck][dk].

| | FY2023 | FY2024 | FY2025 | FY2026 | H1 FY26 | H1 FY27 | Last 12 months |
|---|---:|---:|---:|---:|---:|---:|---:|
| China, ¥B | 64 | 86 | 56.5 | 80.7 | 33 | 28 | 76 |
| China share | 33% | 39% | 30% | 40% | 38% | 28% | 36% |
| **Outside China, ¥B** | 129 | 135 | 132.0 | 120.2 | 54 | 71 | **137** |

So the business without China is about ¥137B of sales. It was flat to down for three years and began to grow in the last twelve months (+15%, plus or minus 2 points). [I] H1 currency added about ¥7B to all sales. [G] [Q2 deck][dk]

**What if China went to zero?** Losing ¥76B at a product margin near 25–30% takes away about ¥19–23B of gross profit. That is about twice the last twelve months' operating profit (¥10.3B). [I] The company would lose money until US chips fill the gap.

**Export rules.**
- The company says TSMC's own limits (November 2024) and the US rule of January 2025 caused some late shipments but "no major impact". [G] [Feb 2025 Q&A][fq25] Its risk section says China sales and reliance on TSMC "may have a material adverse impact". [R] [Annual report][ar]
- **The point nobody seems to discuss:** the US line for chips *not* made for data centers is a score of 4,800. The rule says 600 trillion operations a second at 8 bits meets it, and that the maker's highest advertised figure counts. [R] [Federal Register, Jan 2025][fdd] XPeng advertises 750. [S] [XPeng][xp] On its face that is above the line. [I]
- Do not read this as a breach. "Effective" TOPS may not be the measure the rule uses. The chips have shipped for over a year. The license position is MISSING. It is the first question to ask the company.
- The same rule presumes that chips at 16nm and below are restricted unless a trusted designer, chip maker or packager vouches for them. After 13 April 2026 a designer outside the approved list must have applied for approval. [R] [Federal Register][fdd]
- The January 2026 easing covers exports from the United States. For goods coming from abroad to China, the policy stays "presumption of denial". [R] [Federal Register, Jan 2026][jan]
- In August 2026 the House China committee asked for confirmation that the January 2025 rule is still in force. [R] [Letter][hcc] So the status itself is unclear, and pressure is to tighten.
- China can also move away by itself: XPeng could give the next chip to a local designer. No source found either way.

## B. Drivers

### Question 2. Design wins

All at ¥120 per dollar, except where marked. [R] [FY2026 deck p18–20][fd] [FY2025 deck][fd25]

| ¥B | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---:|---:|---:|---:|---:|
| New wins in the year (about) | 240 | 300 | 300 | 360 | 310 |
| Wins of ¥30B or more | 2 | 4 | 4 | 4 | 5 |
| Turned into sales | | −170 | −190 | −150 | −165 |
| Reviews and cancellations | | +70 | −80 | −50 | +25 |
| **Balance at year end** | 960 | 1,150 | 1,180 | 1,340 | **1,510** |

- **Goal for FY2027:** at least ¥310B, ideally about ¥360B. Balance still rising at the half. [G] [Nov Q&A][qa]
- **Record:** about 15% of wins from FY2020 to FY2026 were later canceled. Upward changes in other projects offset most of it. [G] [FY2026 deck][fd] In FY2025 a large North American car project was canceled, with a ¥1.5B write-down. [R] [FY2025 deck][fd25]
- **Timing:** customers pay for development in years one and two. Production starts from about year three. [G] [FY2026 deck][fd]

**Balance by use and region.** My measurement of ring charts. [I] [FY2026 deck][fd]

| Use | Mar 2024 | Mar 2025 | Mar 2026 | | Region | Mar 2024 | Mar 2025 | Mar 2026 |
|---|---:|---:|---:|---|---|---:|---:|---:|
| Data center and network | 17% | 30% | **32%** | | US | 28% | 30% | **34%** |
| Cars | 34% | 31% | 24% | | Japan | 30% | 28% | 30% |
| Industrial | 22% | 17% | 22% | | Europe, Asia without China | 24% | 25% | 24% |
| Smart devices | 18% | 17% | 18% | | China | 15% | 16% | 11% |

Cars are shrinking in the pipeline. The company has not won a large car project "in the past several years". [G] [Nov Q&A][qa]

**Chip generation.** The balance is not split. MISSING. The best signs: [R] [Q2 deck p41][dk]

| Share at 7nm and below | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | H1 FY27 |
|---|---:|---:|---:|---:|---:|---:|
| Sales | 13% | 33% | 40% | 38% | 53% | 50% |
| Development income | 43% | 59% | 71% | 74% | 84% | **89%** |

**Customers named so far**

| Name | What is known | Strength |
|---|---|---|
| XPeng | Paid ¥37.2B in FY2026. [R] [Annual report][ar] | Filing |
| Waymo | Waymo's August 2026 post names Socionext among its computer partners and shows its own 5nm chip, over 1,000 TOPS. Roles are not given. [R] [Waymo][wy] Socionext's deck calls it a "partnership to enable physical AI with custom silicon". [R] [Q2 deck p30][dk] Fleet about 4,000 vehicles. [S] [TNW][tnw] | Partner sure, role likely |
| Meta | Nikkei, July 2025: people involved say the large data center project is "seen as for Meta". [S] [Nikkei][nk] | Press only |
| Arm | The data center CPU was won "with an IP vendor". Socionext is named as that vendor's supporting partner. [G] [May Q&A][fq] Arm's own CPU is 3nm and was built with Meta. It does not mention Socionext. [R] [Arm][arm] | Pattern fits [I] |

At about 4,000 vehicles, robotaxis alone cannot move sales much. [I]

### Sales by use and region

[R] Company shares, rounded. [Q2 deck p13–15][dk]

| Sales share | FY2023 | FY2024 | FY2025 | FY2026 | H1 FY27 | | Development income share | FY2024 | FY2025 | FY2026 | H1 FY27 |
|---|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---:|
| Cars | 14% | 19% | 21% | 31% | **36%** | | Cars | 48% | 38% | 20% | **10%** |
| Data center, network | 32% | 37% | 27% | 26% | 15% | | Data center, network | 12% | 18% | 53% | **56%** |
| Smart devices | 22% | 21% | 26% | 21% | 20% | | Smart devices | 21% | 21% | 16% | 19% |
| Industrial | 21% | 17% | 19% | 17% | 24% | | Industrial | 13% | 11% | 8% | 13% |
| US | 16% | 15% | 17% | 14% | 14% | | US | 48% | 49% | 43% | 42% |
| Japan | 44% | 38% | 45% | 37% | 44% | | Japan | 20% | 29% | 20% | 27% |

The US is 14% of sales but 42% of development work. That gap is the growth case. [I] US sales actually fell in FY2026, from ¥30.1B to ¥22.1B. [R] [Annual report][ar]

### Question 3. Development income against product sales

- **Growth:** from FY2022 to FY2026 product sales grew 18% a year and development income 8%. [I] In H1 FY2027 it turned: development income +33%, product sales +10%. [R] [Q2 deck][dk]
- **Margin on each:** products 31.4% in FY2026. Development income shows almost 100%, but only because its cost sits in R&D. [I] After all R&D, the company spent ¥20.2B of its own money in FY2026, up from ¥15.1B in FY2022. [I]
- **Why product margin falls.** [G] [Q2 deck][dk] [Nov Q&A][qa] [May Q&A][fq]
  - Bigger projects at the newest generations carry lower margins.
  - Early output has more faulty chips and more testing.
  - Write-off of costly chip masks.
  - Mix: the Chinese car chip still costs more than average.
- **Not the first dip:** product margin was 33.7% in FY2023, then recovered to 42.3% as old products came back. [I] This time management says it stays near or slightly below 31% for years. [G] [May Q&A][fq]
- **Operating margin after stock pay:** 6.2% in FY2026, about 4.8% over twelve months. [R]/[I] Stock pay is small. Two trusts hold ¥3.4B of shares for staff and directors, and the cost is already in the accounts. [R] [Annual report][ar] So no adjustment is needed.

## C. Guidance and record

### Question 4. This year

| ¥B | FY2026 actual | April plan | October plan | Consensus (Sept) | H1 actual | H2 needed |
|---|---:|---:|---:|---:|---:|---:|
| Sales | 200.8 | 215 | **225** | 229.1 | 99.4 | 125.6 |
| Operating profit | 12.4 | 14.0 | **15.5** | 15.7 | 1.7 | **13.8** |
| Net profit | 8.7 | 10.0 | **10.5** | 11.5 | 1.5 | 9.0 |
| EPS, ¥ | 49.74 | 57.05 | 59.86 | 65.66 | 8.70 | |

[Forecast change][rev] [H1 results][h1] [G] · [Forecasts][fc] [C], 5 analysts · H2 [I]

- H2 needs an 11% operating margin. H1 made 1.7%. H2 of FY2026 made 7.6%. [I] This is the main risk before May.
- A cushion: H2 assumes ¥130 per dollar. H1 averaged ¥159.4. [R] [Q2 deck][dk] One yen moves yearly sales by about ¥1B and operating profit by about ¥250M, more in H2. [G] [Nov Q&A][qa] At H1's rate, H2 operating profit would be about ¥4B higher. [I]
- The same sum cuts the other way. At ¥130, H1 would likely have been an operating loss. [I]
- FY2028 sales may beat the April outlook. [G] [Nov Q&A][qa] Consensus for FY2028 is ¥295B, +29%, with EPS of ¥124. [C] [Forecasts][fc] That is almost the company's own goal for a year later.

**Starts of production.** [G] [Q2 deck][dk] [Nov Q&A][qa]

| Product | Start | Size |
|---|---|---|
| Car chip, North America | H2 FY2027 | Not given. Stock is being built. [R] [Half-year report][hr] |
| Data center CPU, North America, 3nm | January–March 2027 | "Limited" this year, "expand substantially" in FY2028 and FY2029 |
| Data center switch chips | FY2028 | Several medium projects |

**Medium-term goals (April 2025, at ¥130):** sales growth in the mid-teens, operating margin in the mid- to high-teens. [G] [Q2 deck p25][dk] About ¥300B of sales in FY2029, a third each from data centers, cars and the rest. [G] [Nov Q&A][qa] The company admits margins are below that path. [G] [May Q&A][fq]

### Record against its own forecasts

| ¥B, sales / operating profit | First forecast | Later changes | Actual | Verdict [I] |
|---|---|---|---|---|
| FY2023 | 170 / 17.0 (earliest found) | [190 / 19.5][g23] | 192.8 / 21.7 | Beat |
| FY2024 | [200 / 22.5][g24] | [214 / 29.0][g24b], [217 / 31.5][g24c] | 221.2 / 35.5 | Beat, on China base station demand |
| FY2025 | [200 / 27.0][g25] | [190 / 24.0][g25b] | 188.5 / 25.0 | Miss |
| FY2026 | [175 / 14.0][g26] | [190 / 10.0][g26b] | 200.8 / 12.4 | Sales beat, profit miss |
| FY2027 | [215 / 14.0][g27] | [225 / 15.5][rev] | open | |

**The FY2026 "beat" was mostly the yen.** The plan used ¥130 and the actual rate was ¥150.8. [R] [FY2026 deck][fd] At ¥1B of sales and ¥300M of profit per yen [G] [Feb Q&A][tq], currency gave about ¥21B of sales and ¥6B of profit. Without it, operating profit would have been near ¥6B against a ¥14B plan. [I]

## D. Shares, cash and holders

### Question 6

| Shares | Number | Source |
|---|---:|---|
| Issued, 30 Sep 2026 | 180,033,930 | [R] [H1 results][h1] |
| Less treasury and trust shares | −4,599,737 | [R] [H1 results][h1] |
| **Net** | **175,434,193** | [I] |
| Options, March 2026 (strikes ¥495 and ¥513, end 2026–2031) | 1,310,175 | [R] [Annual report][ar] |
| Trust shares for staff and directors | 1,122,868 | [R] [H1 results][h1] |
| **Fully diluted** | **177,867,236** | [I] |

- **Issues since listing:** only option exercises. 33.67M shares at listing, times five for the January 2024 split, is 168.3M. [R]/[I] [Oct 2022 results][o22] That is 7% growth in four years.
- **Buybacks:** ¥5B in FY2025 and ¥5B in April–May 2025 (2,722,400 shares). [R] [Notice][bb] None in FY2027.
- **Dividend:** ¥50, a 2.7% yield. [G] [H1 results][h1] It costs about ¥8.8B a year. FY2026 dividend plus buyback was ¥13.9B, while free cash flow was −¥15.2B. [R]/[I] [History file][x]
- **Cash:** ¥22.8B, against borrowings of ¥8.1B. Net cash ¥14.7B, down from ¥72.8B in March 2025. [R]/[I]
- **Where H1 cash went:** masks and equipment ¥15.1B, design blocks ¥5.4B, stock ¥13.5B, unpaid bills from customers ¥8.9B. [R] [Half-year report][hr]
- **Bank line:** ¥50B since July 2026. Drawn ¥8.1B, for North American stock. [R] [Half-year report][hr]
- **My view on funding:** another half like this would use up net cash. The bank line covers it. If data center volume doubles again, a share sale is possible, though the company has not said so. [I]

**Holders.** Stakes from the half-year report's list of filings. [R] [Half-year report][hr]

| Holder | Stake | Date | Direction |
|---|---:|---|---|
| Nomura Securities group | 10.30% | 30 Oct 2026 | Up from 9.65% in October [S] (search extract of a [Matsui notice][nm]; the page refused a direct read) |
| Sumitomo Mitsui Trust AM group | 6.94% → 7.22% | 15 Oct → 15 Dec 2026 | Up [S] [Kabutan][kb] |
| BlackRock group | 5.32% | 30 Jun 2026 | Down from 6.72% in April 2025 |
| BNP Paribas Securities group | 5.29% → 1.83% | 30 Sep → 15 Oct 2026 | Out; looks like trading stock [I] |
| Capital Research | 4.82% | Dec 2023 | Old filing |

**Large sellers:** Development Bank of Japan, Fujitsu and Panasonic sold 12.6M old shares, 37.5% of the company, in July 2023. All went to zero. [R] [Notice][so] No holder with a lock-up is left. A broker with 10% often holds for clients or lending, so treat it as trading stock, not support. [I]

**Trading:** about 5.5M shares and ¥9.7B a day over 20 days. 52-week range ¥1,431 (25 Nov 2026) to ¥3,200 (3 Jun 2026). All-time high ¥5,666 (June 2023). [R]/[I] [Price file][px] The unit is 100 shares, about ¥185,000.

**Value.** Market value ¥325.0B, EV ¥310.3B (¥314.8B fully diluted). [I]

| Multiple | Last 12 months | FY2027 plan | FY2028 consensus |
|---|---:|---:|---:|
| EV / sales | 1.46 | 1.38 | 1.05 |
| EV / operating profit | 30 | 20 | MISSING |
| Price / earnings | 40 | 31 | 15 |

## E. Deals

None found in the last 24 months. All growth is its own. [I] [Annual report][ar] Partnerships, not purchases: TSMC A14 (1 Jul 2026), Intel 18A-P (18 Aug 2026), imec car chiplets (3 Aug 2026), Cadence design AI (20 Oct 2026), Arm chiplets (27 Mar 2026). [R] [Q2 deck][dk]

## F. Costs

- R&D ¥58.5B in FY2026, 29% of sales. H1 FY2027 ¥33.8B, +17%. All of it is expensed. [R] [Annual report][ar] [H1 results][h1]
- Design blocks and masks are capitalized: technology assets ¥15.3B. [R] [History file][x] Depreciation and amortization ¥16.9B in FY2026 against capital spending of about ¥22.2B. [R] [FY2026 deck][fd] This flatters operating profit against cash. [I]
- Selling and admin without R&D ¥18.9B, flat for four years. That is real operating leverage. [R] [History file][x]
- Currency: most sales and purchases are in dollars. R&D is partly in yen. A stronger yen hurts. [G] [May Q&A][fq]
- Tax loss balances: not studied. The implied FY2026 tax rate was about 26%. [I]

## G. Customer concentration

[R] [Annual report][ar] [FY2024 report][ar24] [FY2023 report][ar23]

| ¥B, share of sales | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---:|---:|---:|---:|
| KAGA FEI (sales agent, many end customers) | 57.2, 30% | 56.4, 25% | 50.2, 27% | 43.9, 22% |
| XPeng unit | | | | 37.2, 18.5% |
| CRS Technology | 35.8, 19% | 60.2, 27% | 30.5, 16% | 24.3, 12% |

Three buyers are 52% of sales. If the North American CPU grows as hoped, one more buyer could pass 20%. [I] Suppliers are just as narrow: most chips come from TSMC. [R] [Annual report][ar]

## H. Management

- Masahiro Koezuka, Chairman and CEO since 2018. Earlier at Japan's trade ministry and Fujitsu. Holds 132,244 shares, about ¥245M. Paid ¥122M in FY2026, 21% of it in shares. [R]/[I] [Annual report][ar] His career began in 1974, so succession is near. [I]
- Hisato Yoshida, President and COO since June 2025, came up through chip development. Holds 26,821 shares. [R] [Annual report][ar]
- Directors own little. Pay is modest. Nine board members, two women. No controlling owner and one class of shares. [R] [Annual report][ar]
- Open-market trades by directors: MISSING.

## I. Industry, rivals and peers

### Question 5. Rivals

| Rival | Latest facts | Against Socionext |
|---|---|---|
| Broadcom | FY2026 sales $106.5B. AI chips $22.3B in one quarter, +245%. [R] [8-K][av] | About 80 times Socionext's sales. I found no sign that Socionext competes for these giant projects [I] |
| Marvell | Expects custom chip sales above $10B in fiscal 2029. [S] [Reuters][mr] | Sells to the same kind of cloud customers [I] |
| MediaTek | Expects about $16.0B from its AI chip in 2027, about 20% of the market. [S] [Focus Taiwan][ft] | Shipped its first one only in September 2026. Shows both the prize and the threat [I] |
| Alchip | September sales NT$10.0B, +496%, on a 3nm AI chip. [S] [TrendForce][tf1] | About Socionext's size over twelve months, now growing far faster [I] |
| GUC | September sales NT$7.1B, +98%, on cloud CPUs. [S] [TrendForce][tf1] | TSMC affiliate: a possible edge when capacity is short [I] |
| Faraday | Last 12 months sales −32%. [S]/[I] [StockAnalysis][s3035] | Shrinking after a peak in 2025 [I] |

**Why pick Socionext?**
- It helps define the chip with the customer, then handles design, making, testing and quality. It is free of ties to one design-block seller. [G] [Q2 deck][dk] This suits customers with small chip teams, such as car makers.
- Car-grade quality and proven chips at 5nm and 3nm. Two self-driving programs in production or near it. [I]
- A wide home base: Japan is 44% of sales and 30% of the design win balance. [R]/[I] [Q2 deck][dk]

**Why not?**
- The largest cloud groups design the chip themselves and buy only the last steps. Taiwanese houses win those jobs. Management accepts that this model limits its role. [G] [Nov Q&A][qa]
- It says it has won AI accelerator projects, but aims at small and medium ones first to build a record. [G] [Feb Q&A][tq]
- Its margins say it has little pricing power on big projects. [I]

### Question 8. Peers

I wrote the peer list at 03:20 UTC on 26 Dec 2026, before opening any ratio. All from [StockAnalysis][s6526] pages, 25–26 Dec 2026. [S]/[C] Links per row are in the CSV files.

| | EV / sales | Sales, 12 months | Growth, 12 months | Growth this year | Next year | Gross margin | Operating margin |
|---|---:|---:|---:|---:|---:|---:|---:|
| Alchip | 7.5 | NT$42.6B | 8% | 128% | 93% | 26.9% | 18.5% |
| GUC | 15.1 | NT$56.5B | 103% | 88% | 146% | 21.8% | 12.9% |
| Faraday | 3.3 | NT$12.4B | −32% | −26% | 26% | 44.2% | 5.3% |
| VeriSilicon | 10.4 | CN¥4.1B | 39% | 68% | 54% | 30.6% | −22.1% |
| MegaChips | 2.8 | ¥34.3B | −12% | 16% | 20% | 16.7% | −0.8% |
| *No forecasts, not in the rule* | | | | | | | |
| AD Technology | 1.6 | ₩168B | 35% | MISSING | MISSING | 17.6% | −0.1% |
| Gaonchips | 3.8 | ₩102B | 64% | MISSING | MISSING | 13.4% | 1.1% |
| ASICLAND | 1.2 | ₩188B | 103% | MISSING | MISSING | 13.7% | −1.9% |
| *Larger, for context* | | | | | | | |
| Broadcom | 18.2 | $106.5B | 67% | 68% | 56% | 74.2% | 51.7% |
| Marvell | 13.5 | $10.5B | 35% | 49% | 80% | 52.5% | 18.0% |
| MediaTek | 8.9 | NT$620B | 6% | 15% | 74% | 46.2% | 15.3% |
| **Socionext** | **1.5** | ¥213B | 21% | 14% | 29% | 43.7% | 4.8% |

- **Sale-multiple rule:** `fair_multiple.py peers` gives a middle ratio of **1.17**, so multiply the formula by **1.05**. Range 0.75 to 1.79.
- **EVs of peers are not adjusted** for large share holdings or minority stakes. MegaChips made a large one-off gain, so its EV may mislead. [I]
- **Socionext's 43.7% gross margin is not like-for-like.** It counts development income without its cost. Peers may book design cost in cost of sales. I did not check that line by line. Product margin of about 30% is the fairer figure. [I]
- The Korean peers show the trap: fast growth, low margins, no profit, 1.2 to 3.8 times sales.

### Question 7. The big idea

**Every large company and car maker designs its own chip. Socionext is the engineering firm for those that cannot do it alone.**

| Market | Size | Source |
|---|---|---|
| AI accelerator chips made to order, 2027 | about $80B | [I] from MediaTek: $16.0B at about 20% share. [S] [Focus Taiwan][ft], 31 Oct 2026 |
| Custom data center chips, 2028 | $55.4B | [G] [Marvell][mv], July 2025; now looks low |
| All CPUs as Arm counts them | $52B in 2026, $300B in 2030 | [G] from a seller [TrendForce][tf2], 14 Oct 2026 |
| Custom chips without Apple, 2023 | $12B, Socionext 12% | [G] company sum from Omdia data, leaves out Taiwanese rivals [FY2024 deck][fd24] |
| Car makers' own chips | MISSING | |

**Has it gained from the boom so far? No.** It claimed second place outside Apple with 12% in 2023. Sales in FY2026 were below FY2024. MediaTek and Alchip took the AI wave. [I]

**What five or ten times would take.** [I] From FY2026 sales of ¥200.8B, over ten years:

| | 5 times | 10 times |
|---|---:|---:|
| Sales | ¥1.0T | ¥2.0T |
| Growth a year | 17.5% | 25.9% |
| At ¥130 per dollar | $7.7B | $15.4B |
| Compare | Half of MediaTek's 2027 goal for one AI chip | All of it |
| New wins needed a year, once steady | about ¥0.9T, three times today | about ¥1.8T, six times |

The last row is simple: in a steady state, a company can only sell each year what it wins each year.

**What must happen for five times:**
1. The 3nm data center CPU ships on time and is sold to other customers too.
2. Two or three more US cloud projects of that size follow. New wins must pass ¥500B a year by about FY2029.
3. Another large car win, the first in years, from a maker selling hundreds of thousands of cars.
4. TSMC gives it 3nm and 2nm capacity while larger rivals want the same.
5. Cash for stock: ¥1T of sales at today's stock and receivables needs roughly ¥270B more working capital. [I] That means profits, debt or new shares.
6. No China cut-off on the way.

**My odds:** about 10% for five times and 2–3% for ten times within ten years. Two times by FY2032 is quite possible. These are judgments, not a model. [I]

**Even five times is not five times the profit per yen of sales.** Big projects carry thin margins. At a 10–12% operating margin, ¥1.0T of sales earns ¥100–120B, eight to ten times FY2026. [I] That is the bull case in one line.

## J. Bull and bear

**Strongest bull case**
- A 1.5 times sales price for a company with working 3nm chips, a named Waymo tie and a CPU ramp weeks away.
- Outside China, sales are growing again: about +31% in H1.
- 56% of development income now comes from data centers. In FY2024 it was 12%. Development income leads products by about two years.
- FY2028 sales may beat the plan, and demand for several products is above expectations. [G] [Nov Q&A][qa]
- Selling and admin costs are flat. ¥50B more of product sales at a 28% margin adds ¥14B, more than doubling FY2026 operating profit. [I]
- The yen assumption of ¥130 leaves room if the rate stays near H1's ¥159.
- Clean share count, net cash and a 2.7% dividend.

**Strongest bear case**
- Four years after listing, sales are 9% below their FY2024 peak and operating profit is down 65%. [I]
- Each new wave earns less: product margin 42%, then 31%, then 27%. The CPU will also be below average. [G]
- Without the weak yen, FY2026 profit would have been about half, and H1 FY2027 probably a loss. [I]
- 36% of sales is China. In FY2026 nearly half of that was one car maker, which may change supplier. The chip's advertised speed is above a US control line, and the license position is unknown. [I]
- Design wins are the company's own estimate, are not binding, and have grown only 5–7% a year.
- The plan for this year needs H2 profit eight times H1.
- Net cash fell by ¥58B in 18 months. A slip in the CPU ramp would leave ¥44.6B of stock. [R]/[I] [H1 results][h1]
- Giants with far more money (Broadcom, MediaTek, Marvell) and the TSMC family (GUC) want the same projects.
- No litigation, short-seller report or auditor warning was found. The search was light.

## K. Dated events

| Date | Event | What it could change |
|---|---|---|
| Jan–Mar 2027 | First volume of the 3nm data center CPU. [G] [Nov Q&A][qa] | The whole growth case |
| 28 Jan 2027 | Q3 FY2027 results. [G] [Calendar][cal] | Is H2 on track for ¥13.8B? China share; stock; borrowings |
| H2 FY2027 | North American car chip in volume. [G] [Half-year report][hr] | Less reliance on XPeng |
| About 28 Apr 2027 (last two years' pattern) [I] | FY2027 results, FY2028 plan, new design wins and balance | Wins above ¥360B or below ¥310B is the key number |
| Mid-May 2027 (pattern) [I] | Management deck and Q&A | Product margin outlook, FY2029 goal |
| Late June 2027 (pattern) [I] | Shareholder meeting, annual report | Customer table: does a US name appear? XPeng share |
| FY2028 | Data center switch chips start. [G] [Nov Q&A][qa] | Second data center product |
| Any time | US rules on chips made in Taiwan for Chinese customers. [R] [Letter][hcc] | Up to a third of sales |

## L. Unit economics

- **Life of a project.** The customer pays for development in years one and two. Product sales run from year three. [G] [FY2026 deck][fd] Car chips for assisted driving now live shorter lives than the usual five to seven years. [G] [Q2 deck][dk]
- **Average win.** The ¥310B of FY2026 included five projects of ¥30B or more, so these are at least half of the total. [R]/[I] [FY2026 deck][fd]
- **Return on own R&D.** Own R&D after customer money: ¥20.2B in FY2026. Product gross profit: ¥50.7B. Ratio 2.5, down from 3.3 in FY2025 and 4.6 in FY2024. [I] Each yen of own R&D earns less than before.
- **XPeng chip price check.** One report says 200,000 Turing chips had shipped by November 2026. [S] [Crypto Briefing][cb] If all of ¥37B paid for those, a chip would cost over ¥185,000. That looks too high. Either the count is old or the sales include more than chips. Do not use the count. [I]

## Honest view

Keep it on a watch list, not on a list of frontier companies. The idea is real and the engineering is real. But the record is of a contract designer whose sales have moved sideways since FY2023, while MediaTek, Alchip and Broadcom took the custom AI chip boom. Five times larger needs three times the design wins, and the trend does not show it. The stock could still do well as a cheap turnaround if the CPU ramps. **What would change my mind:** new wins above ¥500B in a year, a second large cloud customer, or product margin back above 35% with US sales past China.

[cal]: https://www.socionext.com/en/ir/calendar.html
[px]: https://stockanalysis.com/api/symbol/a/tyo-6526/history?range=5Y&period=Daily
[dk]: https://www.socionext.com/en/ir/pdf/sn_ir20261105_02e.pdf
[qa]: https://www.socionext.com/en/ir/pdf/sn_ir20261106_01e.pdf
[ar]: https://www.socionext.com/en/ir/pdf/sn_ir20260831_01e.pdf
[ar23]: https://www.socionext.com/jp/ir/pdf/sn_ir20230629_01j.pdf
[ar24]: https://www.socionext.com/jp/ir/pdf/sn_ir20240627_01j.pdf
[fd]: https://www.socionext.com/en/ir/pdf/sn_ir20260514_01e.pdf
[fd25]: https://www.socionext.com/en/ir/pdf/sn_ir20250513_01e.pdf
[fd24]: https://www.socionext.com/en/ir/pdf/sn_ir20240510_01e.pdf
[fq]: https://www.socionext.com/en/ir/pdf/sn_ir20260520_01e.pdf
[tq]: https://www.socionext.com/en/ir/pdf/sn_ir20260219_01e.pdf
[q1q]: https://www.socionext.com/en/ir/pdf/sn_ir20260807_01e.pdf
[fq25]: https://www.socionext.com/en/ir/pdf/sn_ir20250214_01e.pdf
[x]: https://www.socionext.com/en/ir/pdf/sn_ir20261028_04e.xlsx
[h1]: https://www.socionext.com/en/ir/pdf/sn_ir20261028_02e.pdf
[rev]: https://www.socionext.com/en/ir/pdf/sn_ir20261028_01e.pdf
[hr]: https://www.socionext.com/jp/ir/pdf/sn_ir20261113_01j.pdf
[so]: https://www.socionext.com/en/ir/pdf/sn_ir20230705_01e.pdf
[bb]: https://www.socionext.com/en/ir/pdf/sn_ir20250602_01e.pdf
[o22]: https://www.socionext.com/en/ir/pdf/sn_ir20221028_01e.pdf
[g23]: https://www.socionext.com/en/ir/pdf/sn_ir20230130_01e.pdf
[g24]: https://www.socionext.com/en/ir/pdf/sn_ir20230428_02e.pdf
[g24b]: https://www.socionext.com/en/ir/pdf/sn_ir20231031_02e.pdf
[g24c]: https://www.socionext.com/en/ir/pdf/sn_ir20240130_02e.pdf
[g25]: https://www.socionext.com/en/ir/pdf/sn_ir20240426_02e.pdf
[g25b]: https://www.socionext.com/en/ir/pdf/sn_ir20250131_02e.pdf
[g26]: https://www.socionext.com/en/ir/pdf/sn_ir20250428_02e.pdf
[g26b]: https://www.socionext.com/en/ir/pdf/sn_ir20251031_02e.pdf
[g27]: https://www.socionext.com/en/ir/pdf/sn_ir20260428_03e.pdf
[fc]: https://stockanalysis.com/quote/tyo/6526/forecast/
[s6526]: https://stockanalysis.com/quote/tyo/6526/statistics/
[s3035]: https://stockanalysis.com/quote/tpe/3035/statistics/
[nm]: https://finance.matsui.co.jp/news/623402/index
[kb]: https://s.kabutan.jp/news/n202612210442/
[kr]: https://www.36kr.com/p/3249948263293186
[xp]: https://www.xpeng.com/technology/turing_ai_chip
[ah]: https://chejiahao.autohome.com.cn/info/20731344?isfrom=m
[cb]: https://cryptobriefing.com/xpeng-turing-chip-sales-to-rivals/
[wy]: https://waymo.com/blog/2026/08/look-under-our-trunk/
[tnw]: https://thenextweb.com/news/waymo-custom-chip-robotaxi-tsmc-ojai
[nk]: https://www.nikkei.com/article/DGKKZO90208440T20C25A7DTB000/
[arm]: https://newsroom.arm.com/news/arm-agi-cpu-launch
[fdd]: https://www.govinfo.gov/content/pkg/FR-2025-01-16/html/2025-00711.htm
[jan]: https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm
[hcc]: https://chinaselectcommittee.house.gov/media/press-releases/moolenaar-ai-chipmaker-end-user-restrictions-undermined-by-loopholes
[av]: https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm
[mr]: https://www.thestar.com.my/tech/tech-news/2026/05/28/marvell-sees-custom-chip-revenue-topping-10-billion-by-2029-as-ai-demand-grows
[mv]: https://www.marvell.com/blogs/inside-marvell-expanding-custom-silicon-opportunity.html
[ft]: https://focustaiwan.tw/business/202610310007
[tf1]: https://www.trendforce.com/news/2026/10/19/news-mediateks-google-tpu-v9-shipments-may-slip-to-1q28-asic-race-heats-up-as-taiwan-firms-eye-new-opportunities/
[tf2]: https://trendforce.com/news/2026/10/14/ocp-in-focus-arm-targets-300b-cpu-market-by-2030-as-agentic-ai-redefines-data-center-architectures
