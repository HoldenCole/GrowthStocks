# Fervo Energy (FRVO): real power from hot rock, at a price that needs far cheaper wells

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that drilled heat becomes the next big power source. Confidence: medium that the stock is above fair value, low on the exact value, because no outsider has seen how fast the Utah rock cools. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | near total loss | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A fair range for the weighted value, before the big idea, is $4.50 to $7.55, which is one point either way on the discount rates. A rough cross-check, valuing Fervo's first 491 MW at what buyers pay for Ormat's plants and taking off the spending still to come, gives about {{(R('x_sop','Base','FY31')+mktcap-ev)/shares:px}} a share before any later plants. Both answers sit far below {{price:px}}.

**What changed on 26 December 2026.** The project now takes year-five sale prices from outside evidence, not from my judgment. Its formula runs on sales and does not fit a power producer, so I use the middle of four owners of clean power plants: 14.3 times cash profit in the base and bull, and half of that in the bear. Before, it was 12.3, 15 and 8. The weighted value went from $5.73 to {{V('val','W'):px}}. The start range was $6.64 to $8.85 and is now {{ZN('start')}}. The verdict did not change.

The average of the three yearly returns is {{V('irr5avg','W'):p}}. {{HALF}} My base case also ends below half of today's price. The market values the company at about {{mktcap:m}} with every option counted ({{shares:n1}}M shares), or {{ev:m}} after cash, debt, unpaid building bills and outside owners.

{{BUYZONE}}

## The case in five points

1. **It works, so far.** The first 33 MW plant in Utah opened on 30 September 2026, one day before its deadline. Blocks 2 and 3 are due by 1 January 2027. No plant of this kind has run at this size before.
2. **Signed is not the same as dated.** Contracts total 1,054 MW. Only about 604 MW of them have a date before 2031. Around 400 MW is being renegotiated for "circling 2032", and by size I read that as the California contracts.
3. **A plant at today's cost earns about what the money costs.** Blocks 1 to 3 cost about $7,000 per kilowatt (kW). A plant at that cost earns {{R('x_r7','Base','FY31'):p1}} a year before tax and overheads. The Google blocks earn about {{R('x_gt','Base','FY31'):p1}} after tax on their whole cost in my base case. At $3,000 per kW, the long-term goal, a new plant earns {{R('x_r3','Base','FY31'):p}} before tax. The stock is a bet on that fall in cost.
4. **The one long test well is cooling.** The Nevada pilot held steady for about two years, with long stops, then lost about 12F between November 2025 and May 2026. That is about 25F a year. Utah wells flow about three times harder and may behave better. No outside report says so.
5. **The price needs plants that nobody has ordered.** After giving full credit for the first 491 MW and charging for overheads, {{R('x_need','Base','FY31'):m}} of today's value has to come from plants not yet started. At the value each adds in my base case, that takes about {{R('x_mwb','Base','FY31')/1000:n}},000 MW, three times all US geothermal. At bull case economics it takes about {{R('x_mwu','Base','FY31')/1000:n}},000 MW.

![Value per share by scenario against today's price](charts/value.png){4.8}

## Where I differ from the market, and why the market may be right

**The market's view.** Seventeen analysts cover the stock and none says hold or sell. The average target is $29. They see round-the-clock clean power, Google as the buyer, and a federal loan offer at close to Treasury rates.

**My view on revenue.** I am far below consensus from 2028.

| | FY27 | FY28 | FY29 | FY30 |
|---|---|---|---|---|
| Consensus revenue | $70M | $206M | $504M | $780M |
| My base case | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY30'):m}} |
| My bull case, all on the company's dates | {{R('rev','Bull','FY27'):m}} | {{R('rev','Bull','FY28'):m}} | {{R('rev','Bull','FY29'):m}} | {{R('rev','Bull','FY30'):m}} |

- **2028.** The company plans first Google power in mid 2028 and all 396 MW by December. Even on that plan I get only {{R('rev','Bull','FY28'):m}}. Consensus needs all 396 MW running by about late July. This gap hardly matters: two units in 2028 instead of one adds about $0.03 to the weighted value.
- **2029 and 2030.** Every dated contract at full output earns about $380M in 2029, or about $473M with the Corsac plant in Nevada. Consensus for 2030 needs plants that have no dated contract today.

**My view on profit.** For 2030 I expect EBITDA before stock pay of {{R('ebitda_adj','Base','FY30'):m}} against a consensus of $485M, and net income of about {{R('ni','Base','FY30'):m}} against $163M. My figure includes {{R('ptc_d','Base','FY30'):m}} from selling tax credits.

**The loan offer moved the price more than it moved the value.** The offer of 16 December lifted the shares from $13.50 to {{price:px2}}, or about $1.3B of market value. Against a bank loan, the lower rate on the full $4.8B saves roughly $0.3B to $0.5B in today's money, before tax. It also cuts how much new stock Fervo must sell. But it is an offer. It is not closed, and $2.9B of it needs a new contract by 30 September 2027.

**Why the market may be right.**

- **My discount rate could be too high.** Contracts run 15 years and Alphabet stands behind Google's payments. Lazard's power cost study uses 7.7% after tax. At 8% for the whole company, and two points lower for each project, the weighted value is $9.90.
- **Costs could fall as they did for shale.** The company says drilling time fell 75% from 2022 to 2025. If costs reach $3,000 per kW by 2033, my base case is worth about $6.10 a share instead of {{V('val','Base'):px}}.
- **Block 1 was on time and at full size.** My base case still puts the Google blocks about nine months late, because drilling was only 18% done in November and 83 of 179 permits were open. If they arrive on time and on budget, my base value rises to about $4.95.
- **The land may be worth more than I count.** Fervo's own heat estimate for the Utah site is 8.4 GW, and the county has approved 4 GW more. I give no value to plants that open after 2036.

**What the price assumes.** The ReverseDCF tab grants Fervo its $3,000 per kW goal. Even so, at a 50% operating margin revenue must grow about {{REV(2)['g']:p}} a year for ten years, to {{REV(2)['rev']:m}}. That is about 7,000 MW. All geothermal plants in the United States add up to about 4,000 MW after decades of building. At my own base costs no growth rate works in that table. New plants add so little that the price needs the {{R('x_mwb','Base','FY31')/1000:n}},000 MW above.

## If the future arrives: the first big new power source since shale gas

Hot rock lies under most of the world. If drilling into it becomes routine, clean power that never stops can be built almost anywhere. Suppose Fervo runs 10,000 MW by 2036, as much steady output as about nine large nuclear reactors, for data centres, factories and towns. That is more than twice my bull case and more than twice all US geothermal today.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This fits your aim as well as anything in the project.** Cheap steady heat from anywhere would be a real piece of the future. But today's price needs about a {{FR('odds'):p}} chance of it. I give it {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it is {{FR('v10'):px}}. My odds are low because no plant of this kind has held its heat for ten years, and because 10,000 MW means building about seven times Ormat's whole fleet in a decade. Bought near {{ZV('start'):r}}, the same dream would pay about {{(FR('px')/ZV('start')):n}} times your money.

**What would raise my odds in two to three years:** two years of published Utah temperature and flow data with less than 2F of cooling a year, a plant finished below $4,500 per kW, and a second large buyer besides Google.

## The business

**What it does.** Fervo drills down about 9,000 feet, turns sideways into hot dry rock, cracks it, and pumps water through. The hot water drives a turbine and goes back down.

| Plants | MW | Buyer and price | Date in contract or plan | My base case |
|---|---|---|---|---|
| Cape blocks 1-3, Utah | 95 | Shell 31, Southern California Edison 62. About $99 per MWh, an analyst's estimate | Block 1 open; others 1 January 2027 | On time, slow start to 2027 |
| Cape for Google, Utah | 396 | Google, 15 years. I infer $109 | Mid to end 2028 | One unit in late 2028, three in 2029 |
| Corsac, Nevada | 115 | NV Energy for Google, $107 flat, the only published price | February 2030 | Mid 2030 |
| Late contracts | about 450 | Edison 336, California community buyers 74, East Bay 40 | "Circling 2032" or no date | Two thirds built, 2032 and 2033 |
| Not signed | up to 3,000 | Google framework, not binding | Next 600 MW by June 2030 | 600 MW by 2033, 900 MW more by 2036 |

**Megawatts running at year end**

| | FY26 | FY28 | FY29 | FY30 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Bear | {{R('mw_tot','Bear','FY26'):n}} | {{R('mw_tot','Bear','FY28'):n}} | {{R('mw_tot','Bear','FY29'):n}} | {{R('mw_tot','Bear','FY30'):n}} | {{R('mw_tot','Bear','FY31'):n}} | {{R('mw_tot','Bear','FY36'):n}} |
| Base | {{R('mw_tot','Base','FY26'):n}} | {{R('mw_tot','Base','FY28'):n}} | {{R('mw_tot','Base','FY29'):n}} | {{R('mw_tot','Base','FY30'):n}} | {{R('mw_tot','Base','FY31'):n}} | {{R('mw_tot','Base','FY36'):n}} |
| Bull | {{R('mw_tot','Bull','FY26'):n}} | {{R('mw_tot','Bull','FY28'):n}} | {{R('mw_tot','Bull','FY29'):n}} | {{R('mw_tot','Bull','FY30'):n}} | {{R('mw_tot','Bull','FY31'):n}} | {{R('mw_tot','Bull','FY36'):n}} |

The company's own target is 1,100 MW by the end of 2030. Only my bull case meets it.

**The rock decides the value.** Two years ago the company claimed no cooling at all. In November the chief executive said the Nevada pilot had shown "a decline in the production temperature" and called it expected. I read the state's monthly record myself. At the pilot's recent pace, a Utah field would lose about 18% of its output a year. Fervo's own simulation of a field like Utah implies about 2%. My base case uses {{R('dec','Base','FY31'):p1}}, all of it bought back with new wells. That costs {{R('capex_well_d','Base','FY31'):m}} in FY31. From its third year, each plant needs about ${{R('dec','Base','FY31')*R('wcost','Base','FY31'):n}} of new wells per kW a year. The company's published example of plant profit leaves this cost out.

**Water is a second question.** The pilot lost 25% of the water it pumped. Fervo kept 90% in a 30-day Utah test and expects 99% in a full field. The state permit rests on using almost no water, so a large loss would be a legal problem too.

**Competition.** New gas plants cost about $107 per MWh at today's turbine prices, and Nevada solar with batteries was bid near $103. Fervo at $107 to $109 is level with its rivals, not cheaper.

**Management.** Tim Latimer and Jack Norbeck founded the company and hold 52% of the votes with 2.7% of the stock. Three insiders sold $6.4M of stock in December, under plans set in September. The company found material weaknesses in its accounting controls at the end of 2025, and I found no statement that they are fixed.

## What one plant earns

| Build cost per kW | Cooling 2.5% a year | Cooling 4.5% (base) | Cooling 12% |
|---|---|---|---|
| $7,000, blocks 1-3 | {{R('x_r7l','Base','FY31'):p1}} | {{R('x_r7','Base','FY31'):p1}} | {{R('x_r7h','Base','FY31'):p1}} |
| $5,500, Google target | {{R('x_r55l','Base','FY31'):p1}} | {{R('x_r55','Base','FY31'):p1}} | {{R('x_r55h','Base','FY31'):p1}} |
| $4,500 | {{R('x_r45l','Base','FY31'):p1}} | {{R('x_r45','Base','FY31'):p1}} | {{R('x_r45h','Base','FY31'):p1}} |
| $3,000, long-term goal | {{R('x_r3l','Base','FY31'):p1}} | {{R('x_r3','Base','FY31'):p1}} | {{R('x_r3h','Base','FY31'):p1}} |

_(Yearly return over 30 years before tax, debt and overheads. $108 per MWh, 83% of hours, tax credits for ten years. Full grid: BlockReturns tab.)_

**Debt lifts the return, up to a point.** I put the Google blocks at ${{K('c_gg'):n}} per kW with interest: $6,000 to build, against a target of $5,500, plus $400 of interest shown in the federal offer. With the federal loan, shareholders put in {{R('x_ef','Base','FY31'):m}} and earn {{R('x_lf','Base','FY31'):p}}. With a bank loan they put in {{R('x_eb','Base','FY31'):m}} and earn {{R('x_lb','Base','FY31'):p1}}. The federal loan would be covered {{R('x_cv','Base','FY31'):x}} by cash, right at the 1.40 times the government wants. There is no slack for cooler wells.

**Tax credits are safer than for wind and solar.** Plants that start building by the end of 2033 get $31 per MWh for ten years, growing with inflation. Fervo sells the credits for about 91 cents on the dollar.

## Growth, margins and cash

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| of which tax credits sold | none | {{R('ptc_d','Base','FY26'):m}} | {{R('ptc_d','Base','FY27'):m}} | {{R('ptc_d','Base','FY28'):m}} | {{R('ptc_d','Base','FY31'):m}} | {{R('ptc_d','Base','FY36'):m}} |
| Capital spending | {{HA('Capital expenditure','2025-12-31'):m}} | {{R('capex','Base','FY26'):m}} | {{R('capex','Base','FY27'):m}} | {{R('capex','Base','FY28'):m}} | {{R('capex','Base','FY31'):m}} | {{R('capex','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Debt, bills and outside owners | {{HA('Debt (incl. converts, current and non-current)','2025-12-31'):m}} | {{R('debt','Base','FY26'):m}} | {{R('debt','Base','FY27'):m}} | {{R('debt','Base','FY28'):m}} | {{R('debt','Base','FY31'):m}} | {{R('debt','Base','FY36'):m}} |
| Diluted shares | | {{R('sh','Base','FY26'):n}}M | {{R('sh','Base','FY27'):n}}M | {{R('sh','Base','FY28'):n}}M | {{R('sh','Base','FY31'):n}}M | {{R('sh','Base','FY36'):n}}M |

FY36 is not a normal year for cash: I stop paying for plants that would open after 2036.

- **Cash is enough for the Google blocks.** Fervo held $1.92B on 30 September. My base case still has {{R('cash','Base','FY29'):m}} at the end of 2029.
- **It is not enough for what comes next.** In the base case Fervo sells {{R('raise_s','Base','FY28'):m}} of new stock in 2028 and {{R('raise_x','Base','FY31')+R('raise_x','Base','FY32')+R('raise_x','Base','FY33')+R('raise_x','Base','FY34')+R('raise_x','Base','FY35'):m}} from 2031 to 2035, and the share count rises to {{R('sh','Base','FY36'):n}}M.
- **Overheads are heavy.** They run near $112M a year in cash, with stock pay on top. Ormat runs 1,358 MW on about $119M a year. I hold cash overheads near {{R('ga','Base','FY31'):m}}. With land and test wells they cost {{abs(R('nv_oh','Base','FY31')):m}} in today's money, against {{R('nv_p1','Base','FY31')+R('nv_gg','Base','FY31')+R('nv_cor','Base','FY31')+R('nv_ca','Base','FY31')+R('nv_nx','Base','FY31'):m}} for all base case plants.
- **Land and test wells are my estimate.** The company planned about $135M for this year outside its Utah blocks. I count half to 2028, as I judge the rest is for plants I already charge in full. Counting all $135M every year would take the weighted value to $5.00.
- **Outside owners get paid first at blocks 1-3.** Catalyst and Centaurus put in $175M. Centaurus takes 60% of the cash until it is repaid and 53.6% until it earns 12.5%. I count their stakes, $219M on the books, like debt.

![Revenue by project group in the base case](charts/revenue.png){4.4}

![Free cash flow and net cash by scenario](charts/cash.png){4.2}

## Valuation and scenarios

I value each group of plants on its own, out to 2065. The Projects tab shows every line, and those cash flows feed the company accounts.

**Three methods.** Half the weight goes to what a buyer would pay in five years. A quarter goes to the project values added up. A quarter goes to one cash flow for the whole company.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Sale in five years, in today's money | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Projects added up | {{V('cust','Bear'):px}} | {{V('cust','Base'):px}} | {{V('cust','Bull'):px}} |
| One company cash flow at {{K('wacc'):p}} | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |

**Why the sale is worth more than the cash flow.** In the base case it is {{V('pvexit','Base'):px}} against {{V('dcf','Base'):px}}. About $0.45 of the gap is that the cash flow method counts more tax and working capital, and a little less after 2036. About $1.20 is price: a buyer at my FY31 value earns {{R('z_b5','Base','FY31'):p1}} a year, a little under {{K('wacc'):p}}. The rest is loans and new shares. The bull goes the other way, because its plants keep adding value after FY31. In the bear the sale price is kind: its plants earn far less than that.

**The ten-year price uses the plants' own cash flows**, {{R('z_e10','Base','FY31'):m}} in the base case. At peer multiples it would be {{R('z_m10','Base','FY31'):m}}, and the ten-year return {{R('z_im','Base','FY31'):p}} instead of {{V('irr10','Base'):p}} (bull {{R('z_im','Bull','FY31'):p}} instead of {{V('irr10','Bull'):p}}). That buyer would earn only {{R('z_b10','Base','FY31'):p1}} a year, so I do not count on one.

| Base | Blocks 1-3 | Google 396 MW | Corsac | Late contracts | Not signed | Overheads, land | Net cash |
|---|---|---|---|---|---|---|---|
| US$ | {{R('nv_p1','Base','FY31'):m}} | {{R('nv_gg','Base','FY31'):m}} | {{R('nv_cor','Base','FY31'):m}} | {{R('nv_ca','Base','FY31'):m}} | {{R('nv_nx','Base','FY31'):m}} | {{R('nv_oh','Base','FY31'):m}} | {{mktcap-ev:m}} |

These are values today. The first two are after what is still to be spent. About $600M has already gone into the Google blocks, by my estimate, so those blocks do not add value on their full cost.

**Discount rates.** Signed plants get {{K('dr_gg'):p}}, a mix of 65% debt at 6.1% and owners who want 14%. Plants with no buyer get {{K('dr_nx'):p1}}. The whole company gets {{K('wacc'):p}}. These rates already pay the lenders, so interest while building is left out of both cash flow methods.

**Exit multiples.** Sales miss the tax credits and the unfinished plants, so I use EBITDA after stock pay and without tax credits: {{K('mx_op5','Bear'):n1}}, {{K('mx_op5','Base'):n1}} and {{K('mx_op5','Bull'):n1}} times. The four owners sell at 12.9 (Brookfield Renewable), 13.7 (Clearway), 14.9 (Ormat) and 19.0 (NextEra), without their own unfinished plants where I found the figure. I add Fervo's at cost. Tax credits get about 6 times, since they stop after ten years.

**Two other yardsticks.** My base price is 1.0 times what Fervo's plants cost. Clearway sells for 1.4 times, NextEra 1.75 and Ormat 1.9, but their plants are older and written down. Per megawatt it is $7.7M, against ${{R('x_ora','Base','FY31'):n1}}M at Ormat. One points up, the other down. With my old multiples the weighted value would be about $5.70, and the verdict the same.

| | What happens | MW FY31 | EBITDA before stock pay FY31 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Utah cools about 10% a year. The federal loan does not close. Google's blocks come one to two years late at $6,700 per kW plus interest, the last 99 MW is never built, and nobody funds more. Overheads are cut in half | {{R('mw_tot','Bear','FY31'):n}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Cooling at twice the company's simulation, made good with new wells. Google's blocks finish in 2029. The next 600 MW comes two years late. Cost falls to $4,400 per kW by 2036 | {{R('mw_tot','Base','FY31'):n}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Every company date is met, cooling is mild, cost falls to $3,300 per kW, and Google takes most of its framework | {{R('mw_tot','Bull','FY31'):n}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: the only long record of such wells is falling fast, no outside report covers Utah, and three earthquakes above magnitude 3 since September could bring tighter rules. Bull at {{V('prob','Bull'):p}}: block 1 opened on time and Google signed, but four things must go right together. If you think I am too gloomy, try 20% bear and 35% bull. The weighted value becomes {{.2*V('val','Bear')+.45*V('val','Base')+.35*V('val','Bull'):px}}, still well below the price.

**What moves the answer (weighted value, now {{V('val','W'):px}})**

| Change in every case | Kinder | Harsher |
|---|---|---|
| Discount rates one point lower / higher (two points) | $7.55 ($9.90) | $4.50 ($3.75) |
| Build cost 10% lower / higher | $7.00 | $4.70 |
| Cooling two points a year slower / faster | $6.40 | $5.25 |
| Exit multiples 25% higher / lower | $6.65 | $4.95 |
| Hours run five points higher | $7.25 | |
| Overheads and land 25% lower | $6.65 | |
| Price of unsigned power $10 per MWh higher | $6.50 | |
| Tax credits a quarter smaller | | $4.85 |

**The best case for the stock.** Take 10% off build cost, two points off cooling, 25% off overheads and 25% onto multiples, all at once. That gives $9.40. Take two points off the discount rates as well and it is $14.00, or $16.45 with my odds of the big idea.

**Peers.** At today's price, buyers pay about ${{R('x_pmw','Base','FY31'):n1}}M for each MW of the first 491 once finished. Ormat trades near ${{R('x_ora','Base','FY31'):n1}}M per MW. The extra is a payment for plants not yet started.

## Catalysts and entry

- **1 January 2027:** blocks 2 and 3 due. A miss would hurt trust more than profit.
- **February or March 2027:** results and first formal guidance. Look for Utah temperatures.
- **Mid 2027:** debt for the Google blocks. The lenders' engineer will have tested the wells, so the size of the loan is the best outside verdict on the rock.
- **30 September 2027:** last day to take up the $2.9B second part of the federal offer. It needs a signed contract for about 600 MW.

**Chart.** The stock has more than doubled from its November low of $7.64. It is still {{abs(T['dd_high']):p}} below its May high and {{T['price']/T['sma50']-1:p}} above its 50-day average. The November low was inside my start-buying range.

## Main risks to owning it

- **The rock.** Faster cooling costs twice: less power now, more wells later. Contracts add penalties, and the Nevada buyer can call a default below 80% of promised supply.
- **One buyer and one site.** Google stands behind 48% of contracted MW. Every plant due before 2030 sits in one Utah county.
- **Earthquakes, water and flat prices.** New state rules are due by mid 2027, and a water lease ends in June.
- **The IPO lawsuit.** It says the prospectus left out pilot data. I put no cost on it.

**It is three years on and the stock is down 80%. What happened?** The Utah wells began to cool in their second year. The federal loan did not close, and banks lent {{K('L_go','Bear'):m}} instead of $1.9B. Google's blocks opened one to two years late and over budget, and the last unit was dropped. Sales were {{R('rev','Bear','FY29'):m}} in 2029 against the $504M analysts once expected. By then the company owed {{R('debt','Bear','FY29'):m}} and held {{R('cash','Bear','FY29'):m}} of cash, with little profit to pay for new wells.

**What would make me change my mind (up).** A year of published Utah data showing less than 3F of cooling. A bank or federal loan at 70% or more of cost, sized by an outside engineer. A price inside my start-buying range with the Google blocks on schedule.

**What I would sell on, if I owned it.** Block 1 output below 85% of its rating after a full year. Google's first unit slipping past 2028. Build cost above $6,500 per kW. A share sale to fund the Google blocks.

## What I could not verify

- **How the Utah plants run.** The company says block 1 meets its targets, on a few weeks of data. It gives no numbers, and no filing states the cooling its lenders assume. My rates are judgment.
- **Prices.** Only Corsac's is public. Google's $109 is worked out from the jump in backlog, and Edison's $99 comes from an analyst quoted by a short seller. Call quotes are from a third-party transcript.
- **Money already spent on the Google blocks.** I assume $600M. If it is $500M, the base value falls by about $0.25. Land and test wells after 2028 are also my guess.
- **Interest while building.** I assume the $5,500 target leaves it out, as the federal offer lists it apart. It may not: the $514M moved into service for block 1 includes interest. If the target includes it, the base value rises by about $0.35.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
