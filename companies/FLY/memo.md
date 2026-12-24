# Firefly Aerospace (FLY): a proven Moon lander, an unproven rocket business, and a price that assumes both

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that the big idea works. Confidence: medium that the stock is overpriced, low on the exact value. Almost all of the value rests on Eclipse, a rocket that has not flown and whose cost and price are not disclosed. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $5 to $11. The bull case is worth more than the price, so this stock can work. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}.

**Why avoid and not watch?** The price must fall {{1-ZV('start',2)/price:p}} to reach even the top of my start-buying range. No single event on the calendar closes that gap. Moving the odds to 40% bull and 10% bear gives only {{.1*V('val','Bear')+.5*V('val','Base')+.4*V('val','Bull'):px}}.

The market values the company at about {{mktcap:m}}. I use {{shares:n}}M shares: 171.8M outstanding, plus options and unvested stock units. Data sites that use only the first number show less.

{{BUYZONE}}

## The case in five points

1. **Real growth is about 24%, not 259%.** Firefly bought SciTec, a missile-warning software company, in October 2025. With SciTec in both years, third-quarter revenue grew from $89.5M to ${{HQ('Total revenue','2026-09-30'):n1}}M.
2. **The rockets earn almost nothing yet.** Launch made $4.7M of third-quarter revenue. The company planned four Alpha flights in 2026 and flew one. Alpha has flown seven times in five years.
3. **Firm contracts are shrinking while the headline grows.** Firm contract value fell four quarters in a row, from $723M to {{HQ('Firm contract value (remaining performance obligations)','2026-09-30'):m}}. The headline backlog rose to $1.67B. It includes $400M of launch deals with no mission scheduled.
4. **The AST SpaceMobile deal is large and not yet confirmed as paid.** AST agreed in November to pay $400M in cash and 10M to 14M of its own shares for a licence to build Firefly's engines, plus $500M for services and engines. AST has issued 10.0M shares. I found no filing that confirms the cash.
5. **Cash goes out fast.** Free cash flow was {{HQ('Free cash flow (CFO less capex)','2026-09-30'):m}} in the third quarter, and management expects more burn through 2027. Without AST's cash, my base case would run short in 2028.

![Value per share by scenario against today's price](charts/value.png){4.0}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is $35. Buyers see the only fully successful commercial Moon landing, a customer that has agreed to pay for the engine, and a shortage of rockets.

**My view.** I am close to consensus on 2027 revenue. I part ways after that, because the AST licence money ends in 2030 and Eclipse has to replace it.

| | Consensus | My base | My bull |
|---|---|---|---|
| Revenue 2027 | $845M | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Revenue 2030 | $1.87B | {{R('rev','Base','FY30'):m}} | {{R('rev','Bull','FY30'):m}} |
| EBITDA before stock pay, 2027 | -$39M | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Bull','FY27'):m}} |
| Operating profit 2030 | $209M | {{R('ebit','Base','FY30'):m}} | {{R('ebit','Bull','FY30'):m}} |

About $60M of the 2027 EBITDA gap may be definition. The data provider shows -$209M for 2026, but the company had already reported -$195M after nine months. Five analysts forecast 2030. The provider's 2030 EBITDA of $752M does not fit its own operating profit of $209M, so I compare operating profit.

**The gap has three causes.**

- **Eclipse.** I have the first test flight in late 2028, one paid flight in 2029 and {{R('ec_n','Base','FY31'):n}} in 2031. Even my bull case, where the company keeps its own dates, falls short of consensus revenue in 2030.
- **The AST cliff.** AST adds {{R('rev_ast','Base','FY29'):m}} of revenue in 2029 and {{R('rev_ast','Base','FY31'):m}} in 2031. Part of it is stock, which is revenue but not cash.
- **Alpha.** I have {{R('al_n','Base','FY27'):n}} flights in 2027 and {{R('al_n','Base','FY31'):n}} in 2031. The factory is being sized for 12 a year.

**Why the market may be right.**

- Launch supply is short. Rocket Lab raised Neutron's price from $50-55M to $70M while its date slipped, and it trades at {{31330/881.9:n}}x sales.
- AST chose this engine for its own rocket and agreed to pay about $1.3B. That is outside support for the engine.
- NASA gave Firefly $409M of new Moon and Mars work in the twelve months to July 2026.
- The stock has already fallen {{abs(T['dd_high']):p}} from its high.

**How sure of the bull case must you be?** Even with no bear case, the price needs {{(price-V('val','Base'))/(V('val','Bull')-V('val','Base')):p}} odds. I give {{V('prob','Bull'):p}}.

![Revenue in my three cases against analyst consensus](charts/scenarios.png){3.4}

**What the price needs.** On cash flows alone, at a 20% operating margin, revenue must grow about {{REV(3)['g']:p}} a year for ten years, to about {{REV(3)['rev']:m}}. At a defence-company margin of 10% to 12.5% it must grow {{REV(1)['g']:p}} to {{REV(0)['g']:p}}. About one in nine US companies of this size has grown that fast: 11.9% grew more than 25% a year after inflation for ten years, and 7.7% more than 30%. Growth is the easier half. Firefly must also turn a trailing operating margin near -97% into +20%. Counting all of the AST money would cut the growth needed by two to three points.

## If the future arrives: the freight company of the inner solar system

Suppose people live on the Moon by 2036 and Firefly flies the cargo. Eclipse launches every ten days on reused boosters. Other rocket makers buy its engines. I count {{FR('rev'):m}} of revenue in four parts:

- **Moon, $3.0B.** That is 15% of a market of about $20B a year for lunar transport, power and communications. The market is my arithmetic on Deloitte's fast case, the same as in my Intuitive Machines model.
- **Launch, $2.8B.** 36 Eclipse flights at $70M, the Neutron list price, plus 12 Alphas at $25M.
- **Engines, $0.4B.** About 55 a year at the price AST pays.
- **Satellites and defence software, $1.0B.** Close to my bull case.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet.** Today's price needs roughly a {{FR('odds'):p}} chance of this. I give it {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% the value is {{FR('v10'):px}}. My three cases leave this outcome out.

**Why only {{FR('me'):p}}?** This needs about 31% a year after inflation. Fewer than one company in thirteen of this size has grown that fast for ten years. An upright landing and an outside buyer for the engine argue for that rate or better. I take some off because this needs two things at once: a Moon base that governments pay for, and a rocket that has not flown. NASA plans about $3B a year for its Moon base. A $20B market needs about seven times that.

**What would raise my odds by 2029.** A second and third upright landing. Eclipse in orbit by mid-2028. Four or more Alpha flights in one year. A second paying customer for the engine. A Moon-base budget that Congress has funded.

## The business

| Business | Q3 2026 revenue | What it is | Quality |
|---|---|---|---|
| SciTec | about $66M (my estimate) | Missile-warning and radar software, mostly for the Space Force | Mostly cost-plus work. About 20% gross margin. Grew about 19% in 2025 |
| Moon and spacecraft | about $40M (my estimate) | Blue Ghost landers, Elytra orbit vehicles, Moon drones | The proven part. Six missions worth $718M signed, part of it already earned |
| Alpha | $4.7M, with Eclipse work | One-ton rocket, about $22M a flight | Four or five successes in seven flights. Fast-response launches for the military are its niche |
| Eclipse | inside Alpha's line | 16-ton rocket with Northrop Grumman | Not flown. "No earlier than 2027" |
| Engine licence | none yet | AST builds its own rocket on Firefly's engine | Starts in 2027, ends about 2030 |

**The split of 2026 revenue is my estimate.** The company does not report SciTec on its own. I set it so that what is left for the Moon follows the largest customer, which is probably NASA.

**The Moon work is the best asset.** Blue Ghost 1 landed upright in March 2025 and did all its work. Both Intuitive Machines landers tipped over. The next one goes to the far side in 2027, then two or three missions in 2028. NASA's new lunar contract allows $10B over ten years, shared by eight companies. The margin is less impressive. Loss provisions on spacecraft contracts rose from $8.0M to $12.4M this year.

**Alpha keeps slipping.** Flight 8, the first of an improved version, has moved from late summer to the first quarter of 2027. The chief executive says pricing power is there. The backlog says less: $400M of unscheduled launch deals works out at about $13M to $17M each, if they cover 23 to 30 launches. That count is my guess.

**Eclipse decides the value, and it is a blank.** The company does not disclose what it has spent, what is left, or the price. I assume about {{R('rd_e','Base','FY26')+R('rd_e','Base','FY27')+R('rd_e','Base','FY28')+R('rd_e','Base','FY29'):m}} more of development and {{R('cx_e','Base','FY26')+R('cx_e','Base','FY27')+R('cx_e','Base','FY28')+R('cx_e','Base','FY29'):m}} of building work through 2029. For scale, Rocket Lab had spent about $360M on Neutron by the end of 2025 and is still spending. I price a flight at {{R('ec_p','Base','FY29'):m}}, below the $64M average that Rocket Lab got for eight Neutron flights in the third quarter. Eight engines at the price AST pays would cost $56M alone. So Eclipse earns nothing until boosters fly again.

**The AST deal helps now and may hurt later.** If the cash comes, it pays for the engine, and it shows that an outside buyer trusts it. The engine is still not qualified. The deal also helps AST build a 20-ton rocket against a 16-ton Eclipse. Firefly says AST may launch only its own satellites.

**Management and control.** AE Industrial, a private equity firm, holds 29.5% and has been selling, as have the founder and other early holders. No insider has bought shares in the market since the listing. A class action over statements about Alpha is waiting for a first ruling.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){3.8}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| of which AST | none | none | {{R('rev_ast','Base','FY27'):m}} | {{R('rev_ast','Base','FY28'):m}} | {{R('rev_ast','Base','FY31'):m}} | none |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

**The good 2027 cash figure is AST.** It counts $400M of licence cash and about {{285.6-R('ast_hs','Base','FY27'):m}} from selling unlocked AST shares. Without both, free cash flow is {{R('fcf','Base','FY27')-400-285.6+R('ast_hs','Base','FY27'):m}}.

**The next quarter fits guidance.** The company guided to $440M to $450M for 2026. That leaves $131M to $141M for the fourth quarter. I have {{R('rev','Base','Q4 FY26'):m}}.

**Gross margin falls when AST ends.** I charge Alpha flights to cost of sales from 2027 and Eclipse flights from 2029. Today that cost sits in research. So part of the fall is a move between lines.

**What I count for AST**

| Part | Contract | Bear | Base | Bull |
|---|---|---|---|---|
| Licence cash | $400M | half, in 2027 | all, in 2027 | all, by year-end |
| 10.0M AST shares | $286M | sold as they unlock | same | same |
| Services | $250M | about {{250*(R('as_l','Bear','FY27')+R('as_l','Bear','FY28')+R('as_l','Bear','FY29')):m}} | all | all |
| 36 engines | $250M | none | all | all, then repeat orders |

The shares are priced at $28.56, the last close. They unlock between November 2026 and November 2029. After waiting, I value them at about 11% less than their market price. If AST's stock halves, the weighted value falls by about 30 cents. AST held $2.8B of unrestricted cash in September, so it can pay this bill. Its other commitments are close to what is left, which is why my bear case has it stopping halfway.

**Dilution is part of the plan.** The base case sells {{R('raise_x','Base','FY30')+R('raise_x','Base','FY31')+R('raise_x','Base','FY32')+R('raise_x','Base','FY33'):m}} of new shares between 2030 and 2033. The share count reaches {{R('sh','Base','FY31'):n}}M in 2031. The $305M credit line does not help: it needs $381M of cash plus unused credit at all times, so about $76M of cash is locked.

![Free cash flow and net cash by scenario](charts/cash.png){4.4}

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five exit value in base and bull. In the bear case I average the exit value with a break-up at the end of 2029. The discount rate is {{K('wacc'):p1}}: half a point above Intuitive Machines, because more of the value rests on a rocket that has not flown. Stock pay counts as a real cost.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| Year-five exit, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Year-ten exit, discounted (not used in the value) | {{V('p10','Bear')/(1+K('wacc'))**10:px}} | {{V('p10','Base')/(1+K('wacc'))**10:px}} | {{V('p10','Bull')/(1+K('wacc'))**10:px}} |
| Break-up | {{V('cust','Bear'):px}} | n/a | n/a |

**The cash flow values in bear and base are close to nothing.** The bear figure is really below zero; {{V('dcf','Bear'):px}} is a floor. In the base case the company loses money until 2034, and stock pay takes the rest. The exit value is higher because buyers of space companies pay for sales, not profit. I use {{K('exit_s5'):x}} sales in 2031: 2.0x for SciTec, 1.5x for the Moon, 4x for the rockets. If those buyers go away, the base case is worth very little.

| | What happens | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Flight 8 fails and the far-side lander does not land upright. AST pays half its licence cash, then drops its own rocket. Eclipse flies in 2029, fails, and is stopped | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | AST pays. The far-side landing works. Eclipse flies in late 2028, two years after the first plan, and four times for customers in 2031 | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | The company keeps its dates. Eclipse flies around the end of 2027 and nine times in 2031. AST buys more engines | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: Alpha has failed or missed its orbit in two or three of seven flights and lost another rocket on the test stand. Eclipse has gone from 2026 to no firm date. The second landing still has to work. These are the odds I give Rocket Lab's bear case. Bull at {{V('prob','Bull'):p}}: it needs Alpha, Eclipse, the lander and AST to go right together.

**What moves the value.** I ran each change separately on 24 December (tab Stress).

| One change | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| As it stands | $0.96 | $3.78 | $27 | $7.36 |
| AST's $400M never comes, in any case | $0.82 | $2.96 | $25 | $6.67 |
| AST pays in full, even in the bear case | $1.44 | $3.78 | $27 | $7.52 |
| Eclipse flies one year later (base and bull) | $0.96 | $2.88 | $24 | $6.40 |
| Eclipse costs $200M more to develop | $0.80 | $3.09 | $26 | $6.83 |
| Eclipse sells for $70M, the Neutron list price (base and bull) | $0.96 | $5.07 | $28 | $8.16 |
| Alpha never flies more than twice a year (base) | $0.96 | $3.05 | $27 | $7.03 |
| Moon work earns a 10% margin, not 22% to 24% (base) | $0.96 | $3.17 | $27 | $7.08 |
| Eclipse stopped two years sooner (bear) | $1.57 | $3.78 | $27 | $7.57 |
| Kinder base: Eclipse at $70M, half as many Alphas again, 15% less overhead and other research, 14% final margin | $0.96 | $7.36 | $27 | $8.96 |
| Discount rate 10% | $1.00 | $4.67 | $32 | $8.76 |
| Discount rate 13% | $0.91 | $3.18 | $23 | $6.37 |

Nothing here brings the weighted value near the price. The AST cash looks small because my base cash flow value is already close to zero and cannot go below it. Its real job is to buy time: it delays the next share sale by about two years.

**In my base case Eclipse barely pays for itself.** It uses up about $860M before it turns cash positive in 2033. Stopping it today would leave the base value about the same ($4.13). In the bull case it is worth about $24 a share, nearly all of the value. That is why the date, the price and the cost of Eclipse matter more than anything else here.

**Sum of the parts.** SciTec, the Moon business, net cash and the AST deal add up to about $4 to $13 a share, with about $9 in the middle. The middle and high figures count AST's $400M; the low one does not. None gives value to Alpha or Eclipse, and all deduct eight years of head office cost. At today's price you therefore pay about $2B for the two rockets. The middle of that range matches the middle of my start-buying range. My base case is lower because it charges overhead, stock pay and other research in every year, not for eight years only.

**Peers.** The company trades at {{C('EV / sales'):x}} trailing sales, against a peer median of {{C('EV / sales','peer'):x}}. Intuitive Machines trades at 3.4x, Redwire at 2.7x and York at 1.1x.

## Catalysts and entry

- **Any day:** a filing that says AST's $400M arrived, or did not.
- **First quarter of 2027:** Alpha Flight 8, the first Block II rocket.
- **About mid-March 2027:** fourth-quarter results. They should bring the 2027 guide, the launch target and the accounting for AST.
- **2027:** far-side landing, engine qualification, and the first stage for Northrop.
- **About 17 May and 17 November 2027:** more AST shares become free to sell.

**Chart.** The stock is {{abs(T['price']/T['sma200']-1):p}} below its 200-day average and close to its 50-day average of {{T['sma50']:px}}. The low this year was {{T['lo52']:px}}. My start-buying range is below that low.

## Main risks to owning it

- **Eclipse** costs more, comes later or fails. Each year of delay takes about $3 a share off the bull value.
- **Alpha** fails again. The customers are then slow to return, and Eclipse uses the same teams.
- **The second landing.** One success is not a record. Four of the six signed missions are landers.
- **AST** delays the cash, or slows its own rocket.
- **New shares.** Management has raised money at $45 and $48. My base case has it raising at about half of today's price.
- **NASA budgets.** The government runs on a temporary funding law to 19 March 2027.
- **Holders who sell.** AE Industrial still has about 51M shares and all lock-ups are over.

**It is three years on and the stock is down more than 90%. What happened?** Flight 8 failed in early 2027 and Alpha stood still for nine months. The far-side lander tipped over. AST paid half, then stopped its own rocket when costs rose. Revenue peaked at {{R('rev','Bear','FY27'):m}} in 2027 and fell to {{R('rev','Bear','FY29'):m}} in 2029. Free cash flow was {{R('fcf','Bear','FY28'):m}} in 2028. Eclipse flew once, in early 2029, and failed. The company stopped it, cut its head office by more than half, and sold {{R('raise_x','Bear','FY29'):m}} of stock at about $1.40 a share. The share count reached {{R('sh','Bear','FY29'):n}}M.

**What would change my mind (up).** AST's cash confirmed and Miranda qualified. Three or more Alpha flights in 2027. A second upright landing. A dated Eclipse launch with a disclosed price above $60M. Two of these would move weight from bear to base; Eclipse in orbit would move weight to bull.

**What I would sell on, if I owned it.** A Flight 8 failure. No AST cash by the March results. Eclipse moved to 2029. A 2027 revenue guide below $700M with AST included. A share sale below $15.

## What I could not verify

- **AST's cash.** Neither company has filed anything on it since 18 November. AST said "within days" on 9 November.
- **Eclipse.** Cost so far, cost to go, Northrop's share and launch price are not disclosed anywhere I looked.
- **Alpha's cost per flight.** I start at $19M. It is a judgment from Rocket Lab's smaller rocket.
- **SciTec's 2026 revenue** and all profit by business.
- **How much of each Moon contract is already earned.** I estimated it from total revenue and the firm-contract schedule.
- **AST share details.** The number released at each date and the final top-up shares are not public. I use equal thirds and no top-up.
- **2023 and March 2025 balance sheets.** They are from a data service, not a filing, because the company was private. Their equity matches the SEC data.
- **The headline backlog figures** and call quotes come from secondary sources.

_(Sources are in the Sources, Inputs and Frontier tabs of model.xlsx, in data/research.md and in data/spot_check.md. This is research, not personal financial advice.)_
