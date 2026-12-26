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

**How exact is this?** Not very. Changing one big input at a time moves the weighted value between about $1.10 and $4.90. The bull case alone is worth {{V('val','Bull'):px}}, close to today's price. So the price makes sense only if you are about {{(price-V('val','Base'))/(V('val','Bull')-V('val','Base')):p}} sure of the bull case, with the base case as the only other outcome. That sum leaves out the much larger Frontier case below, which I put at {{FR('me'):p}}.

**What changed on 26 December 2026.** The project now takes year-five sale prices from what past companies with the same growth and margins sold for, moved part of the way toward what nuclear companies fetch today. My base price fell from 5 times sales to {{K('exit_s5','Base'):n1}}, and my bull price rose from 8 to {{K('exit_s5','Bull'):n1}}. The weighted value went from $2.41 to {{V('val','W'):px}}. The start range was $2.74 to $3.66 and is now {{ZN('start')}}. The verdict did not change, and it would be the same on my old multiples.

**My base case is worth a little less than the cash.** Cash is {{HQ('Cash, restricted cash and marketable securities','2026-09-30')/shares:px}} a share and there is no debt. In the base case the company spends about {{(HQ('Cash, restricted cash and marketable securities','2026-09-30')+R('raise_s','Base','FY28')-R('cash','Base','FY32')):m}} by 2032 before it breaks even. The plain average of the three five-year returns is about {{V('irr5avg','W'):p}} a year, worse than the weighted figure in the table, which leans on the bull case. {{HALF}} My base case also ends below half of today's price.

{{BUYZONE}}

## The case in five points

1. **The product works.** On 16 December 2026 Radiant's Kaleidos reactor started up on Standard Nuclear's fuel. Full power is not yet tested.
2. **The order book is smaller than the headline.** Of $577.2M of "contract backlog", $119.6M is firm. That is about two tonnes of fuel. The other $443.5M is options the customer may ignore, and $14.1M is not binding.
3. **The price per tonne should fall.** Firm orders are near $57M a tonne. The options at its second customer are already about $41M. X-energy, a rival that makes its own fuel, plans on $14M to $29M.
4. **New capacity is cheap, for everyone.** The first tonne a year at the new Tennessee plant costs about $11.9M. One tonne of fuel sells for several times that. That is a gift in the first years and an invitation to rivals after them.
5. **A wall of shares arrives on 12 January 2027.** About 148M shares can be sold from that day. Only 10M were sold in the IPO. Early holders paid $1.44 on average.

![Value per share by scenario against today's price](charts/value.png){3.7}

## Where I differ from the market, and why the market may be right

**The market's view.** Nine analysts have an average target of $15.88. They see the only independent US maker of TRISO, a uranium fuel sealed in tiny coated particles, a year or more ahead of rivals and selling to anyone. Five of the banks that cover it also sold the IPO.

**My view on revenue.** For 2027 I have {{R('rev','Base','FY27'):m}} against consensus of $57.6M. The gap is a quarter or two of plant delay. For 2028 I have {{R('rev','Base','FY28'):m}} against $350.1M, and {{R('rev','Bull','FY28'):m}} even in the bull case. This is the real disagreement.

**What $350M in 2028 needs.** Consensus for 2027 and 2028 adds to $408M. Every firm order and every option the company holds adds to $563M. So 72% of all of it would have to ship by the end of 2028, or new buyers would have to appear. Yet Radiant's contract runs to 2031, Antares may wait until the end of 2030 for even its firm tonne, and the first Army reactor is due in September 2028. In tonnes, $350M is six to eight and a half in one year, or about 45 reactors.

**The price does not believe consensus either.** At {{price:px2}} the stock is {{price/.75:n1}} times consensus 2028 profit. If $0.75 a share were certain, 20 to 25 times that, discounted two years at 12%, would be about $12 to $15 today. So the price gives consensus roughly 50% to 65% odds. I give it about 5%, and my Frontier odds already stand for that. Each extra ten points would add about $1.0 to $1.3 to my weighted value.

**My view on profit.** I have a loss of {{abs(R('eps','Base','FY28')):px}} a share in 2028 against a consensus profit of $0.75. Stock pay already granted costs about $39M a year until 2029.

**Why the market may be right.**

- Analysts may know of orders I cannot see. The company says it is in talks on another $844.7M of work.
- Firm backlog rose from $8.2M to $119.6M in six months. If a third and fourth customer sign at $50M a tonne in 2027, my price path is too low.
- If the price for new orders never fell, the base case would be worth about $3.70 and the weighted value about $4.85. That is the strongest single argument against me. It is still well below today's price.
- One broker, Needham, has $1.08B of sales in 2030. I could read only a search extract. At $41M to $57M a tonne that is 19 to 26 tonnes in a year.

**What the price assumes.** There are two routes to it. In tonnes, both are far from today: no plant I found, anywhere, makes even three tonnes a year now.

| Route to {{price:px2}} | Tonnes a year in 2036 | Price a tonne | Operating margin | Revenue in 2036 |
|---|---|---|---|---|
| High price, high margin (my bull case, worth {{V('val','Bull'):px}}) | {{R('mt','Bull','FY36'):n}} | ${{R('p_mk','Bull','FY36'):n}}M | {{R('ebit','Bull','FY36')/R('rev','Bull','FY36'):p}} | {{R('rev','Bull','FY36'):m}} |
| My base price and an ordinary margin | about {{REV(2)['rev']/R('p_mk','Base','FY36'):n}} | ${{R('p_mk','Base','FY36'):n}}M | 25% | {{REV(2)['rev']:m}} |

The company's goal is up to 40 tonnes a year. Its forecast for all TRISO reactors is 116 tonnes in 2035.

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

**What would raise my odds:** ten or more paid reactors running on its fuel, three or more firm customers, Antares using most of its options, and a fuel price that holds above $40M a tonne after X-energy opens its plant in 2028.

## The business

**What it sells.** Customers supply the uranium and keep owning it. Standard Nuclear charges for turning it into fuel. So all revenue is for the work, and it carries no uranium stock. Fuel sales began in the June 2026 quarter at {{HQ('Revenue: Fuel fabrication','2026-06-30'):m}} and reached {{HQ('Revenue: Fuel fabrication','2026-09-30'):m}} in the next. Services brought in {{HQ('Revenue: Development and services','2026-09-30'):m}} that quarter. The operating loss was {{abs(HQ('Operating income','2026-09-30')):m}}, and two-thirds of that was stock pay.

**The history is very short.** The company was formed in July 2024. It bought the idle fuel assets of Ultra Safe Nuclear out of bankruptcy that December for $32.9M. What sank it is worth remembering: a reactor maker's funding stopped.

### Tonnes: where fuel can be made

| Plant | Rated tonnes a year | Status |
|---|---|---|
| SN-0, Tennessee | 0.5 | Running at just above a quarter of capacity |
| SN-TN, Tennessee | 1.0, room for 2.5 | Built. Target approval 28 February 2027 |
| SN-ID, Idaho | 1.0, room for 2.5 | Built, equipment going in. Same target |
| Richland, Washington (two-thirds owned with Framatome) | 1.0, room for 2.0 | Under 10% enrichment only, so it cannot serve Radiant or Antares. Not in reported revenue |
| SN-TN20, Tennessee | Up to 20 | Land only. No date |

Approval has slipped twice, from the third quarter of 2026 to February 2027. My base case has the new plants working from mid 2027. It makes {{R('mt','Base','FY27'):n1}} tonnes in 2027, {{R('mt','Base','FY31'):n1}} in 2031 and {{R('mt','Base','FY36'):n1}} in 2036. The bull case makes {{R('mt','Bull','FY36'):n}} tonnes in 2036. **Plant is not the limit in any case after 2027. Orders are.**

### Price: how it falls as rivals arrive

![Price for new orders, and tonnes made](charts/price.png){4.1}

**What I know, in $M a tonne.** The company's order book assumes 50 to 80 for 2026 to 2030. By my sums Radiant's first core was about 62, the Antares firm tonne about 57 and its optional tonnes about 41. X-energy's plan averages 14 to 29 over 60 years.

**My rule.** A new rival plant pays its way at about ${{R('p_fl','Base','FY26'):n}}M a tonne: about $10.5M to run it and the rest to repay the plant. That is the floor, and it rises with inflation. Above it sits a scarcity premium, which shrinks as open capacity grows. BWXT makes about 0.2 tonnes a year now and is nearly quadrupling that. X-energy opens a 6.25-tonne plant in 2028, mainly for itself.

The rule is a little harsh early: my 2028 base price is below the $41M that Antares signed for. It is a little kind late: in 2036 there is more open capacity than demand, yet my price still sits above the floor. This is why base revenue stalls in 2029. Tonnes grow {{R('mt','Base','FY29')/R('mt','Base','FY28')-1:p}}, but the firm orders at $55M to $57M run out and later tonnes sell for about ${{R('p_mk','Base','FY29'):n}}M.

| Price for new orders, $M a tonne | 2026 | 2028 | 2031 | 2036 |
|---|---|---|---|---|
| Bear | {{R('p_mk','Bear','FY26'):n}} | {{R('p_mk','Bear','FY28'):n}} | {{R('p_mk','Bear','FY31'):n}} | {{R('p_mk','Bear','FY36'):n}} |
| Base | {{R('p_mk','Base','FY26'):n}} | {{R('p_mk','Base','FY28'):n}} | {{R('p_mk','Base','FY31'):n}} | {{R('p_mk','Base','FY36'):n}} |
| Bull | {{R('p_mk','Bull','FY26'):n}} | {{R('p_mk','Bull','FY28'):n}} | {{R('p_mk','Bull','FY31'):n}} | {{R('p_mk','Bull','FY36'):n}} |
| Base, in today's money | {{R('p_mk','Base','FY26')/R('ix','Base','FY26'):n}} | {{R('p_mk','Base','FY28')/R('ix','Base','FY28'):n}} | {{R('p_mk','Base','FY31')/R('ix','Base','FY31'):n}} | {{R('p_mk','Base','FY36')/R('ix','Base','FY36'):n}} |
| Own cash cost, base | {{R('cpt','Base','FY26'):n}} | {{R('cpt','Base','FY28'):n}} | {{R('cpt','Base','FY31'):n}} | {{R('cpt','Base','FY36'):n}} |

**Cheap capacity cuts both ways.** At my 2030 price, a copy of the Tennessee plant would earn back its cost in about half a year. Rivals still need a licence, enriched uranium and a tested fuel. That buys Standard Nuclear a few years, not ten.

### Reactors: who builds them, and my odds

![Reactors fuelled by the end of 2030](charts/reactors.png){3.7}

| | Radiant | Antares |
|---|---|---|
| Orders | 19 for the US Army and Air Force, one Navy, 20-unit Equinix preorder | Army from 2028, Air Force, a $161M Space Force award |
| Contract here | Firm, "multiple tonnes" with options, through 2031 | One tonne firm by end of 2030, seven optional. Deliveries can run to 2035 |
| Price of later tonnes | Not disclosed | Fixed through 2030 (about $41M), then a target price with a floor and a ceiling |
| Whose fuel it runs on | Kaleidos runs on Standard Nuclear's | BWXT's, in Mark-0 and next in Mark-1 |
| Other supplier | None found | BWXT, one tonne, October 2026 |
| Fuel per reactor (my estimate) | about 110 kg | about 200 kg, weak source |
| Odds: one paid unit by 2029 | 60% | 50% |
| Odds: full plan by 2031 | 20% | 20% |

**The second customer has yet to run a reactor on this company's fuel.** Antares says [BWXT's fuel](https://www.world-nuclear-news.org/articles/antares-bwxt-in-triso-procurement-deal) will also power Mark-1, its first reactor meant to make electricity, in 2027. Past forecasts for small reactors missed by five years or more.

**Options that lapse.** Antares must give notice on its seven optional tonnes by 31 December 2027, in steps of one tonne. Seven tonnes would fuel about 35 reactors, and it must decide before its first Army unit runs. Weighted by my odds, about 29% of the $443.5M turns into sales. The rest lapses. The floor on Antares' price after 2030 is signed evidence against a free fall, but only for tonnes it orders by 2027.

| Share of options used | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Radiant, $156.5M (split is my guess) | 0% | 68% | 100% | 50% |
| Antares, $287.0M (seven tonnes) | none | 1 tonne | 4 tonnes | 18% |
| Both | 0% | 33% | 72% | 29% | 

**First cores against refuelling.** Kaleidos runs about five years on one core and Antares' R1 six or more. So first cores are {{R('fcs','Base','FY31'):p}} of base tonnes in 2031 and still {{R('fcs','Base','FY36'):p}} in 2036. Until the 2030s, sales depend on new reactors, not on repeat orders. If reactor building pauses, revenue stops.

### Cost and scrap

Only 63.3% of what enters the process comes out as good fuel, and that figure did not move between March and September. Taking yield to 80% barely moves my values, because crews and buildings are most of the cost. **Filling the plants matters far more.** Base cash cost falls from ${{R('cpt','Base','FY27'):n}}M a tonne in 2027 to ${{R('cpt','Base','FY36'):n}}M in 2036.

**Management and control.** Kurt Terrani, the chief executive, came from Oak Ridge and Ultra Safe Nuclear. Thomas Hendrix, founder and executive chair, holds 61.5% of votes. The chief executive's spouse owns a contractor that was paid $0.72M in nine months and has since won a $3.7M contract. The company reports two serious weaknesses in its financial controls. Hendrix's firm bought 1.3M shares in the IPO at $15, and I found no open-market sales by insiders.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){3.2}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Tonnes made | n/a | about 0.2 | {{R('mt','Base','FY27'):n1}} | {{R('mt','Base','FY28'):n1}} | {{R('mt','Base','FY31'):n1}} | {{R('mt','Base','FY36'):n1}} |
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating profit | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

- **No funding problem.** Cash was {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}}. It does not fall below about {{min(R('cash','Base','FY32'),R('cash','Base','FY34'),R('cash','Base','FY35')):m}} in the base case. A 20-tonne plant would need much more, and I assume it is built in steps.
- **Dilution comes from staff awards.** There are 157.8M shares and about 25M more in options and awards. I count all of them. So the $112.0M still to be booked for them is taken out of future stock pay, in the value and in later share issues. Awards not yet made are charged in full. I also add a {{R('raise_s','Base','FY28'):m}} share sale in 2028. The cash is not needed. It brings the count to 1.3 times today's shares, the usual growth of past companies: {{R('sh','Base','FY31'):n}}M in 2031.

## Valuation and scenarios

In the base and bull cases I weight a ten-year cash flow model (with ten more years of fading growth) equally with a year-five exit value. In the bear case a wind-up value replaces the cash flow model. Stock pay counts as a real cost. The discount rate is {{K('wacc'):p1}}, about seven points over the 10-year Treasury, because customers are themselves unproven.

| | What happens | Tonnes 2031 | Revenue 2031 | EBITDA before stock pay 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | A handful of Army reactors are built, milestones slip, later units are cancelled. All options lapse. Rivals sell spare fuel. Idaho closes in 2028 | {{R('mt','Bear','FY31'):n1}} | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Both customers sell reactors, a year or more behind plan. Firm orders ship and part of the options are used | {{R('mt','Base','FY31'):n1}} | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Everyone delivers on their own timetable. Plants open in March 2027. Radiant fuels 24 reactors in 2030 and 50 a year by 2035. Other makers add 1.3 GW by 2036 | {{R('mt','Bull','FY31'):n1}} | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: nearly all firm orders sit with two start-ups paid on Army milestones, and the last owner of these assets went bankrupt when reactor money dried up. Bull at {{V('prob','Bull'):p}}: customers must run on time, options must be used and the price must stay above $30M a tonne while rivals build. If you think I am too gloomy, try 20% bear and 40% bull. The weighted value becomes {{.2*V('val','Bear')+.4*V('val','Base')+.4*V('val','Bull'):px}}.

**The two methods.** In the base case the cash flow model gives {{V('dcf','Base'):px}} and the exit value {{V('pvexit','Base'):px}}, with a buyer in 2031 paying {{K('exit_s5','Base'):n1}} times sales. In the bull case they give {{V('dcf','Bull'):px}} and {{V('pvexit','Bull'):px}}, at {{K('exit_s5','Bull'):n1}} times sales, about {{K('exit_s5','Bull')*R('rev','Bull','FY31')/R('ebitda_adj','Bull','FY31'):n}} times EBITDA before stock pay.

**Where the multiples come from.** A formula fitted on 1,864 past prices gives 2.9 and 7.3 times for my growth and margins in 2031 and 2032. Six nuclear companies sell at 1.6 times what it gives for them, from 0.45 times at Centrus to 3.9 at Cameco. In the past about a third of such a gap lasted, so I add 17%. This is rough: half of past companies like my base case sold between 2.0 and 5.5 times sales.

Others will find my 2028 sales too low. By the end of 2028 my base case has shipped about 80% of the firm orders, with about half of the contract time gone. With Radiant a year faster the base case is worth $1.45 and the weighted value $2.49. The bull gross margin reaches {{R('gp','Bull','FY36')/R('rev','Bull','FY36'):p}} in 2036, near the top of the 30% to 60% X-energy plans for fuel. Its operating margin is {{R('ebit','Bull','FY36')/R('rev','Bull','FY36'):p}} that year. I bring that down to {{K('tm','Bull'):p}} in even steps over the ten years after, as the price slides toward the floor. The base margin climbs to {{K('tm','Base'):p}} in the same way.

**What moves the answer.** One change at a time, in every case. Values were run on 26 December 2026.

| Change | Base value | Weighted value |
|---|---|---|
| Price for new orders never falls | $3.68 | $4.86 |
| Price falls to the rival floor at once | $0.37 | $1.10 |
| A third more reactors, all makers, every year | $1.86 | $3.31 |
| A third fewer reactors | $0.40 | $1.26 |
| Fixed plant cost 25% lower | $1.44 | $2.60 |
| Discount rate 10% | $1.45 | $2.88 |
| Exit multiples half as high again | $1.35 | $2.83 |
| Price never falls **and** a third more reactors | $5.09 | $6.56 |

**A simple check.** Cash, the plants at cost and what the old assets fetched in bankruptcy add up to about {{(HQ('Cash, restricted cash and marketable securities','2026-09-30')+HQ('Property, plant and equipment','2026-09-30')+33)/shares:px}} a share. My start-buying range sits above that, so it already pays for growth.

**Peers.** The stock trades at {{C('EV / sales'):n}} times trailing sales against {{C('EV / sales','peer'):x}} for the middle peer. BWXT, its main rival in this fuel, trades at 3.8 times sales and 25 times EBITDA after stock pay, with organic growth of 7% to 9% and naval reactor work behind it.

## Catalysts and entry

- **12 January 2027:** about 148M shares unlock on one day.
- **28 February 2027:** target approval for both new plants. I expect a slip.
- **31 December 2027:** Antares' options lapse. This decides between base and bull.
- **First half of 2028:** X-energy's plant opens. Watch whether it sells to others.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its September high and about {{abs(T['price']/T['sma50']-1):p}} below its 50-day average. The top of my start-buying range is {{-ZV('gap',0):p}} lower.

## Main risks

- **Two customers.** Radiant and Antares are nearly all of the firm orders, by my reading. They can delay, cut or end them. Exit fees are not disclosed.
- **Fuel price.** A quarter off the whole price path takes the weighted value to about $1.40.
- **Overhang and control.** One person controls the votes, and most shares will soon be free to trade.
- **If you stay out:** a third large customer, a takeover, or an early win on Army deliveries could move a stock with this few freely traded shares a long way in a day.

**It is three years on and the stock is down about 90%. What happened?** The Army took its first Radiant units late and cancelled the later ones. Antares let its options lapse and gave its next order to BWXT. X-energy sold spare fuel at half the 2026 price. Revenue peaked at {{R('rev','Bear','FY27'):m}} in 2027 and fell to {{R('rev','Bear','FY29'):m}} in 2029. The Idaho plant closed. The company still had {{R('cash','Bear','FY29'):m}} of cash and no reason for anyone to pay for growth.

**What would make me change my mind (up).** Antares takes four or more optional tonnes, and a third customer signs a firm order above $40M a tonne. Or Radiant delivers ten or more paid reactors in a year. Or a price in my start-buying range with firm backlog intact.

**What I would sell on, if I owned it.** No new firm order by December 2027. New plants not approved by September 2027. Any fuel fault in Kaleidos. A new order below $30M a tonne before 2029.

## What I could not verify

- **Contract prices and tonnes.** No fuel maker publishes them. The $62M, $57M and $41M figures are my sums. So is Radiant's 1.05 firm tonnes at $55M.
- **Uranium per reactor.** The 110 kg for Kaleidos is my sum. The 200 kg for Antares is from a search extract of a page that would not load. Half as much again lifts the weighted value to about $3.25.
- **Not found:** fixed cost per plant, a capex plan, a cost or date for BWXT's expansion (I assume 2028 to 2029), the source of the 2028 consensus, and whether the Framatome venture met its 1 December 2026 deadline.

_(Sources: the Sources and Inputs tabs of model.xlsx, and data/research.md. Research, not personal advice.)_
