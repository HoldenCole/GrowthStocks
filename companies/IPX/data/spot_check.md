# IPX spot check and model log

All per share amounts are US dollars per depositary share (ADS). One ADS is 10 ordinary shares.

## Part 1. The counting rule, written before any company was counted

Written 25 December 2026, before the list was searched and before any value was calculated.

**Who counts.** A company or business unit that
1. owned a new way to make a metal, a metal powder, or metal parts (not a mine, not a user of someone else's standard process),
2. had made real product on its own line but had less than US$10 million of yearly sales of it, and
3. had outside money (listed shares, venture money, or a sale process) of at least about US$20 million, or was picked in an outside review as a leading new titanium process, and
4. reached that point at least five years ago (by December 2021), so that the result can be seen.

Failures count. Companies later bought count. Machine makers count only if they sold a new way to make metal parts.

**Starting lists.** Two, so that no single list decides.
- List A: every process named in an outside review of new titanium processes (named here first as a 2004 review for Oak Ridge National Laboratory; see the correction below). It was written by others, long before the results were known.
- List B: companies found by searching for listed or venture-backed new metal processes that meet points 1 to 4.

**The result that is counted.**
- WIN: sales of the new product of US$50 million a year or more within ten years, and the owners made money from the starting date.
- PARTIAL: real, lasting sales but under US$50 million, or a sale of the company at a price that gave owners some but not most of their money back.
- FAIL: closed, insolvent, sold for scraps, or owners lost more than 80% and sales stayed small.

**Line moves to test.** (a) US$5 million and US$20 million in point 2. (b) A win at US$25 million and at US$100 million of sales. (c) Listed companies only. (d) Titanium only.


**Correction to list A.** When I wrote the rule I named a 2004 review from memory. The review I could open is from July 2002: EHK Technologies for the US energy department and Oak Ridge, table 3 (https://info.ornl.gov/sites/publications/Files/Pub57770.pdf). I added a 1999 paper by two US government authors (https://www.osti.gov/servlets/purl/900531). Both were written long before the results were known, so the purpose of the rule holds.

### The count

The full list with outcomes and sources is in `processed/similar_companies.csv` and on the Record tab.

| Group | Companies | Failed | Lasted, small | Won |
|---|---|---|---|---|
| Lists A and B: makers of metal, powder and parts | 22 | 55% | 41% | 5% |
| With 7 makers of metal printers | 29 | 52% | 31% | 17% |
| Titanium only | 16 | 50% | 50% | 0% |
| Listed only, printers in | 16 | 44% | 38% | 19% |
| List A only | 6 | 83% | 17% | 0% |
| All 29, a win is US$25M of sales | 29 | 52% | 21% | 28% |
| All 29, a win is US$100M of sales | 29 | 52% | 41% | 7% |

The start line at US$5M or US$20M of sales changes nobody's class. I could not find sales at the start for every company, so this test is weak.

What I chose by hand, and it matters:
- Boston Metal and Coogee still exist but have no bulk sales after more than ten years. I count them as failed. As "lasted" they would move the failures from 55% to 45%.
- Magnequench is a win on sales (about US$100M), although it was sold for only US$70M.
- NanoSteel and Modumetal fit the rule, but I could not find how they ended. They are left out.
- Plasma Quench, MIT and Boston University are in the 2002 study but never had a product line. They are left out.
- Not checked at a first source: Concept Laser's price, ExOne's listing price, Metalysis's sale price and the end of Western Magnesium's registration.

**Odds taken: bear 50%, base 37%, bull 13%.** About halfway between the first two rows. Machine makers count half because IperionX sells metal, not machines.

### What army tests turned into

| Case | What happened | Source |
|---|---|---|
| All US military small-business research contracts, 1995 to 2018 | 16,959 second-phase contracts. 58% led to some sales. 6% led to US$10M or more, 0.7% to US$100M or more | sbir.gov economic impact study by TechLink |
| Army lightweight programs | Five separate programs with lighter designs; "none of which has reached production" | National Academies, nap.edu 13277, chapter 6 |
| 18 weapon systems that began with prototype agreements | 10 planned standard production contracts. The Pentagon does not track the outcome | GAO-25-107546 |
| Ceradyne, ceramic armor | Eight loss years, 1987 to 1994. Sales of US$30M in 1999 became US$216M in 2004, when a war needed armor plates | company history and SEC filings |
| CPS Technologies, Navy armor | First order in February 2021. Later orders of US$8.8M and US$1.4M | company releases |

So tests often lead to some sales and rarely to large ones. This is why the base case keeps army parts small and the bull case needs a buyer in bulk.

## Part 2. Every input, written before the first build

Written on 25 December 2026, before the workbook was built or any value was seen. One thing I had seen: a rough rebuild of the Titan study, done to test that I read it correctly. It showed that the mine is worth little at past prices. The share path is the only input solved by a rule.

**How the parts fit.** Metal: tonnes sold times price, by powder, plate and parts. Costs: a powder plant with fixed and variable cost taken from the company's own two cost points, times an overrun. Building: tonnes of new capacity times the company's cost per tonne, times an overrun, less refunds that arrive only after spending. Shortfalls of cash are met with new shares at a price that fits the case. The board then takes the better of carrying on and stopping. Titan has its own tab and its own odds.

**One world.** In each case all buyers, lenders and the board see the same prices and orders. Rare-earth prices are lowest in the bear case and highest in the bull case.

| Input | Bear | Base | Bull | Why | Source |
|---|---|---|---|---|---|
| Probability | 0.5 | 0.37 | 0.13 | A count, not a feeling. 22 makers of new metals, powders and parts: 55% failed, 41% lasted but stayed small, 5% won. With 7 makers of metal printers: 52%, 31% and 17%. I go halfway between the two. The win line in the count is US$50M of sales; my bull case asks for more than that, so 13% is not harsh | data/processed/similar_companies.csv, rule in data/spot_check.md part 1 |
| Discount rate | 0.12 | 0.12 | 0.12 | Ten-year Treasury 5.0% plus 7 points for a small company without sales that must sell shares every year. Plant and order risk is in the odds and the cases | shared/MODEL_GUIDE.md starts at 10% for a profitable company |
| Growth forever | 0.02 | 0.03 | 0.03 | About the growth of prices. The bear is a small niche | Judgment, reason in data/spot_check.md part 2 |
| Operating margin after year ten, after stock pay | 0.03 | 0.1 | 0.22 | Timet made 16.7% in 2011, a good year, as the largest US maker. Oerlikon, Osaka and Baoti make 6% to 12% before depreciation. Bull is close to Howmet today | https://www.sec.gov/Archives/edgar/data/1011657/000119312512087802/d228252d10k.htm ; companies/IPX/data/raw/comps_stockanalysis_2026-12-25.csv |
| Return on new capital after year ten | 0.1 | 0.12 | 0.15 | About the discount rate; higher in bull | Judgment, reason in data/spot_check.md part 2 |
| Tax rate | 0.25 | 0.25 | 0.25 | Federal 21% plus Virginia 6%, which is deductible | Judgment, reason in data/spot_check.md part 2 |
| Share of depreciation in cost of sales | 0.8 | 0.8 | 0.8 | Plant | Judgment, reason in data/spot_check.md part 2 |
| Share of patent amortization in cost of sales | 0 | 0 | 0 | The company books it in research | Judgment, reason in data/spot_check.md part 2 |
| Share of stock pay in cost of sales | 0 | 0 | 0 | One line in the accounts | ASX 03145101 |
| Share of stock pay in research | 0 | 0 | 0 | One line in the accounts | ASX 03145101 |
| Least cash the board holds | 12 | 20 | 30 | Four to six months of spending. It sold shares in July 2026 with 35 in hand | ASX 03112956 |
| Tax losses and write-offs already earned | 149 | 149 | 149 | 37.2 of unused tax assets at about 25% | ASX 03145101 |
| Titan, value in this case (formula: Titan tab) | 0 | 0 | 0 | Set by the Titan tab | Judgment, reason in data/spot_check.md part 2 |
| Yearly rise in plant and building cost | 0.025 | 0.025 | 0.025 | About the ten-year Treasury less its real yield; the company's figures are 2025 money | Judgment, reason in data/spot_check.md part 2 |
| Building cost, US$ thousands per yearly tonne | 62.6 | 62.6 | 62.6 | 75.1M for 1,200 t, contingency in | ASX 02989876 |
| Building cost against that budget | 1.6 | 1.25 | 1 | 63 mines and plants ran over by 25% on average, and large projects that ran over did so by 62% | companies/NB/data/spot_check.md, sources there |
| Yearly upkeep, share of building cost | 0.03 | 0.03 | 0.03 | The company's 1.4 a kg for repairs is about 2.2%; the rest is replacement | ASX 02989876 |
| Plant fixed cost at zero tonnes of capacity, 2025 money | 6.07 | 6.07 | 6.07 | Solved from the company's two points: 55 a kg at 200 t and 29 a kg at 1,400 t, both full, with 19.1 a kg variable | ASX 02989876 |
| Plant fixed cost per 1,000 t of capacity | 5.67 | 5.67 | 5.67 | As above | ASX 02989876 |
| Powder variable cost, US$ a kg | 19.1 | 19.1 | 19.1 | Materials 14.7, power 3.0, contingency 1.4 | ASX 02989876 |
| Titan: rare-earth concentrate price against the column used | 1 | 1 | 1 | Bear uses the average of 2021 to 2025. Base uses the geometric middle between that average and the study price. Bull uses the study price for all but yttrium and gadolinium, which stay halfway. Prices rose because China limits exports since 2025. The spike of 2011 was gone within about three years, and this mine would sell from the early 2030s | ASX 03101000 |
| Titan: ilmenite, US$ a tonne | 286 | 318 | 353 | Average of 2021 to 2025, less 10% in bear; study price in bull | ASX 03101000 |
| Titan: rutile, US$ a tonne | 1200 | 1335 | 1471 | As above | ASX 03101000 |
| Titan: zircon concentrate, US$ a tonne | 711 | 790 | 829 | As above | ASX 03101000 |
| Titan: capital cost against the study | 1.62 | 1.25 | 1 | Average overrun of large projects that ran over, average of 63 projects, and on budget | companies/NB/data/spot_check.md |
| Titan: running cost against the study | 1.15 | 1.1 | 1 | A study with an error band of 15% | ASX 03101000 |
| Titan: discount rate after inflation | 0.1 | 0.1 | 0.1 | 12% less about 2 points of inflation. The study uses 8% | Judgment, reason in data/spot_check.md part 2 |
| Titan: years until building starts | 4 | 3 | 2 | The study says January 2027. The two processing plants have no permit, and there is no buyer, lender or partner | ASX 03101000 |
| Titan: chance it is ever built | 0.05 | 0.2 | 0.4 | Needs permits, buyers and US$228M. The NB count in this project: about one in three US loan requests of this kind ends in a loan. A mine without a buyer, and with an owner that puts its metal plant first, stands lower | companies/NB/data/spot_check.md |
| Titan: share of the mine IperionX keeps | 0.3 | 0.5 | 0.6 | It cannot pay its part of US$381M, so a partner takes a share. The value is then for a share that has to fund its own part | Judgment, reason in data/spot_check.md part 2 |
| Titan: land and permits if it is never built | 3 | 6 | 8 | Nearby Camden cost 3.0 in July 2026. The books carry 7.8 of exploration assets | ASX 03110726 ; ASX 03145101 |
| Price for the process and plant if the board stops in June 2028 | 20 | 30 | 45 | Five similar processes sold for 0 to 35, middle 19. More in the better cases, because the US would want the plant kept open. The US keeps title to equipment it paid for | Routes tab ; ASX 02914791 |
| Cost of stopping: staff, leases, clean-up | 8 | 8 | 8 | About four months of pay for 145 people, and leases of 4.2 | ASX 03145101 |
| Exit basis (2 = sales) | 2 | 2 | 2 | EBITDA is too thin in FY31 | Judgment, reason in data/spot_check.md part 2 |
| EV / EBITDA, FY31 | 0 | 0 | 0 | Not used | Judgment, reason in data/spot_check.md part 2 |
| EV / sales, FY31 | 1 | 4 | 5.5 | Now: 6K Additive 4.5 (growing 73%, losing money), Tekna 6.1 (growing 61%, near break-even), Carpenter 5.3, Toho 3.0, Osaka 2.6, Baoti 2.3. Deals: Arcam about 10, SLM about 7, AP&C 5.4, Timet 2.8, RTI 1.9. Losers: Metalysis, Norsk and MesoCoat near nothing. Base still loses money in FY31, so I go below 6K. Bull grows 40% with a real margin | companies/IPX/data/raw/comps_stockanalysis_2026-12-25.csv ; https://www.sec.gov/Archives/edgar/data/1011657/000119312512087802/d228252d10k.htm ; https://www.foxbusiness.com/markets/alcoa-to-buy-titanium-supplier-rti-international-in-1-5b-deal-that-helps-grow-aerospace-push |
| EV / EBITDA, FY36 | 0 | 0 | 0 | Not used | Judgment, reason in data/spot_check.md part 2 |
| EV / sales, FY36 | 0.8 | 2 | 3.3 | Growth is about 10% by then. Base is near the RTI deal at 1.9. Bull is above the Timet deal at 2.8, with a better margin | https://www.sec.gov/Archives/edgar/data/1011657/000119312512087802/d228252d10k.htm ; https://www.foxbusiness.com/markets/alcoa-to-buy-titanium-supplier-rti-international-in-1-5b-deal-that-helps-grow-aerospace-push |
| Dividends per share | 0 | 0 | 0 | None | Judgment, reason in data/spot_check.md part 2 |
| Weight: engine DCF | 0 | 0 | 0 | It leaves out the cost of selling new shares, which is the main cost here. The next line but one replaces it | Judgment, reason in data/spot_check.md part 2 |
| Weight: sales multiple in FY31 | 0 | 0.5 | 0.5 | Half. A bear case has no buyer at a multiple | Judgment, reason in data/spot_check.md part 2 |
| Weight: cash flows after new shares, or a stop, whichever is better | 1 | 0.5 | 0.5 | Half; all of the bear case | Judgment, reason in data/spot_check.md part 2 |

Yearly inputs, FY27 to FY36.

| Input | Case | Values | Why | Source |
|---|---|---|---|---|
| Titanium sold, tonnes | Bear | 3, 8, 15, 20, 25, 30, 35, 40, 45, 50 | Army test orders repeat but never turn into bulk buying. Fifty tonnes is a small specialist | ASX 03159107 ; ASX 03051938 ; https://stockanalysis.com/stocks/ipx/forecast/ ; https://financialmodelingprep.com/stable/analyst-estimates?symbol=IPX&period=annual ; data/processed/similar_companies.csv, rule in data/spot_check.md part 1 |
| Titanium sold, tonnes | Base | 5, 25, 80, 180, 300, 420, 530, 630, 720, 800 | Sales reach the size of the small group that lasted: 6K Additive about US$27M, Tekna about US$26M and Amaero about US$12M, some seven years after their lines started. I put IperionX a little above them in FY31, its seventh year, because the US pays half of the next plant. FY27: orders in hand are under US$1M | as above |
| Titanium sold, tonnes | Bull | 10, 60, 220, 550, 1000, 1400, 1800, 2250, 2700, 3200 | The 1,400 t plant is sold out in FY32 and grows after that. Sales in FY31 come out near the low end of the broker figures (161M to 909M) | as above |
| Share of tonnes sold as finished parts | Bear | 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6 | The Army buys bolts, pins and small parts | ASX 03161459 |
| Share of tonnes sold as finished parts | Base | 0.6, 0.5, 0.45, 0.42, 0.4, 0.4, 0.4, 0.4, 0.4, 0.4 | Bolts and pins first, then powder and plate as volume comes | as above |
| Share of tonnes sold as finished parts | Bull | 0.6, 0.5, 0.5, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45 | More parts than powder, as the company plans | as above |
| Share of tonnes sold as mill products (plate, bar, sheet) | Bear | 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1 | The Navy plate award is still at its first US$0.2M | ASX 03110010 |
| Share of tonnes sold as mill products (plate, bar, sheet) | Base | 0, 0.1, 0.15, 0.2, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25 | as above | as above |
| Share of tonnes sold as mill products (plate, bar, sheet) | Bull | 0, 0.1, 0.15, 0.2, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25 | as above | as above |
| Powder price, US$ a kg | Bear | 70, 66, 62, 60, 60, 60, 61, 62, 63, 64 | The low end of the company's own range, and then rivals' new plants | ASX 03161459 ; ASX 02588082 ; https://3dprint.com/331541/3d-printing-financials-6k-additive-sales-rise-as-aerospace-and-defense-demand-grows/ ; https://www.barchart.com/story/news/3402156/amaero-releases-quarterly-activities-report-for-the-period-ending-june-2026 |
| Powder price, US$ a kg | Base | 80, 76, 73, 71, 70, 70, 71, 72, 73, 75 | The company now shows 60 to 120. It showed 250 in 2022 and 200 in 2023. 6K Additive is building 1,000 t and Amaero has 480 t, so I go below the middle of 90 | as above |
| Powder price, US$ a kg | Bull | 95, 92, 90, 88, 86, 85, 85, 85, 85, 85 | The middle of the range holds | as above |
| Mill product price, US$ a kg | Bear | 55, 54, 53, 52, 52, 52, 53, 54, 55, 56 | The company shows 50 to 80. Timet, the big sponge-based maker, got 51.95 in 2011 | ASX 03161459 ; https://www.sec.gov/Archives/edgar/data/1011657/000119312512087802/d228252d10k.htm |
| Mill product price, US$ a kg | Base | 62, 61, 60, 60, 60, 61, 62, 63, 64, 65 | as above | as above |
| Mill product price, US$ a kg | Bull | 72, 72, 71, 70, 70, 70, 70, 70, 70, 70 | as above | as above |
| Finished part price, US$ a kg | Bear | 300, 250, 220, 200, 200, 200, 200, 200, 200, 200 | The company shows 200 to 1,000 or more. The high end is for tiny orders. Bolts and pins in volume sit at the low end, because the rival is a steel bolt that costs a few dollars a kg | ASX 03161459 |
| Finished part price, US$ a kg | Base | 300, 270, 240, 225, 215, 210, 210, 210, 210, 210 | as above | as above |
| Finished part price, US$ a kg | Bull | 350, 320, 290, 265, 250, 240, 230, 220, 210, 200 | as above | as above |
| Tonnes of new yearly capacity paid for in the year | Bear | 50, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Building stops when orders do not come | ASX 02989876 ; data/research.md, list of goals |
| Tonnes of new yearly capacity paid for in the year | Base | 150, 200, 150, 0, 0, 100, 200, 100, 100, 0 | Half of the next step is built, over three years. The company builds ahead of orders because the US refunds part of the cost. Five of ten dated goals were missed | as above |
| Tonnes of new yearly capacity paid for in the year | Bull | 400, 800, 0, 0, 400, 500, 500, 500, 400, 300 | The whole step to 1,400 t is ready by June 2028, six months to a year after the company's date, then more | as above |
| Money to finish the first 200 t, US$ m | all | 8, 0, 0, 0, 0, 0, 0, 0, 0, 0 | The September quarter alone took 5.7 | ASX 03159107 |
| Government refunds for building, received | Bear | 5, 3, 0, 0, 0, 0, 0, 0, 0, 0 | Refunds follow spending. When spending stops they stop | ASX 03159107 ; ASX 03145101 |
| Government refunds for building, received | Base | 8, 8, 6, 3, 0, 0, 0, 0, 0, 0 | 25 of the 33.7 still to claim. Refunds come only after the company has spent, and its own share of the program rose from 23.6 to 49.2 | as above |
| Government refunds for building, received | Bull | 12, 14, 7.7, 0, 0, 0, 0, 0, 0, 0 | All 33.7 | as above |
| Army development money received | Bear | 3, 3.5, 3, 2, 1, 0, 0, 0, 0, 0 | The 12.8 already funded, less a little claimed before | ASX 03132983 ; ASX 03159107 |
| Army development money received | Base | 3, 4, 4, 3.5, 2, 0, 0, 0, 0, 0 | The 12.8 funded and 60% of the 6.9 of options | as above |
| Army development money received | Bull | 3.5, 6, 8, 8, 7, 6, 4, 2.5, 0, 0 | All options and a third of the 79.2 of room left under the ceiling. The ceiling is not an order | as above |
| Plant cost against the company's own forecast | Bear | 1.6, 1.6, 1.6, 1.6, 1.6, 1.6, 1.6, 1.6, 1.6, 1.6 | First plants of a new kind cost more | ASX 02989876 |
| Plant cost against the company's own forecast | Base | 1.3, 1.3, 1.25, 1.25, 1.2, 1.2, 1.15, 1.15, 1.1, 1.1 | The forecast is for a full plant and holds no actual figure. In the RAND sample used for SLX and NB in this project, early estimates averaged 62% to 78% of the final cost, or 1.3 to 1.6 times | as above |
| Plant cost against the company's own forecast | Bull | 1.15, 1.1, 1.1, 1.05, 1, 1, 1, 1, 1, 1 | The company is right from FY31 | as above |
| Least tonnes made in the year | Bear | 25, 10, 0, 0, 0, 0, 0, 0, 0, 0 | The September quarter made 8.7 t of finished powder. The company says output follows demand. It had 19 t in stock, against 5 t I expect it to sell this year | ASX 03159107 |
| Least tonnes made in the year | Base | 30, 40, 0, 0, 0, 0, 0, 0, 0, 0 | as above | as above |
| Least tonnes made in the year | Bull | 40, 70, 0, 0, 0, 0, 0, 0, 0, 0 | as above | as above |
| Cost of making parts from powder, share of the part price | Bear | 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58 | The company gives 7 to 30 a kg for pressing only. Parts also need heat, machining and testing. Howmet, the best in this trade, keeps about 31% of sales as EBITDA. These shares give at most that in the bull case | ASX 02989876 ; companies/IPX/data/raw/comps_stockanalysis_2026-12-25.csv |
| Cost of making parts from powder, share of the part price | Base | 0.55, 0.52, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5 | as above | as above |
| Cost of making parts from powder, share of the part price | Bull | 0.5, 0.48, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45 | as above | as above |
| Cost of rolling, US$ a kg | Bear | 22, 22, 22, 22, 22, 22, 22, 22, 22, 22 | Inside the company's 7 to 30 for pressing. It gives no figure for rolling | ASX 02989876 |
| Cost of rolling, US$ a kg | Base | 15, 15, 15, 15, 15, 15, 15, 15, 15, 15 | as above | as above |
| Cost of rolling, US$ a kg | Bull | 10, 10, 10, 10, 10, 10, 10, 10, 10, 10 | as above | as above |
| Research and trial parts, cash | Bear | 14, 9, 4, 2.5, 2, 2, 2, 2, 2, 2 | Cut to what the Army pays for | ASX 03145101 |
| Research and trial parts, cash | Base | 14, 13, 12, 10, 9, 8, 8, 8, 8, 8 | FY26 was 21.5 before depreciation and included the running of the plant, which now has its own line. The plant line takes about 10 this year. It falls as money gets scarce | as above |
| Research and trial parts, cash | Bull | 14, 15, 16, 17, 18, 20, 21, 22, 23, 24 | Rises with success | as above |
| Head office and business development, cash | Bear | 21, 14, 6, 4, 3.5, 3.5, 3.5, 3.5, 3.5, 3.5 | Staff went from 75 to 145 in a year. A small Army supplier needs far less | ASX 03145101 |
| Head office and business development, cash | Base | 22, 20, 18, 16, 15, 14, 14, 14, 14.5, 15 | FY26 was about 22: 25.9 of head office costs less the 5.2 settled in shares, 0.7 of depreciation and 1.4 of legal costs, plus 4.05 of business development | as above |
| Head office and business development, cash | Bull | 23, 23, 24, 25, 27, 29, 31, 33, 35, 37 | Rises with success | as above |
| Titan study work and one-off costs | Bear | 5, 1.5, 0.5, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3 | The move to a US parent costs 2.47. Exploration cost 5.4 in FY26, of which the US refunded 4.6 | ASX 03180120 ; ASX 03145101 |
| Titan study work and one-off costs | Base | 5.5, 2.5, 2, 1.5, 1.5, 1, 1, 1, 1, 1 | as above | as above |
| Titan study work and one-off costs | Bull | 5.5, 4, 3, 2, 2, 2, 2, 2, 2, 2 | as above | as above |
| New stock awards, US$ m a year (an amount, not a share of sales) | Bear | 4, 2.5, 1.5, 1, 1, 1, 1, 1, 1, 1 | FY26 was 9.17 and FY25 9.57. FY27 is lower because the 4.5 million units already granted are in the share count, and nothing may be counted twice | ASX 03145101 |
| New stock awards, US$ m a year (an amount, not a share of sales) | Base | 5, 6, 6, 6, 6, 6, 6, 6.5, 6.5, 7 | as above | as above |
| New stock awards, US$ m a year (an amount, not a share of sales) | Bull | 6, 9, 10, 11, 12, 13, 14, 15, 16, 17 | as above | as above |
| Depreciation rate, plant and equipment | all | 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09 | 3.05 on an average of 33 in FY26 | ASX 03145101 |
| Amortization of patents | all | 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3 | 1.30 in FY26. Main patents have 10.7 years left | ASX 03145101 |
| Interest earned on cash | all | 0.04, 0.037, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035 | 1.87 on average cash near 45 in FY26 is 4.2% | ASX 03145101 |
| Price at which new shares are sold, against today's price | all | solved by rule | Rule written before the run: this year the middle between today's price and the case's own value, after that the case's own value, always less 10% for the price cut and fees of a sale. The July 2026 sale cost 8% in fees alone. Solved by path.py | ASX 03159107 ; ASX 03112956 |
| Receivables: floor, US$ m | all | 2.5, 1.5, 1, 1, 1, 1, 1, 1, 1, 1 | 3.28 at June 2026, mostly refunds due. Then about two months of sales | ASX 03145101 |
| Receivables: plus this share of sales | all | 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15 | 3.28 at June 2026, mostly refunds due. Then about two months of sales | ASX 03145101 |
| Inventory: floor, US$ m | Bear | 4, 3, 1.5, 1, 1, 1, 1, 1, 1, 1 | 3.91 at June 2026, of which 2.76 is free scrap. Then about ten weeks of sales | ASX 03145101 |
| Inventory: floor, US$ m | Base | 5, 5, 5, 5, 5, 5, 5, 5, 5, 5 | as above | as above |
| Inventory: floor, US$ m | Bull | 6, 8, 8, 8, 8, 8, 8, 8, 8, 8 | as above | as above |
| Inventory: plus this share of sales | all | 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2 | 3.91 at June 2026, of which 2.76 is free scrap. Then about ten weeks of sales | ASX 03145101 |
| Prepayments: floor, US$ m | all | 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5 | 1.53 at June 2026 | ASX 03145101 |
| Prepayments: plus this share of sales | all | 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01 | 1.53 at June 2026 | ASX 03145101 |
| Payables: floor, US$ m | Bear | 8, 4, 2, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5 | 10.45 at June 2026, part of it for equipment. Falls as building slows | ASX 03145101 |
| Payables: floor, US$ m | Base | 9, 8, 7, 6, 6, 6, 6, 6, 6, 6 | as above | as above |
| Payables: floor, US$ m | Bull | 10, 10, 9, 9, 9, 9, 9, 9, 9, 9 | as above | as above |
| Payables: plus this share of sales | all | 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12 | 10.45 at June 2026, part of it for equipment. Falls as building slows | ASX 03145101 |
| Deferred income (free scrap not yet used): floor, US$ m | all | 1.5, 1, 0.5, 0, 0, 0, 0, 0, 0, 0 | 1.77 at June 2026 | ASX 03145101 |
| Deferred income (free scrap not yet used): plus this share of sales | all | 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 | 1.77 at June 2026 | ASX 03145101 |
| Leave owed to staff: floor, US$ m | all | 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7 | 0.74 at June 2026 | ASX 03145101 |
| Leave owed to staff: plus this share of sales | all | 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01 | 0.74 at June 2026 | ASX 03145101 |
| New loans | Bear | 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Lenders stay away | ASX 02932630 ; ASX 02977813 |
| New loans | Base | 0, 5.5, 0, 0, 0, 0, 0, 0, 0, 0 | Half of the US$11M equipment loan that the US export bank approved in April 2025. It is still not drawn, so I give it even odds | as above |
| New loans | Bull | 0, 11, 0, 0, 25, 0, 0, 0, 0, 0 | The whole of it, and a sixth of the US$150M of tax-free bonds the company may sell. None is sold | as above |
| Repayment of new loans | Bear | 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Over eight years or more | Judgment, reason in data/spot_check.md part 2 |
| Repayment of new loans | Base | 0, 0, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.6 | as above | as above |
| Repayment of new loans | Bull | 0, 0, 2, 2, 2, 2, 2, 2, 2, 2 | as above | as above |
| Interest rate, new loans | all | 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08 | Ten-year Treasury 5.0% plus three points | Judgment, reason in data/spot_check.md part 2 |
| Repayment of leases and equipment loans | all | 0.6, 0.6, 0.5, 0.5, 0.5, 0.4, 0.3, 0.2, 0.2, 0.2 | 0.63 is due within a year | ASX 03145101 |
| Interest rate, leases and equipment loans | all | 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08 | 0.33 paid on about 4.0 in FY26 | ASX 03145101 |

**The big idea.** years 14 (To December 2040. The company speaks of more than 10,000 tonnes of parts by 2030 but has no budget for it); rev 2700 (60,000 t at US$45 a kg. Anchors: the whole world used 108,080 t of titanium mill products in 2011 (Timet 10-K); a 2002 US energy study saw 5,000 to 10,000 t a year of new military use and truck springs worth US$408M if the cost fell (https://info.ornl.gov/sites/publications/Files/Pub57770.pdf). US$45 has to beat steel on weight and life, so it is far below today's part prices); margin 0.2 (After depreciation and stock pay. Above Timet's 16.7% in 2011, below Howmet today); mult 15 (About 20 times after-tax profit, for a company still growing); net_cash -600 (60,000 t at half of today's US$62,600 a tonne is about US$1.9B of plants. About a third still owed); shares 110 (Bull case count in FY36 plus about 40 million new ADS for the plants, sold at prices of this world); my_odds 0.03 (None of the 29 similar companies made a metal cheap enough to change what everyday things are made of. One more try makes one in thirty. These odds come out of the bull case's 13%, so the weighted value uses them once)

## Part 3. What I changed after seeing values

The tables in part 2 are the first version, kept as written. I changed the inputs below **after** I had seen values. A reader should know that. None of the changes gave another word: it was Avoid in every run.

**Net size.** The first build showed a weighted value of $1.70, but its share price path was not solved yet, so that figure means little. With the path solved, the first inputs give $1.15 (bear 0.26, base 0.28, bull 7.00). Today's give $1.68 (bear 0.35, base 0.78, bull 9.36). So my own later changes **raised** the value by about $0.53. The top of the start-buying range is $2.51.

| Input | Case | First version | Now |
|---|---|---|---|
| Least cash the board holds | Bear / Base / Bull | 12 / 20 / 30 | 8 / 20 / 30 |
| EV / sales, FY31 | Bear / Base / Bull | 1 / 4 / 5.5 | 1 / 5 / 6 |
| Share of tonnes sold as finished parts | Base | 0.6, 0.5, 0.45, 0.42, 0.4, 0.4, 0.4, 0.4, 0.4, 0.4 | 0.6, 0.5, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45 |
| Share of tonnes sold as mill products (plate, bar, sheet) | Base | 0, 0.1, 0.15, 0.2, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25 | 0, 0.1, 0.15, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2 |
| Powder price, US$ a kg | Base | 80, 76, 73, 71, 70, 70, 71, 72, 73, 75 | 80, 76, 73, 71, 70, 71, 73, 74, 76, 77 |
| Finished part price, US$ a kg | Bear | 300, 250, 220, 200, 200, 200, 200, 200, 200, 200 | 300, 270, 250, 250, 250, 250, 250, 250, 250, 250 |
| Finished part price, US$ a kg | Base | 300, 270, 240, 225, 215, 210, 210, 210, 210, 210 | 350, 320, 300, 290, 280, 285, 290, 295, 300, 305 |
| Finished part price, US$ a kg | Bull | 350, 320, 290, 265, 250, 240, 230, 220, 210, 200 | 380, 350, 320, 290, 270, 255, 240, 230, 220, 210 |
| Tonnes of new yearly capacity paid for in the year | Base | 150, 200, 150, 0, 0, 100, 200, 100, 100, 0 | 100, 100, 0, 0, 150, 150, 150, 100, 100, 50 |
| Research and trial parts, cash | Bear | 14, 9, 4, 2.5, 2, 2, 2, 2, 2, 2 | 14, 7, 2, 1, 1, 1, 1, 1, 1, 1 |
| Research and trial parts, cash | Base | 14, 13, 12, 10, 9, 8, 8, 8, 8, 8 | 14, 9, 7, 6, 6, 6, 6, 6, 6.5, 7 |
| Head office and business development, cash | Bear | 21, 14, 6, 4, 3.5, 3.5, 3.5, 3.5, 3.5, 3.5 | 21, 12, 4, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5 |
| Head office and business development, cash | Base | 22, 20, 18, 16, 15, 14, 14, 14, 14.5, 15 | 22, 16, 12, 11, 11, 11, 11.5, 12, 12.5, 13 |

New input: the share of the plant's fixed cost that is kept. Bear 1, 0.8, then 0.35; base and bull 1. The date of a stop moved from June 2028 to the end of 2027.

| Change, taken back one at a time | Reason I made it | Weighted value without it | Effect |
|---|---|---|---|
| Base: plant sized to its orders, lower overheads, more parts | The base is a company that lasts. The first version built 400 t ahead of orders, sold shares to do it and never earned money. The companies I counted as lasting do not look like that | 1.41 | +0.27 |
| Bear: a real shrink, and an earlier stop | A board without orders does not keep a full plant for 50 t | 1.62 | +0.06 |
| Part prices higher | My first prices sat at the low end of the company's range of 200 to 1,000 for tonnes that are still small lots | 1.48 | +0.20 |
| FY31 multiples 5 and 6, not 4 and 5.5 | Tekna, close to break-even as my base is, trades at 6.1 | 1.50 | +0.18 |
| Share price path from what buyers pay, not from my cash value | The old rule fed on itself: a low value meant more shares, which lowered the value again. In the same case buyers pay the market price | 1.47 | +0.21 |

The effects overlap, so they do not add up to 0.53. All five moved the value up. I kept them because each has a reason of its own, but the sceptic should test them first. With every one of them taken back the word is the same.

Also changed: the goals list on the Record tab first held three "met" rows that I had put together myself. It now shows the ten goals of `research.md`, section C.

## Part 4. Ten key inputs against the filings

| Input | In the model | In the filing | Source |
|---|---|---|---|
| Ordinary shares, 11 December 2026 | 36.230354M ADS | 362,303,540 | Scheme booklet, 17 December 2026, idsId 03180120 |
| Cash, June 2026 | 35.2 | 35,244,220 | Annual report, idsId 03145101 |
| July 2026 share sale, net | 46.1 | 2,275,000 ADS at US$21.98; net proceeds about US$46.1 million | September report, idsId 03159107 |
| Cash, September 2026 | Not an input. The model has 50.6 at December 2026 in base | US$63.0 million | same |
| Customer receipts, FY26 | 0.063 | 63,480 (FY25: 569,484) | Annual report |
| Running cash used, FY26 | -45.0 | -44,954,662 | Annual report |
| Finished powder, September quarter | 8.7 t | 8.7 tons (June quarter 1.4) | September report |
| US refunds left | 33.7 | IBAS 47.1 less 13.4 = 33.7 | September report |
| Cost at 200 t and at 1,400 t; building cost | 55 and 29; 75.1 for 1,200 t | "~US$55/kg at full utilization", "US$29 per kg, at full utilization of 1,400 tpa", "US$75.1 million" | Expansion paper, idsId 02989876 |
| Titan: value, capital | Rebuild 828 after tax and 1,045 before; 381.3 | 813 and 1,016; 228 + 153 | Study, idsId 03101000 |
| Titan permits | Two plants without permits | "Neither the mineral separation plant nor the rare earth plant are currently permitted" | Study, section 1.12 |

**History that is a plug.** The accounts have no sales line. I show receipts from customers as sales and take the same amount out of other income, so the yearly loss still ties. Second halves are the full year less the first half. Net loss, assets, the balance sheet and cash tie to the accounts with no difference in FY22 to FY26.

**Second calculation.** `second_calc.py` works in plain Python with whole years. It does not use the workbook or the shared evaluator.

| | Workbook | Second calculation |
|---|---|---|
| Base: FY31 sales, EBITDA | 48.8, -6.9 | 48.8, -6.9 |
| Base: money raised; price in June 2031 | 143; 2.26 | 142; 2.28 |
| Base: value per ADS | 0.78 | 0.77 |
| Bull: FY31 sales, EBITDA | 164.8, 29.7 | 164.8, 29.7 |
| Bull: money raised; price in June 2031 | 159; 20.05 | 157; 20.11 |
| Bull: value per ADS | 9.36 | 8.89 |

The gap in bull is the years after 2036: the workbook lets growth fade slowly, my check stops it at once. Titan was also calculated twice, on the Titan tab and in a separate script: bear -298, base 40, bull 296, study 828, the same in both.

**A limit of a shared tool.** `shared/strict/evaluator.py` expects a part year in the first column and sets every scalar input itself. IperionX has whole years, and Titan's value comes from a formula. `path.py` works around both.

**Not verified at a first source.** See the end of `memo.md` and the notes in part 1.

## Part 5. The revision after the independent review: inputs settled before the run

Written on 25 December 2026, before any formula was rerun. The review is in `skeptic_raw.md`. Each claim was checked first.

### Inputs

| Input | First draft | Now (bear, base, bull) | Why |
|---|---|---|---|
| Share sale in the first half of 2027 | None planned | 3.4M ADS at 85% of today's price, or $35.6M, times 70% odds that buyers are there: $24.9M, the same in every case | Eight sales since August 2021, on average 9.4% of the shares. Discounts to the last price were 3% to 10% in seven of them and 15% in July 2026, on average 8%. Fees were 8% in July 2026. Nobody knows in spring 2027 which case is true, so buyers pay the market price. The 70% is judgment. Amaero, Titomic and Tekna all raised money in the past year. Norsk had to sell at NOK 1.00 in June 2026 |
| Price of later new shares | Case price less 10%; bear fed on itself | Base and bull unchanged. Bear: what a holder would get if the company stopped in June 2027, less 10% | A price taken before the sale cannot fall because of the sale. The loop is gone |
| When the board stops | End of 2027 only | One chance in four at the end of 2027, three in four in June 2029. The same formula in all cases | See the count of stops below |
| What a stop pays | Process, cash, land of Titan | Process, cash and Titan at the price a buyer pays | A company that closes sells the mine too |
| Titan | 2.9, 7.8, 63.4 from odds of building | 3%, 10%, 22% of the study value without the yttrium spike | See the count of projects below |
| Army money that is income | 12.5, 16.5, 45.0 | 2.5, 5.2, 15.3 | Appendix A of Task Order 2: all $18.5M of the base order is furnaces and fastener machines to "procure, install and commission". The annual report says the first order also "facilitates the purchase of equipment", that such equipment belongs to the US, and that no income is booked. I keep 20% of it, for staff already in my cost lines. Only the $6.9M of options is work, and I let half of that be cost. Bull adds a third of the $79.2M left under the ceiling, with 30% kept |
| Equipment for the next plant step, already paid for | Not counted | 0, 4.4, 8.7 less to spend | The US had refunded $13.4M on this program by September 2026. About $4.7M of it was for the Titan study. The other $8.7M bought equipment for the 1,400 t plant, and the first draft charged the full $75.1M again |
| Money to finish the first 200 t | 8 | 12 in every case | The September quarter used $18.3M in all, $5.7M of it for building. My first draft used $31M in the half year to December. That pace points to $36M |
| Margin after 2036 | 3%, 10%, 22% | The margin of the year to June 2036 in each case, by formula | No reason for a jump |
| Bull tonnes, FY27 to FY32 | 10, 60, 220, 550, 1,000, 1,400 | 10, 75, 260, 600, 1,050, 1,400 | FY28 sales were below the lowest broker figure of about $14M. A yearly order of $20M is only about 80 t of parts. An order signed by the end of 2027 ships from early 2028. The full plant opens in June 2028. It then runs at 19%, 43% and 75% of its size, and is full in the fourth year. The reviewer's 300 and 700 need a full order book on opening day, and IperionX has less than $1M of orders |
| Odds | 50%, 37%, 13% | 50%, 39%, 11% | Halfway between the two rows is 53%, 36% and 11%. The first draft called 13% halfway, which was wrong. Boston Metal and Coogee still exist without bulk sales. Counted as lasting at half weight or more, they move 2 to 4 points from bear to base; I move 3. The reviewer's 14% for bull rests on US building money that no other company had. That money is already in the case as cash |
| Bulk Army order by the end of 2027 | 16% | 8% (1%, 8%, 40% by case) | Judgment. Named cases: CPS had a first order in 2021, then $8.8M and $1.4M. Ceradyne lost money for eight years before a war brought orders. Only 6% of 16,959 military small-business contracts ever reached $10M of sales |
| Big idea | 60,000 t at $45 in 2040, $13.95 today | 10,000 t of parts at $150 in December 2036, 20% margin, 15 times operating profit, $200M of debt, 70M ADS: $61 then, $19.78 today. Odds stay 3% | The company's own target, about six years late. Timet's $52 a kg of 2011 is about $96 in 2036 money, and a part saves cutting. Debt and shares: 6,800 t more than the bull case costs about $675M; $150M comes from the bull case's cash, $325M from 14M new ADS and $200M from loans |

The big idea against other figures: the $71 of the first draft was the whole plan on time, with Titan built and a price of six times sales in 2031. The reviewer's $25 has a margin of 22% and less time to wait.

Not changed: prices, plant costs, overheads, exit multiples, discount rate. The reviewer did not dispute them, or judged them fair.

### When boards stop

Eleven companies in my list failed on their own: Metalysis, Liquidmetal, Norsk, Puris, Western Magnesium, MesoCoat, Boston Metal, Coogee, Desktop Metal, Velo3D and Markforged. Two acted with money left. Liquidmetal closed its plant in July 2019 "to preserve and maximize the value" and kept its other business. Markforged was sold for $5.00 a share in cash in April 2025. The other nine ran until the money or the lender ran out, or still run. That is 18%. I use 25%, because IperionX has no lender who can force it on, and a US owner of its equipment who may want a sale.

### What buyers paid for projects like Titan

| Project | Event | Share of study value |
|---|---|---|
| Donald | Partner pays for 49% | 22% |
| Toliara | Bought | 9% with rare earths, 18% without: 13% |
| Thunderbird | Partner pays for 50% | 13% |
| Goschen | No buyer; market price | 7% |
| Kasiya | No buyer; market price | 6% |
| Coburn | Built, failed, sold by receivers | 2% |
| Fingerboards | Refused, unsold | 0% |
| Elk Creek | No buyer; shares below cash | 0% |
| **Average, middle** | | **8%, 6%** |

Sources are in `processed/titan_deals.csv`. Left out: Fungoni and Tajiri in Tanzania, sold together for A$43M in 2024, because I found no study value for the second. The study uses $779 a kg for yttrium. The average of 2021 to 2025 was $8.20, and the US Geological Survey shows about $6 for China in 2025. So I first take the study value with yttrium at its past average, which my rebuild puts at about $436M, not $813M. Bear takes 3%, about the worst third of the list. Base takes 10%, a little above the average, because the site is in the US. Bull takes the best price paid, 22%. Weighted by my odds that is 8%, the same as the list.

The reviewer's three deals are right, with one change. They missed Coburn, Fingerboards, Thunderbird and Kasiya. The first two pull the average down.

### Three figures the reviewer could not confirm

- **Customer receipts of $63,480 in FY26.** The annual report shows "Receipts from third-parties 63,480" and 569,484 a year earlier. The four quarterly reports add up to about the same. I tried the SEC copy too, but the page is cut before the cash flow table. Confirmed in the company's report, not at the SEC.
- **FY28 broker sales of $84M.** The page is behind a paywall now. It still shows growth of 141% to 2,486% on $5.8M, or $14M to $150M, with an average of 1,348%, which is $84M. So the figure holds. The memo now gives the range.
- **Past oxide prices.** They are in the study itself, as "Historic 2021-2025 annual avg", from Argus Media. The study was also filed with the SEC on 4 June 2026.

### Two more looks before the run

**Errors that would make my value too LOW**

1. The US-owned furnaces of the Army order (up to $18.5M) may replace furnaces in the $75.1M plan. No filing says so. Worth up to about $0.30 in bull.
2. Yttrium may stay scarce for years. Titan at the full study value and the same shares of it would almost double.
3. Interest from the US state in a sale of the process could lift the $20M to $45M I use for a stop.
4. The market may stay generous for years, as with Tekna and Amaero. Then base sells later shares far above its own value. Tested in WhatIf.
5. Fixed: no share sale in 2027, equipment charged twice, one stop date, a bear price that fed on itself.

**Errors that would make my value too HIGH**

1. The 2027 sale at $10.48 may come at $6 or not at all. Shares fell from $21.98 to $12.33 in five months.
2. Base is worth more to buyers in 2031 at five times sales than its cash flows support. Half its value rests on that.
3. Bull costs meet the company's forecast from FY31. No actual cost has been published.
4. The bear pays $8M to close. The US could ask for its equipment, and a sale can take longer.
5. Titan's owner must share a sale price with new holders, and Titan costs money each year. Partly in `oneoff`.
6. Fixed: Army money counted as profit, margins that jump, building money for the current year too low, bull odds of 13%.

## Part 6. After the run

No input was changed after the rerun. One detail of the settled rule shows up in the results: in the bear case the money already runs low in June 2028, so the late stop in June 2029 includes one more share sale of $11M at $1.40. Nine of the eleven failed companies also kept going, so I left it. Without that last year and sale, a stop in June 2028 would pay about $0.61 today instead of $0.45, or about $0.06 more in the weighted value.

**Effect of each change.** Each line takes one change back from the final model.

| Change | Weighted value without it | Effect |
|---|---|---|
| Titan at a share of study value | 1.56 | +0.35 |
| Share sale in the first half of 2027 | 1.66 | +0.25 |
| Bull tonnes | 1.84 | +0.07 |
| Equipment already paid for | 1.87 | +0.04 |
| Stop mostly late, not only at the end of 2027 | 2.29 | -0.38 |
| Odds 50%, 39%, 11% | 2.08 | -0.17 |
| Army money mostly not income | 2.04 | -0.13 |
| Margins after 2036 | 1.98 | -0.07 |
| More money to finish the first 200 t | 1.97 | -0.06 |

The effects overlap. With all of them taken back the model gives 1.71. The last 0.03 is the new rule for bear prices and for Titan in a stop. With the reviewer's own figures for the share sale, Titan, bull tonnes and odds, my model gives 2.63, against 2.74 in the review.

**Second calculation.** `second_calc.py` now stands alone. It reads the inputs and works out the share price path, Titan and the stop value of every case itself. It reads the workbook only to print its numbers beside mine.

| | Workbook | Second calculation |
|---|---|---|
| Titan study value without the yttrium spike | 436 | 436 |
| Bear: stop early; stop late; value | 0.98; 0.45; 0.59 | 1.00; 0.46; 0.60 |
| Base: carry on; price in June 2031; value | 0.58; 3.64; 1.38 | 0.56; 3.68; 1.38 |
| Bull: carry on; price in June 2031; value | 6.45; 21.89; 9.79 | 5.83; 21.93; 9.48 |
| Price of new shares in FY28, by case | 1.40; 2.20; 13.25 | 1.42; 2.23; 13.27 |
| Weighted value | 1.91 | 1.88 |

The gap in bull is the years after 2036. The workbook lets growth fade slowly, my check stops it at once.

**In WhatIf, a sure sale of Titan makes the bear case worth more than base.** Bear sells fewer new shares, so each ADS holds more of the mine.

**Growth, as the dashboard's test sees it.** Bull sales grow from $63,480 in FY26 to $173M in FY31, or 387% a year. That number means nothing, because the start is almost zero. From FY28 ($16.4M) to FY31 it is 119% a year, and from FY28 to FY36 51% a year.
