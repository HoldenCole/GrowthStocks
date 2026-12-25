# 464A spot check, 24 December 2026

Model values read from `model.xlsx`. Source values read again from the PDFs, not from the dossier. JPY millions unless stated. The annual report was downloaded again for this check, because the first text copy did not load.

- **Q1 results:** https://www2.jpx.co.jp/disc/464A0/140120261014550614.pdf
- **Q1 slides:** https://www2.jpx.co.jp/disc/464A0/140120261014550627.pdf
- **Contract notice:** https://www2.jpx.co.jp/disc/464A0/140120260220566060.pdf
- **Upgrade:** https://www2.jpx.co.jp/disc/464A0/140120261014550601.pdf
- **FY2026 results:** https://www2.jpx.co.jp/disc/464A0/140120260713591990.pdf
- **Annual report FY2026:** https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YYOW.pdf
- **Mizuho loan notice:** https://www2.jpx.co.jp/disc/464A0/140120260114533236.pdf
- **Draft contract terms:** https://www.mod.go.jp/j/budget/release/pfi/satellite_constellation/pdf/

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Defence contract, total | 69,731 | 69,731, before tax, fees not included | Yes | Contract notice, page 1 |
| 2 | Its booking by year | 11%, 17%, 24%, 25%, 21% for FY27 to FY31 | Same. FY26 "under 2%" | Yes | Contract notice, page 1 |
| 3 | Contract end | 31 March 2031 | 31 March 2031 | Yes | Contract notice, page 1 |
| 4 | Cash and deposits, 31 Aug 2026 | 18,983 | 18,983 | Yes | Q1 results, page 4 |
| 5 | Loans, 31 Aug 2026 | 6,300 | 1,875 due within a year + 4,425 = 6,300 | Yes | Q1 results, page 4. The dossier table lacks the 1,875. I added it in `history464.py` |
| 6 | Satellites in use; being built | 10,997; 8,617 | 10,997; 8,617 | Yes | Q1 results, page 4 |
| 7 | Net assets; customer money received ahead | 32,202; 1,835 | 32,202; 1,835 | Yes | Q1 results, page 4 |
| 8 | Q1 sales; operating profit | 1,895; 594 | 1,895; 594 | Yes | Q1 results, page 5 |
| 9 | FY26 sales; operating loss; depreciation | 3,803; -833; 1,678 | 3,803; -833; 1,678 | Yes | FY2026 results |
| 10 | FY27 guidance: sales, operating, ordinary, net profit | 10,000; 2,000; 3,200; 2,700 | Same | Yes | Upgrade, page 1 |
| 11 | FY31 goal: sales, operating profit, EBITDA | 30,000; 3,000; 20,000 | ¥30.0B; ¥3.0B; ¥20.0B | Yes | Q1 slides, page 19 |
| 12 | Backlog: all; defence; fund grant | 98,760; 68,570; 19,500 | 987.6; 685.7; 195 (¥100M) | Yes | Q1 slides, order table |
| 13 | Cost of a batch: Nos. 13; 16 to 18; 19 to 21; 22 to 24; 25 to 27 | 2,024; 3,986; 5,894; 6,654; 6,047 | Same | Yes | Annual report, page 26 |
| 14 | Satellite life in the books | 5 years, straight line | 5 years, straight line | Yes | Annual report, pages 62 and 95 |
| 15 | Cost of a satellite launched in FY25 to FY26 | About 1,600, my estimate, then scaled by 0.97 | Five satellites, 7,976, or 1,595 each | Yes | Annual report, page 114 |
| 16 | Tax rate; tax worth of past losses | 30.5%; 1,119 | 30.5%; 1,119. The company gives them no value in its books | Yes | Annual report, page 75 |
| 17 | Data links; outside work, FY26 | 403; 1,069 | 403; 1,069 | Yes | Annual report, page 91 |
| 18 | Mizuho loan: limit; due date | 6,200; 31 March 2031 | ¥6.2B; 31 March 2031 | Yes | Loan notice |
| 19 | Extension of the contract | By agreement, no cap on number | "can be extended by agreement, to the point where extension is thought feasible" | Yes | Ministry papers of July and August 2025 and the terms of February 2026 |

**Not checked again:** analyst figures, peer multiples, rivals' image prices and resolution. They come from the dossier. The batches for Nos. 28 to 39 come from the placement filing and were not reopened.

**Estimated, not reported.**

- **Sales by kind in single quarters.** The company published 325 of image sales for Q1 FY26 and later 312 for the half year, so it moved some. I split the half evenly.
- **Defence sales in Q1 FY27,** 1,749: 583 a month, the rate of April and May 2026.
- **Quarterly cash flow.** None is published. I worked it out from the balance sheets.
- **Working dates** of satellites 13 and later.

## First version: what I changed after seeing a result

| Step | Bear | Base | Bull | With the big idea | Signal |
|---|---|---|---|---|---|
| First full run | 194 | 390 | 2,961 | 938 | **Watch** |
| Second run | 278 | 442 | 2,323 | 866 | Avoid |
| Third run, and as published | 278 | 442 | 2,059 | 816 | Avoid |

**Second run.**

- **Bull.** Its operating margin reached 47% in FY37. JSAT earns 30% with longer-lived satellites. I raised overhead growth, cut the FY37 image price from ¥255,000 to ¥225,000 and the share of capacity sold from 5.6% to 5.0%, slowed renewal growth from 5% to 4% a year, and stopped the fall in satellite cost at 1,750.
- **Bear.** The company kept launching for a contract it had lost. A board would stop. The fleet now runs off.
- **Base.** The least a buyer pays in 2032 rose from 0.8 to 1.25 times sales, after a look at Planet's lowest prices in 2024.

**Third run.** The bull exit multiple fell from 22 to 18 times operating profit in FY32, and from 18 to 15 in FY37. The first figures implied about 8 times sales. Takeovers went at 4 to 6. Share price paths now follow each case.

**Later, for accuracy.** I replaced my guesses for the start of service of Nos. 7 to 15 with the company's dates. The weighted value moved by about ¥1. I also changed what happens in base and bull if the contract is lost, and in bear if it is renewed. Neither touches a published value.

The bull changes lowered the value and moved the signal from Watch to Avoid. I made them because of the margin and the sales multiple, not to reach a verdict. A reader who prefers the first bull case should treat this as a Watch.

## Inputs settled before the revision run, 25 December 2026

Written after the skeptic review and **before any run of the revised model**. Order: Bear / Base / Bull. JPY millions unless stated. Numbers in brackets are reviewer items.

**New fact, not in the first version or in the review.** The cabinet approved the five-year defence plan on 18 December 2026. It covers April 2027 to March 2032. The outline sets about ¥0.9 trillion for "building the image satellite constellation" (page 12 of the PDF, "amounts under scrutiny, may change"). The text asks for one "more capable than the present one". The present contract is ¥283B with tax. Neither paper says who gets the money, or how it relates to the present contract. The shares closed at ¥1,112 on 18 December and ¥1,333 on 22 December, so the market has seen it. Sources: https://www.mod.go.jp/j/policy/agenda/guideline/plan/pdf/plan_outline.pdf , https://www.mod.go.jp/j/policy/agenda/guideline/plan/pdf/plan.pdf (page 5; money on page 27)

| Input | Old | New | Why, with the evidence |
|---|---|---|---|
| Net price per image, ¥000 (1) | 280 to 133 / 300 to 192 / 300 to 225 | 290 to 190 by FY32, then 2% a year down / 300 to 250 by FY32, then flat / 300 flat | QPS covers 7 x 7 km. Umbra's US$950 is for 5 x 5 km. Umbra's larger 0.5 m scene is US$1,900, about ¥308,000; by area, US$1,862. That is what the BUYER pays. The buyer pays QPS ¥400,000, and QPS keeps ¥300,000. So QPS is still about 30% dearer for the same area, and the review compared a list price with a net price. Real price history: Umbra's 0.5 m image was US$750 in February 2023 and is US$950 now, up 27%. TerraSAR-X's 1 m spotlight went from EUR 6,750 (list of August 2011) to EUR 5,950 (a later Airbus list, date not found), down 12%. So lists have not collapsed. Base: the buyer's price falls to Umbra's ¥308,000, three sales in four go through resellers at 25%, which leaves ¥250,000. Bear: half the buyers need only 25 sq km and pay for that (¥154,000), which leaves ¥188,000. Bull: speed holds today's price |
| Images outside defence, sales (5) | FY32 2,200 / 5,500 / 11,500; FY37 to 9,600 in base | Base 230, 500, 1,000, 1,700, 2,500, 3,300, 4,000, 4,700, 5,400, 6,000, 6,600. Bull 280, 900, 2,200, 4,000, 5,900, 7,700, 9,600, 11,600, 13,600, 15,700, 18,000. Bear 190, 330, 500, 700, 850, 1,000, then with the fleet | Start: about 0.3B in FY27. Pace: Capella sold US$21.5M from 11 July to 31 December 2025 (IonQ annual report), about US$45M or ¥7.3B a year, some five years after its first images, with four satellites, mainly to the US and allied governments. Synspective: 96% of 2026 sales to governments, foreign growth from 2028. Base reaches 45% of Capella's rate five years after the first foreign sale and 90% in ten. Bull reaches Capella's rate in five years and 40% of ICEYE's 2025 total (EUR 250M, whole satellites included) in ten. The company's ¥13B goal for FY31 is met in no case. Possible buyers: Italy and other states through e-GEOS; the EU's Copernicus programme, which picked Synspective and Airbus in October 2026; Asian coast guards; Mitsui Sumitomo and other insurers; Japan's land and disaster agencies |
| Satellite life in service, years (3) | 4.5 / 5 / 6 | 4 / 4.5 / 5 | Five is the design life, and nobody has reached it. Of Synspective's ten in orbit, two will be written off after 2.8 and 2.6 years. (8 x 5 + 2 x 2.7) / 10 = 4.5. Bull: the design life. No evidence supports more |
| Lost early, a year (3) | 8% / 5% / 3% | 10% / 7% / 5% | QPS: 2 sudden failures in 16.5 satellite-years. Synspective: none in 11.0. Together 2 in 27.5, or 7.3%. Synspective's two early write-offs are counted in life, not here. Later satellites look better: none of QPS's last 12 has failed in 14.4 satellite-years. But if the true rate were 5% a year, that would still happen half the time. Hence 5% in bull only |
| Defence fee: service level | .85 / .95 / 1 | .95 / .97 / 1, times the fleet test below | Faults only. The cost of too few satellites is now separate |
| Fleet needed for the full fee (10) | None | 8, 13, then 19.2 from FY29. After March 2031: 19.2 x the size of the renewal | The company plans 24 satellites when full service starts. Ministry papers say the working number may not fall below 80% of the number needed. 24 x 80% = 19.2. Below it the fee falls in proportion. The true number is confidential |
| Satellites launched | Base 7, 6, then 5 to 6 from FY30; bull 9, 8, then 8 to 9 | Base 2, 6, 8, 6, 6, then 5.5. Bull 3, 8, 9, 8, 8, then 7.5. Bear as before | Enough for the needed fleet plus about 5% to 10% spare. A board does not buy satellites that no contract asks for |
| Early stop of the contract (8) | None | 1% a year, all cases | 180 days' notice. The US record is one stop (GeoEye, 2012) in about 26 contract-years, 4%. Japan signed ten months ago and has just raised the budget, so a quarter of that. The fee is multiplied by the chance that the contract still runs |
| Odds (8) | 35 / 45 / 20 | 30 / 50 / 20 | 2010: both US suppliers got new ten-year contracts. 2012: one of two was cut. 2022: Maxar stayed. One loss in five, 20%. I add 10 points: QPS has the least sharp images, and the new plan asks for better ones. The bull keeps 20%: it still needs a renewal half again as large and a five-year march to Capella's sales |
| Fee after March 2031, share of last rate | .75 (unused) / .90 / 1.35 | .75 / 1.00 / 1.50 | The new plan puts more than three times the present contract into images in 2027 to 2031. Part buys better satellites, and rivals will bid. Base: QPS keeps its fee and none of the growth. Bull: it keeps about a third of the growth. Growth after that unchanged, 1.5% and 4% |
| Overhead after FY32 (4) | Base +3% a year; bull +12% to 14% | Grows one for one with sales, all cases | Fixed operations, head office and research. No margin target. Levels to FY32 unchanged |
| Margin after year 10 (4, 7) | .05 / .18 / .28 | 85% of the case's own average margin of FY35 to FY37, between 5% and 30% | Rivals can launch the same satellites. JSAT earns 30%. A formula, so that it follows the case |
| Exit in year 10 (6, 7) | 10 / 15 / 15 times operating profit | The DCF's own later cash flows, valued at 8% instead of 10% | One story. JSAT at 14.0 times operating profit implies that its buyers accept about 6%. My rate is 10%. A buyer of QPS sits in between: 8%. Same growth, margin and return on capital as the DCF |
| Exit in year 5 (6) | 12 / 18 / 18 times FY32 profit, at least .5 / 1.25 / 1.25 times sales | Year-10 value plus the cash made in between, brought back at 8%. At least .5 / 1.0 / 1.0 times sales | FY32 is a trough, because grants have ended and the first big batch wears out. The floor is only a backstop: Planet's lowest price in 2024, the lowest of five. The others at their low: BlackSky 2.6, Spire 2.6, Terran Orbital 3.3 (sale), GeoEye about 2.1 (after losing its contract) |
| Method weights, discount rate, growth after year 20, costs to FY32, satellite cost, grants, loans, big idea | | Unchanged | No objection, or none supported. The big idea keeps 4% and 150B of sales. Its Japanese part now rests on the 0.9 trillion plan |

**Deals and prices used to test the exits, EV to sales.** Winners: ICEYE's private round, over EUR 10B on EUR 250M, about 40 times (a round, not a sale of the company). Capella US$424.8M at closing, or US$318M when announced (Satellite Today; the review has US$311M), on about US$45M a year: 9.4 or 7.1 times. The review's 35 times uses 2023 sales. Spire's shipping data 5.8. Maxar 4.0. CLS 4.0. Losers: Terran Orbital 3.3, GeoEye 2.1, Planet's low 1.0.

**Rule for afterwards.** One run. The share price path is then made to follow each case's own prices, as the method requires. Any fault found is fixed and listed in `review.md` with its effect. The verdict rule is applied as written.

## After the revision run, 25 December 2026

**The run.** The first build stopped on two formula faults in the new tabs (a cell on the Exit tab pointed at itself, and the PeerYear tab counted the first quarter twice). I saw no value from it. The first valid run gave 231 / 437 / 1,470 a share, weighted 582, or 694 with the big idea. Top of the start range 821: Avoid.

**Share price path.** Made to follow each case, as planned. Weighted with the idea 694 to 692.

**One input was then treated differently from what is written above, after I had seen the result.** Above, the fee is multiplied by the chance that the contract still runs. That cut the fee for ever, because the chance falls each year and carries into every later year, while the model still bought every satellite and never sold the fleet. The odds stay at 1% a year. They now give a 4.5% chance that the contract stops before March 2031, and in that case the fleet is sold at half of book value, as in bear. Effect: 246 / 520 / 1,562, weighted with the idea 692 to 757, top 818 to 894. Avoid before and after. It moves the value up. A reader who prefers the first treatment should use 692 and 818.

**A wording error above.** A renewal half again as large is about a quarter of the growth in the new plan, not a third (0.5 of 2.2). The input stays at 1.50.

**Nothing else changed.** What-if tables were rerun on the final model.
