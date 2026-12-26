# Infleqtion (INFQ): real clocks, early computers, and a price that needs both to win big

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that it becomes one of the leaders in quantum computing and sensing. With my own named peers in place of the project's formula the word is the same, with a top of $2.18. Confidence: medium that the stock is priced far above fair value, low on the exact value, because the company reports one segment and does not publish units, prices or margins by product. Prices as of {{date:d}}.

**What changed on 26 December 2026.** One shared formula now sets every company's sale multiples: what past US companies with the same growth and margins sold for (1,864 past prices), adjusted for what similar companies fetch today. For 2031 the bear stays at {{K('exit_s5','Bear'):n2}} times sales, the base goes from 3.8 to {{K('exit_s5','Base'):n2}} and the bull from 7.9 to {{K('exit_s5','Bull'):n2}}. The weighted value went from $1.53 to {{V('val','W'):px2}} and the top of the range from $2.18 to {{ZV('start',2):px2}}. The formula alone takes away $0.11. The adjustment gives back $0.13, because quantum and sensor companies are dear today. A newer price adds less than $0.01.

**The result is wide.** Every case still loses money in 2031, so the formula rests on growth and gross margin alone. Half of such companies sold between 0.61 and 1.63 times the figure. That gives $1.31 to $1.94 a share. {{HALF}} My base case also ends far below half of today's price.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px2}} | {{V('val','Base'):px2}} | {{V('val','Bull'):px2}} | {{V('val','W'):px2}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px2}} | {{V('p5','Base'):px2}} | {{V('p5','Bull'):px2}} | {{V('p5','W'):px2}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | n/a, closed by 2030 | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The base and bear values include a {{K('sale_p'):p}} chance that a larger company buys Infleqtion. The five-year and ten-year prices leave that out.

**An outside check.** Adding up the parts at prices buyers have paid gives about $2.35, $4.50 and $7.10 for low, middle and high. That view is higher because it ignores the cash still to be spent. Every setting that is kind to the company, all at once, gives $5.50. None of these reaches today's price.

**Why is my value below the cash?** The company holds about $532M net, or roughly $2.10 a share. Holders cannot make it pay that out. In my base case cash falls to {{R('cash','Base','FY28')/R('sh','Base','FY28'):px2}} a share by the end of 2028 and {{R('cash','Base','FY31')/R('sh','Base','FY31'):px2}} by 2031, before the business pays for itself.

The market values the company at about {{mktcap:m}} once every share is counted. The full count is {{shares:n1}}M, with options, share awards and shares for the Rydberg purchase. The 10.4M warrants at $11.50 count only above that price.

{{BUYZONE}}

**What the range means.** It sits around or below net cash per share. At those prices you pay for the cash and get the business for almost nothing.

## The case in five points

1. **The cash is real and large.** Net cash is about $532M after $28.3M of payroll tax still owed. There is no debt. At last quarter's pace of about $86M a year, it lasts about six years.
2. **Gross profit has gone negative.** It was {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} of revenue in 2025 and {{HQ('Gross profit','2026-09-30')/HQ('Total revenue','2026-09-30'):p}} last quarter. Without stock pay it was still only 11%.
3. **One NASA contract made all of this year's growth.** It added $12.9M in nine months, while total revenue rose $11.8M. It ends on 30 December 2027. I put it at {{R('nasa_sh','Base','FY27'):p}} of 2027 revenue and {{R('nasa_sh','Base','FY29'):p}} of 2029.
4. **The main clock contract has ended.** The Army paid $10.9M for rack-mounted clocks, up to 28 September 2026. I found no follow-on. The Army's matching contract with a rival runs to March 2027.
5. **New orders are better than old ones.** Signed work rose from $22.5M to $51.2M in one quarter. The UK then added about $30M. That covers most of 2027. It does not cover 2028.

![Value per share by scenario against today's price](charts/value.png){4.8}

## Two businesses, two very different bets

I model the sensor business and the computer business apart. The company reports one segment, so **the split is my estimate**. The table shows the base case.

| | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|
| Clocks and sensors, revenue | {{R('rev_sens','Base','FY27'):m}} | {{R('rev_sens','Base','FY28'):m}} | {{R('rev_sens','Base','FY31'):m}} | {{R('rev_sens','Base','FY36'):m}} |
| Government sensor research, revenue | {{R('rev_gov','Base','FY27'):m}} | {{R('rev_gov','Base','FY28'):m}} | {{R('rev_gov','Base','FY31'):m}} | {{R('rev_gov','Base','FY36'):m}} |
| Sensor side, profit after half of shared cost | {{R('rev_sens','Base','FY27')+R('rev_gov','Base','FY27')-R('c_sens','Base','FY27')-R('c_gov','Base','FY27')-R('rd_s','Base','FY27')-.5*(R('sg','Base','FY27')+R('fx','Base','FY27')+R('sbc','Base','FY27')):m}} | {{R('rev_sens','Base','FY28')+R('rev_gov','Base','FY28')-R('c_sens','Base','FY28')-R('c_gov','Base','FY28')-R('rd_s','Base','FY28')-.5*(R('sg','Base','FY28')+R('fx','Base','FY28')+R('sbc','Base','FY28')):m}} | {{R('rev_sens','Base','FY31')+R('rev_gov','Base','FY31')-R('c_sens','Base','FY31')-R('c_gov','Base','FY31')-R('rd_s','Base','FY31')-.5*(R('sg','Base','FY31')+R('fx','Base','FY31')+R('sbc','Base','FY31')):m}} | {{R('rev_sens','Base','FY36')+R('rev_gov','Base','FY36')-R('c_sens','Base','FY36')-R('c_gov','Base','FY36')-R('rd_s','Base','FY36')-.5*(R('sg','Base','FY36')+R('fx','Base','FY36')+R('sbc','Base','FY36')):m}} |
| Computers, revenue | {{R('rev_comp','Base','FY27'):m}} | {{R('rev_comp','Base','FY28'):m}} | {{R('rev_comp','Base','FY31'):m}} | {{R('rev_comp','Base','FY36'):m}} |
| Computers, profit after half of shared cost | {{R('rev_comp','Base','FY27')-R('c_comp','Base','FY27')-R('rd_c','Base','FY27')-.5*(R('sg','Base','FY27')+R('fx','Base','FY27')+R('sbc','Base','FY27')):m}} | {{R('rev_comp','Base','FY28')-R('c_comp','Base','FY28')-R('rd_c','Base','FY28')-.5*(R('sg','Base','FY28')+R('fx','Base','FY28')+R('sbc','Base','FY28')):m}} | {{R('rev_comp','Base','FY31')-R('c_comp','Base','FY31')-R('rd_c','Base','FY31')-.5*(R('sg','Base','FY31')+R('fx','Base','FY31')+R('sbc','Base','FY31')):m}} | {{R('rev_comp','Base','FY36')-R('c_comp','Base','FY36')-R('rd_c','Base','FY36')-.5*(R('sg','Base','FY36')+R('fx','Base','FY36')+R('sbc','Base','FY36')):m}} |

**The sensor business has customers now.** The National Institute of Standards and Technology bought its optical clocks for official US time. NASA put $40M into one gravity sensor. It is small, and in my base case it reaches break-even only around 2035 once it carries half of the shared cost.

**The computer business is a long shot.** It has sold three machines in its life, all to public bodies. At today's price, after the cash and a fair price for sensors, you pay about $1.7 billion for it. That is roughly 85 times my 2027 computer revenue.

**What IonQ paid is an anchor, not proof.** IonQ paid $181.5M for Vector Atomic, a similar clock maker. That was about 5 times sales, if you take its first quarter inside IonQ ($8.7M) times four. Against its average federal contracts since 2019, about $12M a year, it was nearer 15 times. Frequency Electronics, a profitable maker of precise clocks, trades at 13.2 times. Even at 15 times, Infleqtion's clock business is worth less than $1 a share.

## Where I differ from the market, and why the market may be right

**The market's view.** Analysts have an average target of $17.88 and a lowest target of $12. They see $532M of cash, orders that doubled in a quarter, and a company with both sensors and computers in a hot sector.

**My view on revenue.** I agree on 2027: {{R('rev','Base','FY27'):m}} against $56.5M. I am lower after NASA ends: {{R('rev','Base','FY28'):m}} against $73.7M in 2028, and {{R('rev','Base','FY30'):m}} against $273.3M in 2030. The 2030 figure comes from one analyst and needs sales to rise 170% in a single year. My bull case has {{R('rev','Bull','FY30'):m}}.

**My view on losses.** I expect a loss of about {{abs(R('ni','Base','FY27')/R('sh','Base','FY27')):px2}} a share in 2027 against about $0.29. Stock pay alone was {{HQ('Stock-based compensation','2026-09-30'):m}} last quarter, more than revenue. Consensus appears to leave out part of it. My count is a little harsh the other way: awards already made are in both the share count and future cost, worth about $0.10 a share.

**Why the market may be right.**

- **Similar companies cost as much or more.** The peer median is {{C('EV / sales','peer'):x}} trailing sales and Infleqtion is at {{C('EV / sales'):x}}. IonQ trades at about 17 times next year's sales. If the sector stays this dear, my multiples are too low. At 10 times sales in the base case and 15 times in the bull case, the weighted value is still only $2.17.
- **A larger company could buy it.** Buyers have paid a lot for quantum companies with almost no sales: $1,590M for Oxford Ionics, $539M for Quantum Circuits and $306M for Lightsynq. Most of that was paid in shares, and the shares paid for the two largest have since lost about half their value or more. I found no report of a bid here. One above today's price is possible and would beat every value in my three cases. The valuation section shows how I count a sale.
- **The order run rate has changed.** If the last two quarters of awards repeat every year, my 2028 is too low.

**What the price assumes.** Suppose the operating margin reaches 25% in ten years, like a strong instrument company. Revenue must then grow {{REV(2)['g']:p}} a year for ten years, to {{REV(2)['rev']:m}}. At a 35% margin it must still grow {{REV(4)['g']:p}} a year. Of US companies this small, 5% grew faster than 35% a year after inflation for ten years, and 2% faster than 45%. That record leaves out the companies that failed. My base case grows about 22% a year and my bull case about 38%.

![Growth needed to justify today's price at different final margins](charts/reverse.png){3.8}

## If the future arrives: atoms that keep time, steer ships and compute

Suppose GPS becomes unreliable, and ships, aircraft and data centres carry optical clocks and quantum sensors. Suppose neutral atoms also become one of the few kinds of quantum computer that work. Infleqtion takes 5% of the computing market that McKinsey expects in 2035. It also takes 10% of the sensing market, at the top figure of $10B that the company itself quotes.

| If it happens | |
|---|---|
| Revenue in 2036 | {{FR('rev'):m}} |
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px2}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the bet you are looking for, but the price already charges for it.** Today's price needs about a {{FR('odds'):p}} chance of this outcome. I give it {{FR('me'):p}}. My reasoning has two steps. There is about one chance in four that quantum computing is a market of this size by 2036, because no machine yet does useful work better than a normal computer. Then there is about one chance in twelve that this company takes such a share of both, with a dozen funded rivals. History agrees: 2% of companies this small grew faster than 45% a year for ten years after inflation, and this needs {{FR('gr'):p}}. My odds lift fair value from {{V('val','W'):px2}} to {{FR('vme'):px2}}. At 4% it would be {{.04*FR('pv')+.96*V('val','W'):px2}}, and at 10% {{FR('v10'):px2}}.

**The technical lead is thin.** A logical qubit is a group of atoms that protects one piece of information from errors. The company's headline result is 30 of them, linked together. In the published paper, 39 of 88,218 runs passed the checks. The method finds errors but does not correct them. DARPA runs a programme that tests such claims. It lists Atom Computing, for up to $300M, and QuEra. It does not list Infleqtion, though absence is not proof of rejection.

**What would raise my odds in two to three years:** real error correction on 100 logical qubits, a place in the DARPA programme, machine orders above $30M from a company and not a public body, and a clock order in the hundreds.

## The business

**What it sells.** Infleqtion uses lasers to hold and cool atoms. The same skill makes clocks, radio receivers, motion and gravity sensors, and quantum computers. Governments were {{HA('Share of revenue from governments','2025-12-31'):p}} of sales in 2025 and 89% last quarter.

| Driver | Now | What I assume in the base case |
|---|---|---|
| Optical clocks | About $225,000 each, per the chief executive. No volume disclosed; I estimate about 15 a year at most | {{R('tk_n','Base','FY31'):n}} clocks at {{R('tk_p','Base','FY31')*1000:n}} thousand dollars in 2031, {{R('tk_n','Base','FY36'):n}} at {{R('tk_p','Base','FY36')*1000:n}} thousand in 2036 |
| New defence clock and sensor orders | None signed | Up to $24M in 2031, counted at a {{K('ar_p'):p}} chance |
| NASA gravity sensor | $40.1M signed, about $17.5M left by my estimate | {{R('nasa_c','Base','FY27'):m}} in 2027, then zero. {{K('no_p'):p}} of the $12.8M of options is used |
| Next flight sensor programme | Not signed. NASA plans to fly in 2030 | Counted at a {{K('fo_p'):p}} chance |
| UK radio direction finder | About $12M, won in October | Spread to 2029 |
| Illinois and UK computers | About $10M and $18M | Delivered by 2029 |
| Further computers | None signed | {{R('qc_n','Base','FY31'):n1}} a year at {{R('qc_p','Base','FY31'):m}} in 2031, {{R('qc_n','Base','FY36'):n1}} at {{R('qc_p','Base','FY36'):m}} in 2036 |

**NASA is not the prize it looks like.** The contract earned about 33% before shared cost, because much of the money passes to subcontractors. If NASA paid $14M a year for good, my base value would rise by only about $0.02.

**Competition.** In clocks: Vector Atomic (IonQ), Frequency Electronics, Microchip and AOSense. In neutral-atom computers: QuEra, Atom Computing and Pasqal.

**Management and control.** Matthew Kinsella has been chief executive since April 2024. Four things worry me. A director's firm sold about $256M of stock in May, starting on the day the Commerce letter was announced. Kinsella sold about $13M in the same week. The company corrected its 2024, 2025 and early 2026 accounts in August. And it has not yet paid over $28.3M of tax withheld from staff, although it had said it would do so last quarter.

## Growth, margins and cash

- **Gross margin will look poor again in March.** I expect about {{(R('gp','Base','FY26')-3.581)/(R('rev','Base','FY26')-32.594):p}} for the fourth quarter, or {{(R('gp','Base','FY26')-3.581+.18*(R('sbc','Base','FY26')-31.296))/(R('rev','Base','FY26')-32.594):p}} before stock pay.
- **2028 is the test.** NASA falls away and base revenue grows only {{R('rev','Base','FY28')/R('rev','Base','FY27')-1:p}}. In the bear case it falls {{1-R('rev','Bear','FY28')/R('rev','Bear','FY27'):p}}.
- **Direct cost has to fall a lot.** Management wants a 50% to 60% gross margin on sensors and gives no date. I have direct margins of {{1-R('v_se','Base','FY31'):p}} for clocks and sensors and {{1-R('v_co','Base','FY31'):p}} for computers in 2031, before shared production cost.
- **Spending is about twice what the business can carry.** R&D and administration before stock pay run at about $95M a year. Even at a 50% gross margin, that needs about $190M of revenue. In the base case the board reviews this after the 2028 qubit goal. It cuts computing research by about 30% and administration by about 15%. The company has not shown that discipline yet: this cost rose 41% from the first to the third quarter.
- **The cash lasts in every case.** The low point is {{min(R('cash','Base','FY33'),R('cash','Base','FY34'),R('cash','Base','FY35'),R('cash','Base','FY36')):m}} in the base case. That includes $100M from the Commerce Department, which is not signed. Without it, the company would need to raise money around 2033.

![Revenue by business in the base case](charts/revenue.png){4.8}

| Base case, calendar years | 2025 actual | 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating profit | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

**The $100M from Washington is a share sale, not a grant.** The Commerce Department would buy at 85% of the lower of two closing prices. That is about 12.6M new shares at $9.36, or 18.6M at the 24 November price of $6.34. The letter was announced in May and is still unsigned. Only part of the money comes up front. The rest depends on milestones, although all the shares are issued on day one. I assume $40M in 2027 and $20M a year to 2030. It counts in the share price paths and the sale value, not in the cash flow values. Without it, the weighted value falls by about $0.03.

**Earn-outs are small.** Insiders have none left. The sponsor's 1.5M shares vested in April. The sellers of SiNoptiq could get 0.5M shares, which the company calls not probable. I leave those out.

## Valuation and scenarios

I start with the chance of a sale. In the base case it is {{K('sale_p'):p}}. The rest is split equally between a ten-year cash flow model and a year-five value. In the bear case the rest is split between the year-five value and a break-up at the end of 2030. Sale and break-up are different outcomes, so neither is counted twice. Stock pay counts as a real cost. The discount rate is {{K('wacc'):p1}}, about 7 points over the 10-year Treasury.

| Value per share today | Bear | Base | Bull |
|---|---|---|---|
| Sale of the whole company at the end of 2028 | {{(K('sale_v','Bear')-K('sale_c','Bear')+R('cash','Bear','FY28')+K('other_claims','Bear'))/R('sh','Bear','FY28')/(1+K('wacc','Bear'))**(739/365):px2}} | {{V('cust','Base'):px2}} | not used |
| Break-up at the end of 2030 | {{(K('bu_s','Bear')*R('rev_sens','Bear','FY30')+K('bu_g','Bear')*R('rev_gov','Bear','FY30')+R('cash','Bear','FY30')-K('bu_c','Bear')+K('other_claims','Bear'))/R('sh','Bear','FY30')/(1+K('wacc','Bear'))**(1469/365):px2}} | not used | not used |
| Ten-year cash flow | not used | {{V('dcf','Base'):px2}} | {{V('dcf','Bull'):px2}} |
| Year-five sales multiple | {{V('pvexit','Bear'):px2}} | {{V('pvexit','Base'):px2}} | {{V('pvexit','Bull'):px2}} |
| **Weighted** | {{V('val','Bear'):px2}} | {{V('val','Base'):px2}} | {{V('val','Bull'):px2}} |

**Why the base methods disagree.** The year-five value is {{V('pvexit','Base')/V('dcf','Base'):n1}} times the cash flow value. A buyer in 2031 pays {{K('exit_s5'):n1}} times sales for growth that has not yet earned anything. My own peers would give 3.8. The cash flow model charges for ten years of losses and sees little profit after them. I think the truth lies between them. A 2031 buyer at my multiple would earn only about {{(V('p10','Base')/V('p5','Base'))**.2-1:p}} a year to 2036, so if anything the multiple is kind.

**What a sale is worth.** A buyer pays for the business plus the cash that is left on the day, not today's cash. I use $300M for the business in the base case and $150M in the bear case. The four deals above, with Vector Atomic, have a middle price of about $410M at signing and $260M at today's share prices, after the cash in each target. I take off $60M for closing costs and losses until closing. About 5% of listed US companies are bought in a typical year, or 23% over five years.

| | What happens | Revenue 2031 | EBITDA before stock pay 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | NASA ends with little to follow. The Army fields the rival clock. Rivals win the public computer orders. Spending is cut by more than half from 2029. Computing closes in 2030 and the rest is sold, unless a buyer comes first | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Clocks and radio sensors grow into a small instrument business. Three computers every two years go to national laboratories. Computing research is cut after 2028. The company covers its cash running costs from about 2034 | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | A defence programme fields the clock. 100 logical qubits arrive a year late. Larger machines sell | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: the end of NASA has a date, the main clock contract is already gone, and gross profit has just turned negative. Bull at {{V('prob','Bull'):p}} is generous. Only 5% of companies this size have grown that fast. I give more than three times that rate because of the cash and the new orders. With the big idea, that makes 20% for bull or better. At odds of 25/45/30 the value is {{.25*V('val','Bear')+.45*V('val','Base')+.30*V('val','Bull'):px2}}. At 50/40/10, nearer to history, it is {{.5*V('val','Bear')+.4*V('val','Base')+.1*V('val','Bull'):px2}}.

**What moves the answer.** All figures are weighted value per share, against {{V('val','W'):px2}} as modelled.

| One change | Weighted value |
|---|---|
| Year-five multiples of 10 times sales (base) and 15 times (bull) | $2.17 |
| Twice as many further computers sold | $2.26 |
| Discount rate of 10% | $1.88 |
| Chance of a sale of 50%, or none | $1.72 or $1.38 |
| R&D and administration 20% lower, or 20% higher, by 2029 | $1.73 or $1.37 |
| The formula without the adjustment for similar companies | $1.42 |
| Everything kind together: 20% lower costs, twice the computers, 10 and 15 times sales, 10% rate, odds of 25/45/30, a 50% chance of a sale at twice the price | $5.50 |

**One judgment helps the company.** The base margin steps from {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} in 2036 to {{K('tm'):p}} the year after. At 8% the base cash flow value is only $0.06.

![Free cash flow and net cash by scenario](charts/cash.png){3.9}

## Catalysts and entry

- **31 December 2026:** a patent licence from Wisconsin can lose its exclusivity if no quantum computing product is on sale. The company has not said whether it meets the test.
- **Any day:** winners of Project Farseer, a defence purchase of portable clocks worth up to $200M in total. This matters most for sensors.
- **About March 2027:** fourth-quarter results and first 2027 guidance. I expect about ${{R('rev','Base','FY26')-32.6:n1}}M of revenue in the quarter.
- **First half of 2027:** the price paid for Rydberg Technologies becomes known.
- **30 December 2027:** the NASA contract ends.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its April high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It rose about a third in the last month. My start-buying range is below any price it has ever traded at.

## Main risks

**If I am right, what went wrong for holders (the bear case, written from 2031).** NASA did not extend. The Army chose the other clock. The 100-logical-qubit machine came late, and Atom Computing and QuEra took the public orders. Management kept spending until 2028 to protect the story. Revenue fell to about {{R('rev','Bear','FY30'):m}}. The stock then traded near the cash that was left.

**If I am wrong, it will look like this.** A defence buyer orders hundreds of clocks in 2027. Or a larger quantum company pays a high price in shares. The stock moves about 9% on an average day and 14% of its shares are sold short, so a good headline can lift it sharply.

**What would change my mind.** One order of 100 or more clocks at $150,000 or more each. Two computer orders of $20M or more in a year from new buyers. Gross margin before stock pay above 40% for two quarters with NASA a smaller part of sales.

**If you own it, sell triggers are:** gross margin before stock pay below 5% in the March report (worse than I expect), no NASA follow-on by September 2027, or spending above $115M a year without new orders to match.

## What I could not verify

- **Revenue by business.** The split into clocks, government research and computers is mine. So are clock volumes.
- **About $15M of signed work.** I can match at most $36M of the $51.2M to named contracts. Little of it is due after 2027.
- **The Rydberg price.** I assume $30M, half in shares. At $60M the weighted value falls by about $0.05.
- **Older quarters.** Figures for 2023 and the last quarter of 2024 come from a data site, not a filing. I built the history by hand, because the company's data file mixes in the shell company it merged with.
- **Contract details.** Neither UK award states an end date. The Illinois price comes from a call. The cost of a clock or a computer is not disclosed.
- **Tax losses.** No study has been done on whether past losses can still be used. I cut them by a third.

_(Model: model.xlsx. Inputs and sources: Inputs and Sources tabs. The split by business is on the Split tab, deals on Sale, contracts on Contracts, and the tests above on WhatIf. This is research, not personal advice.)_
