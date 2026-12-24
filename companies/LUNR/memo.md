# Intuitive Machines (LUNR): a fair satellite business carrying an expensive head office and a moon option

> **Verdict: AVOID at {{price:px2}}.** Buy below **{{buy:px}}**, or {{FR('buyme'):px}} if you count my {{FR('me'):p}} odds of a Moon-base boom. With kinder inputs I could stretch to about $4, not further. Confidence: medium that the stock is overpriced, low on the exact value. In the base case the next ten years of cash flow add up to less than zero today, and key prices are not disclosed. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $2.50 to $5, which gives a buy price between about $2 and $4. The bull case is worth a little more than the price, so this stock can work. But you pay today for the good outcome. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}.

The market values the company at about {{mktcap:m}} once every share is counted. Data sites that show only Class A stock (177M shares) miss 55M Class C shares, held mostly by the founders and chairman. I use {{shares:n}}M, including options, stock units, warrants and preferred.

## The case in five points

1. **The growth was bought.** Lanteris, a satellite maker acquired in January 2026 for $853M, made {{HQ('Revenue: Lanteris satellites (acquired Jan 2026)','2026-09-30')/HQ('Total revenue','2026-09-30'):p}} of third-quarter revenue. The original lunar business shrank 20% in the first nine months.
2. **The good third quarter was not that good.** Adjusted EBITDA of $8.3M included about $19M of one-time gains on programmes and a $9.5M customer write-down. Take both out and it is about zero.
3. **Nearly a third of backlog rests on one unnamed customer.** The company signed a contract of more than $600M for three large satellites, and calls the total an estimate. Only $45M of work was authorised at the start. The remaining $587M is part of the $1.87B backlog but not of the $1.0B of firm orders in the filing.
4. **2027 forecasts need orders that do not exist.** Consensus of $1.15B requires $307M to $400M won and earned inside the year. The last nine months of 2026 should deliver $62M to $115M on the same measure.
5. **Cash goes out before it comes in.** I expect free cash flow of {{R('fcf','Base','FY27'):m}} in 2027 as the company builds relay satellites and works off customer advances. Cash falls from $477M in September to about {{R('cash','Base','FY27'):m}} at the end of 2027, against $345M of convertible notes due in 2030.

![Value per share by scenario against today's price](charts/value.png){5.0}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $24. Buyers see $1.87B of backlog against a {{mktcap:m}} market value, a new spending wave on moon bases and missile-tracking satellites, and a stock down {{abs(T['dd_high']):p}} from its high.

**My view.** If consensus comes true, the company is worth about $12 today, some 20% above the price. My bull case sits just below consensus sales for 2030 and is worth {{V('val','Bull'):px}}. Analysts treat that as the central case. I give it {{V('prob','Bull'):p}}. The bull is also the only case where management delivers on time.

| | Consensus | My base | My bull |
|---|---|---|---|
| Revenue 2027 | $1.15B | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Revenue 2030 | $2.12B | {{R('rev','Base','FY30'):m}} | {{R('rev','Bull','FY30'):m}} |
| EBITDA 2027, after stock pay | $24M | {{R('ebitda','Base','FY27')+R('c_one','Base','FY27'):m}} | {{R('ebitda','Bull','FY27')+R('c_one','Bull','FY27'):m}} |
| EBITDA 2030, after stock pay | $267M | {{R('ebitda','Base','FY30')+R('c_one','Base','FY30'):m}} | {{R('ebitda','Bull','FY30')+R('c_one','Bull','FY30'):m}} |

My figures leave out one-off costs. The data provider does not define its EBITDA; "after stock pay" is my reading of its 2026 number. Only two analysts forecast 2030.

**The gap has three causes.**

- **Satellite orders.** The company has won about 72 missile-tracking satellite bodies since 2022, or 14 to 18 a year, with a peak of 38 in 2026. My base has 20 in 2027 and 30 in 2031. The bull starts at 32 and reaches 55.
- **Margin.** I let Lanteris gross margin rise from about 20% in 2027 to 24% in 2030. It was 16% in 2024 and 20% in 2025.
- **Overhead.** Without one-off items and stock pay it was $22M, $42M and $43M in the first three quarters of 2026. On the first-quarter call the finance chief said overhead should "normalize materially" as the Lanteris integration ends. On the next call they pointed to added staff. I use {{R('ga','Base','FY27'):m}} for 2027, between the nine-month pace of $142M and the recent pace of $170M.

**Why the market may be right.**

- Bookings are strong. The company booked $1.8B of awards in nine months, and 36 missile-tracking satellites came from one customer this year.
- Lanteris reported $47.9M of operating income in its first eight and a half months, helped by the one-time gains.
- The finance chief said in November that the company is "probably getting to a new level of revenue going forward versus seeing a decline over time".
- NASA wants regular lunar deliveries. The company is one of eight on a new ten-year, $10B contract.

If you put bull odds at 40% and bear at 10%, the weighted value rises to {{.1*V('val','Bear')+.5*V('val','Base')+.4*V('val','Bull'):px}}. To justify the price with only base and bull outcomes, bull odds must be {{(price-V('val','Base'))/(V('val','Bull')-V('val','Base')):p}}.

![Revenue in my three cases against analyst consensus](charts/scenarios.png){4.6}

**What the price needs.** On cash flows alone, at a 10% operating margin, revenue must grow about {{REV(2)['g']:p}} a year for ten years, to about {{REV(2)['rev']:m}}. The bull case gets there with only {{R('rev','Bull','FY36'):m}}, because it assumes a 12% margin and buyers who still pay 16x EBITDA in 2031. That growth is rare. About 5% of US companies of this size have grown faster than 20% a year after inflation for ten years. BWX Technologies, a well-run government supplier, grew 8% a year from 2016 to 2025.

## If the future arrives: the delivery, power and phone network of a Moon base

Suppose people live on the Moon by 2036. This company lands a fifth of the cargo, runs the relay satellites and sells power on the ground. Its satellite factory does as well as in my bull case. Deloitte puts core lunar activity at $46B a year by 2050. My arithmetic on its figures gives $16B to $22B a year by 2036, and about $20B for transport, power and communications in its fast case. A fifth of that is $4B. Satellites add $2.1B. That makes {{FR('rev'):m}} of revenue, at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet.** Today's price needs roughly a {{FR('odds'):p}} chance of this. I would give it about {{FR('me'):p}}. That lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}} and the buy price from {{buy:px}} to {{FR('buyme'):px}}. Even at 10% the value is {{FR('v10'):px}}. My three cases leave this outcome out.

**Why only {{FR('me'):p}}?** About one company in twenty of this size grows this fast for ten years. The market must also exist: NASA plans about $20B over seven years for its Moon base, or $3B a year. A $20B market needs about seven times that. And the phone network alone is small. PwC expects only $0.3B to $0.4B a year of lunar communication revenue in the late 2030s, so most of the money must come from deliveries, where SpaceX and Blue Origin fly bigger landers.

**What would raise my odds by 2029.** An upright landing in 2027 and a second one after it. A signed relay price, with minutes above NASA's minimum. Two or more deliveries a year for paying customers. A power contract on the surface. A Moon-base budget that Congress has funded, not only planned.

![Growth needed to justify today's price at different final margins](charts/reverse.png){4.4}

## The business

| Business | Q3 2026 revenue | What it is | Quality |
|---|---|---|---|
| Commercial satellites (Lanteris) | $93M | Large radio, TV and broadband satellites | About 20% gross margin. Without the unnamed customer I estimate backlog of only two quarters at the current pace |
| National security (Lanteris) | $68M | Satellite bodies for missile tracking, mostly sold to L3Harris | About 20% gross margin, repeat builds, one main customer |
| Civil space (Lanteris) | $55M | NASA propulsion and science craft | 56% margin in Q3, which probably holds most of the one-time gains |
| Landers and services (original) | $54M | Moon deliveries, NASA engineering, ground stations | About 12% gross margin; two loss-making missions still to fly |
| Lunar relay network | none yet | Five satellites selling communication minutes to NASA | First launch spring 2027, price per minute not disclosed. NASA's minimum is about 0.5M minutes a year |

**Customers are few.** Three customers made up 76% of third-quarter revenue.

**The moon record is mixed.** Both landers reached the surface and both tipped over. The third mission has slipped to March or April 2027. The company lost a lunar rover contract to two rivals in May. NASA also cut back a propulsion project, part of a $95M reduction in backlog this year.

**The satellite market is improving from a low base.** Lanteris won two of 11 large satellite orders worldwide in 2025, the best year since 2016. A US plan to clear radio spectrum by 2030 and 2031 could repeat the 2020 order wave, when Lanteris (then part of Maxar) won four satellites from Intelsat.

**Demand for missile tracking is real, but the big money goes to others.** Whole satellites cost the government about $49M each. I estimate the company gets about $11M for each satellite body.

**Management and control.** Two founders and the chairman held about 53% of the votes in April, mainly through Class C stock. They have sold some since. Insiders sold about $80M of shares in twelve months, and I found no open-market purchases. The head of the Lanteris unit resigned in November, less than a year after the deal. In December the board added a former Northrop Grumman finance chief, who also sits on a "Strategic Review" committee. The filing does not say what the committee reviews.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){4.4}

**The third quarter, cleaned up**

| US$ | Reported | Cleaned up | Change |
|---|---|---|---|
| Gross profit | $69.3M | $50.3M | Less about $19M of one-time gains |
| Gross margin | 26% | 19% | |
| Overhead (G&A) | $82.9M | $42.9M | Less stock pay, deal costs, unusual legal costs and the $9.5M write-down |
| Adjusted EBITDA | $8.3M | about zero | |
| Free cash flow | $33.5M | negative | Customer advances rose $74M in the quarter |

**I assume a step down in 2027.** The company expects to turn 40% to 45% of backlog into 2027 revenue, or $747M to $840M. My {{R('rev','Base','FY27'):m}} adds about $170M of new work to the middle of that range, more than 2026 delivered on the same measure. It means about $240M a quarter after {{HQ('Total revenue','2026-09-30'):m}} in the third quarter, so I disagree with the finance chief's "new level" here. If they are right and 2027 reaches $1.1B, headlines change but value hardly does.

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

Gross margin is before D&A, as the company reports it. EBITDA is after one-off costs; the company's "adjusted" figure adds them back. For the fourth quarter my number on the company's basis is {{R('ebitda_adj','Base','FY26')-HQ('EBITDA before stock comp','2026-03-31')-HQ('EBITDA before stock comp','2026-06-30')-HQ('EBITDA before stock comp','2026-09-30')+R('c_one','Base','FY26'):m}}. It must beat $3.0M to meet the "positive" guidance for the year.

**Dilution is part of the plan.** Share sales raised $512M in the first nine months of 2026, and about $163M of the current selling programme is left. My base case sells another {{R('raise_x','Base','FY28')+R('raise_x','Base','FY29')+R('raise_x','Base','FY30'):m}} between 2028 and 2030, at the $2.60 to $3.20 a share that my own values imply. The share count reaches {{R('sh','Base','FY31'):n}}M in 2031.

**Four balance sheet points to know**

- **Customer advances.** The company holds $294M of customer money, over half its cash.
- **Bank facility.** A $250M facility with ING turns long-dated customer payments into cash. It ran to 1 December 2026. I found no renewal in any filing and assume no new money from it. The $44M borrowed is deducted.
- **Bankrupt customers.** Hughes owes the company about $32M, of which $9.5M is reserved. The company is also building a satellite for another EchoStar affiliate that is not in bankruptcy.
- **Tax agreement.** Pre-listing owners receive 85% of certain future tax savings. In early 2024 the company estimated $148M of payments over 20 years, or $100M at once if the company is sold, at a $10 share price. The latest filing gives no figure. I count neither the savings nor the payments in the cash flows, which is about neutral. I deduct $100M wherever I value a sale.

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five exit value in base and bull. In the bear case I average the exit value with a break-up at the end of 2028. The discount rate is {{K('wacc'):p}}. Stock pay counts as a real cost.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| Year-five exit, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Year-ten exit, discounted (not used in the value) | {{V('p10','Bear')/1.11**10:px}} | {{V('p10','Base')/1.11**10:px}} | {{V('p10','Bull')/1.11**10:px}} |
| Break-up | {{V('cust','Bear'):px}} | n/a | n/a |

The bear cash flow value is really below zero; {{V('dcf','Bear'):px}} is a floor. The base methods run from {{V('dcf','Base'):px}} to {{V('p10','Base')/1.11**10:px}} because buyers' multiples are kinder than my cash flows. The exit multiple of {{K('exit_eb5'):n}}x EBITDA is before stock pay. It equals 15x after stock pay, between L3Harris (13.9x) and Lockheed Martin (16.0x), and about 1.0x sales, near York.

| | What happens | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | The unnamed customer leaves. The third lander and first relay satellite are lost. Shares are sold at low prices | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Three quarters of the unnamed programme is built. Missile-tracking orders grow from 20 a year to 30 | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | The full programme, more satellite orders, an upright landing, and margins near defence primes | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: two tipped landers, one customer behind a third of backlog, a fraud-law inquiry, weak controls and a divisional head leaving. The bear also wipes out nearly everything because {{abs(R('debt','Base','FY26')):m}} of debt ranks ahead of shareholders. It does not take every accident at once. If satellite orders only stay at 16 a year, the pace of the record, my base case is already down to $0.80. Bull at {{V('prob','Bull'):p}}: it needs four things to go right together.

**What moves the base value.** I ran each change separately on 24 December.

| Change to the base case (as it stands: $1.79) | Worse | Better |
|---|---|---|
| Relay built but earns nothing / price is 50% higher | $0.06 | $2.99 |
| Relay cancelled now, no more spending | $0.77 | n/a |
| Missile-tracking orders 25% lower / higher | $1.22 | $2.40 |
| Orders flat at 16 a year / growing from 28 to 44 | $0.80 | $2.25 |
| Overhead starts 2027 at $170M / $142M | $1.24 | $2.09 |
| Lanteris margin 2 points lower / higher from 2028 | $1.38 | $2.23 |
| Unnamed customer cancels / completes in full | $1.58 | $1.87 |
| Better orders, margin, programme and 20% less overhead, all together | n/a | $3.83 |

Even four upgrades at once leave the base case far below the price. The relay network matters most, and its price is a guess. I use ${{R('rl_p','Base','FY27'):n}} a minute, the price at which my minutes earn {{K('wacc'):p}} on the building cost by 2035. At NASA's minimum of 0.5M minutes it would take about $215. The unnamed programme matters less for value, because it is one contract at a thin margin.

**Sum of the parts.** Simple sales multiples give about {{(.8*(R('rev_lan','Base','FY27')+R('rev_geo','Base','FY27'))+.5*R('rev_leg','Base','FY27')+.5*(126.5+R('capex_alt','Base','FY26')+R('capex_alt','Base','FY27'))+476.981-336.86+K('other_claims')-100.4-R('capex_alt','Base','FY26')-R('capex_alt','Base','FY27'))/shares:px}} to {{(1.6*(R('rev_lan','Base','FY27')+R('rev_geo','Base','FY27'))+1.5*R('rev_leg','Base','FY27')+1.5*(126.5+R('capex_alt','Base','FY26')+R('capex_alt','Base','FY27'))+476.981-336.86+K('other_claims')-100.4-R('capex_alt','Base','FY26')-R('capex_alt','Base','FY27'))/shares:px}} a share, above my buy price of {{buy:px}}. The gap is overhead, which the sum ignores. The group plans to spend about {{R('ga','Base','FY27')+R('rd','Base','FY27')-55:m}} a year more on overhead and research than Lanteris spent on overhead alone. Each $50M a year of that takes about $1.60 off the share value at eight times. A buyer who could remove it would pay more than I would. That is the best argument for the top of my range.

**Peers.** The company trades at {{C('EV / sales'):x}} trailing sales, including Lanteris before the deal. York, the closest listed satellite maker, trades at 1.1x, which would put this company at about $4.50. Redwire trades at 2.7x and Firefly at 8.1x. Lanteris itself changed hands at 1.4x eleven months ago.

![Free cash flow and net cash by scenario](charts/cash.png){4.6}

## Catalysts and entry

- **About 13 January 2027:** the seller of Lanteris can sell its remaining 11.5M shares. It sold the first half in July at $12.84.
- **By late March 2027:** fourth-quarter results and the first 2027 guidance. Revenue guided below $1.05B would support my view.
- **March or April 2027:** third moon landing attempt, with the first relay satellite on the same rocket. This is the largest single event.
- **During 2027:** first awards under NASA's new lunar delivery contract, and firm authorisation, or not, for the unnamed programme.

**Chart.** The stock is {{abs(T['price']/T['sma200']-1):p}} below its falling 200-day average and slightly below its 50-day average of {{T['sma50']:px}}. About 27% of the freely traded shares are sold short, so good news can cause sharp rallies. None of the support levels is near my buy price.

## Main risks to owning it

- **The unnamed satellite customer** cancels or shrinks the order.
- **Fixed-price work.** It is 87% of revenue. Lunar contracts lost $27M in nine months, mostly on the next two missions.
- **NASA budgets.** The government runs on a temporary funding law to 19 March 2027. The White House asked for a smaller NASA budget.
- **Legal.** On 27 October the Justice Department served the company itself with a demand for information in a False Claims Act inquiry. The filing says it is too early to estimate a loss. I allow $16M in the base case and $74M in the bear, which are guesses. An older inquiry into Lanteris is covered by the seller.
- **Controls.** The company reported a material weakness in its accounting for the Lanteris purchase.

**It is three years on and the stock is down 70%. What happened?** The third lander failed in spring 2027 and the first relay satellite was lost with it. The unnamed customer never gave full approval. Revenue fell to {{R('rev','Bear','FY27'):m}} in 2027, and the company burned {{abs(R('fcf','Bear','FY27')):m}} because customer advances ran down as well. Management cut overhead by almost half, too late. It sold about {{R('raise_x','Bear','FY28'):m}} of stock in 2028 at a fraction of today's price, and the share count reached {{R('sh','Bear','FY29'):n}}M in 2029. In that model the loss is well beyond 70%.

**What would change my mind (up).** Full authorisation of the $587M programme with a named customer. Two quarters of gross margin above 22% without one-time gains. Overhead below $33M a quarter. An upright landing. Any two of these would move weight from base to bull, though I would still want a price well below today's.

**What I would sell on, if I owned it.** 2027 guidance below $950M. Another landing failure. A new share sale below $10. A charge or large settlement in the federal inquiry. Another senior departure at Lanteris.

## What I could not verify

- **The $587M figure and the split of backlog** come from a third-party digest of the 10-Q. The filing confirms $1.0B of firm fixed-price obligations. The company's second-quarter release confirms the size of the order and the $45M authorisation. The digest's revenue and cost by market add up to the filing's totals.
- **Prices that drive the model.** The relay price per minute and the price of each missile-tracking satellite body are not disclosed. Both are my estimates. The government has not said how many satellites it will buy next.
- **The $19M of one-time gains and the backlog conversion rates** come from call transcripts, not filings.
- **How the backlog splits** between landers, services, and Lanteris civil work. I estimated it.
- **Lanteris tax losses.** The filings do not say whether $269M of past losses came with the deal. I count 30%.
- **The Moon market in 2036** is my own arithmetic on forecasts by Deloitte and PwC, which differ widely.

_(Sources are in the Sources, Inputs and Frontier tabs of model.xlsx, in data/research.md and in data/spot_check.md. This is research, not personal financial advice.)_
