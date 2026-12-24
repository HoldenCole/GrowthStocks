# Standard Nuclear (STDN): the fuel works, but the price needs almost the whole bull case

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that it fuels half of all small reactors. Confidence: medium that the stock is overpriced, low on the exact value, because it depends on how many reactors two start-ups build, and neither has yet delivered one to a paying customer. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. Changing one big input at a time moves the weighted value between about $1.10 and $4.20. The bull case alone is worth {{V('val','Bull'):px}}, close to today's price. So the price makes sense only if you are about {{(price-V('val','Base'))/(V('val','Bull')-V('val','Base')):p}} sure of the bull case, with the base case as the only other outcome.

**My base case is worth less than the cash.** Cash is {{HQ('Cash, restricted cash and marketable securities','2026-09-30')/shares:px}} a share and there is no debt. In the base case the company spends about {{(HQ('Cash, restricted cash and marketable securities','2026-09-30')-R('cash','Base','FY32')):m}} of it by 2032 before it breaks even. The plain average of the three five-year returns is about {{V('irr5avg','W'):p}} a year, worse than the weighted figure in the table, which leans on the bull case.

{{BUYZONE}}

## The case in five points

1. **The product works.** On 16 December 2026 Radiant's Kaleidos reactor started up on Standard Nuclear's fuel. Full power is not yet tested.
2. **The order book is smaller than the headline.** Of $577.2M of "contract backlog", $119.6M is firm. That is about two tonnes of fuel. The other $443.5M is options the customer may ignore, and $14.1M is not binding.
3. **The price per tonne should fall.** Firm orders are near $57M a tonne. The options at its second customer are already about $41M. X-energy, a rival that makes its own fuel, plans on $14M to $29M.
4. **New capacity is cheap, for everyone.** The first tonne a year at the new Tennessee plant costs about $11.9M. One tonne of fuel sells for several times that. That is a gift in the first years and an invitation to rivals after them.
5. **A wall of shares arrives on 12 January 2027.** About 148M shares can be sold from that day. Only 10M were sold in the IPO. Early holders paid $1.44 on average.

![Value per share by scenario against today's price](charts/value.png){4.4}

## Where I differ from the market, and why the market may be right

**The market's view.** Nine analysts have an average target of $15.88. They see the only independent US maker of TRISO, a uranium fuel sealed in tiny coated particles, a year or more ahead of rivals and selling to anyone. Five of the banks that cover it also sold the IPO.

**My view on revenue.** For 2027 I have {{R('rev','Base','FY27'):m}} against consensus of $57.6M. The gap is a quarter or two of plant delay. For 2028 I have {{R('rev','Base','FY28'):m}} against $350.1M, and {{R('rev','Bull','FY28'):m}} even in the bull case. This is the real disagreement.

**What $350M in 2028 needs.** At $41M to $57M a tonne it is six to eight and a half tonnes in one year. Radiant and Antares would have to fuel about 45 reactors that year. Radiant's whole order book, including a 20-unit preorder, is 40. The plants the company fully owns start at 2.5 tonnes a year and can reach 5.5. The company itself expects $41.4M of revenue from signed work in the twelve months to September 2027.

**My view on profit.** I have a loss of {{abs(R('eps','Base','FY28')):px}} a share in 2028 against a consensus profit of $0.75. Stock pay already granted costs about $39M a year until 2029.

**Why the market may be right.**

- Analysts may know of orders I cannot see. The company says it is in talks on another $844.7M of work. That list is not binding.
- Firm backlog rose from $8.2M to $119.6M in six months. If a third and fourth customer sign at $50M a tonne in 2027, my price path is too low.
- If the price for new orders never fell, the base case would be worth about $3.10 and the weighted value about $4.20. That is the strongest single argument against me. It is still far below today's price.
- One broker, Needham, has $1.08B of sales in 2030. I could read only a search extract. At $41M to $57M a tonne that is 19 to 26 tonnes in a year.

**What the price assumes.** At a 25% operating margin, revenue must grow about {{REV(2)['g']:p}} a year for ten years to reach {{REV(2)['rev']:m}}. Growth from {{ttm:m}} means little, so think in tonnes. At my base price of about ${{R('p_mk','Base','FY36'):n}}M a tonne that is close to {{REV(2)['rev']/R('p_mk','Base','FY36'):n}} tonnes a year. The company's own goal is up to 40. Its forecast for all TRISO reactors, including those of makers that fuel themselves, is 116 tonnes in 2035. No plant I found, anywhere, makes even three tonnes a year now.

## If the future arrives: the company that fuels every small reactor

Suppose small reactors on army bases, at data centres and in remote towns become normal. Most use TRISO, most of their makers buy fuel from outside, and Standard Nuclear makes half of it: 58 tonnes a year at $28M a tonne. That is {{FR('rev'):m}} of revenue at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the kind of company you are looking for, at the wrong price.** Fuel for small reactors is a real gate on that future, and this team has passed through it once. But today's price needs about a {{FR('odds'):p}} chance of the full dream. I would give it about {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it is {{FR('v10'):px}}, and at 20% it is {{FR('v20'):px}}. My odds are low for two reasons. Several reactor makers must succeed at once, and the largest ones (X-energy, Kairos, Valar, BWXT) plan to make their own fuel. Bought near {{ZV('start'):r}}, the same dream would pay about {{(FR('px')/ZV('start')):n}} times your money.

**What would raise my odds in two to three years:** ten or more paid reactors running on its fuel, three or more firm customers, Antares using most of its options, and a fuel price that holds above $40M a tonne after X-energy opens its plant in 2028.

## The business

**What it sells.** Customers supply the uranium and keep owning it. Standard Nuclear charges for turning it into fuel. So all revenue is for the work, and it carries no uranium stock. It also earns fees for developing fuel with reactor makers and for government research.

Fuel sales began in the June 2026 quarter at {{HQ('Revenue: Fuel fabrication','2026-06-30'):m}} and reached {{HQ('Revenue: Fuel fabrication','2026-09-30'):m}} in the next. Services brought in {{HQ('Revenue: Development and services','2026-09-30'):m}} that quarter. The operating loss was {{abs(HQ('Operating income','2026-09-30')):m}}, and two-thirds of that was stock pay.

**The history is very short.** The company was formed in July 2024. It bought the idle fuel assets of Ultra Safe Nuclear out of bankruptcy that December for $32.9M. The prospectus gives no accounts for the old firm, so there is no earlier record to test. What sank it is worth remembering: a reactor maker's funding stopped.

### Tonnes: where fuel can be made

| Plant | Rated tonnes a year | Status |
|---|---|---|
| SN-0, Tennessee | 0.5 | Running at just above a quarter of capacity |
| SN-TN, Tennessee | 1.0, room for 2.5 | Built. Target approval 28 February 2027 |
| SN-ID, Idaho | 1.0, room for 2.5 | Built, equipment going in. Same target |
| Richland, Washington (two-thirds owned with Framatome) | 1.0, room for 2.0 | Limited to under 10% enriched fuel, so it cannot serve Radiant or Antares. Its sales will not appear in reported revenue |
| SN-TN20, Tennessee | Up to 20 | Land only. No date |

Approval has slipped twice, from the third quarter of 2026 to February 2027. My base case has the new plants working from mid 2027. It makes {{R('mt','Base','FY27'):n1}} tonnes in 2027, {{R('mt','Base','FY31'):n1}} in 2031 and {{R('mt','Base','FY36'):n1}} in 2036. The bull case makes {{R('mt','Bull','FY36'):n}} tonnes in 2036. **Plant is not the limit in any case after 2027. Orders are.**

### Price: how it falls as rivals arrive

![Price for new orders, and tonnes made](charts/price.png){4.5}

| Price point, $M a tonne | |
|---|---|
| Company's order book assumption, 2026 to 2030 | 50 to 80 |
| Radiant's first core, 2026 (my sum) | about 62 |
| Antares firm tonne, August 2026 (my sum) | about 57 |
| Antares options, seven tonnes, price fixed to 2030 (my sum) | about 41 |
| X-energy's plan, average over 60 years (my sum) | 14 to 29 |
| US government lab, first plants | 5 to 30 |

**My rule.** A new rival plant pays its way at about ${{R('p_fl','Base','FY26'):n}}M a tonne: about $10.5M to run it and the rest to repay the plant. That is the floor, and it rises with inflation. Above it sits a scarcity premium, which shrinks as open capacity grows. BWXT makes about 0.2 tonnes a year now and is nearly quadrupling that. X-energy opens a 6.25-tonne plant in 2028, mainly for itself.

| Price for new orders, $M a tonne | 2026 | 2028 | 2031 | 2036 |
|---|---|---|---|---|
| Bear | {{R('p_mk','Bear','FY26'):n}} | {{R('p_mk','Bear','FY28'):n}} | {{R('p_mk','Bear','FY31'):n}} | {{R('p_mk','Bear','FY36'):n}} |
| Base | {{R('p_mk','Base','FY26'):n}} | {{R('p_mk','Base','FY28'):n}} | {{R('p_mk','Base','FY31'):n}} | {{R('p_mk','Base','FY36'):n}} |
| Bull | {{R('p_mk','Bull','FY26'):n}} | {{R('p_mk','Bull','FY28'):n}} | {{R('p_mk','Bull','FY31'):n}} | {{R('p_mk','Bull','FY36'):n}} |
| Own cash cost, base | {{R('cpt','Base','FY26'):n}} | {{R('cpt','Base','FY28'):n}} | {{R('cpt','Base','FY31'):n}} | {{R('cpt','Base','FY36'):n}} |

This is why base revenue stalls in 2029. Tonnes grow {{R('mt','Base','FY29')/R('mt','Base','FY28')-1:p}}, but the firm orders at $55M to $57M run out and later tonnes sell for about ${{R('p_mk','Base','FY29'):n}}M.

**Cheap capacity cuts both ways.** At my 2030 price, a full copy of the Tennessee plant would earn back its cost in about half a year. Even a plant as costly as X-energy's would take about two. Rivals still need a licence, enriched uranium and a fuel that a reactor maker has tested. That buys Standard Nuclear a few years. It does not hold the price up for ten.

### Reactors: who builds them, and my odds

![Reactors fuelled by the end of 2030](charts/reactors.png){4.6}

| | Radiant | Antares |
|---|---|---|
| Orders | 19 for the US Army and Air Force, one for the Navy, and a 20-unit Equinix preorder | Army base in North Carolina from 2028, Air Force, a $161M Space Force award |
| Contract here | Firm, "multiple tonnes" with options, through 2031 | One tonne firm by end of 2030, seven optional |
| Other supplier | None found | BWXT, one tonne, signed two months later |
| Fuel per reactor (my estimate) | about 110 kg | about 200 kg, weak source |
| My odds of one paid reactor by end of 2029 | 60% | 50% |
| My odds of the full government plan by 2031 | 20% | 20% |

Past forecasts for small reactors missed by five years or more, and several projects died.

**Options that lapse.** Antares must give notice on its seven optional tonnes by 31 December 2027. Seven tonnes would fuel about 35 reactors. I expect it to use 0.6 tonnes above its firm order by 2030 in the base case, 4.3 in the bull and none in the bear. Weighted by my odds, about 28% of the $443.5M turns into sales. The rest lapses.

**First cores against refuelling.** Kaleidos runs about five years on one core and Antares' R1 six or more. So first cores are {{R('fcs','Base','FY31'):p}} of base tonnes in 2031 and still {{R('fcs','Base','FY36'):p}} in 2036. Until the 2030s, sales depend on new reactors, not on repeat orders. If reactor building pauses, revenue stops.

### Cost and scrap

Only 63.3% of what enters the process comes out as good fuel, and that figure did not move between March and September. Rejects are recycled, so the uranium is not lost, but the work is. At 63%, each good tonne takes about 1.6 passes. In my base case the repeat work costs {{R('scr','Base','FY31'):m}} in 2031. Taking yield to 80% from 2028 barely moves my values: crews and buildings are most of the cost, and I do not cut the number of plants to match. **Filling the plants matters far more.** Base cash cost falls from ${{R('cpt','Base','FY27'):n}}M a tonne in 2027 to ${{R('cpt','Base','FY36'):n}}M in 2036. X-energy's own plan implies $10M to $11.5M.

**Management and control.** Kurt Terrani, the chief executive, came from Oak Ridge and Ultra Safe Nuclear. Thomas Hendrix, founder and executive chair, holds 61.5% of votes. The chief executive's spouse owns a contractor that was paid $0.72M in nine months and has since won a $3.7M contract. The company reports two serious weaknesses in its financial controls. Hendrix's firm bought 1.3M shares in the IPO at $15, and I found no open-market sales by insiders.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){4.2}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Tonnes made | n/a | about 0.2 | {{R('mt','Base','FY27'):n1}} | {{R('mt','Base','FY28'):n1}} | {{R('mt','Base','FY31'):n1}} | {{R('mt','Base','FY36'):n1}} |
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating profit | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

- **Quarterly margins say little yet.** Gross margin was 67% in the June quarter and 30% in the September quarter. In June $2.0M of cost moved to the research line. In September a $0.5M depreciation fix helped.
- **Overheads are built for a bigger company.** Administration ran at about $6M of cash a quarter, equal to all of its sales.
- **No funding problem.** Cash was {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}}. It does not fall below about {{min(R('cash','Base','FY32'),R('cash','Base','FY34'),R('cash','Base','FY35')):m}} in the base case, without a share sale. A 20-tonne plant would need much more, and I assume it is built in steps.
- **Dilution comes from staff awards.** There are 157.8M shares and about 25M more in options and awards. My share count reaches {{R('sh','Base','FY31'):n}}M in 2031.

## Valuation and scenarios

In the base and bull cases I weight a ten-year cash flow model (with ten more years of fading growth) equally with a year-five exit value. In the bear case I replace the cash flow model with a wind-up value, because an owner would stop, not burn cash for ten years. Stock pay counts as a real cost. The discount rate is {{K('wacc'):p1}}, about seven points over the 10-year Treasury, because first sales came this year and depend on customers who are themselves unproven.

| | What happens | Tonnes 2031 | Revenue 2031 | EBITDA before stock pay 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | A handful of Army reactors are built, milestones slip, later units are cancelled. All options lapse. X-energy and BWXT sell spare fuel. Idaho closes in 2028 | {{R('mt','Bear','FY31'):n1}} | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Both customers sell reactors, a year or more behind plan. Firm orders ship and part of the options are used | {{R('mt','Base','FY31'):n1}} | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Everyone delivers on their own timetable. Plants open in March 2027. Radiant fuels 24 reactors in 2030 and 50 a year by 2035. Other makers add 1.3 GW by 2036 | {{R('mt','Bull','FY31'):n1}} | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: nearly all firm orders sit with two start-ups paid on Army milestones, and the last owner of these assets went bankrupt when reactor money dried up. Bull at {{V('prob','Bull'):p}}: customers must run on time, options must be used and the price must stay above $30M a tonne while rivals build. If you think I am too gloomy, try 20% bear and 40% bull. The weighted value becomes {{.2*V('val','Bear')+.4*V('val','Base')+.4*V('val','Bull'):px}}.

**The two methods.** In the base case the cash flow model gives {{V('dcf','Base'):px}} and the exit value {{V('pvexit','Base'):px}}, because I assume a buyer in 2031 still pays {{K('exit_s5','Base'):n}} times sales for a business that barely earns money. That is generous. In the bull case they give {{V('dcf','Bull'):px}} and {{V('pvexit','Bull'):px}}. I use {{K('exit_s5','Bull'):n}} times sales there, about {{K('exit_s5','Bull')*R('rev','Bull','FY31')/R('ebitda_adj','Bull','FY31'):n}} times EBITDA before stock pay. The bull gross margin reaches {{R('gp','Bull','FY36')/R('rev','Bull','FY36'):p}} in 2036, at the very top of the 30% to 60% X-energy plans for fuel, so the bull case is kind on cost. Its operating margin is {{R('ebit','Bull','FY36')/R('rev','Bull','FY36'):p}} that year. I bring that down to {{K('tm','Bull'):p}} after that, as the price slides toward the floor.

**A simple check.** Cash, the new plants at cost and what the old assets fetched in bankruptcy add up to about {{(HQ('Cash, restricted cash and marketable securities','2026-09-30')+HQ('Property, plant and equipment','2026-09-30')+33)/shares:px}} a share. My start-buying range sits above that, so it already pays for growth.

**What moves the answer.** One change at a time, in every case. Values were run on 24 December 2026.

| Change | Base value | Weighted value |
|---|---|---|
| Price for new orders never falls | $3.12 | $4.22 |
| Price falls to the rival floor at once | $0.48 | $1.13 |
| A third more reactors, all makers, every year | $1.78 | $3.09 |
| A third fewer reactors | $0.54 | $1.34 |
| Fixed plant cost 25% lower | $1.39 | $2.47 |
| Discount rate 10% | $1.48 | $2.80 |
| Exit multiples half as high again | $1.45 | $2.78 |
| Price never falls **and** a third more reactors | $4.22 | $5.55 |

Even the last line, which grants both of the things that matter most, stays below today's price.

**Peers.** The stock trades at {{C('EV / sales'):n}} times trailing sales against {{C('EV / sales','peer'):x}} for the middle peer. BWXT, its main rival in this fuel, trades at 4.0 times sales, earns money and has naval reactor work behind it. X-energy trades at 16.8 times.

## Catalysts and entry

- **12 January 2027:** about 148M shares unlock on one day. Normal trading is 0.5M a day. If holders sell one share in ten, that is about 30 days of all trading. The founder and the largest holders face volume limits, and all still sit on large gains.
- **28 February 2027:** target approval for both new plants. I expect a slip.
- **31 December 2027:** Antares' options lapse. This decides between base and bull.
- **First half of 2028:** X-energy's plant opens. Watch whether it sells to others.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its September high and about {{abs(T['price']/T['sma50']-1):p}} below its 50-day average. It has traded for five months, so there is no floor to lean on. It takes a {{-ZV('gap',0):p}} drop to reach the top of my start-buying range.

## Main risks

- **Two customers.** Radiant and Antares are nearly all of the firm orders, by my reading. Customers can delay, cut or end orders. The exit fees are not disclosed.
- **Fuel price.** A quarter off the whole price path takes the weighted value to about $1.50.
- **Uranium.** The government expects 21.2 tonnes of this grade for all developers by end 2028.
- **Overhang and control.** One person controls the votes, and most of the stock is about to be free to trade.
- **If you stay out:** a third large customer, a takeover, or an early win on Army deliveries could move a stock with this few freely traded shares a long way in a day.

**It is three years on and the stock is down 85%. What happened?** The Army took its first Radiant units late and cancelled the later ones. Antares let its options lapse and gave its next order to BWXT. X-energy sold spare fuel at half the 2026 price. Revenue peaked at {{R('rev','Bear','FY27'):m}} in 2027 and fell to {{R('rev','Bear','FY29'):m}} in 2029. The Idaho plant closed. The company still had {{R('cash','Bear','FY29'):m}} of cash and no reason for anyone to pay for growth.

**What would make me change my mind (up).** Antares takes four or more optional tonnes, and a third customer signs a firm order above $40M a tonne. Or Radiant delivers ten or more paid reactors in a year. Or a price in my start-buying range with firm backlog intact.

**What I would sell on, if I owned it.** No new firm order by December 2027. New plants not approved by September 2027. Any fuel fault in Kaleidos. A new order below $30M a tonne before 2029.

## What I could not verify

- **Contract prices and tonnes.** No fuel maker publishes them. The $62M, $57M and $41M figures are my sums. The Radiant split (about 1.05 firm tonnes at $55M) is inferred from what is left in the backlog.
- **Uranium per reactor.** The 110 kg for Kaleidos comes from sales divided by price. The 200 kg for Antares comes from a search extract of a government document that would not load. Half as much again per core would lift the weighted value to about $3.05.
- **Costs.** No fixed cost per plant, capex plan or margin target is published. Mine are fitted to two quarters and to X-energy's plan. X-energy's plant cost ($300M) is from a search extract.
- **Not found:** a cost or date for BWXT's expansion, whether the Framatome venture met its 1 December 2026 deadline, accounts of Ultra Safe Nuclear, and balance sheets for the first three quarters of 2025.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
