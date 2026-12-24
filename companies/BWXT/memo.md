# BWX Technologies (BWXT): a rare franchise, priced for the plan to work

> **COMPARISON POINT, not a candidate.** At about {{mktcap:m}} this company is above the small and mid cap range you asked for. I model it fully so the smaller names have something solid to be measured against.

> **Verdict: WATCH at {{price:px2}}.** Buy below **{{buy:px}}**. Confidence: medium on the range, low on the exact value, because the largest growth pieces after 2030 are not signed yet. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** A fair range for the weighted value is $90 to $130. The two methods disagree. The base case cash flow model gives {{V('dcf','Base'):px}}. The year-five exit value gives {{V('pvexit','Base'):px}}. The gap exists because buyers of defence companies accept a lower return than the {{K('wacc'):p1}} I ask for. A third check, adding up today's businesses at peer multiples, gives $79, $104 or $124 a share for low, middle and high multiples. None of them reaches {{price:px}}.

## The case in five points

1. **Nobody else can do the core job.** Management says BWXT is the only supplier of reactors and fuel for US submarines and aircraft carriers, with 425 delivered. Backlog is $8.6B.
2. **The fall was in the multiple, not the business.** The price is {{abs(T['dd_high']):p}} below its April high, while 2026 profit guidance went up. The shares went from about 52 to 30 times this year's earnings. Thirty is still a full price for sales growth of 7% to 9%.
3. **The price needs about {{REV(2)['g']:p}} growth a year for ten years** at a 16% operating margin. That is {{REV(2)['rev']:m}} of revenue, {{REV(2)['mult']:n1}} times today. BWXT grew 8.5% a year over the last ten, partly by buying companies.
4. **Part of the growth has an end date.** Canadian reactor refurbishment fills the commercial plants until about 2032. New reactors must then replace it. Only one reactor vessel order is in hand.
5. **Third-quarter backlog growth was bought.** Backlog rose $158M, but about $500M came with Precision Components Group. Without it, backlog fell about $340M. New orders were 0.56 times revenue, though 1.16 times over twelve months.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** Seventeen analysts have an average target of about $195. They expect revenue of $5.5B in 2030, close to the company's target of $5.5B to $6.0B.

**My view.** For 2027 I agree with guidance and with analysts: revenue of {{R('rev','Base','FY27'):m}} against $4.1B, and adjusted earnings of about {{(R('ni','Base','FY27')+0.78*(R('c_one','Base','FY27')+0.65*R('amort','Base','FY27')+16))/R('sh','Base','FY27'):px}} a share against $5.23. My figure uses a lower share count. The gap opens later:

| 2030 | Company target | Analysts | My base case |
|---|---|---|---|
| Revenue | $5.5B to $6.0B | $5.5B | {{R('rev','Base','FY30'):m}} |
| EBITDA, company definition | $1.1B to $1.2B | not usable | {{R('ebitda','Base','FY30')+R('c_one','Base','FY30'):m}} |
| Adjusted earnings per share | none | $7.73 (3 analysts) | {{(R('ni','Base','FY30')+0.78*(R('c_one','Base','FY30')+0.65*R('amort','Base','FY30')+16))/R('sh','Base','FY30'):px}} |
| Free cash flow | $525M to $575M | not found | {{R('fcf','Base','FY30'):m}} |

Three things explain it. Enrichment money is released by task order, and only the first order is signed. New reactor orders start slowly, because the Ontario operator said in November that the first small reactor will miss its October 2030 date and its budget. And naval output grows by a step, not a leap.

**There is also a bill that is easy to miss.** The $1.25B of 0% notes falls due in November 2030, the last year most forecasts cover. I assume 60% is refinanced at 6.25% and the rest paid from cash. That takes about {{(750*0.0625+500*0.032)*0.78/R('sh','Base','FY31'):px2}} a share off earnings from 2031.

**Why the market may be right.**

- Management has met or beaten its first guidance on nearly every measure for two years, and raised it twice in 2026.
- Government margin reached 22.6% last quarter as old low prices ran off. If the next pricing agreement holds that, my margins are too low.
- Defence buyers do pay 16 times EBITDA and more. At an 8% discount rate instead of {{K('wacc'):p}}, my base cash flow value rises to about $109.
- My cases leave out the outcome optimists hope for: reactors built in fleets worldwide, plus submarines for Australia and a new surface ship. If you give a 5% chance to a company worth $450 a share in today's money, the weighted value rises to about {{.95*V('val','W')+.05*450:px}}. That is still below the price.

For {{price:px}} to be fair on my numbers, the bull case would need odds of about {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}, not {{V('prob','Bull'):p}}.

![Growth needed to justify today's price at different final margins](charts/reverse.png)

## The business

| Business | Base revenue 2026 | What drives it | Quality |
|---|---|---|---|
| Naval reactors and fuel | {{R('rev_naval','Base','FY26'):m}} | About three reactor sets a year times price | Sole supplier, five-year agreements, audited margins |
| Special materials | {{R('rev_special','Base','FY26'):m}} | Tonnes of depleted uranium, enrichment orders, downblending | Two awards worth $3.1B, early in their life |
| Micro-reactors and design | {{R('rev_micro','Base','FY26'):m}} | Development money, special fuel | Mostly cost-plus; no unit has run yet |
| Commercial components | {{R('rev_comp','Base','FY26'):m}} | Steam generators, reactor fuel, the plant bought in July | 60 steam generators on order, then a drop |
| Nuclear services | {{R('rev_serv','Base','FY26'):m}} | Refurbishment, inspection, engineering | Steady; flat for four quarters |

**Advantages.** Management says it holds the only commercial US licence for this grade of uranium and is the Navy's sole source. In heavy commercial parts it says it is the only such maker in North America, but Doosan and others compete worldwide.

**One customer.** The US government was 63% of revenue in the first nine months of 2026. Two contracts carry most of the special materials growth.

**Hidden profit.** BWXT shares in the profit of joint ventures that run government sites: $72M in nine months, with no revenue against it. That is about a fifth of operating profit. It lifts margins and depends on contracts that are re-bid.

**The shipyards are the bottleneck.** They finish about 1.2 Virginia submarines a year against two bought. BWXT is paid as it builds reactors, so it is ahead of the yards. If the Navy ever slows orders to let the yards catch up, BWXT feels it.

**Management.** Chief executive Rex Geveden has run the company since 2017 and will also become chair in April 2027, which I count as a small negative. I found no share purchases by insiders in twelve months, and about $7M of sales.

## What changed after the quarter

Data sites still show the old picture. All of this is in the model.

| Event | Amount | How I treat it |
|---|---|---|
| Medical business sold, 1 December | $750M, up to $800M | Out of the forecast. I book $600M of cash and $150M for the 20% kept (estimate) |
| Shares bought, November and December | $347.6M | About 2.8M shares at an estimated $124, leaving 88.8M, not the 91.6M on the last filing |
| New 6.5% notes due 2034 | $500M | Replace $800M of 4.125% notes |
| 0% convertible notes due 2030 | $1.25B | Counted as debt. They convert at $262.51, and a hedge covers dilution up to $396.24 |

Net debt is about $1.2B, or 1.9 times this year's EBITDA. **The November notes are not convertible**, whatever some sites say.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA after stock comp | {{HA('EBITDA (after stock comp)','2025-12-31'):m}} | {{R('ebitda','Base','FY26'):m}} | {{R('ebitda','Base','FY27'):m}} | {{R('ebitda','Base','FY28'):m}} | {{R('ebitda','Base','FY31'):m}} | {{R('ebitda','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

These EBITDA figures include one-off costs, which the company leaves out. FY25 and FY26 include the medical business: I estimate about $105M and $118M of revenue.

- **Growth without purchases is slowing:** 11%, 9% and 7% in the last three quarters.
- **The fourth quarter must jump.** Guidance needs revenue 14% above the third quarter.
- **Cash flow is held back by building.** Capital spending is about 6% of revenue until at least 2027. Guided 2027 free cash flow is flat to slightly up.
- **Some of this year's cash is borrowed from next year.** Customer advances rose from $305M to $428M in nine months, and unpaid bills doubled.

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five exit value. The base exit multiple is {{K('exit_eb5'):x}} EBITDA. That blends 15.5x for government work with 17.5x for commercial. The discount rate is {{K('wacc'):p}}, one point below my usual start, because the main customer has no second supplier and the debt is investment grade.

| | What happens | Revenue 2031 | EBITDA 2031 | New reactor revenue 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | The Navy slows reactor orders in 2028. The regulator stops a fuel plant for months. Enrichment stays a pilot. Small reactors stall after cost overruns | {{R('rev','Bear','FY31'):m}} | {{R('ebitda','Bear','FY31'):m}} | {{R('rev_new','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Naval work grows about 4% a year. The enrichment contract is spent in full. New reactor orders build from 2028 | {{R('rev','Base','FY31'):m}} | {{R('ebitda','Base','FY31'):m}} | {{R('rev_new','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | The 2030 plan is beaten. Reactors are ordered in fleets. Enrichment moves to production. Carriers are ordered faster | {{R('rev','Bull','FY31'):m}} | {{R('ebitda','Bull','FY31'):m}} | {{R('rev_new','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: it needs two or three setbacks at once, but they are ordinary ones. The Tennessee fuel plant stopped at the end of 2009, and its last line was cleared to restart in July 2011. Bull at {{V('prob','Bull'):p}}: it needs fleets of reactors that no utility has yet ordered.

**My base case is not harsh.** It assumes {{sum([R('sm_o','Base',y) for y in ['FY27','FY28','FY29','FY30','FY31']]):n}} small reactors and {{sum([R('ap_o','Base',y) for y in ['FY27','FY28','FY29','FY30','FY31']]):n}} large AP1000 units ordered worldwide by 2031, and gives BWXT a share of each. New reactors are {{R('rev_new','Base','FY36')/R('rev','Base','FY36'):p}} of base revenue in 2036, from almost nothing today.

![Free cash flow and net cash by scenario](charts/cash.png)

**What moves the answer.** One point on the discount rate moves the base cash flow value by about a fifth to a quarter. Four points on the final margin move it by about 18%.

**Peers.** BWXT trades at {{C('EV / EBITDA'):x}} trailing EBITDA. The peer median is {{C('EV / EBITDA','peer'):x}}. The big defence builders sit between 12x and 16x. Curtiss-Wright, the closest match, is at 22x.

## Catalysts and entry

- **By end 2026:** the company's own target for a decision on a US heavy-component plant. I found no announcement.
- **Late February 2027:** full 2027 guidance, and the first accounts to show the medical cash and the new share count.
- **By mid-2027:** the new cost and date for Ontario's first small reactor. This is the event I would wait for.
- **2027:** the next naval pricing agreement and more enrichment orders.

**Chart.** The stock is {{abs(T['price']/T['sma200']-1):p}} below its 200-day average after a 22% bounce in a month. That is a downtrend with a rally in it. The company was a large buyer during the bounce, and that programme is finished.

## Main risks to owning it

- **Multiple.** A slide from 21 to 16 times EBITDA takes away about a quarter of the company's value before anything goes wrong.
- **Shipyards and budgets.** One customer decides volume, timing and allowed profit.
- **A plant stoppage.** Uranium work depends on two sites and one regulator.
- **Fixed-price work.** Old contracts hurt margins for years, and new heavy parts are first of a kind.
- **Reactor timing.** Every delay lands when refurbishment work is ending.

**It is three years on and the stock is down 60%. What happened?** Congress bought one Virginia submarine instead of two for two years running. A safety finding stopped a fuel plant, and one-off costs reached {{R('c_one','Bear','FY28'):m}} in 2028. Ontario paused its next three small reactors after the first ran far over budget. Free cash flow fell to {{R('fcf','Bear','FY28'):m}} from {{R('fcf','Bear','FY26'):m}} in 2026. The company still earned {{R('ni','Bear','FY29'):m}} in 2029, but nobody paid a growth multiple for it any more.

**What would make me change my mind (up).** Signed orders for at least two more small reactors or one AP1000 set with a dollar value. Or a naval pricing agreement that holds government margin above 22%. Or a price near {{buy:px}}.

**What I would sell on, if I owned it.** Orders below revenue for four quarters in a row. Government margin below 19%. A fuel plant stopped for more than three months. A budget with one Virginia submarine a year. A purchase above $1B while organic growth slows.

## What I could not verify

- **How much cash the medical sale brought in.** The company gives a headline value only. If all $750M was cash on top of the kept stake, value rises by about $1.60 a share.
- **Medical revenue in past accounts.** It is not split out. I use management comments: about $105M in 2025. I also assume it sat in the Nuclear Manufacturing line.
- **How many shares were bought.** The company gives dollars, not shares.
- **The sole-supplier claim** comes from management at the Investor Day. I did not find it stated in the parts of the annual report I read.
- **Content per submarine reactor.** Management will not disclose it. My $581M a set is revenue divided by an assumed three sets, so volume and price are both estimates.
- **Micro-reactor prices, refurbishment revenue per unit and the split of fixed cost** are guesses. The totals fit reported figures, the parts may not.
- **Investor Day figures and call comments** come from third-party transcripts. The company's site refused access.
- **EBITDA consensus.** The data provider's figure does not match the company's definition, so I left it out.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
