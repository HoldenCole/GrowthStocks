# SAMCO (6387, Tokyo Prime): research dossier

As of 26 Dec 2026. Share price ¥6,810 (25 Dec close). [R] [Price file][px] Accounts are in yen, Japanese GAAP, parent company only (it does not consolidate). The year ends 31 July, so **FY2027 = August 2026 to July 2027** and Q1 FY2027 = August to October 2026. Rates used for other currencies: $1 = ¥161.95, £1 = ¥206.9, $1 = CNY 6.68, 24 Dec 2026. [ECB rates][fx]

Labels: [R] reported by a company, government or exchange. [G] management guidance or claim. [C] consensus. [I] my inference or sum. [S] secondary source or third-party estimate. [X] seen only as a search extract; the page was refused or not opened.

Data files, all in `processed/`: `accounts.csv` (3,183 lines, three statements, FY2020 to Q1 FY2027, with page), `accounts_checks.csv` (286 checks, none failed), `quarters_derived.csv` (single quarters by subtraction), `segments.csv` (3,202 lines: orders, backlog, sales by product, use, region, from 2002), `forecast_record.csv` (18 years), `machine_prices.csv` (26 public awards), `laser_plant_tools.csv`, `price_vs_group.csv`, `industry_peers.csv`, `facts.csv`. Links and hashes of all PDFs: `raw/pdf_manifest.csv` (PDFs stay local). Annual accounts are audited (KPMG Azsa). Quarter results have no auditor review.

What it does: SAMCO makes machines that etch (cut patterns) and coat small wafers with plasma. Customers make lasers, LEDs, phone radio filters, sensors, power chips and quantum devices. Universities buy a large part.

## The 10 facts that matter most for valuation

1. **The "fivefold" jump in light-chip tools is mostly a weak base.** Q1 sales for light devices were ¥1,352M against ¥273M a year before. [R] [Q1 deck][k1] But the three quarters in between averaged about ¥1,270M. [I] Against those, Q1 is only about 6% higher. The line also covers LEDs, micro LED and light sensors, not only lasers. [R] [Q1 results][r1]
2. **Orders are the real news.** Q1 orders ¥6,321M (+103%), backlog ¥13,938M (+108%). [R] [Q1 results][r1] Backlog plus Q1 sales is ¥17.8B, above the ¥14.5B plan for the year, which was not raised. [I]
3. **SAMCO does not say how much of the backlog is for laser plants, or in which countries.** This is the fact that would settle the case, and it is MISSING.
4. **China was all of last year's growth.** China sales went from ¥1,414M to ¥2,771M (25.7% of sales). Sales without China: ¥7,928M to ¥8,029M, up 1.3%. [R]/[I] [Annual report FY2026][ar26]
5. **Real laser and transceiver makers are customers.** Annual reports list Lumentum Japan, Applied Optoelectronics, Mitsubishi Electric, Nichia and Hamamatsu Photonics among receivables or prepayments. [R] [FY2026][ar26] [FY2023][ar23] The named laser sums are small: about ¥0.1–0.2B each.
6. **The biggest rival has the biggest customer.** Oxford Instruments supplies Coherent's 6-inch plants. Its chip-tool division took £132M (¥27B) of orders in April–September 2026, about 75% for data links. [R] [Oxford call][oxc] SAMCO took ¥10.6B for all uses in May–October. [I]
7. **SAMCO earns far more on it.** Operating margin 27.8% last year and 33.6% in Q1, after all costs. No stock pay. [R] [FY2026 results][r4] [Q1 results][r1] Oxford's division made 2.6%. [R] [Oxford FY2026][oxr]
8. **It has missed its own first sales forecast in 13 of 18 years.** Average gap −11%. The bad years were −39% (FY2012) and −43% (FY2017). [I] `forecast_record.csv`. The last six years were within −5% to +6%.
9. **It is a cycle stock.** Sales fell 27% after the 2001 telecom bust, 23% in FY2009, 27% after the LED boom and 42% in FY2017, when it made a loss. [R] From FY2008 to FY2026 sales grew only 4.1% a year. [I]
10. **EV is ¥44.8B: 3.4 times twelve-month sales, 10.8 times operating profit, 20 times this year's planned EPS.** [I] Net cash is ¥9.9B, of which ¥2.6B is customer prepayments. No options, warrants or convertibles. [R] [Q1 results][r1] [Annual report FY2026][ar26]

House spec map: A segments = 1. B drivers and L unit economics = 3. C guidance and record = 5. D capital, F costs, H management = 6. E deals = 6. G customers and geography = 1 to 3. I industry = 4, 7, 9. J bull and bear = 10. K events = 11.

## MISSING

| Item | What was tried |
|---|---|
| Backlog by use, by country, by customer | All results, decks, annual reports since 2008. Only by product type |
| China sales in Q1 FY2027 | Q1 results and deck give "Asia" only |
| What China buys (lasers, power, filters, research) | Not given. Only two China customer names in prepayments |
| Delivery time in months | Not given in any filing. Company says it is shortening it and builds ahead of orders. The orders are all inside one year at signing |
| Cancellations | Not disclosed. Orders roll into backlog exactly every quarter, so any cancellation is netted inside orders |
| Laser-only sales | Only "optoelectronics", which includes LED, micro LED, VCSEL and photodiodes |
| Power-chip sales | Sit inside "electronic parts" with filters, sensors and radio chips |
| Price list | None. Public award prices used instead (26 cases) |
| SAMCO units in any laser plant | Not disclosed. One Chinese plant's tool list found; it does not name the makers |
| Share of the InP etch market | No reliable figure. Report sellers disagree (from "<1%" of all dry etch to 4.3% of compound etch) [X]; not used |
| Mitsubishi Electric's own release on laser capacity | Trade paper only |
| Analyst consensus with source page | FMP refused on the current plan. Stock site has no forecast page. A Japanese site shows ¥15.4B sales for FY2027 [X]; page refused. No target price found |
| Dated news saying why the stock fell | No company event found. Group comparison used instead |
| Coherent's full Q1 call text; LightCounting and Yole pages | Login or refused. Other pages used |
| Exchange page with daily price limits | Page refused |
| Date for the ¥20B capacity, and its cost | Deck says only "in sight" |
| Sales by use, first half of FY2008 | File read did not add up, so the rows were left out |
| Consumption-tax basis of the public award prices | Not stated on the list; most likely included |

## 1. Sales and orders

**Years (¥M).** [R] [FY2026 results][r4], `accounts.csv`. Margins [I].

| | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Q1 FY26 | Q1 FY27 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Orders | 8,402 | 8,221 | 8,146 | 9,104 | **17,134** | 3,109 | **6,321** |
| Backlog, end | 5,028 | 5,419 | 5,362 | 5,124 | 11,457 | 6,706 | **13,938** |
| Sales | 6,401 | 7,830 | 8,203 | 9,342 | 10,800 | 1,527 | 3,840 |
| Gross margin | 49.8% | 49.4% | 51.1% | 50.0% | 51.3% | 49.1% | 52.3% |
| Operating profit | 1,371 | 1,858 | 2,017 | 2,342 | 3,004 | 151 | 1,292 |
| Operating margin | 21.4% | 23.7% | 24.6% | 25.1% | 27.8% | 9.9% | 33.6% |
| Net profit | 1,052 | 1,366 | 1,471 | 1,697 | 2,230 | 124 | 874 |

**Single quarters (¥M).** [I] by subtraction, `segments.csv` and `quarters_derived.csv`. From FY2009 in the file.

| | Q1 | Q2 | Q3 | Q4 |
|---|---:|---:|---:|---:|
| Orders FY2024 | 1,355 | 2,308 | 2,001 | 2,482 |
| Orders FY2025 | 2,126 | 2,167 | 2,284 | 2,528 |
| Orders FY2026 | 3,109 | 4,316 | 5,430 | 4,279 |
| Orders FY2027 | **6,321** | | | |
| Sales FY2024 | 1,380 | 2,725 | 1,654 | 2,444 |
| Sales FY2025 | 1,276 | 2,845 | 2,120 | 3,100 |
| Sales FY2026 | 1,527 | 3,061 | 2,827 | 3,386 |
| Sales FY2027 | **3,840** | | | |
| Backlog FY2026 | 6,706 | 7,961 | 10,564 | 11,457 |

The first quarter is always the weakest. That is why the yearly growth rate looks so high. Orders were above sales in each of the last five quarters (1.65 times in Q1). [I]

**By use, new groups (¥M).** [R] [FY2026 deck][k4] [Q1 deck][k1]

| | FY2025 | FY2026 | Change | Q1 FY26 | Q1 FY27 | Change |
|---|---:|---:|---:|---:|---:|---:|
| Light devices ("opto") | 3,124 | 4,084 | +31% | 273 | 1,352 | +394% |
| Electronic parts (sensors, power, radio, phone filters) | 2,283 | 3,329 | +46% | 578 | 1,014 | +75% |
| Leading edge (quantum, health, wafer fault checks, university shared rooms) | 2,254 | 1,405 | −38% | 372 | 1,061 | +185% |
| Other | 325 | 456 | | 15 | 0 | |
| Parts and maintenance | 1,354 | 1,523 | +12% | 286 | 412 | +44% |

The groups were redrawn in September 2026. For FY2024–FY2026 the old "compound semiconductor" line ran 3,437 / 3,066 / 4,474. By quarter in FY2026: 335, 1,120, 1,033, 1,987. [I] `segments.csv`. So the step up came in FY2026, not in Q1.

**Why it rose.** The company says strong demand for optical links in AI data centers, plus better sales in the two other groups. [G] [Q1 results][r1] It gives no customer or country. Production tools were 61% of Q1 sales, up from 47%. [R] [Q1 deck][k1]

**By country (¥M).** [R] Revenue notes, [FY2026][ar26] [FY2024][ar24]

| | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---:|---:|---:|---:|---:|
| Japan | 4,138 | 5,145 | 4,408 | 5,755 | 4,346 |
| China | 1,053 | 1,269 | 1,936 | 1,414 | **2,771** |
| Taiwan | 171 | 248 | 350 | 549 | 717 |
| Korea | 322 | 475 | 506 | 341 | 463 |
| Other Asia | 214 | 109 | 113 | 218 | 572 |
| North America | 391 | 445 | 824 | 830 | 1,435 |
| Europe | 75 | 64 | 51 | 220 | 370 |
| Other | 33 | 71 | 12 | 11 | 122 |

Q1 FY2027: Japan 40%, Asia ¥1,732M (45%), North America ¥281M, Europe ¥277M. [R] [Q1 results][r1] Japan fell 24.5% in FY2026.

**Backlog by product, October 2026.** Etch ¥8,465M, coating ¥3,352M, cleaning ¥1,095M, parts ¥1,027M. [R] [Q1 results][r1] Coating orders in Q1 (¥1,228M) were 2.4 times coating sales, so mix may shift. [I]

**When it turns into sales.** No contract is longer than one year at signing. [R] [Annual report][ar26] So most of the ¥13.9B should ship by October 2027. [I] Domestic sales are booked at shipment, exports at customs clearance, installation later. [R]

**Prepayments are a good sign.** They rose from ¥437M (July 2025) to ¥1,545M (July 2026) and ¥2,648M (October 2026). [R] `accounts.csv`

## 2. China

- **Size.** 25.7% of FY2026 sales. First half ¥1,004M, second half about ¥1,767M (28% of second-half sales). [R]/[I] Rising within the year.
- **Record.** Up 20% in FY2023, up 53% in FY2024, down 27% in FY2025, up 96% in FY2026. [I] It is lumpy.
- **Machines.** About 500 sold there by January 2026, against 170 in October 2020. [R] [FY2026 deck][k4] [October 2020 deck][k2010]
- **Who.** Two names appear in July 2026 prepayments: "Shaanxi Electronic Information" (¥163M) and "Jiangsu Source Communication" (¥128M). [R] [Annual report][ar26] The second looks like the Jiangsu unit of laser and transceiver maker Source Photonics. [I] I could not prove the link. Source Photonics' owner announced a $1.2B laser chip and module expansion in Changzhou, Jiangsu, in June 2026. [R] [Securities Times][stcn]
- **Demand there.** Yuanjie, the largest Chinese laser chip seller, says sales grew 320% in the first nine months of 2026 and has two new orders of RMB 1.78B and RMB 1.74B. [R] [Securities Times, 16 Dec 2026][yj]
- **Japan's rules.** Since July 2023 Japan needs a permit for 23 kinds of advanced chip tools, including 3 etch and 11 coating kinds. China needs single permits. [S] [Timewell][tw] SAMCO reports no permit problem. Its FY2025 annual report mentions an inspection of its export controls by the trade ministry as a board topic. [R] [FY2025][ar25] Whether any SAMCO model is on the list: MISSING.
- **New rules coming.** Japan published more changes on 18 December 2026, in force 18 February 2027. A US bill to push allies on chip tools to China failed in the House on 16 December 2026. [S] [Timewell][tw] I could not find the item list, so the effect on SAMCO is unknown.
- **China's own rules.** Since 6 January 2026 China bars dual-use exports to Japan for military use, with a wide catch-all. [S] [National Law Review][nlr] Indium phosphide wafers need export permits. [R] [AXT][axtq3] This can slow SAMCO's customers in Japan and the US.
- **Local rivals.** AMEC and Naura are strong in silicon. I found no proof of an indium phosphide win by them. That is absence of evidence, not safety.

**Without China:** FY2026 ¥8,029M, up 1.3%. If China sales stopped, FY2026 operating profit would fall by about ¥1.3B, or 43%, at the 46% loss rate seen in FY2017. [I]

## 3. Who buys, and sales built from drivers

**Named customers.** [R] Lists of receivables, contract assets and prepayments. These are year-end balances, not sales. [FY2026][ar26] [FY2025][ar25] [FY2024][ar24] [FY2023][ar23]

| Group | Names and balances (¥M) |
|---|---|
| Laser and light | Lumentum Japan (104 + 64 in 2026; 102 in 2025), Applied Optoelectronics (182 prepaid, 2026), Nichia (133 in 2026; 313 in 2024), Mitsubishi Electric (171 in 2023), Hamamatsu Photonics, Furukawa Electric (84 in 2024), Stanley, Sony Semiconductor |
| Radio filters | Skyworks Filter Solutions Japan: ¥1,083M, **10.0% of FY2026 sales**; 18.9% in FY2022. Taiyo Yuden |
| Research | NICT, RIKEN, DTU (Denmark), Argonne (US), III-V Lab (France, two InP etchers, [deck][k2503]) |
| Other | SpaceX (41), Konica Minolta, Kyocera, Fujitsu, Novel Crystal |

Coherent, Sumitomo Electric and Broadcom do not appear in the four lists I read. The lists show only the largest names.

**Price of a machine.** The Japanese government prints award prices. I found 26 SAMCO awards from 2021 to 2024. [R] [example list][cas] `machine_prices.csv`

| Measure | ¥M |
|---|---:|
| Lowest / highest | 18 / 433 |
| Median | 75 |
| Mean without the ¥433M lot | 63 |
| Coating tool for superconducting quantum chips (2024) | 120 |

These are research tools, prices as published (most likely with 10% tax). Factory tools with cassette loading should cost more. [I]

**Check.** FY2026 equipment and installation sales were ¥9,277M. [R] At ¥63–75M each that is about 125–145 machines. [I] The company went from 4,900 to 5,000 machines sold between October 2025 and August 2026. [R] The two fit.

**Tools in a laser plant.** One source: the 2026 environmental filing of a Hangzhou maker of high-performance lasers, planned investment RMB 1.0B, 10 million chips a year. [R] [Filing, printed pages 36–37][eia]

| Tool | Units | SAMCO sells the type |
|---|---:|---|
| Indium phosphide etcher | 2 | yes |
| Oxide etcher | 1 | yes |
| Plasma coating (PECVD) | 2 | yes |
| Oxygen asher | 2 | yes |
| Growth reactor (MOCVD) | 2 | no |
| Stepper, aligner, e-beam, evaporator, anneal | 5 | no |

So **about 7 machines, or roughly ¥0.5B, per 10 million chips a year, if SAMCO won all of them**. [I] One plant only, on small wafers. Bigger wafers need fewer tools per chip.

**Laser market to tool demand.** The laser chip market is put at $3.9B in 2025 and $22.9B in 2030. [S] [CIC, in Yuanjie's draft Hong Kong prospectus][hk] Yuanjie's data center chips sold at RMB 22.2 (about $3.3) in 2025. [R] [same prospectus][hkf]

| Average chip price [I] | Extra chips a year by 2030 | Tools of SAMCO's types | Spend over 5 years | A year | A year if larger wafers halve the need |
|---|---:|---:|---:|---:|---:|
| $3.3 | 5.7B | 4,000 | ¥300B | ¥60B | ¥30B |
| $6 | 3.2B | 2,200 | ¥166B | ¥33B | ¥17B |
| $10 | 1.9B | 1,330 | ¥100B | ¥20B | ¥10B |

Cross-check: Oxford alone booked about £99M (¥20B) of data-link orders in six months. [I] from [the call][oxc]. So the field is at least the size of the middle rows today. At a 20% share SAMCO's laser sales would be ¥2–12B a year. [I] FY2026 light-device sales were ¥4.1B.

**Sales model for the modeler.** [I]

| Driver | FY2026 | FY2028 plan |
|---|---:|---:|
| Machines | about 125–145 | about 205–245 |
| Price each | ¥63–75M | ¥63–75M |
| Equipment and installation | ¥9.3B | about ¥15.5B |
| Parts and service (14%) | ¥1.5B | about ¥2.5B |
| Sales | ¥10.8B | ¥18.0B [G] |

**Laser and wafer capacity plans**

| Company | Plan | Source |
|---|---|---|
| Coherent | InP output doubled in a year, a quarter early; double again by end-2027. Quarterly capital spending $776M, from $104M | [R]/[G] [results][coh] [call summary][cohc] |
| Lumentum | Expanding two InP plants in Japan now. Greensboro, US: first sales early 2028, full by end-2028 into 2029. "Significantly behind" demand | [G] [Semiconductor Today, Aug 2026][lite] |
| Applied Optoelectronics | Laser capacity up about 350% by end-2027 | [G] [release, Apr 2026][aoi] |
| Mitsubishi Electric | 3x FY2024 level in FY2028, 4x in FY2029. New laser tools go in during 2027 | [S] [Sangyo Times, 10 Apr 2026][sgy] |
| Furukawa Electric | 5x or more in 2028 against FY2025; new plant in Kitakami, total ¥38B, start April 2028 | [S] [Sangyo Times][sgy] |
| Sumitomo Electric | Light devices for data centers: 12x 2023 level by 2028. Wafers: April plan 2.4x 2023 by 2028; raised to 3.1x FY2024 by FY2028 for about ¥18B | [S] [Sangyo Times][sgy] [TechNews][tn] |
| JX Metals (wafers) | About 3x 2025 by 2030, about ¥20B, in steps from FY2027 | [S] [Sangyo Times][sgy] |
| AXT (wafers) | Passed its 2026 doubling in August; double again in 2027. Backlog over $500M | [S] [Semiconductor Today, Nov 2026][axt] |
| Yuanjie (China) | Laser project raised to RMB 757M, of which RMB 689M for equipment; plus RMB 1.25B second base over 18 months | [R] [notice 1][yj1] [notice 2][yj2] |
| Source Photonics (China) | $1.2B chips and modules, Changzhou | [R] [Securities Times][stcn] |
| Vertilite (China) | About RMB 5B InP laser base, Changzhou | [S] [Compound Semiconductor][cs] |

SAMCO's best openings are in Japan (Lumentum Japan, Mitsubishi Electric, Furukawa, Sumitomo), at Applied Optoelectronics and in China. [I] All these plans end in 2028–2029. A tool maker's orders peak before the plants fill.

## 4. Rivals

| Rival | What is known |
|---|---|
| **Oxford Instruments** (UK) | Called "the leading supplier of InP plasma etch equipment to the datacom market"; supplies Coherent in Texas and Sweden. [S] [Semiconductor Today][oxco] Division sales £108.5M in FY March 2026; margin 2.6%. H1 orders £132M, more than double; lead time about 12 months; site can handle £250M of tool sales a year. [R] [results][oxr] [call][oxc] Also won a large multi-year US order and an order from quantum firm Rigetti. [R] [results][oxr] |
| Oxford's sale | It sold NanoScience (cooling and magnets for quantum work) to Quantum Design on 2 January 2026 for £55.4M. [R] [results, note 13][oxr] [buyer][qd] It kept etch and coating. The sale made it more focused on SAMCO's market, not less |
| SPTS (KLA) | Sells InP etch processes. No 2026 laser order found |
| Plasma-Therm (US, private) | Full range of etch and coating. No 2026 laser order found |
| Veeco, Aixtron | Neighbors, not direct rivals: growth and facet coating. Veeco took over $250M of InP laser orders, deliveries from 2026, faster in 2027. [R] [Semiconductor Today][veeco] |
| Lam, Tokyo Electron, ULVAC | Far larger, mostly 300 mm silicon; ULVAC also power and displays. No sourced laser win found |
| AMEC, Naura, Leuven Instruments | Silicon first. No sourced laser win found |

**Why pick SAMCO.** Long work with small and odd-shaped wafers; same chamber from lab to factory tool, so a recipe moves over; full set of etch, coating and cleaning; direct sales, no agents. [G] [Company model page][model] [December 2026 product note][rie] SAMCO claims smooth, low-damage InP etch on 3, 4 and 6-inch wafers. No test numbers are given. [G] [InP page][inp] Japanese makers can also get service nearby. [I]

**Why not.** Oxford already supplies Coherent. SAMCO's cassette-type InP factory tools were launched only in 2026, three of them in December. SAMCO's market is a niche: it says compound tools are "a few percent" of all chip tools. [G] [model page][model]

**Share, my sum.** Yole puts compound chip tools at about $10B a year. [S] quoted by [Oxford][oxr] SAMCO's FY2026 sales are about 0.7% of that. [I] This market includes growth reactors and silicon carbide tools it does not make.

## 5. Plans, record, plant and past cycles

**Guidance.** [G] [FY2026 results][r4] [FY2026 deck][k4]

| ¥M | FY2026 actual | FY2027 plan | FY2028 plan | FY2028 old plan |
|---|---:|---:|---:|---:|
| Sales | 10,800 | 14,500 | **18,000** | 12,300 |
| Growth | 15.6% | 34.3% | 24.1% | |
| Operating profit | 3,004 | 3,880 | 4,880 | 3,140 |
| Margin | 27.8% | 26.8% | 27.2% | 25.6% |
| Sales abroad | 59.8% | 60% | 60% | 50% |

FY2027: net profit ¥2,740M, EPS ¥341.12, dividend ¥75, $1 = ¥155. H1 sales plan ¥7,000M. Q1 already made 55% of it, and 33% of the year's operating profit. [I]

**Record: first forecast against result.** [R]/[I] `forecast_record.csv`

| Year | Forecast sales | Actual | Gap | Operating profit gap |
|---|---:|---:|---:|---:|
| FY2009 | 5,800 | 4,039 | −30% | −57% |
| FY2011 | 6,000 | 5,253 | −12% | −24% |
| FY2012 | 6,300 | 3,829 | **−39%** | −73% |
| FY2013 | 5,400 | 4,201 | −22% | −63% |
| FY2014 | 5,050 | 4,233 | −16% | −59% |
| FY2016 | 6,400 | 5,345 | −16% | −10% |
| FY2017 | 5,500 | 3,125 | **−43%** | loss |
| FY2018 | 4,500 | 5,466 | +21% | +70% |
| FY2019 | 6,400 | 4,936 | −23% | −66% |
| FY2020–FY2025 (six years) | | | −5% to +2% | −1% to +20% |
| FY2026 | 10,200 | 10,800 | +6% | +22% |

**Past falls.** [R]/[I] `segments.csv`, [FY2002 results][r2002]

| Bust | Orders | Sales | Backlog | Profit | Cause given |
|---|---|---|---|---|---|
| FY2001→FY2002 | not read | 4,078→2,966 (−27%) | | Net −49% | Telecom and optical bust |
| FY2008→FY2009 | 5,522→2,678 (−52%) | −23% | 1,752→391 (−78%) | Operating −51% | Financial crisis |
| FY2011→FY2012 | 5,183→3,011 (−42%) | −27% | | Operating −60% | Fewer factory-tool orders in Asia: euro debt crisis, strong yen, China slowdown; big LED tools fell |
| FY2016→FY2017 | 6,157 (FY2015)→3,441 (−44%) | −42% | | ¥744M profit→¥279M loss | Weaker spending on radio chips and parts; projects pushed back |

- **The LED case is the closest match.** In September 2011 SAMCO forecast +20%. Three months later it cut the year by 28%, after first-quarter orders fell 59%. [R] [Dec 2011 notice][cut2011] Light-device sales fell 41% that year. [I]
- **The 2001 case is the same product.** SAMCO wrote that etch tools for telecom use "did not move at all", and coating tools for optical telecom plants stalled in the second half. [R] [FY2002 results][r2002] Sales passed the FY2001 level again only in FY2007. [I]
- In FY2017 each ¥100 of lost sales cost ¥46 of operating profit. [I] If sales fell 42% from ¥18.0B, operating profit would drop from ¥4.9B to about ¥1.4B. [I]

**Factory.** SAMCO designs and tests; partners build. [R] Partners can handle up to about twice today's assembly. Test room for small and mid tools is up about 50%; the same for larger tools has begun. The company says ¥20B of yearly capacity is "in sight". [G] [FY2026 deck][k4]

| Project | Cost | Date |
|---|---:|---|
| New head office and plant, Kyoto | ¥1,501M (¥701M paid, mostly land) | started March 2021; **done July 2029** |
| Air conditioning, second production building | ¥35M | December 2026 to July 2027 |
| Technology development building | finished | September 2025 |

[R] [Annual report FY2026][ar26]. So growth to ¥20B needs little money. Above that needs people, partners and the 2029 plant. [I]

## 6. Costs, margins, cash, shares

- **Margins are on full cost.** Research is expensed. There is no stock pay. [R] [Annual report][ar26] Twelve months to October 2026: sales ¥13,113M, gross margin 51.8%, operating profit ¥4,145M (31.6%), net profit ¥2,981M. [I]
- **Why it rises.** Q1 selling and admin cost rose 20% while sales rose 151%. [I] The company also cites fewer discounts and better use of its plant. [G] [June 2026 notice][up26]
- **It plans lower margins.** FY2027 gross margin 50.1%. The tool cost ratio is planned at 46.6% against 44.3%. [G]
- **Research cost** ¥378M, 3.5% of sales. [R] Low for a tool maker. Oxford aims for 8–9%. [R] [Oxford][oxr] A risk if rivals out-spend it.
- **Service and parts** ¥1,523M, 14.1% of FY2026 sales; 10.7% in Q1. [R] Low, so there is little cushion in a slump.
- **People.** 201 staff, average pay ¥7.2M, up 7.8%. [R] Sales per head ¥54M. [I]

**Cash (¥M).** [R] `accounts.csv`

| | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---:|---:|---:|---:|---:|
| Operating cash flow | 1,181 | −189 | 1,642 | 1,206 | 3,807 |
| Plant bought | −234 | −19 | −256 | −407 | −121 |
| Dividends | −241 | −281 | −361 | −361 | −482 |

FY2026 cash flow got ¥1,108M from customer prepayments and ¥1,327M from collecting receivables and contract assets. Without these it was about ¥1.4B. [I] Five-year operating cash flow is 98% of five-year net profit. [I]

**Balance, 31 October 2026 (¥M).** Cash 10,944; borrowings and leases 1,023; work in process 2,970; land 3,464; net assets 15,913; total 22,954. [R] [Q1 results][r1]

**Shares.** 8,042,881 issued, 10,573 held by the company, 8,032,308 outstanding. No options, rights or convertibles, so diluted equals basic. Last new shares: 1,000,000 in September 2015. [R] [Annual report][ar26] The founder group holds about 33–36%; free-trading shares about 5.96M. [S]/[I]

**Dividend.** ¥75, payout 27%, yield 1.1%. Flat in the FY2027 plan. [R]/[G] No buyback found.

**Owners, 31 July 2026.** [R] [Annual report][ar26]

| Holder | Share |
|---|---:|
| Samco Science and Technology Foundation | 12.45% |
| Osamu Tsuji (founder, chairman and CEO) | 10.73% |
| Samco Engineering (Tsuji's holding company) | 10.09% |
| Master Trust Bank of Japan (trust) | 8.05% |
| Kazumi Tsuji | 2.51% |
| Nomura group | 5.22% on 15 Dec 2026, from 6.27% on 30 Oct and 8.40% in June. [S] [filing note][nom] |

Nomura has been a steady seller.

**Management.** Mr. Tsuji is 84. President since 2018 is Tsukasa Kawabe (about 52). **He is the founder's son-in-law.** [R] [Annual report, notes to directors][ar26] Nine directors, three outside. No pay or nomination committee. Directors' pay ¥177M for five, of which ¥40M is tied to profit and capped. No one is paid in shares. [R] [Annual report][ar26] [Governance report][cg] The 27 October 2026 meeting passed all items. [R] [Notice][agm] Succession is settled inside the family; what happens to the founder's stake is the main open question. [I]

**Split of the shares.** The minimum lot costs about ¥681,000. On 23 October 2026 the company said it would "consider" a lower lot size; nothing decided. [R] [Notice][unit]

**Deals in the last 24 months.** No acquisition, sale or capital raise found. It signed an academic exchange memo with IIT Delhi in September 2025. No money involved that I could see. [R] H1 FY2026 deck, link in `raw/pdf_manifest.csv`

## 7. The big idea: 5 to 10 years

| Theme | Size | Source |
|---|---|---|
| Laser chips | $3.9B (2025) to $22.9B (2030) | [S] [CIC][hk] |
| Laser and light chips for AI links | $2.3B (2025) to $30B (2031); 74% from links inside the rack | [S] Yole, in [Compound Semiconductor, Oct 2026][cs]. Yole reissued its figures in November [X] |
| Optical modules, three paths to 2031 | about $94.5B base; $213B high; **$52B low with a 35% fall in 2028–2029** | [S] LightCounting, read off charts by [SimpleTechTrend][lc] |
| Compound chip tools | about $10B a year | [S] Yole, in [Oxford][oxr] |
| Quantum computers | 41.8% a year growth, no yen size given | [G] quoted by [SAMCO][k4] |
| Quantum chip foundry work | $0.1–0.2B (2026) to $1.6–3.2B (2036) | [X] one report seller |
| Micro displays | No sourced tool market. Oxford got one £10M order | [R] [Oxford][oxr] |

**Light for copper.** Lumentum expects large shipments of lasers for in-rack links from the second half of 2027, for use in 2028. [G] [August call][litec] Yole says wafer capacity on paper is about twice demand, but usable supply is short for two to three years. [S] [Compound Semiconductor][cs] So the tool rush may be 2026–2028, followed by a pause.

**Quantum.** SAMCO sells to RIKEN, DTU and Japan's AIST, and lists tools for superconducting chips. The whole "leading edge" line, which holds much else, was ¥1.4B in FY2026 and ¥1.1B in Q1. [R] It will not carry the company by 2031. [I]

**Power chips.** Oxford calls silicon carbide "weak globally". [R] [Oxford][oxr] SAMCO quotes 5.4% a year. [G]

**Five times larger = ¥54B.** That needs 17.5% a year for ten years. What must happen [I]:
1. Light-device sales go from ¥4B to about ¥25–30B a year. That is around half of today's visible field, or a third of one twice as large.
2. SAMCO becomes process of record at two or three of the largest laser makers. Not shown so far.
3. China stays open and local tools stay weak in indium phosphide.
4. Capacity goes to 2.5 times the ¥20B now in sight.
5. The slump after 2028 is short.

It is possible, not likely. I would put it near one in ten over ten years. [I]

**Ten times larger = ¥108B.** About 7% of today's whole compound tool market, against 0.7% now, and 26% a year for ten years. I find no evidence for it. It would need a new product field.

**Reaching the caller's cases by 2031.** ¥24.8B needs 11% a year after the FY2028 plan. ¥35.3B needs 25% a year. [I] The first is fair if there is no bust; past cycles say one is likely in that window.

## 8. Why the stock fell from ¥16,930

No company bad news was found. Orders and profit rose the whole time. The stock fell with its group. [I] `price_vs_group.csv` (16 June 2026 close = 100)

| | 15 Jul | 31 Aug | 25 Nov | 25 Dec |
|---|---:|---:|---:|---:|
| **SAMCO** | 77 | 55 | 31 | **42** |
| AXT | 57 | 65 | 34 | 38 |
| Applied Optoelectronics | 64 | 63 | 22 | 19 |
| Furukawa Electric | 82 | 87 | 34 | 43 |
| Fujikura | 109 | 116 | 44 | 50 |
| Aixtron | 75 | 64 | 45 | 54 |
| Lumentum | 86 | 105 | 54 | 72 |
| Coherent | 78 | 73 | 51 | 67 |
| US chip fund | 94 | 86 | 65 | 72 |
| Nikkei 225 fund | 99 | 96 | 83 | 87 |

What seems to have mattered, in order [I]:
1. **It had run too far.** From ¥4,395 on 9 January to ¥16,930 on 16 June: nearly fourfold. At the top it cost about 50 times the EPS now planned for FY2027.
2. **The AI-light group fell in July and again in November.** SAMCO dropped in the same weeks.
3. **Small float.** About ¥1.4B trades a day. Nomura cut its stake over the period.
4. **Plan not raised.** On 9 December the stock opened up, reached ¥7,170 and closed at ¥6,130, down 5.3%. [S] [article][jio]

It is still up about 60% from 22 December 2025. [I]

## 9. Peers

List fixed on 26 Dec 2026, 04:06 UTC, before any ratio was read. Lam, Tokyo Electron, KLA and Naura were left out as far larger and silicon-based. All values read 26 Dec 2026; sources in `industry_peers.csv` (StockAnalysis statistics and forecast pages). [S]/[C]

| Peer | Sales, last 12 months | Growth this year | Next year | Gross margin | Operating margin | EV | EV/sales |
|---|---:|---:|---:|---:|---:|---:|---:|
| Aixtron | €545M | 3% | 58% | 42.4% | 20.0% | €2.81B | 5.15 |
| Veeco | $726M | 18% | 33% | 37.9% | 5.0% | $1.99B | 2.75 |
| Axcelis | $890M | 10% | 22% | 42.8% | 10.3% | $2.57B | 2.89 |
| Oxford Instruments | £439M | 6% | 7% | 55.9% | 17.3% | £1.44B | 3.29 |
| ULVAC | ¥290B | 8% | 5% | 28.8% | 8.1% | ¥262B | 0.90 |
| AMEC | CNY 14.7B | 33% | 46% | 38.5% | 13.2% | CNY 227B | 15.51 |
| PVA TePla | €251M | 5% | 33% | 29.7% | 2.3% | €587M | 2.34 |
| Shibaura Mechatronics | ¥89B | 26% | 20% | 39.0% | 15.6% | ¥129B | 1.45 |
| **SAMCO** | ¥13.1B | 34% [G] | 24% [G] | 51.8% | 31.6% | ¥44.8B | **3.41** |

The middle peer is at 2.8 times. AMEC is an outlier: the market pays for China's self-supply. The house rule (`fair_multiple.py`) gives a middle ratio of 0.68, so it multiplies its formula by 0.88. Veeco and Axcelis are merging; closing is now expected by end-March 2027, subject to China. [R] [notice][vecoacls]

## 10. Bull case, bear case

**For**
- Backlog covers this year's plan and part of the next.
- Margins above 30% on full cost, and little money needed to grow to ¥20B.
- Net cash about 18% of market value; no dilution in 11 years.
- Laser makers in Japan, the US and China have dated plans to add two to twelve times capacity, and some already pay SAMCO.
- At the FY2028 plan the stock is about 2.5 times EV/sales and about 16 times earnings. [I]
- Oxford's 12-month lead times may push buyers to SAMCO. [I]

**Against**
- Last year's growth was all China. Rules can change by government order.
- The laser share of the backlog is hidden. The "fivefold" headline misleads.
- The leader is Oxford, with Coherent and a second large US buyer. SAMCO has no announced win of that size.
- Four busts in 25 years, each with sales down 23–42%. Two hit light-chip tools hardest (telecom 2002, LED 2012).
- LightCounting's low path has the module market falling 35% by 2029. SAMCO's orders would fall first and more.
- One phone-filter customer is 10% of sales.
- Founder is 84, his son-in-law is president, and the family group holds about a third.
- Research spending is thin. Service is only 14% of sales.

**My view.** A very good niche firm in a hot year. It is not a frontier company that could be far bigger by itself. The likely range in ten years is two to three times today's sales, with a deep dip on the way. [I]

## 11. Dated events

| Date | Event | Watch |
|---|---|---|
| 18 Feb 2027 | New Japanese export rules start [S] [Timewell][tw] | Any etch or coating item for compound chips |
| about 12 Mar 2027 | H1 FY2027 results. Date is my guess from past years | Orders above ¥5B? Plan raised? **China sales** (given at half-year) |
| by 31 Mar 2027 | Veeco–Axcelis closing [G] | China approval |
| about 11 Jun 2027 | Q3 results [I] | The plan was raised in May 2025 and June 2026 |
| July 2027 | FY2027 ends | ¥14.5B plan |
| about 14 Sep 2027 | Full year, new plan to FY2029 [I] | Whether growth continues past FY2028 |
| late Oct 2027 | Annual report | **Names in receivables and prepayments** |
| during 2027 | Mitsubishi Electric fits new laser tools [S] | Tool choice |
| end-2027 | Coherent and Applied Optoelectronics targets [G] | Order slowdown after |
| early 2028 | Lumentum Greensboro first sales; Furukawa plant April 2028 | Tool orders for these come in 2027 |
| July 2028 | FY2028 ends | ¥18.0B plan |
| July 2029 | New head office and plant done [G] | |

## 12. Checks and limits

- Balance sheets balance, cash ties, profit lines add up, and each year's figures match those reprinted a year later: 286 checks, none failed.
- Orders and backlog roll forward within ¥2 thousand in every year-to-date period checked (73, from FY2009), except FY2022 (−¥423M at the start of the year, change in sales rules).
- Country figures are rounded down, so sums fall ¥3–5M short.
- Installed-machine counts are round numbers from decks.
- The laser plant tool list is one case. The market table built from it is a rough size, not a forecast.
- "Lumentum", "Coherent" and market figures marked [S] come from trade press or summaries.

[px]: https://stockanalysis.com/api/symbol/a/TYO-6387/history?range=5Y&period=Daily
[fx]: https://api.frankfurter.dev/v1/latest?base=USD&symbols=JPY,CNY,GBP,EUR
[r1]: https://www.samco.co.jp/ir/library/uploads/FY2027_1Q_Financial_Results_JP.pdf
[k1]: https://www.samco.co.jp/ir/library/uploads/FY2027_Q1_Presentation_Materials.pdf
[r4]: https://www.samco.co.jp/whatsnew/uploads/114ee15ba6dad6b0a5a9321bd7c5cc41580406d9.pdf
[k4]: https://www.samco.co.jp/whatsnew/uploads/3d9e53935ad8e9f83b10efa4ab4603dde6a0252b.pdf
[ar26]: https://www.samco.co.jp/ir/library/uploads/e88d01cff1119d18f939c96fd30a1995e48a24b8.pdf
[ar25]: https://www.samco.co.jp/ir/library/uploads/829a67a0c7e5c15b8aa55c337b36db3e472f996c.pdf
[ar24]: https://www.samco.co.jp/ir/library/uploads/efdd1e9e31ae3cfb9eea5c800399ea7f9f14a3b6.pdf
[ar23]: https://www.samco.co.jp/ir/library/uploads/4e423811d62c7b2168ae6b46d9ebf2736ff1b867.pdf
[k2010]: https://www.samco.co.jp/whatsnew/uploads/8890512edee563561896d866ca644bcae2c55e25.pdf
[k2503]: https://www.samco.co.jp/whatsnew/uploads/fy46-2Q-Earnings-call.pdf
[up26]: https://www.samco.co.jp/whatsnew/uploads/earnings-revision-dividend-revision-3Q.pdf
[r2002]: https://www.samco.co.jp/ir/library/uploads/200207tanshin.pdf
[cut2011]: https://www.samco.co.jp/ir/library/uploads/20111208_33th1q-2.pdf
[cg]: https://www.samco.co.jp/whatsnew/uploads/cg_20261116.pdf
[agm]: https://www.samco.co.jp/ir/stock/meeting/uploads/47th%20period%20Resolution%20Notice.pdf
[unit]: https://www.samco.co.jp/en/ir/library/uploads/261023_Notice-Regarding-Position-on-Lowering-Minimum-Investment-Unit_Samco-Inc.pdf
[model]: https://www.samco.co.jp/ir/info/model/
[rie]: https://www.samco.co.jp/whatsnew/products/2026/12/590mmccp-rie-2001lc.php
[inp]: https://www.samcointl.com/?p=11794
[cas]: https://www.cas.go.jp/jp/seisaku/chotatsu/04tyoutasu/rakusatsu/1_buppin/pdf/808.pdf
[eia]: https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3249/site/attach/0/8a4d68f30f60412bb567dd32c2e10249.pdf
[hk]: https://www1.hkexnews.hk/app/sehk/2026/108326/a131067/sehk26032500790.pdf
[hkf]: https://www1.hkexnews.hk/app/sehk/2026/108326/a131067/sehk26032500799.pdf
[yj]: https://finance.eastmoney.com/a/202612153956102783.html
[yj1]: https://stockmc.xueqiu.com/202602/688498_20260210_O1GC.pdf
[yj2]: http://file.finance.sina.com.cn/211.154.219.97:9494/MRGG/CNSESH_STOCK/2026/2026-2/2026-02-10/11957443.PDF
[stcn]: https://stcn.com/article/detail/3965002.html
[tw]: https://timewell.jp/en/columns/semiconductor-equipment-industry-export-control
[nlr]: https://natlawreview.com/article/china-imposes-escalated-export-controls-dual-use-items-japan
[axtq3]: https://www.sec.gov/Archives/edgar/data/0001051627/000143774926033941/ex_1013304.htm
[axt]: https://semiconductor-today.com/news_items/2026/nov/axt-161126.shtml
[coh]: https://finviz.com/news/415844/coherent-corp-reports-first-quarter-fiscal-2027-results
[cohc]: https://statementdog.com/analysis/COHR/earnings_calls/321194
[lite]: https://semiconductor-today.com/news_items/2026/aug/lumentum-190826.shtml
[litec]: https://www.webull.com/news/15426275333481472
[aoi]: https://finviz.com/news/345458/aoi-expands-its-houston-area-footprint-to-900000-square-feet-to-increase-capacity-and-support-future-growth
[sgy]: https://www.sangyo-times.jp/article.aspx?ID=15055
[tn]: https://technews.tw/2026/07/03/sumitomo-electric-industries-raised-inp-capex/
[cs]: https://compoundsemiconductor.net/article/125737/AI_optics_a_USD30b_market_waiting_on_InP
[lc]: https://www.simpletechtrend.com/en/post/ocp-2026-lightcounting-cpo-npo-forecast-scenarios-en
[oxr]: https://www.oxinst.com/assets/uploads/Oxford_Instruments_plc_preliminary_FY26_results_9_June_2026.pdf
[oxc]: https://stockanalysis.com/quote/lon/OXIG/transcripts/672005-h1-2027/
[oxco]: https://semiconductor-today.com/news_items/2025/nov/oipt-coherent-171125.shtml
[qd]: https://thequantuminsider.com/2026/01/05/quantum-design-acquires-oxford-nanoscience-joining-two-historic-cryogeniccompanies/
[veeco]: https://semiconductor-today.com/news_items/2026/may/veeco-060526.shtml
[vecoacls]: https://finviz.com/news/413093/axcelis-technologies-and-veeco-instruments-provide-update-on-expected-timing-of-merger-closing
[nom]: https://maonline.jp/kabuhoyu/sh-s100zown
[jio]: https://jioinc.jp/investleaders/analysis_6387/
