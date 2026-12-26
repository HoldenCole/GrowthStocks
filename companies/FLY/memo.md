# Firefly Aerospace (FLY): a proven Moon lander, unproven rockets, and a price that assumes both

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that the big idea works. Confidence: medium that the stock is overpriced, low on the exact value. With the multiples of my own named peers it is Avoid too. About four fifths of my weighted value does not need Eclipse, the big rocket that has not flown. Today's price does: even my bull case is worth only about $12 without it. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $5 to $10. The bull case is worth a little more than the price, so this stock can work. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}.

**Why avoid and not watch?** The price must fall {{1-ZV('start',2)/price:p}} to reach even the top of my start-buying range. No single event on the calendar closes that gap. The kindest change to the business that I tested gives $8.68.

**What changed on 26 December 2026.** One shared formula now sets the 2031 sale multiples of every company: what past companies with the same growth and margins sold for, times 1.01 for what space and defense peers fetch today. The bear goes from 0.9 to {{K('exit_s5','Bear'):n1}} times sales, the base from 2.4 to {{K('exit_s5','Base'):n1}} and the bull from 4.2 to {{K('exit_s5','Bull'):n1}}. Shares that a case must sell now go at no more than the case is worth. The weighted value fell from $7.45 to {{V('val','W'):px}} and the start-buying range from $8.17-11.18 to ${{ZV('start',0):n2}}-{{ZV('start',2):n2}}. The multiples took away $0.84 and the shares $0.17. With my old multiples, built from named peers, the range would be $7.93-10.72. The word is Avoid in every run. The formula explains a third of the spread in past prices, so it can be far off.

The market values the company at about {{mktcap:m}}. I use {{shares:n}}M shares: 171.8M outstanding, plus options and unvested stock units. 

{{BUYZONE}}

## The case in five points

1. **Real growth is about 24%, not 259%.** Firefly bought SciTec, a missile-warning software company, in October 2025. With SciTec in both years, third-quarter revenue grew from $89.5M to ${{HQ('Total revenue','2026-09-30'):n1}}M.
2. **The rockets earn almost nothing yet.** Launch made $4.7M of third-quarter revenue. The company planned four Alpha flights in 2026 and flew one. Alpha has flown seven times in five years.
3. **Firm contracts are shrinking while the headline grows.** Firm contract value fell four quarters in a row, from $723M to {{HQ('Firm contract value (remaining performance obligations)','2026-09-30'):m}}. The headline backlog rose to $1.67B. It includes $400M of launch deals with no mission scheduled.
4. **The AST SpaceMobile deal is large and not yet confirmed as paid.** AST agreed in November to pay $400M in cash and 10M to 14M of its own shares for a license to build Firefly's engines, plus $500M for services and engines. AST has issued 10.0M shares and holds back the rest until a later average price is known. I count 12.0M, the middle. I found no filing that confirms the cash.
5. **Cash goes out fast.** Free cash flow was {{HQ('Free cash flow (CFO less capex)','2026-09-30'):m}} in the third quarter, and management expects more burn through 2027. Without AST's cash, my base case has to sell shares in 2028, not 2030.

![Value per share by scenario against today's price](charts/value.png){3.3}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is $35. Buyers see the only fully successful commercial Moon landing, a customer that has agreed to pay for the engine, and a shortage of rockets.

**My view.** I am close to consensus on 2027 revenue. I part ways after that, because the AST license money ends in 2030 and Eclipse has to replace it.

| | Consensus | My base | My bull |
|---|---|---|---|
| Revenue 2027 | $845M | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Revenue 2030 | $1.87B | {{R('rev','Base','FY30'):m}} | {{R('rev','Bull','FY30'):m}} |
| EBITDA before stock pay, 2027 | -$39M | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Bull','FY27'):m}} |
| Operating profit 2030 | $209M | {{R('ebit','Base','FY30'):m}} | {{R('ebit','Bull','FY30'):m}} |

The provider's 2030 EBITDA of $752M does not fit its own operating profit of $209M, so I compare operating profit. My 2029 operating loss ({{R('ebit','Base','FY29'):m}}) is smaller than consensus (-$100M). The dispute is about 2030 and later.

**The gap has three causes.**

- **Eclipse.** I have the first test flight in late 2028, one paid flight in 2029 and {{R('ec_n','Base','FY31'):n}} in 2031. Even my bull case, where the company keeps its own dates, falls short of consensus revenue in 2030.
- **The AST cliff.** AST adds {{R('rev_ast','Base','FY29'):m}} of revenue in 2029 and {{R('rev_ast','Base','FY31'):m}} in 2031. Part of it is stock, which is revenue but not cash.
- **Alpha.** I have {{R('al_n','Base','FY27'):n}} flights in 2027 and {{R('al_n','Base','FY31'):n}} in 2031.

**Why the market may be right.**

- **If analysts are right on sales, the stock is not dear.** Consensus for 2030, grown 16%, is about $2.2B of sales in 2031. At my base multiple of 2.1x that is worth about $14 today; at my bull multiple of 3.1x, about $21. The price needs 3.0x. The formula gives about 3.1x for the growth and profit analysts expect. So on their numbers the price is fair, not cheap. It is the best case against me.
- Launch supply is short. Rocket Lab raised Neutron's price from $50-55M to $70M while its date slipped. Firefly's chief executive said in November that demand "affords higher pricing for medium lift as well".
- He also sees "around $400 million to $500 million of upside" in a ground-radar contract. I count it only as part of SciTec's growth.
- AST agreed to pay about $1.3B for this engine. NASA gave Firefly $409M of work in the year to July.

Even with no bear case, the price needs {{(price-V('val','Base'))/(V('val','Bull')-V('val','Base')):p}} odds. I give {{V('prob','Bull'):p}}.

![Revenue in my three cases against analyst consensus](charts/scenarios.png){2.8}

**What the price needs.** On cash flows alone, at a 20% operating margin, revenue must grow about {{REV(3)['g']:p}} a year for ten years, to about {{REV(3)['rev']:m}}. At a defense-company margin of 10% to 12.5% it must grow {{REV(1)['g']:p}} to {{REV(0)['g']:p}}. About one in nine US companies of this size has grown that fast: 11.9% grew more than 25% a year after inflation for ten years, and 7.7% more than 30%. Firefly must also turn a trailing operating margin near -97% into +20%. Counting all of the AST money cuts the growth needed by two to three points.

## If the future arrives: the freight company of the inner solar system

Suppose people live on the Moon by 2036 and Firefly flies the cargo. Eclipse launches every ten days on reused boosters. Other rocket makers buy its engines. I count {{FR('rev'):m}} of revenue:

- **Moon, $3.0B.** That is 15% of a lunar market of about $20B a year, my arithmetic on Deloitte's fast case. My Intuitive Machines model uses the same.
- **Launch, $2.8B.** 36 Eclipse flights at $70M, the Neutron list price, plus 12 Alphas at $25M.
- **Engines, $0.4B.** About 55 a year at the price AST pays.
- **Satellites and defense software, $1.0B.** Close to my bull case.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet.** Today's price needs roughly a {{FR('odds'):p}} chance of this. I give it {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% the value is {{FR('v10'):px}}. My three cases leave this outcome out.

**Why only {{FR('me'):p}}?** This needs about 31% a year after inflation. Fewer than one company in thirteen of this size has grown that fast for ten years. The upright landing and the outside engine buyer argue for that rate or better. I take some off because it needs both a Moon base that governments pay for and a rocket that has not flown. NASA plans about $3B a year for its Moon base; a $20B market needs about seven times that.

**What would raise my odds by 2029.** A second and third upright landing, Eclipse in orbit by mid-2028, a second paying customer for the engine, and a Moon-base budget that Congress has funded.

## The business

| Business | Q3 2026 revenue | What it is | Quality |
|---|---|---|---|
| SciTec | about $66M (my estimate) | Missile-warning and radar software, mostly for the Space Force | Mostly cost-plus work. About 20% gross margin. Grew about 19% in 2025 |
| Moon and spacecraft | about $40M (my estimate) | Blue Ghost landers, Elytra orbit vehicles, Moon drones | The proven part. Six missions worth $718M signed, part of it already earned |
| Alpha | $4.7M, with Eclipse work | One-ton rocket, about $22M a flight | Four or five successes in seven flights. Fast-response launches for the military are its niche |
| Eclipse | inside Alpha's line | 16-ton rocket with Northrop Grumman | Not flown. "No earlier than 2027" |
| Engine license | none yet | AST builds its own rocket on Firefly's engine | Starts in 2027, ends about 2030 |

**The Moon work is the best asset.** Blue Ghost 1 landed upright in March 2025 and did all its work. Both Intuitive Machines landers tipped over. The next one goes to the far side in 2027, then two or three missions in 2028. The margin is less impressive. Loss provisions rose from $8.0M to $12.4M this year.

**NASA's ceiling limits the upside.** Its new lunar contract allows $1B a year on average for ten years, shared by eight firms, with nothing promised. New awards in my two base cases, Firefly and Intuitive Machines, use 48% of that in 2031 and 57% in 2036. I hold Firefly's bull at about half of the ceiling. Both bull cases together would take 92% in 2031 and 113% in 2036, so they cannot both come fully true.

**Alpha keeps slipping.** Flight 8, the first of an improved version, has moved from late summer to the first quarter of 2027. The chief executive talks up prices, but $400M of unscheduled launch deals works out at about $13M to $17M each, if they cover 23 to 30 launches.

**Eclipse is a blank.** The company does not disclose what it has spent, what is left, or the price. I assume about {{R('rd_e','Base','FY26')+R('rd_e','Base','FY27')+R('rd_e','Base','FY28')+R('rd_e','Base','FY29'):m}} more of development and {{R('cx_e','Base','FY26')+R('cx_e','Base','FY27')+R('cx_e','Base','FY28')+R('cx_e','Base','FY29'):m}} of building work through 2029. Rocket Lab had spent about $360M on Neutron by the end of 2025. I price a flight at {{R('ec_p','Base','FY29'):m}}, below the $64M average that Rocket Lab got for eight Neutron flights in the third quarter. Eight engines cost about $44M, if they cost 80% of what AST pays. So a flight earns almost nothing until boosters are reused.

**My Eclipse is slower than my Neutron, on purpose.** Rocket Lab flew Electron 25 times in 2026; Firefly flew Alpha once. My Firefly bull is close to my Rocket Lab base.

| Paid flights a year | Odds | 2029 | 2031 | 2033 | 2036 |
|---|---|---|---|---|---|
| Eclipse: base / bull | 45% / 20% | 1 / 3 | 4 / 9 | 8 / 17 | 12 / 25 |
| Neutron: base / bull | 45% / 20% | 3 / 9 | 8 / 24 | 14 / 39 | 23 / 54 |

If Eclipse followed the Neutron bull a year late, my bull would be $33 and the weighted value $8.68.

**The AST deal helps now and may hurt later.** The cash would pay for the engine, and the order shows that an outside buyer trusts it. But the engine is not qualified yet, and the deal helps AST build a 20-ton rocket against a 16-ton Eclipse. Firefly says AST may launch only its own satellites.

**Management and control.** AE Industrial, a private equity firm, holds 29.5% and has been selling, as has the founder. No insider has bought in the market since the listing. A class action over Alpha is pending.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){3.1}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| of which AST | none | none | {{R('rev_ast','Base','FY27'):m}} | {{R('rev_ast','Base','FY28'):m}} | {{R('rev_ast','Base','FY31'):m}} | none |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

**The good 2027 cash figure is AST.** It counts $400M of license cash and about {{342.7-R('ast_hs','Base','FY27'):m}} from selling unlocked AST shares. Without both, free cash flow is {{R('fcf','Base','FY27')-400-342.7+R('ast_hs','Base','FY27'):m}}.

**Gross margin falls when AST ends.** Part of the fall is only a move between lines: I charge rocket flights to cost of sales, and today that cost sits in research.

**What I count for AST**

| Part | Contract | Bear | Base | Bull |
|---|---|---|---|---|
| License cash | $400M | all, in 2027 | all, in 2027 | all, by year-end |
| 12.0M AST shares | $343M | sold as they unlock | same | same |
| Services | $250M | all | all | all |
| 36 engines | $250M | none | all | all, then repeat orders |

**The share count is an estimate.** AST's filings say 10M to 14M shares, set by a later average price. I use 12.0M, as in my AST model. At 14.0M the weighted value is $0.16 higher; at 10.0M it is $0.17 lower. I price them at $28.56, the last close. They unlock in steps to November 2029, so I value them about 11% below market. If AST's stock halves, the weighted value falls by about 50 cents.

**I assume AST pays in every case.** It is one upfront fee, and AST held $2.8B of unrestricted cash in September. In my bear case it then stops its own rocket and takes no engines.

**Dilution is part of the plan.** The base case sells {{R('raise_x','Base','FY30')+R('raise_x','Base','FY31')+R('raise_x','Base','FY32')+R('raise_x','Base','FY33'):m}} of new shares between 2030 and 2033, at about $5.50. The share count reaches {{R('sh','Base','FY31'):n}}M in 2031, 1.6 times today's. Past companies grew theirs about 1.3 times, the best fifth 1.2 times. The bull sells $283M of shares to match that fifth. The $305M credit line does not help: it needs $381M of cash plus unused credit at all times, so about $76M of cash is locked.

![Free cash flow and net cash by scenario](charts/cash.png){4.3}

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five exit value in base and bull. In the bear case I average the exit value with a break-up at the end of 2029. The discount rate is {{K('wacc'):p1}}: half a point above Intuitive Machines, because more of the value rests on a rocket that has not flown. Stock pay counts as a real cost.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| Year-five exit, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Year-ten exit, discounted (not used in the value) | {{V('p10','Bear')/(1+K('wacc'))**10:px}} | {{V('p10','Base')/(1+K('wacc'))**10:px}} | {{V('p10','Bull')/(1+K('wacc'))**10:px}} |
| Break-up | {{V('cust','Bear'):px}} | n/a | n/a |

**The cash flow values in bear and base are close to nothing.** In the base case the company loses money until 2035, and stock pay takes the rest. I leave out tax losses worth about $0.10 of weighted value. Against that, the margin jumps from {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} in 2036 to 10% a year later, which is kind. The exit value is higher because buyers pay for sales, not only profit. If they stop, the base case is worth very little.

**Is the multiple fair?** For the base it is kind. The formula counts a loss as zero, and the base still loses {{-R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} of sales in 2031. The cash my model shows after that year supports only about 0.8x sales. For the bull it may be harsh: Rocket Lab sells today at six times what the formula gives, and SpaceX at three times. If Firefly kept its own premium of today, 1.19 times, the weighted value would be $7.02. Multiples would have to triple to bring the stock within a quarter of my range.

| | What happens | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Flight 8 fails and the far-side lander does not land upright. AST pays, then stops its own rocket and takes no engines. Eclipse flies in 2029, fails, and is stopped | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | AST pays. The far-side landing works. Eclipse flies in late 2028 and four times for customers in 2031 | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | The company keeps its dates. Eclipse flies around the end of 2027 and nine times in 2031. AST buys more engines | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}, as for Rocket Lab: Alpha has failed or missed its orbit in two or three of seven flights, Eclipse has gone from 2026 to no firm date, and the second landing still has to work. Bull at {{V('prob','Bull'):p}}: it needs Alpha, Eclipse, the lander and AST to go right together.

**What moves the value.** Each change was run separately (tab Stress).

| One change | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| As it stands | $1.93 | $3.16 | $22 | $6.43 |
| AST's $400M never comes, in any case | $1.24 | $2.20 | $20 | $5.47 |
| Eclipse flies one year later (base and bull) | $1.93 | $2.16 | $19 | $5.43 |
| Eclipse costs $200M more to develop | $1.36 | $2.38 | $21 | $5.72 |
| Eclipse sells for $70M, as Neutron lists (base, bull) | $1.93 | $4.57 | $23 | $7.39 |
| Eclipse costs per flight what I give Neutron (base) | $1.93 | $3.88 | $22 | $6.75 |
| No Eclipse, 20% less overhead and research (base) | $1.93 | $4.77 | $22 | $7.15 |
| Alpha never flies more than twice a year (base) | $1.93 | $2.24 | $22 | $6.01 |
| Moon work earns a 10% margin, not 22% to 24% (base) | $1.93 | $2.34 | $22 | $6.06 |
| Kinder base: four changes together* | $1.93 | $6.85 | $22 | $8.09 |
| Discount rate 10% | $2.04 | $3.97 | $26 | $7.67 |
| Discount rate 13% | $1.84 | $2.62 | $19 | $5.55 |

*Eclipse at $70M, 50% more Alpha flights, 15% less overhead and other research, and a 14% final margin.

Nothing here brings the weighted value near the price. {{HALF}}

**What Eclipse is worth.** Taking it out of the model altogether changes the value like this:

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| With Eclipse | $1.93 | $3.16 | $21.63 | $6.43 |
| Without Eclipse | $3.28 | $3.82 | $12.37 | $5.34 |
| Eclipse adds | -$1.35 | -$0.66 | +$9.26 | +$1.09 |

In my base case Eclipse loses value. It uses up about $860M before it turns cash positive in 2033. The bull case pays for the attempt. If the base case came true, management could stop it and cut overhead, which would lift the base to $4.77.

**Sum of the parts.** SciTec, the Moon business, net cash and the AST deal add up to about $1 to $10 a share, with about $6 in the middle. That is after overhead, stock pay and half of other research. At today's price you therefore pay about $2.5B for Alpha and Eclipse.

**Peers.** Enterprise value to sales, with completed purchases counted for a full year on both sides: Firefly {{C('EV / sales'):x}}, Rocket Lab 23.8x, Intuitive Machines 2.7x, Redwire 2.7x, York 1.1x. The peer median is {{C('EV / sales','peer'):x}}.

## Catalysts and entry

- **Any day:** a filing that says AST's $400M arrived, or did not.
- **First quarter of 2027:** Alpha Flight 8, the first Block II rocket.
- **About mid-March 2027:** fourth-quarter results. The 2027 guide and the accounting for AST.
- **2027:** far-side landing, engine qualification, the first stage for Northrop.

**Chart.** The stock is {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. My range is below this year's low of {{T['lo52']:px}}.

## Main risks to owning it

- **Eclipse** costs more, comes later or fails. Each year of delay takes about $3 off the bull and $1 off the base.
- **Alpha** fails again. Eclipse uses the same teams.
- **The second landing** fails. Four of the six signed missions are landers.
- **New shares.** Management raised at $45 and $48. My base case has it raising near $5.50.
- **Holders who sell.** AE Industrial still has about 51M shares. **NASA budgets** are also unsettled.

**It is three years on and the stock is down about 85%. What happened?** Flight 8 failed in early 2027 and Alpha stood still for nine months. The far-side lander tipped over. AST paid, then stopped its own rocket and took no engines. Its fees hid the damage: they were {{R('rev_ast','Bear','FY29'):m}} of {{R('rev','Bear','FY29'):m}} of revenue in 2029, and about to end. Eclipse flew once, in early 2029, and failed. The company stopped it and cut its head office by more than half. SciTec was put up for sale.

**What would change my mind (up).** AST's cash confirmed and Miranda qualified. Three or more Alpha flights in 2027. A second upright landing. A dated Eclipse launch with a disclosed price above $60M. Eclipse in orbit would move weight to the bull case.

**What I would sell on, if I owned it.** A Flight 8 failure. No AST cash by the March results. Eclipse moved to 2029. A 2027 revenue guide below $700M with AST included. A share sale below $15.

## What I could not verify

- **AST's cash.** No filing since 18 November mentions it. AST said "within days" on 9 November.
- **Eclipse.** Cost so far, cost to go, Northrop's share and launch price are not disclosed anywhere I looked.
- **AST shares.** The formula, the final top-up and the number released at each date are not public.
- **My estimates:** Alpha's cost per flight, SciTec's 2026 revenue, share of each Moon contract earned.
- **Secondary sources:** headline backlog, call quotes, 2023 and March 2025 balance sheets.

_(Sources: model.xlsx, data/research.md and data/spot_check.md. Research, not personal financial advice.)_
