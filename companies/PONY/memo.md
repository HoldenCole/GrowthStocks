# Pony AI (PONY): you pay for the cash and get the robot taxis almost free, but the cash is being spent

> **Verdict: on the line. The rule says BUY MORE at {{price:px2}}, by one cent. Treat it as START BUYING: one small first position.** Start buying at **{{ZV('start',0):px2}} to {{ZV('start',2):px2}}** and buy more at **{{ZV('more',0):px2}} to {{ZV('more',2):px2}}**, counting my {{FR('me'):p}} odds of robot taxis taking over big cities. Confidence: low. I give {{V('prob','Bear')+V('prob','Base'):p}} odds to cases in which you lose money over five years. Most of the value comes from a {{V('prob','Bull'):p}} chance. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**One cent decides the label, so ignore the label.** The buy-more range tops out at {{ZV('more',2):px2}}. I rebuilt the value a second time without the model's formulas and got $2.93. In Hong Kong the shares were at HK$23.60, about $3.03, at midday on 24 December. Small changes in my judgment move the ranges more than that:

| If you change one thing | Start buying | Rule says at $2.94 |
|---|---|---|
| Nothing | $2.95 to $3.93 | Buy more, by a cent |
| Bull odds 14%, not 15% | $2.84 to $3.78 | Start buying |
| No credit for the big idea | $2.45 to $3.26 | Start buying |
| Bull odds 10% and no big idea | $1.91 to $2.54 | Too dear |
| Bull odds 16%, not 15% | $3.06 to $4.08 | Buy more |

A fair range for the weighted value is $1.50 to $5. The bull case supplies {{V('prob','Bull')*V('val','Bull')/V('val','W'):p}} of it. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}. This is a lottery ticket with a cash refund that shrinks each quarter. Size it so that losing all of it would not matter.

The company is worth {{mktcap:m}} on {{shares:n1}}M shares: 354.1M Class A, 81.1M Class B, and 16.3M options and stock units, less a little for what options cost to exercise. One US-listed share (ADS) equals one Class A share, so price and share count are on the same basis.

{{BUYZONE}}

The table rounds to ten cents. The exact line between the two ranges is {{ZV('more',2):px2}}. The cash is {{1154/shares:px2}} a share. The middle of the buy-more range is close to that, so the sales multiple there is near or below zero.

## The case in five points

1. **Nearly all of the price is cash.** The company holds $1,154M, or {{1154/shares:px}} a share, and has no loan that it discloses. The market values the business itself at {{ev:m}}, or {{C('EV / sales'):x}} sales. WeRide, the closest rival, trades at 3.1x.
2. **The cash is not a floor.** The company burned $276M in the last four quarters. In my base case {{R('cash','Base','FY27'):m}} is left at the end of 2027 and {{R('cash','Base','FY28'):m}} at the end of 2028. After that it must sell about {{R('raise_x','Base','FY29')+R('raise_x','Base','FY30')+R('raise_x','Base','FY31')+R('raise_x','Base','FY32')+R('raise_x','Base','FY33')+R('raise_x','Base','FY34'):m}} of new shares.
3. **Very little of "robotaxi" revenue is fares.** I estimate {{HQ('Revenue: Robotaxi fares, China (history is my estimate)','2026-09-30'):m}} of the $17.8M reported for the third quarter. The rest was cars sold to partners and engineering work. Car sales stop when deliveries stop.
4. **The service is real and growing.** Cars without a driver carry paying riders in Beijing, Shanghai, Guangzhou and Shenzhen. The fleet went from 270 at the end of 2024 to 2,768 in September. It should reach the target of 3,500 this month.
5. **Regulators hold the switch.** China froze new permits from April to July 2026 after a rival's cars stopped in Wuhan. That rival, Baidu, saw rides fall from 3.2M to about 1.0M in a quarter.

## Where I differ from the market, and why the market may be right

**The market has two views.** The share price says the business is worth almost nothing. Analysts say the opposite: an average target of $13.88 and revenue of $2.7B in 2030. The targets are stale. Barclays went from $10 to $4 and Deutsche Bank from $14.10 to $7.

| | Consensus | My base | My bull |
|---|---|---|---|
| Revenue 2026 | $157M | {{R('rev','Base','FY26'):m}} | {{R('rev','Bull','FY26'):m}} |
| Revenue 2027 | $325M | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Revenue 2028 | $666M | {{R('rev','Base','FY28'):m}} | {{R('rev','Bull','FY28'):m}} |
| Revenue 2030 | $2,668M | {{R('rev','Base','FY30'):m}} | {{R('rev','Bull','FY30'):m}} |
| Net loss 2027 | $238M | {{abs(R('ni','Base','FY27')):m}} | {{abs(R('ni','Bull','FY27')):m}} |
| EBITDA before stock pay 2030 | $1,011M | {{R('ebitda_adj','Base','FY30'):m}} | {{R('ebitda_adj','Bull','FY30'):m}} |

I am above consensus for 2026 and far below it after that. Only two analysts forecast profit for 2030.

**The gap has three causes:** cars in China, cars abroad, and fares.

- **Cars in China.** I have {{R('cn_end','Base','FY27'):n}} at the end of 2027 and {{R('cn_end','Base','FY30'):n}} in 2030. City approvals restarted in July but are stricter. Deutsche Bank, still a buyer, warns of "increasing downside risk" to Pony's Chinese fleet from 2027.
- **Cars abroad.** The company talks of over 4,000. Its own filing says "under agreements in negotiation". Uber's 2,000 have no dates and no named payer. I reach 4,000 during 2030. The bull does it early in 2029.
- **Fares.** I let a working car earn RMB{{R('fare_rmb','Base','FY27'):n}} a day in 2027 and {{R('fare_rmb','Base','FY31'):n}} in 2031.

**Why the market may be right to pay so little.** No robot-taxi company anywhere has shown a profit. One person controls the votes. The company changed its cash measure without explaining why. The shares have lost {{abs(T['dd_high']):p}} from their January high.

**Why analysts may be right instead.** Management has beaten its fleet targets. It had 1,159 cars at the end of 2025 against 1,000 promised, and raised the 2026 target from 3,000 to 3,500. Insurers now charge about 40% of the rate for a human-driven taxi. If the overseas pipeline alone arrives on the bull timetable, my base value doubles to about $2.50.

![Revenue in my three cases against analyst consensus](charts/scenarios.png){3.7}

**What the price needs.** On cash flows alone, at a 15% operating margin, revenue must grow about {{REV(2)['g']:p}} a year for ten years, to {{REV(2)['rev']:m}}. At 20% it is about {{REV(3)['g']:p}}. Growth is needed even at this price because the losses come first. Among US companies that started with under $325M of sales, 7.7% grew faster than 30% a year after inflation for ten years. About 2% passed 45%, which is close to what my bull case needs.

## If the future arrives: 700,000 robot taxis on three continents

Suppose robot taxis replace most human-driven ones in big Chinese cities by 2036. Pony runs 500,000 cars there. Its software drives another 200,000 for partners in Europe, the Gulf and Asia. That makes {{FR('rev'):m}} of revenue at a {{FR('mg'):p}} margin. Frost & Sullivan, paid by Pony, expects 4.2M robot taxis in China in 2035. This is 12% of that. I value it at 15x operating profit. Uber trades at 16.5x EBITDA, but Chinese platforms are far cheaper: Didi, with $36.6B of revenue, is valued at under $10B.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |

**I give it about {{FR('me'):p}}.** That is one chance in five that robot taxis are this common, times one in seven that Pony is a winner of this size. It lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% odds the value would be {{FR('v10'):px}}. Without this idea the price is a little above my weighted value.

**What would raise my odds by 2029.** More than 15,000 cars in China. A profit after all costs in one city, shown in audited accounts. Fares reported in dollars. Partners, not Pony, paying for most cars. More than 5,000 cars abroad with a licence fee that the company discloses.

## The business

| Business | Q3 2026 revenue | What it is | Quality |
|---|---|---|---|
| Robot taxi fares | {{HQ('Revenue: Robotaxi fares, China (history is my estimate)','2026-09-30'):m}} (my estimate, range $3M to $5M) | Rides in four big Chinese cities | Repeats every day. Up nearly 400% in a year. Not reported in dollars |
| Cars sold and engineering | {{HQ('Revenue: Robotaxi car sales and engineering (history is my estimate)','2026-09-30'):m}} (the rest) | Cars or kits sold to partners, project work | One-time, thin margin |
| Trucks | $18.0M | Freight, mostly for Sinotrans, which also owns 49% of the main truck unit | Still needs a driver on board, so margins match ordinary trucking or worse |
| Control boxes and licences | $8.9M | Computers for delivery robots and sweepers | Down from $15.5M in the first quarter |

**What a car really earns.** The company quotes RMB299 and RMB338 a day. Those figures cover two weeks in Guangzhou and one month in Shenzhen, for the newest cars only. The last full average was $27.4, or about RMB184, for cars that charge fares, from January to October 2025. Only 202 of 726 cars charged fares then. Over the whole fleet I get about $16 a day in the third quarter, within a range of $13 to $22.

| RMB per working car per day | Base 2027 | Base 2031 | Bull 2031 |
|---|---|---|---|
| Fares | {{R('fare_rmb','Base','FY27'):n}} | {{R('fare_rmb','Base','FY31'):n}} | {{R('fare_rmb','Bull','FY31'):n}} |
| Remote helpers | {{R('rem_day','Base','FY27'):n}} | {{R('rem_day','Base','FY31'):n}} | {{R('rem_day','Bull','FY31'):n}} |
| Power, insurance, cleaning, ground staff, idle cars | {{R('run_d','Base','FY27')*6.7e6/(R('cn_a','Base','FY27')*R('work','Base','FY27')*365)-R('rem_day','Base','FY27'):n}} | {{R('run_d','Base','FY31')*6.7e6/(R('cn_a','Base','FY31')*R('work','Base','FY31')*365)-R('rem_day','Base','FY31'):n}} | {{R('run_d','Bull','FY31')*6.7e6/(R('cn_a','Bull','FY31')*R('work','Bull','FY31')*365)-R('rem_day','Bull','FY31'):n}} |
| App commission | {{R('plat','Base','FY27')*R('fare_rmb','Base','FY27'):n}} | {{R('plat','Base','FY31')*R('fare_rmb','Base','FY31'):n}} | {{R('plat','Bull','FY31')*R('fare_rmb','Bull','FY31'):n}} |
| The car: rent to partners and wear on own cars | {{(R('lease_d','Base','FY27')+R('dep_fleet_r','Base','FY27'))*6.7e6/(R('cn_a','Base','FY27')*R('work','Base','FY27')*365):n}} | {{(R('lease_d','Base','FY31')+R('dep_fleet_r','Base','FY31'))*6.7e6/(R('cn_a','Base','FY31')*R('work','Base','FY31')*365):n}} | {{(R('lease_d','Bull','FY31')+R('dep_fleet_r','Bull','FY31'))*6.7e6/(R('cn_a','Bull','FY31')*R('work','Bull','FY31')*365):n}} |
| **Left for research and head office** | {{R('fare_rmb','Base','FY27')-(R('cogs_fare_d','Base','FY27')+R('dep_fleet_r','Base','FY27'))*6.7e6/(R('cn_a','Base','FY27')*R('work','Base','FY27')*365):n}} | {{R('fare_rmb','Base','FY31')-(R('cogs_fare_d','Base','FY31')+R('dep_fleet_r','Base','FY31'))*6.7e6/(R('cn_a','Base','FY31')*R('work','Base','FY31')*365):n}} | {{R('fare_rmb','Bull','FY31')-(R('cogs_fare_d','Bull','FY31')+R('dep_fleet_r','Bull','FY31'))*6.7e6/(R('cn_a','Bull','FY31')*R('work','Bull','FY31')*365):n}} |

**The company's break-even claim can be true and still not help.** If a car works every day, my costs also come to about RMB300 in 2027. But in my numbers only about half of fleet-days carry paying riders, and parked cars still wear out. A Guangzhou taxi with a driver takes RMB560 a day.

**Cost per car and remote staff.** The company gives one cost figure: a target of under RMB230,000 (about $34,000) by mid-2027. It is a parts cost for the vehicle and the self-driving kit, so assembly and delivery come on top. I use RMB{{R('car_rmb','Base','FY27'):n}},000 for 2027 and RMB{{R('car_rmb','Base','FY31'):n}},000 for 2031. One remote helper watched 20 cars in December 2025. The goal was 30 by then, and I found no report that it was met. I reach {{R('rem','Base','FY28'):n}} in 2028 and {{R('rem','Base','FY31'):n}} in 2031.

**Who owns the cars.** Until the end of 2025 Pony owned every car that carried riders. Now partners, including a joint venture with Toyota, buy cars and rent them to Pony, which keeps the fares. I assume partners own {{1-R('own','Base','FY31'):p}} of the Chinese fleet in 2031. This saves cash but adds rent. Abroad, the partner buys the car up front, runs it and should pay a licence fee. No fee or split is disclosed anywhere. I assume ${{R('os_fee','Base','FY28'):n}} a car a day in 2028.

**Baidu and WeRide.**

| | Pony | WeRide | Baidu (Apollo Go) |
|---|---|---|---|
| Robot taxis | 2,768 (September) | Over 2,300 (October) | Not found. Runs in 30 cities |
| Use | About $3.5M of fares in Q3, my estimate | 21 orders a car a day in China | 3.2M rides in Q1, about 1.0M in Q2 after Wuhan |
| Where the money is | China. $1.1M from abroad in six months | Over 90% of robot-taxi revenue is abroad | China, inside a group with $18.9B of sales |
| Business value to sales | {{C('EV / sales'):x}} | 3.1x | 0.5x (whole group) |

WeRide is ahead abroad, where fares are higher. Baidu has more riders and far more money. Didi and XPeng began trials in Guangzhou this year. I found no proof of a price war yet.

**Control.** Class B shares carry ten votes each. The chief executive holds 51.5% of the votes and the technology chief 18.1%. Outside holders cannot force a change, a buyback or a return of cash. The old contract structure (VIE) ended in February 2024, so the company now owns its Chinese units directly.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){3.7}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Cars at year end | 1,159 | {{R('fleet','Base','FY26'):n}} | {{R('fleet','Base','FY27'):n}} | {{R('fleet','Base','FY28'):n}} | {{R('fleet','Base','FY31'):n}} | {{R('fleet','Base','FY36'):n}} |
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating profit | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Shares (millions) | {{HA('Weighted diluted shares (m)','2025-12-31'):n}} | {{R('sh','Base','FY26'):n}} | {{R('sh','Base','FY27'):n}} | {{R('sh','Base','FY28'):n}} | {{R('sh','Base','FY31'):n}} | {{R('sh','Base','FY36'):n}} |

**The fourth quarter should look good.** I expect {{R('rev','Base','Q4 FY26'):m}} of revenue, against about $38M implied by one consensus source. The company wants robotaxi revenue of 3.5 times 2025, which needs $19.7M in the quarter. How many cars are sold to partners before 31 December decides it. Gross margin may dip to about {{R('gp','Base','Q4 FY26')/R('rev','Base','Q4 FY26'):p}} from 18%, as more cars start work at a loss.

**Research spending decides how long the cash lasts.** It runs near $210M a year before stock pay. I let it grow 3% to 4% a year. The robot taxis must pay for it, and in the base case they do so only in 2034.

**The cash number changed.** In August the company reported $1,390.5M for June. In November it showed June as $1,206.1M, with no note on why. The $184.4M gap equals its listed shares, mostly a stake in the chip maker Moore Threads. I use the new, lower measure, $1,154.0M for September. I add {{K('other_claims'):m}} for listed shares and private stakes, after tax, minority holders and a haircut. About a fifth of the cash sat in yuan in Chinese units at the end of 2025, and paying it out needs profits and up to 10% tax. A $25M advance for a joint venture was written off in the second quarter. The partner is not named.

## Valuation and scenarios

In base and bull I weight a ten-year cash flow model equally with a year-five exit value. In the bear case I average the exit value with a break-up at the end of 2028. The discount rate is {{K('wacc'):p}} in every case. Stock pay counts as a real cost.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| Year-five exit, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Break-up | {{V('cust','Bear'):px}} | n/a | n/a |

The bear cash flow value is really below zero. In the bull case cash flow gives nearly twice the exit value. In 2031 sales are still growing about 40% a year, and a multiple of {{K('exit_s5','Bull'):x}} sales does not pay for all of that. In the bull case {{V('tvs','Bull'):p}} of the cash flow model comes from after 2036.

| | What happens | Cars 2031 | Revenue 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | A serious crash brings a second, longer permit freeze. Prices fall and partners stop buying. Spending is cut two years late | {{R('fleet','Bear','FY31'):n}} | {{R('rev','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Permits come city by city. Orders abroad arrive late, in 2030. Still loss-making in 2031 | {{R('fleet','Base','FY31'):n}} | {{R('rev','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Management delivers on time in China and abroad. Fares reach about 80% of a human taxi | {{R('fleet','Bull','FY31'):n}} | {{R('rev','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: permits already froze once this year, rivals are richer, and burn is rising. Bull at {{V('prob','Bull'):p}}: it needs permits, prices, partner money and foreign orders together. That is generous. Only about 2% of small companies grew that fast for ten years. I go higher because the fleet has beaten its targets and the cash is in the bank.

**What I changed after seeing values.** The odds never moved. Four early fixes to costs and the bull margin took the weighted value from $3.04 to $2.88. A final review took it to {{V('val','W'):px}}. It deducts Sinotrans's share of truck profit, which the model had credited to Pony, and uses the current Moore Threads price.

**What moves the base value.** I ran each change on its own on 24 December.

| Change to the base case (as it stands: $1.22) | Worse | Better |
|---|---|---|
| Cars abroad stay at 400 / arrive on the bull timetable | $0.56 | $2.53 |
| Fares per working car 15% lower / higher | $0.78 | $1.66 |
| Research 25% higher / lower from 2028 | $0.81 | $1.64 |
| Pony keeps owning 62% of cars / partners own 15 points more | $0.85 | $1.42 |
| Licence fee abroad half / 1.5 times | $0.94 | $1.49 |
| Paid fare days 8 points lower / higher | $0.97 | $1.46 |
| Cost per car 15% higher / lower | $1.00 | $1.43 |
| Cars in China 25% lower / higher | $1.02 | $1.40 |
| Remote helpers stay at 1 per 21 cars / reach bull levels | $0.98 | $1.27 |

**Sum of the parts.** Cash and stakes plus simple sales multiples give {{(2*R('rev_fare','Base','FY27')+.3*R('rev_sale','Base','FY27')+5*R('rev_fee','Base','FY27')+.2*R('rev_truck','Base','FY27')+R('rev_lic','Base','FY27')+1154+K('other_claims')+R('fcf','Base','FY27')+R('fcf','Base','FY28')+R('fcf','Base','Q4 FY26'))/shares:px}} to {{(10*R('rev_fare','Base','FY27')+1.2*R('rev_sale','Base','FY27')+20*R('rev_fee','Base','FY27')+R('rev_truck','Base','FY27')+3*R('rev_lic','Base','FY27')+1154+K('other_claims'))/shares:px}} a share, with a middle of {{(5*R('rev_fare','Base','FY27')+.6*R('rev_sale','Base','FY27')+10*R('rev_fee','Base','FY27')+.5*R('rev_truck','Base','FY27')+2*R('rev_lic','Base','FY27')+1154+K('other_claims')+.5*(R('fcf','Base','FY27')+R('fcf','Base','FY28')+R('fcf','Base','Q4 FY26')))/shares:px}}. The low end takes off all cash burned to the end of 2028. Both buying ranges sit inside this span. At WeRide's 3.1x sales the shares would be worth about {{(3.055*ttm+1154+K('other_claims'))/shares:px}}.

## Catalysts and entry

- **31 December 2026:** the test of 3,500 cars and 20 cities.
- **Late March 2027:** fourth-quarter results. Look for robotaxi revenue above $19.7M, fares in dollars and the cash balance.
- **April 2027:** annual report. Look for the tax status, cash held in China and the founders' pledges.

**Chart.** The stock is in a downtrend, {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It made its low of {{T['lo52']:px}} on 16 December. There is no support below that in the last 300 sessions.

**How I would act.** I would open one small position and wait for the March results before adding, because the main facts, fares and cash burn, get their next test then.

## Main risks to owning it

- **Chinese policy.** One accident, even a rival's, can stop new cars overnight.
- **US and Chinese politics, and delisting.** Listing rules, chip export limits (the cars use NVIDIA chips) and the US ban on Chinese driving software are outside its control. The auditor is in Beijing. If US inspectors lose access for two years, US trading would stop. The Hong Kong listing softens that.
- **US tax.** The company says there is a "substantial risk" that it is a passive foreign investment company for 2025 and later. For US taxpayers, gains could then carry extra tax and an interest charge unless an election is made. Ask a tax adviser before buying.

## The founders' share pledges

Both founders took cash against their shares this year, through prepaid forward contracts arranged with Goldman Sachs. **This is confirmed** by their filings with the US regulator.

| | Chief executive, 30 September 2026 | Technology chief, 30 March 2026 |
|---|---|---|
| Shares | 3.0M, worth $19.6M that day | 2.5M, worth $22.9M that day |
| Pledged as security | 3.0M Class B shares | 2.5M Class B shares |
| Settles | 2028, in shares or cash | 2029, in shares or cash |

Each contract has a floor and a cap. Below the floor the founder hands over the shares and keeps the cash, so a fall is the buyer's problem. The levels and the cash received are not disclosed. The chief executive's 3.0M shares are 5% of their holding. Days after the technology chief's deal, the two founders were granted 2.0M new stock units.

The company's own trading policy bans pledges "in any circumstance". It also bans prepaid forwards and collars that are designed to hedge or speculate. I found no waiver and no explanation. I found no open-market purchase by any insider in twelve months.

## The short-seller report

Grizzly Research published it on 10 July 2025. Its disclaimer says its people profit if the price falls.

| What it claims | What it rests on | Status |
|---|---|---|
| Driving data was falsified and managers hid it | An anonymous 2023 post on a Chinese forum | **Not confirmed.** No name, document or official finding |
| Fewest pick-up points. Waits over 20 minutes, against 10 at WeRide and 5 at Baidu | Its own rides in one unnamed city | **Not confirmed.** No other test found |
| Sinotrans was 40.9% of 2024 revenue, and the rest shrank | Company accounts | **Confirmed.** The rest fell from $49.4M to $44.3M. Sinotrans was 32.9% in 2025 |
| California suspended its driverless permit after a 2021 crash | Public records | **Confirmed.** The annual report blames a software fault. No injuries |
| A car caught fire in Beijing in May 2025 | Chinese press | **Reported by the press.** No injuries |
| Sinotrans and Pony have army links | A 2019 US Navy college paper and a letter from two US congressional committee chairs | **Not confirmed.** The letter asked for delisting, which is a risk even if it is wrong |

I found no reply from the company to the data claim. Permits for driverless paid rides in four big cities came later. They speak against the worst claim but do not disprove it.

## What could go wrong, and what would change my mind

**It is three years on and the stock is down 80%. What happened?** A crash in 2027 brought a second freeze. The Chinese fleet stalled near {{R('cn_end','Bear','FY28'):n}} cars and partners stopped buying. Revenue fell to {{R('rev','Bear','FY28'):m}} in 2028. Management kept spending, and cash dropped to {{R('cash','Bear','FY28'):m}} by the end of 2028 and {{R('cash','Bear','FY29'):m}} a year later. The chief executive refused to stop, and outsiders had no votes to make them.

**What would change my mind (up).** Fares above $8M in a quarter, stated in dollars. Quarterly cash burn below $60M. A signed overseas order with a payer, dates and a fee.

**What I would sell on.** A second national permit freeze. Free cash outflow above $90M for two quarters in a row. Fares growing less than 100% a year. A share sale near today's price. Proof that test data was falsified. Any US step to force delisting.

## What I could not verify

- **Fares in dollars, who owns which cars, and on what terms.** Rent, app commission, licence fees and the number of cars abroad are not disclosed. My figures are estimates.
- **Costs per car.** Only the RMB230,000 parts target is published. My cost rules come within about 2% of reported cost of revenue for the first nine months of 2026, but miss single quarters by up to 9%.
- **A $17M financing inflow in the third quarter.** The release does not explain it. I treat it as a loan and deduct it.
- **Whether the Moore Threads stake is still held.** The third-quarter loss matches an unchanged holding. It has been free to sell since 7 December.
- **Sinotrans's true share of truck profit.** I take 40%. Fees that Pony charges the unit are not disclosed.
- **The short seller's data claim,** and whether the board approved the founders' pledges.

_(Sources are in the Sources, Inputs and Frontier tabs of model.xlsx, in data/research.md and in data/spot_check.md. This is research, not personal financial advice.)_
