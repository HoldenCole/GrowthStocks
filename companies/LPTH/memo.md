# LightPath Technologies (LPTH): real orders, but the price needs nearly everything to go right

> **Verdict: AVOID at {{price:px2}}.** Buy below **{{buy:px}}**. Confidence: medium that the stock is priced above fair value, low on the exact value, because one undisclosed customer holds about half the backlog by my estimate, and the company does not publish margins by product. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $3.50 to $6.50. The cash flow model gives {{V('dcf','Base'):px}} for the base case and the year-five exit method gives {{V('pvexit','Base'):px}}. A simple sum of the product lines at peer sales multiples, plus cash, gives about $3.30, $4.75 and $6.70 for low, middle and high multiples. My buy price sits at the low end of that range on purpose. I want to be paid for the odds of a large loss.

**Why avoid and not just watch?** The weighted return is about {{V('irr5','W'):p}} a year. That is below the {{K('wacc'):p1}} I think a stock like this should earn, and it comes with a {{V('prob','Bear'):p}} chance of losing about three quarters of the money. The price does not pay for that risk.

The market values the company at about {{mktcap:m}} once every share is counted. Many data sites show 70.1M shares. The full count is {{shares:n1}}M: they miss preferred stock, share awards and shares owed to the sellers of G5 Infrared, a camera maker LightPath bought in February 2025.

## The case in five points

1. **The orders are real.** Backlog rose from $37.4M in June 2025 to $132.9M in September 2026. Another $29.7M of orders came in December and is not in that figure. Management describes the backlog as firm, funded orders with delivery dates.
2. **The company cannot yet deliver them fast enough.** Revenue fell to {{HQ('Total revenue','2026-09-30'):px2}}M in the September quarter from {{HQ('Total revenue','2026-06-30'):px2}}M in June, while backlog jumped. Motors, detectors and outsourced lenses arrived late.
3. **Analysts need a climb the company has never managed.** Consensus of $104.7M for the year to June 2027 needs revenue to rise by about $3.6M every quarter. The best single rise in two years was $3.0M, and it included the first full quarter of G5.
4. **Growth was mostly bought.** Revenue grew {{HA('Total revenue','2026-06-30')/HA('Total revenue','2025-06-30')-1:p}} in the year to June 2026. Without G5 and Amorphous Materials it grew about 25%.
5. **One customer decides the outcome.** I estimate the main camera customer at {{R('tc_sh','Base','FY29'):p}} of revenue in FY29. By my reading, its orders in hand end in December 2027. If it stops buying, EBITDA before stock pay in FY29 falls from {{R('ebitda_adj','Base','FY29'):m}} to about {{R('ebitda_adj','Base','FY29')-R('tc_rev','Base','FY29')*(1-R('v_am','Base','FY29')):m}}.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** Five analysts rate the stock a buy, with an average target of $13.50. They see a US maker of infrared glass and cameras with a backlog larger than next year's revenue, new American rules against Chinese germanium, and a place on the team bidding to replace the Stinger missile.

**My view on revenue.** I have {{R('rev','Base','FY27'):m}} for FY27 against consensus of $104.7M, and {{R('rev','Base','FY28'):m}} for FY28 against $145.6M. About $110.8M of backlog is due in the twelve months to September 2027, which is $27.7M a quarter. LightPath shipped $20.8M in the September quarter and has just sold its China unit, which brought in about $1.1M a quarter. If every quarter matched its best rise ever, FY27 would still end near $101M.

**My view on profit.** I expect a net loss of {{abs(R('ni','Base','FY27')):m}} in FY27 against consensus of about $1M. For FY28 I have net income of {{R('ni','Base','FY28'):m}} against about $8.3M. EBITDA for FY28 is {{R('ebitda','Base','FY28'):m}} after stock pay and {{R('ebitda_adj','Base','FY28'):m}} before it. Consensus is $17.2M, from two or three analysts, and the source does not say how it treats stock pay.

**Why the market may be right.**

- The finance chief spoke of growth in FY27 "similar if not more" than last year. In dollars that would mean about $106M. They know the delivery schedule and I do not.
- Gross margin reached {{HQ('Gross profit','2026-09-30')/HQ('Total revenue','2026-09-30'):p1}} last quarter, up from 29.8% a year before. If it keeps rising with volume, my base margins are too low.
- The December orders were for counter-drone lenses and border tower cameras. They show demand beyond the main camera customer.
- A larger defence company might want a US supplier with its own glass. I give no value to a takeover.
- **My cases leave out the outcome buyers hope for.** If you give a 5% chance to a company worth $35 a share in today's money (about $2.7B), the weighted value rises to about {{.95*V('val','W')+.05*35:px}}. That is a fair point, and still below the price.

For the current price to be fair with my odds, you would need a one-in-ten chance of an outcome worth about {{(price-0.9*V('val','W'))/0.1:px}} a share today. That is about {{(price-0.9*V('val','W'))/0.1/V('val','Bull'):n1}} times my bull case.

**What the price assumes.** At a 15% operating margin, revenue must grow about {{REV(2)['g']:p}} a year for ten years to reach {{REV(2)['rev']:m}}. At a 20% margin it must still grow about {{REV(3)['g']:p}} a year. My base case grows about 15% a year and my bull case about 24%. LightPath grew about 3% a year from FY17 to FY25.

![Growth needed to justify today's price at different final margins](charts/reverse.png){4.9}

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
| Global technology customer, infrared cameras | {{R('tc_rev','Base','FY28'):m}} | {{R('tc_rev','Base','FY32'):m}} | About $58M of orders in the June backlog, plus $11M in July. Deliveries end in 2027 |
| Counter-drone supplier, lens assemblies | {{R('cu','Base','FY28'):m}} | {{R('cu','Base','FY32'):m}} | $19.9M ordered in December for FY28 and about $19M ordered from July to October |
| Drone camera assemblies | {{R('dr_rev','Base','FY28'):m}} | {{R('dr_rev','Base','FY32'):m}} | One order of 50,000 units. The price is not disclosed; I assume about $90 each |
| Border tower cameras | {{R('bo_rev','Base','FY28'):m}} | {{R('bo_rev','Base','FY32'):m}} | $9.8M for summer 2027 |
| Navy ship camera (SPEIR, with L3Harris) | {{R('sp_rev','Base','FY28'):m}} | {{R('sp_rev','Base','FY32'):m}} | Only supplier, but only one or two cameras shipped so far |
| Stinger replacement (NGSRI, with Lockheed) | {{R('ng_rev','Base','FY28'):m}} | {{R('ng_rev','Base','FY32'):m}} | Not won. Counted at a {{K('ng_p'):p}} chance |
| Not yet named | {{R('oth','Base','FY28'):m}} | {{R('oth','Base','FY32'):m}} | Seven platforms in design or test. My weakest line |

**The missile is worth less than the company says.** Management puts the Stinger replacement at $50M to $100M a year with a 50% chance. In 2024 it put its content at $5,000 to $10,000 per missile. The claim therefore needs about 10,000 missiles a year. The Army is asking each alternate supplier for 1,100. At that rate LightPath would earn about $8M a year. In November the Army also opened the contest to a third supplier. I use a 40% chance and allow for foreign sales, which gives {{R('ng_rev','Base','FY37'):m}} in FY37.

**Germanium is a real pull with a date.** Germanium costs about $4,200 a kilo in China and about $9,100 in the West. From 18 December 2027, US rules restrict Chinese germanium in defence purchases. LightPath holds an exclusive licence to Naval Research Laboratory glass. But requalifying a weapon can take two years, Umicore and Schott also sell germanium-free glass, and management has said its glass struggled when germanium was cheap. I add {{R('ge_rev','Base','FY32'):m}} of new glass work by FY32.

**Competition.** Teledyne FLIR, Clear Align, Ophir and Controp sell rival assemblies. Lockheed, RTX and Elbit can do the work in-house. Management sees a lead of three to four years, which is its own claim.

**Management.** Sam Rubin has led the company since 2020 and changed it from a lens maker into a camera supplier. Three things worry me. Their pay was $15.8M in FY26, equal to 22% of revenue, and about 28% of votes opposed the pay plan. North Run, the investor with board links, sold about $90M of stock this year, while insiders bought about $57,000. And the G5 purchase cost $19.5M in later payments against $3.5M booked at the start.

## Growth, margins and cash

![Revenue by product group in the base case](charts/revenue.png){5.6}

- **Margins are moving the right way.** Gross margin was {{HA('Gross profit','2025-06-30')/HA('Total revenue','2025-06-30'):p}} in FY25, {{HA('Gross profit','2026-06-30')/HA('Total revenue','2026-06-30'):p}} in FY26 and {{HQ('Gross profit','2026-09-30')/HQ('Total revenue','2026-09-30'):p}} last quarter. I hold it near 42% to 43%, inside the company's own "starts with a four" comment. Volume buyers push prices down as they grow.
- **Profit depends on how you count stock pay.** The company reported adjusted EBITDA of $1.3M last quarter. Stock pay was {{HQ('Stock-based compensation','2026-09-30'):m}}. After it, EBITDA was negative.
- **Cash is leaving.** Free cash flow was {{HA('Free cash flow (CFO less capex)','2026-06-30'):m}} in FY26 and {{HQ('Free cash flow (CFO less capex)','2026-09-30'):m}} in the September quarter alone. Inventory rose $13.5M in three months, ahead of deliveries.
- **There is no funding problem today.** Cash was {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}}. Even in the bear case it does not fall below about {{min(R('cash','Bear','FY27'),R('cash','Bear','FY28'),R('cash','Bear','FY29')):m}}.
- **Another share sale is still likely.** The company sold stock four times in 22 months. A $50M sale at $4 would take about 3% off my base value and hand away about 16% of the company. A $100M sale at that price needs more shares than the charter leaves free, so holders would have to vote.
- **FY29 growth slows for a reason.** Camera deliveries to the main customer peak in FY28 and dip in FY29, and new programmes only partly fill the gap.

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
| Bear ({{V('prob','Bear'):p}}) | The main customer takes its 2027 deliveries, then brings in a second supplier. Drone and tower orders do not repeat. Lockheed loses. Revenue falls by a quarter in FY29 and costs are cut a year late | {{R('rev','Bear','FY32'):m}} | {{R('ebitda_adj','Bear','FY32'):m}} |
| Base ({{V('prob','Base'):p}}) | The backlog ships late but ships. The main customer keeps ordering at about the recent pace. Drone lenses grow several-fold at a low price | {{R('rev','Base','FY32'):m}} | {{R('ebitda_adj','Base','FY32'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Counter-drone work goes into volume, tower orders repeat, Lockheed wins, the germanium rule bites. Revenue passes the company's $300M target in FY31, on time | {{R('rev','Bull','FY32'):m}} | {{R('ebitda_adj','Bull','FY32'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: about half the backlog rests on one customer by my estimate, and LightPath has made an operating loss in each of the last six years. Bull at {{V('prob','Bull'):p}}: it needs repeat camera orders, high drone volume, a missile win and cost control together. If you think I am too gloomy, try 20% bear and 35% bull. The weighted value becomes {{.2*V('val','Bear')+.45*V('val','Base')+.35*V('val','Bull'):px}}, still below the price.

**Why the two methods disagree.** In the base case the exit method gives {{V('pvexit','Base')/V('dcf','Base'):n1}} times the cash flow value, and in the bull case {{V('pvexit','Bull')/V('dcf','Bull'):n1}} times. Exit multiples of {{K('exit_eb5','Base'):x}} and {{K('exit_eb5','Bull'):x}} EBITDA are close to what buyers pay for large defence electronics companies today. The cash flow model, at an {{K('wacc'):p1}} discount rate and with heavy inventory needs, supports only about {{V('imp','Base'):n}} to {{V('imp','Bull'):n}} times by year ten. If defence multiples come back down, the exit values are too high. In the bear case the cash flow value of the business is slightly negative, so the {{V('dcf','Bear'):px}} it gives is only what is left of the cash.

**What moves the answer.** Two points on the terminal margin move the base cash flow value by about 7%. One point on the discount rate moves it by about 12% to 15%. Neither gets it near {{price:px}}. Three more points of growth a year add about 28%.

**Peers.** LightPath trades at {{C('EV / sales'):x}} trailing sales, a little above the {{C('EV / sales','peer'):x}} median of a dozen optics and defence peers. On gross profit it is a little cheaper: {{C('EV / gross profit'):x}} against {{C('EV / gross profit','peer'):x}}. Most of those peers already earn money. The stock is not wildly priced against its group. The group is expensive.

![Free cash flow and net cash by scenario](charts/cash.png)

## Catalysts and entry

- **1 to 15 January 2027:** $6.3M of cash and $2.7M of stock go to the G5 sellers.
- **About 10 February 2027:** December quarter results. I expect about $22M of revenue. A number near $25M would say the supply problem is fixing itself.
- **First half of 2027:** new camera orders for 2028 from the main customer. This matters more than any other event.
- **September 2027:** Army awards for the Stinger replacement.
- **18 December 2027:** the germanium rule starts.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its May high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It has bounced from $4.89 in late November on two order announcements. That is a downtrend with a rally in it. My buy price is below the November low, so patience costs little unless the bull case starts to arrive.

![Price, moving averages and levels](charts/technicals.png){3.9}

## Main risks to owning it

- **One customer.** It is not named, and its orders end in 2027.
- **Supply.** Detectors can take ten months or more to arrive. Late parts have already cost one quarter.
- **Price pressure.** Drone lenses are a volume product. I assume prices fall 2% to 3% a year.
- **Dilution.** The share count rose from 43M to 70M in the year to June 2026.
- **Preferred stock.** The holder may get up to 0.4M more shares than the headline count, and can ask for at least $13.4M in 2030 if the price is low.

**It is three years on and the stock is down about 70%. What happened?** The main customer took its last cameras in December 2027 and gave the next order to two suppliers. Revenue fell from {{R('rev','Bear','FY28'):m}} in FY28 to {{R('rev','Bear','FY29'):m}} in FY29. About {{R('writeoff','Bear','FY29'):m}} of inventory was written off. Management kept spending for a year, waiting for the missile award that went to others, and the operating loss reached {{abs(R('ebit','Bear','FY29')):m}}. Nothing on that list is exotic.

**What would make me change my mind (up).** New orders of $40M or more from the main customer for 2028, with gross margin still above 42%. Or quarterly revenue of $30M by June 2027 without a jump in costs. Or a price near {{buy:px}} with the backlog intact.

**What I would sell on, if I owned it.** No repeat camera order by the end of 2027. Gross margin below 37% for two quarters. A share sale below $6. Inventory still above 40% of yearly revenue in June 2027.

## What I could not verify

- **Who the customers are.** I treat the 24% customer and the "global technology" customer as separate facts. UK sales suggest they may be the same. The camera backlog at September ($64M) is my estimate.
- **Margins by product.** Not published. My split is fitted so that the total matches the reported gross margin.
- **The value of the 50,000-unit drone order, and the number of tower cameras.** Both are undisclosed. My prices are guesses inside the company's own ranges.
- **G5's own revenue.** About $30M for FY26 is my inference, and so is the 25% growth without deals.
- **Licence terms for the Naval Research Laboratory glass.** I found no royalty, term or limits.
- **China unit balances at the sale date.** The opening balance sheet still includes them.
- **The full management discussion in the latest quarterly filing.** The page was cut off when I read it. Call comments come from third-party transcripts.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
