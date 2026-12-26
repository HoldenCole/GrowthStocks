# LightPath Technologies (LPTH): real orders, but the price needs nearly everything to go right

> **Verdict: WATCH at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that it grows as big as FLIR Systems was. The price is {{price/ZV('start',2)-1:p}} above the first range. With my own named peers in place of the shared formula for sale prices, it is still a Watch. On the stricter test, with each program on its own odds, it is an Avoid. Confidence: medium that the stock is priced above fair value, low on the exact value, because one undisclosed customer holds about half the backlog by my estimate, and the company does not publish margins by product. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $3.50 to $6.50. The cash flow model gives {{V('dcf','Base'):px}} for the base case and the year-five exit method gives {{V('pvexit','Base'):px}}. A simple sum of the product lines at peer sales multiples, plus cash, gives about $3.40, $4.80 and $6.80 for low, middle and high multiples.

**Why watch and not buy now?** The weighted five-year price implies about {{V('irr5','W'):p}} a year. The plain average of the three returns is about {{V('irr5avg','W'):p}}, because the first figure leans on the bull case. Both are below the {{K('wacc'):p1}} a stock like this should earn, and the chance of losing half of the money is about 45%. A fall of about {{-ZV('gap',0):p}} takes the stock to the top of my start-buying range, and it was below that in November.

The market values the company at about {{mktcap:m}} once every share is counted. Many data sites show 70.1M shares. The full count is {{shares:n1}}M, with preferred stock, share awards and shares owed to the sellers of G5 Infrared, a camera maker bought in February 2025.

{{BUYZONE}}

## The case in five points

1. **The orders are real.** Backlog rose from $37.4M in June 2025 to $132.9M in September 2026. Another $29.7M of orders came in December and is not in that figure. Management describes the backlog as firm, funded orders with delivery dates.
2. **The company cannot yet deliver them fast enough.** Revenue fell to {{HQ('Total revenue','2026-09-30'):px2}}M in the September quarter from {{HQ('Total revenue','2026-06-30'):px2}}M in June, while backlog jumped. Motors, detectors and outsourced lenses arrived late.
3. **Analysts need a climb the company has never managed.** Consensus of $104.7M for the year to June 2027 needs revenue to rise by about $3.6M every quarter. The best single rise in two years was $3.0M, and it included the first full quarter of G5.
4. **Growth was mostly bought.** Revenue grew {{HA('Total revenue','2026-06-30')/HA('Total revenue','2025-06-30')-1:p}} in the year to June 2026. Without G5 and Amorphous Materials it grew about 25%. In the September quarter it grew about 31% without Amorphous.
5. **One customer decides the outcome.** I estimate the main camera customer at {{R('tc_sh','Base','FY29'):p}} of revenue in FY29. By my reading, its orders in hand end in December 2027. If it stops buying, EBITDA before stock pay in FY29 falls from {{R('ebitda_adj','Base','FY29'):m}} to about {{R('ebitda_adj','Base','FY29')-R('tc_rev','Base','FY29')*(1-R('v_am','Base','FY29')):m}}.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** Five analysts rate the stock a buy, with an average target of $13.50. They see a US maker of infrared glass and cameras with a backlog larger than this year's revenue, new American rules against Chinese germanium, and a place on the team bidding to replace the Stinger missile.

**My view on revenue.** I have {{R('rev','Base','FY27'):m}} for FY27 against consensus of $104.7M, and {{R('rev','Base','FY28'):m}} for FY28 against $145.6M. About $110.8M of backlog is due in the twelve months to September 2027, which is $27.7M a quarter. LightPath shipped $20.8M in the September quarter and has just sold its China unit, which brought in about $1.1M a quarter. If every quarter matched its best rise ever, FY27 would still end near $101M. My bear and base cases ship late. Only the bull case ships on time, with {{R('rev','Bull','FY27'):m}}.

**My view on profit.** I expect a net loss of {{abs(R('ni','Base','FY27')):m}} in FY27 against consensus of about $1M. For FY28 I have operating profit of {{R('ebit','Base','FY28'):m}} against about $10.9M, and EBITDA after stock pay of {{R('ebitda','Base','FY28'):m}} against $17.2M.

**The real disagreement is not about this year.** Shipping the whole camera backlog on time adds nothing to my base value. What matters is the margin after 2030, the discount rate and the multiple. At a 10% discount rate the weighted value is about $4.90, still Watch.

**Why the market may be right.**

- The chief executive said in November that they are "very confident in our ability to deliver on the $110 million backlog" due within twelve months. The finance chief spoke of growth "similar if not more" than last year, which in dollars means about $106M. My base case assumes they are wrong on timing, because the last quarter was late.
- The $13.5M inventory build was almost all raw material ($9.5M to $17.4M) and work in process ($8.0M to $13.3M). That looks like work ahead of deliveries.
- Gross margin reached {{HQ('Gross profit','2026-09-30')/HQ('Total revenue','2026-09-30'):p1}} last quarter, up from 29.8% a year before. If it keeps rising with volume, my margins are too low.
- **Peers point to about today's price.** At the median peer multiple of sales the stock is worth {{(C('EV / sales','peer')*ttm+mktcap-ev)/shares:px}}, and at the median multiple of gross profit {{(C('EV / gross profit','peer')/C('EV / gross profit')*ev+mktcap-ev)/shares:px}}. This is the best evidence against me. Most of those peers earn money already, and LightPath does not.

**What the price assumes.** At a 15% operating margin, revenue must grow about {{REV(2)['g']:p}} a year for ten years to reach {{REV(2)['rev']:m}}. At a 20% margin it must still grow about {{REV(3)['g']:p}} a year. My base case grows about 15% a year and my bull case about 24%. For scale: AeroVironment managed about 24% for ten years with a very large purchase, and LightPath about 3% from FY17 to FY25.

## If the future arrives: the eyes of every machine

Suppose drones, robots, vehicles and border towers all need to see heat, and buyers want it made without Chinese germanium. LightPath becomes the main independent Western supplier, from glass to finished camera. In ten years it is as large as FLIR Systems was in 2020, the year before Teledyne bought it: {{FR('rev'):m}} of revenue, here at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**The price asks a lot for this bet.** Today's price needs about a {{FR('odds'):p}} chance of a second FLIR. I would give it about {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it is {{FR('v10'):px}}. My odds are low because LightPath makes the glass and lenses but buys in the detectors, the part that does the seeing. It also needs to grow faster than any company in the comparison above.

**What would raise my odds in two to three years:** volume orders from two or more robot or drone makers, its own glass designed into a large weapons programme after December 2027, gross margin above 45%, and growth paid for by its own cash.

![Growth needed to justify today's price at different final margins](charts/reverse.png){4.6}

## The business

**What it sells.** LightPath makes lenses, lens assemblies and cameras that see heat. It also melts its own infrared glass, sold as BlackDiamond, which can replace germanium. The fiscal year ends on 30 June.

| Product group | FY26 revenue | Sept 2026 quarter | What to know |
|---|---|---|---|
| Assemblies, cameras and modules | {{HA('Revenue: Assemblies, cameras and modules','2026-06-30'):m}} | {{HQ('Revenue: Assemblies, cameras and modules','2026-09-30'):m}} | The growth engine. Cooled cameras from G5, drone and counter-drone lenses |
| Infrared components | {{HA('Revenue: Infrared components','2026-06-30'):m}} | {{HQ('Revenue: Infrared components','2026-09-30'):m}} | Lenses and glass. Limited by melting capacity |
| Visible components | {{HA('Revenue: Visible components','2026-06-30'):m}} | {{HQ('Revenue: Visible components','2026-09-30'):m}} | Mature lenses for telecom and industry. Shrinks after the China sale |
| Engineering | {{HA('Revenue: Engineering services','2026-06-30'):m}} | {{HQ('Revenue: Engineering services','2026-09-30'):m}} | Paid development work |

**The programmes that matter.** I forecast the first group by programme, not by a growth rate. Figures are revenue in the base case.

| Programme | FY28 | FY32 | What supports it |
|---|---|---|---|
| Global technology customer, infrared cameras | {{R('tc_rev','Base','FY28'):m}} | {{R('tc_rev','Base','FY32'):m}} | Up to $58M of orders in the June backlog, plus $11M in July. About $35M a year. Deliveries end in 2027 |
| Counter-drone supplier, lens assemblies | {{R('cu','Base','FY28'):m}} | {{R('cu','Base','FY32'):m}} | $19.9M ordered in December for FY28 and about $19M ordered from July to October |
| Drone camera assemblies | {{R('dr_rev','Base','FY28'):m}} | {{R('dr_rev','Base','FY32'):m}} | One order of 50,000 units. The price is not disclosed; I assume about $90 each |
| Border tower cameras | {{R('bo_rev','Base','FY28'):m}} | {{R('bo_rev','Base','FY32'):m}} | $9.8M for summer 2027 |
| Navy ship camera (SPEIR, with L3Harris) | {{R('sp_rev','Base','FY28'):m}} | {{R('sp_rev','Base','FY32'):m}} | Only supplier, but only one or two cameras shipped so far |
| Stinger replacement (NGSRI, with Lockheed) | {{R('ng_rev','Base','FY28'):m}} | {{R('ng_rev','Base','FY32'):m}} | Not won. Counted at a {{K('ng_p'):p}} chance |
| Not yet named | {{R('oth','Base','FY28'):m}} | {{R('oth','Base','FY32'):m}} | Seven platforms in design or test. My weakest line |

**The missile is worth less than the company says.** Management puts the Stinger replacement at $50M to $100M a year with a 50% chance. In 2024 it put its content at $5,000 to $10,000 per missile. The claim therefore needs about 10,000 missiles a year. In November the Army opened the contest to a third supplier and asked for capacity of about 1,100 a year. Lockheed's own volume is not disclosed. At 1,100 a year LightPath would earn about $8M. I use a 40% chance and allow for foreign sales, which gives {{R('ng_rev','Base','FY37'):m}} in FY37.

**Germanium is a real pull with a date.** Germanium costs about $4,200 a kilo in China and about $9,100 in the West. From 18 December 2027, US rules restrict Chinese germanium in defence purchases. LightPath holds an exclusive licence to Naval Research Laboratory glass. But requalifying a weapon can take two years, Umicore and Schott also sell germanium-free glass, and management has said its glass struggled when germanium was cheap. I add {{R('ge_rev','Base','FY32'):m}} of new glass work by FY32.

**Competition.** Teledyne FLIR, Clear Align, Ophir and Controp sell rival assemblies. Lockheed, RTX and Elbit can do the work in-house.

**Management.** Sam Rubin has led the company since 2020 and changed it from a lens maker into a camera supplier. Three things worry me. Their pay was $15.8M in FY26, equal to 22% of revenue, and about 28% of votes opposed the pay plan. North Run, the investor with board links, sold about $90M of stock this year, while insiders bought about $57,000. And the G5 purchase cost $19.5M in later payments against $3.5M booked at the start.

## Growth, margins and cash

![Revenue by product group in the base case](charts/revenue.png){5.6}

- **Margins are moving the right way.** Gross margin was {{HA('Gross profit','2025-06-30')/HA('Total revenue','2025-06-30'):p}} in FY25, {{HA('Gross profit','2026-06-30')/HA('Total revenue','2026-06-30'):p}} in FY26 and {{HQ('Gross profit','2026-09-30')/HQ('Total revenue','2026-09-30'):p}} last quarter. I hold it near 42% to 43%, inside the company's own "starts with a four" comment. Volume buyers push prices down as they grow.
- **Overheads stay heavy.** Development and administration are {{(HQ('Research and development','2026-09-30')+HQ('Selling, general and administrative','2026-09-30'))/HQ('Total revenue','2026-09-30'):p}} of revenue now. I bring them down to {{(R('rnd','Base','FY32')+R('sga','Base','FY32'))/R('rev','Base','FY32'):p}} in FY32 and {{(R('rnd','Base','FY37')+R('sga','Base','FY37'))/R('rev','Base','FY37'):p}} in FY37. The closest optics peers run at 35% (nLIGHT, $318M of sales) and 34% (IPG Photonics, $1.1B).
- **Profit depends on how you count stock pay.** The company reported adjusted EBITDA of $1.3M last quarter. Stock pay was {{HQ('Stock-based compensation','2026-09-30'):m}}. After it, EBITDA was negative.
- **Cash is leaving.** Free cash flow was {{HA('Free cash flow (CFO less capex)','2026-06-30'):m}} in FY26 and {{HQ('Free cash flow (CFO less capex)','2026-09-30'):m}} in the September quarter alone.
- **There is no funding problem today.** Cash was {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}}. Even in the bear case it does not fall below about {{min(R('cash','Bear','FY27'),R('cash','Bear','FY28'),R('cash','Bear','FY29')):m}}.
- **More share sales are likely.** The company sold stock four times in 22 months, and its share count grew 2.6 times in five years. By FY32 I let it grow to 1.3 times today's in base, 1.2 in bull and 1.5 in bear, as past companies did. A $50M sale at $4 would hand away about 16% of the company. Holders would have to vote on it.

| Base case, year to June | FY26 actual | FY27 | FY28 | FY29 | FY32 | FY37 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2026-06-30'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY32'):m}} | {{R('rev','Base','FY37'):m}} |
| Gross margin | {{HA('Gross profit','2026-06-30')/HA('Total revenue','2026-06-30'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('gp','Base','FY32')/R('rev','Base','FY32'):p}} | {{R('gp','Base','FY37')/R('rev','Base','FY37'):p}} |
| Operating margin | {{HA('Operating income','2026-06-30')/HA('Total revenue','2026-06-30'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('ebit','Base','FY32')/R('rev','Base','FY32'):p}} | {{R('ebit','Base','FY37')/R('rev','Base','FY37'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2026-06-30'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY29'):m}} | {{R('ebitda_adj','Base','FY32'):m}} | {{R('ebitda_adj','Base','FY37'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2026-06-30'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY29'):m}} | {{R('fcf','Base','FY32'):m}} | {{R('fcf','Base','FY37'):m}} |

FY26 includes a $15.6M charge for the rising cost of the G5 purchase. Without it the operating margin was about -6%.

## Valuation and scenarios

I weight a ten-year cash flow model (with ten more years of fading growth) equally with a year-five exit value. Stock pay counts as a real cost. The discount rate is {{K('wacc'):p1}}, about 6.5 points over the 10-year Treasury, because the company is small, concentrated and not yet profitable.

| | What happens | Revenue FY32 | EBITDA before stock pay FY32 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | The main customer gives most new work to a second supplier; its old orders ship late, into FY29. Drone and tower orders do not repeat. Lockheed loses. Revenue falls by a quarter in FY29 and costs are cut a year late | {{R('rev','Bear','FY32'):m}} | {{R('ebitda_adj','Bear','FY32'):m}} |
| Base ({{V('prob','Base'):p}}) | The backlog ships late but ships. The main customer keeps ordering about $35M a year, the recent pace. Drone lenses grow several-fold at a low price | {{R('rev','Base','FY32'):m}} | {{R('ebitda_adj','Base','FY32'):m}} |
| Bull ({{V('prob','Bull'):p}}) | The backlog ships on time. Counter-drone work goes into volume, tower orders repeat, Lockheed wins, the germanium rule bites. Revenue passes the company's $300M target in FY31, on time | {{R('rev','Bull','FY32'):m}} | {{R('ebitda_adj','Bull','FY32'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: about half the backlog rests on one customer by my estimate, and LightPath has made an operating loss in each of the last six years. Bull at {{V('prob','Bull'):p}}: it needs repeat camera orders, high drone volume, a missile win and cost control together. If you think I am too gloomy, try 20% bear and 35% bull. The weighted value becomes {{.2*V('val','Bear')+.45*V('val','Base')+.35*V('val','Bull'):px}}, below the price, but the word would be Start buying.

**Why the two methods disagree.** The exit method gives {{V('pvexit','Base')/V('dcf','Base'):n1}} times the cash flow value in the base case and {{V('pvexit','Bull')/V('dcf','Bull'):n1}} times in the bull case. I sell base at {{K('exit_eb5','Base'):x}} and bull at {{K('exit_eb5','Bull'):x}} EBITDA before stock pay (next paragraph). The cash flow model, with an {{K('wacc'):p1}} discount rate and heavy inventory, supports much less. In the bear case the business has slightly negative cash flow value, so the {{V('dcf','Bear'):px}} is only what is left of the cash.

**What changed on 26 December 2026.** My weighted value went from $4.11 to {{V('val','W'):px}} and the top of the range from $6.05 to {{ZV('start',2):px}}. The word stays Watch. One shared formula now sets every company's sale multiples: what past US companies with the same growth, gross margin and operating margin sold for (1,864 past prices). The result is multiplied by 1.01, because twelve optics and defence peers sell today at 1.02 times the formula. Base goes from 2.2 to 3.2 times sales (+$0.29), bull from 4.4 to 4.6 (+$0.05). The bear stays at 1.0: half of its figure, because LightPath loses money today on sales under $100M. New shares in all cases take about $0.18 away. They sell at no more than the case is worth. The formula explains only a third of the spread, so a single multiple can be far off. My own peers would pay 2.2 and 4.4. That gives a top of $5.75, still Watch.

**{{HALF}}** My bear ends at {{V('p5','Bear')/price:p}} of today's price. The record's worst 35% kept 26%.

**What moves the answer.** Administration costs 15% lower from FY29 lift the base value by about $0.55, and a 10% discount rate by about $0.60. Either one alone leaves a Watch. Exit multiples 30% higher give Start buying, just, and 20% lower give Avoid. All the kinder choices together give a weighted value of about $6.65, and Start buying.

**Peers.** LightPath trades at {{C('EV / sales'):x}} trailing sales against a {{C('EV / sales','peer'):x}} median of a dozen optics and defence peers, and at {{C('EV / gross profit'):x}} gross profit against {{C('EV / gross profit','peer'):x}}. It is priced with its group. The group is expensive.

![Free cash flow and net cash by scenario](charts/cash.png){5.2}

## Catalysts and entry

- **1 to 15 January 2027:** $6.3M of cash and $2.7M of stock go to the G5 sellers.
- **About 10 February 2027:** December quarter results. I expect about $22M of revenue. A number near $25M would say the supply problem is fixing itself.
- **First half of 2027:** camera orders for 2028 from the main customer. This matters most.
- **September and December 2027:** Army awards for the Stinger replacement, then the germanium rule on 18 December.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its May high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It has bounced from $4.89 in late November on two order announcements. The top of my start-buying range is {{-ZV('gap',0):p}} below the price, so an ordinary pullback could reach it.

## Main risks to owning it

- **One customer.** It is not named, and by my reading its orders in hand end in 2027.
- **Supply and price.** Detectors can take ten months to arrive. Drone lens prices should fall 2% to 3% a year.
- **Dilution.** The share count rose from 43M to 70M in the year to June 2026.
- **Preferred stock.** If unpaid dividends convert, as the certificate reads, the holder gets 0.4M more shares now, about 1.1M by 2030 and at most 1.8M by 2032. The holder can also ask for at least $13.4M in 2030.

**It is three years on and the stock is down about 60%. What happened?** The main customer gave its 2028 orders to a second supplier and took the last of its old ones late. Revenue fell from {{R('rev','Bear','FY28'):m}} in FY28 to {{R('rev','Bear','FY29'):m}} in FY29. About {{R('writeoff','Bear','FY29'):m}} of inventory was written off. Management kept spending for a year, waiting for the missile award that went to others, and the operating loss reached {{abs(R('ebit','Bear','FY29')):m}}.

**What would make me change my mind (up).** New orders of $40M or more from the main customer for 2028, with gross margin still above 42%. Or quarterly revenue of $30M by June 2027 without a jump in costs. Or a price in my start-buying range with the backlog intact.

**What I would sell on, if I owned it.** No repeat camera order by the end of 2027. Gross margin below 37% for two quarters. A share sale below $6. Inventory still above 40% of yearly revenue in June 2027.

## What I could not verify

- **Who the customers are.** I treat the 24% customer and the "global technology" customer as separate facts. They may be the same. The September camera backlog ($64M) is my estimate.
- **Margins by product, the value of the drone order and the number of tower cameras.** None is published. My margins are fitted to the reported total, and my prices are guesses inside the company's own ranges.
- **G5's own revenue and the glass licence.** About $30M for G5 in FY26 is my inference, and so is the 25% growth without deals. I found no royalty or term for the Naval Research Laboratory licence.
- **Management's full discussion of the last quarter.** The page was cut off. Call comments come from third-party transcripts.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
