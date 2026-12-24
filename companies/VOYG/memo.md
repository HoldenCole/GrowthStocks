# Voyager Technologies (VOYG): growth it bought, a station nobody has funded, $862M of notes

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that the big idea works. Confidence: medium that the stock is overpriced, low on the exact value. Two of my three cases are worth almost nothing, and most of the value sits in one good case. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $5 to $13. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}.

**The base case rests on one judgment.** The cash flows do not cover the notes, so all of the base value is what a buyer pays in 2031. I use 15x EBITDA before stock pay, on the average of the 2031 and 2036 margins. That equals {{K('ex5_core','Base'):x}} sales, or 1.3x with the station. At 15x the EBITDA of 2031 alone, the base is worth $0.25 and the weighted value is $6.84. At 1.75x sales, my first choice, $1.91 and $8.27.

**Why avoid and not watch?** The price must fall {{1-ZV('start',2)/price:p}} to reach even the top of my start-buying range. NASA's station award, expected about 15 April 2027, could change the picture, but a second contest then decides who builds.

**One share count, used everywhere.** I use {{shares:n1}}M shares and a market value of {{mktcap:m}}. The legal count is 62.1M. I take off 4.7M shares that Voyager has already paid for and gets back by November 2030, and add options and stock units. The $862.5M of notes are debt, less {{508.3:m}} of cash outside the station.

{{BUYZONE}}

## The case in five points

1. **Most of the growth was bought.** Third-quarter sales rose 124%. Without the Moon lander maker Astrobotic they rose 45%. Without two other purchases they rose about 13%, and over nine months they fell about 10%. The last two figures are my estimates.
2. **Sales barely cover their direct cost.** Gross margin was {{HQ('Gross profit','2026-09-30')/HQ('Total revenue','2026-09-30'):p1}} in the third quarter, against guidance of about 17%. The fourth-quarter guide went from the mid-20s to the mid-teens in six months.
3. **Orders are the good news.** Defence and space orders were $329M in twelve months, against about $192M of sales without Astrobotic. Firm contracts due in 2027 are $335M. But only {{390.3:m}} of the {{HQ('Backlog','2026-09-30'):m}} backlog is funded.
4. **The station needs about $2.4B to $2.9B more.** It costs $2.8B to $3.3B, and about $370M has been spent. NASA wrote in March 2026 that it "cannot even afford one" station.
5. **The notes come due before the profits.** $460M falls due in November 2030. In my base case EBITDA before stock pay has only just turned positive by then.

![Value per share by scenario against today's price](charts/value.png){2.7}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is $39. Buyers see missile defence orders, Moon landers and a private space station.

| | Consensus | My base | My bull |
|---|---|---|---|
| Revenue 2027 | $519M | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Revenue 2028 | $956M | {{R('rev','Base','FY28'):m}} | {{R('rev','Bull','FY28'):m}} |
| Revenue 2030 | $2.4B | {{R('rev','Base','FY30'):m}} | {{R('rev','Bull','FY30'):m}} |
| EBITDA before stock pay, 2027 | -$1M | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Bull','FY27'):m}} |
| Operating profit 2027 | -$91M | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Bull','FY27'):m}} |
| Operating profit 2030 | $192M | {{R('ebit','Base','FY30'):m}} | {{R('ebit','Bull','FY30'):m}} |

**Part of the gap is not a real disagreement.** The company's own plan is about $550M of revenue in 2030 without Astrobotic or the station. Consensus is four times that. It must include the station or more purchases. I keep the station out of these lines and value it separately. Only three to seven analysts forecast 2028 and later. The EBITDA figure is weak evidence: the data service does not say if it includes the station or is before stock pay.

**The real gaps are three.**

- **Core growth.** The company says at least 25% in 2027. I have {{R('rev_def','Base','FY27')/R('rev_def','Base','FY26')-1:p}}. Firm contracts due in 2027 are $335M for the whole company, and my base earns all of them. New orders bring the total to {{R('rev','Base','FY27'):m}}. My bear case has {{R('rev','Bear','FY27'):m}}, because a lost lander delays part of the firm work. The gap opens later: I expect growth to slow, and consensus nearly doubles sales in 2028.
- **Margin.** The company wants a gross margin of 30% to 35% by 2030. My base reaches {{R('gp','Base','FY30')/R('rev','Base','FY30'):p}} in 2030 and {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} in 2036.
- **Break-even.** The company says EBITDA turns positive in the fourth quarter of 2027. My base gets there in 2030, about two years late. My bull case is on time.

**Why the market may be right.**

- Part of the low margin comes from building a plant ahead of orders. If the Pueblo plant fills in 2027, margins could jump.
- Production of the Next Generation Interceptor could bring Voyager about $1B over five or more years. Management said an early order could come by the end of 2026.
- Outside investors have paid a much higher price for Starlab than my own estimate (see the Starlab section).

**How sure of the bull case must you be?** Even with no bear case, the price needs {{(price-V('val','Base'))/(V('val','Bull')-V('val','Base')):p}} odds. I give {{V('prob','Bull'):p}}.

![Revenue in my three cases against analyst consensus](charts/scenarios.png){2.5}

**What the price needs.** At a 20% operating margin, sales must grow about {{REV(4)['g']:p}} a year for ten years, to {{REV(4)['rev']:m}}. At a good defence contractor's margin of 10% to 12.5% they must grow {{REV(2)['g']:p}} to {{REV(1)['g']:p}}. Fewer than one in thirteen US companies this small has grown that fast. My base value of the station is already taken off the price here.

## If the future arrives: the arsenal and the outpost

Suppose three things happen by 2036. America builds interceptors by the thousand, and Voyager makes their motors and steering. Its landers fly to a Moon base about once a month. Starlab has replaced the present station and is full. I count {{FR('rev'):m}} of revenue:

- **Defence and space, $2.6B.** About 1.7 times my bull case.
- **Moon, $2.0B.** A tenth of a market of about $20B a year, the same market I use for Intuitive Machines and Firefly.
- **Station, $1.4B.** The company's $4B a year, times the 35% I expect Voyager to own after raising the money.

| If it happens | |
|---|---|
| Share price in 2036; times your money | {{FR('px'):px}}; {{FR('x'):x}} |
| Return a year; growth in sales it needs a year | {{FR('ret'):p}}; {{FR('gr'):p}} |
| Worth today; chance the current price needs | {{FR('pv'):px}}; {{FR('odds'):p}} |

**This is the real bet.** Today's price needs roughly a {{FR('odds'):p}} chance of this. I give it {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% the value is {{FR('v10'):px}}. My three cases leave this outcome out. Firefly and Intuitive Machines get 5% each, for one or two bets. Voyager needs three to win at once.

**What would raise my odds by 2029.** NASA signs Starlab at above $350M per astronaut-year, interceptor production orders pass $300M a year, and two landers land upright.

## The business

| Business | Q3 2026 sales | What it is | Quality |
|---|---|---|---|
| Defence and space | {{HQ('Revenue: Defence and space technology, without Astrobotic','2026-09-30'):m}} | Small rocket motors and steering for interceptors, electric thrusters for satellites, space hardware | Strong orders. Many fixed-price contracts, and $16M of cost overruns in nine months |
| Moon landers | {{HQ('Revenue: Moon landers: Astrobotic (from 10 July 2026)','2026-09-30'):m}} | Astrobotic, bought in July 2026 for about $275M | Its only flight failed in January 2024. Came with $54M of expected contract losses |
| Starlab | none | 61.1% of a planned private space station | Not built. Launch planned for 2029, slipped from 2027 |

**Defence.** The largest programme is the Next Generation Interceptor, built by Lockheed Martin. It brought about $47M of sales in 2025 and is flat in 2026. First fielding has moved to about 2030. The new growth comes from space-based interceptors and other missile motors. Voyager won $84M of Golden Dome work in the second quarter alone, about 60% of it for space-based interceptors. The Space Force gave twelve prime awards for these interceptors, worth up to $3.2B together ([list](https://www.airandspaceforces.com/space-force-reveals-space-based-interceptor-awards-golden-dome/)). Voyager is not on the list. Its five Golden Dome customers are not named. I treat it as a supplier to some of the twelve, and I expect few of them to be kept.

**I count about 60% of management's hope of $1B from the big interceptor.** A 2021 estimate put the whole production phase near $2.3B.

**Moon.** Signed work was $347M in September, and NASA added a $160M lander on 21 December. I have {{R('rev_lun','Base','FY27'):m}} in 2027, against $150M to $200M from the company. After that I assume {{R('aw_n','Base','FY29'):n}} new delivery a year, slightly below Firefly and Intuitive Machines, because Astrobotic has not landed yet. Its lander margin reaches only {{1-R('ln_c','Base','FY31'):p}} in 2031, the same as my figure for Intuitive Machines.

Eight companies share NASA's new contract. It has a ceiling of $10B over ten years, and nothing in it is promised. My three forecasts must fit inside it.

| New awards, 2027 to 2036 | Base | Bull |
|---|---|---|
| Intuitive Machines | $2.3B | $4.5B |
| Firefly | $2.4B | $4.5B |
| Voyager | {{R('aw_v','Base','FY27')+R('aw_v','Base','FY28')+R('aw_v','Base','FY29')+R('aw_v','Base','FY30')+R('aw_v','Base','FY31')+R('aw_v','Base','FY32')+R('aw_v','Base','FY33')+R('aw_v','Base','FY34')+R('aw_v','Base','FY35')+R('aw_v','Base','FY36'):m}} | {{R('aw_v','Bull','FY27')+R('aw_v','Bull','FY28')+R('aw_v','Bull','FY29')+R('aw_v','Bull','FY30')+R('aw_v','Bull','FY31')+R('aw_v','Bull','FY32')+R('aw_v','Bull','FY33')+R('aw_v','Bull','FY34')+R('aw_v','Bull','FY35')+R('aw_v','Bull','FY36'):m}} |
| All three, as share of $10B | {{(2270+2412.6+R('aw_v','Base','FY27')+R('aw_v','Base','FY28')+R('aw_v','Base','FY29')+R('aw_v','Base','FY30')+R('aw_v','Base','FY31')+R('aw_v','Base','FY32')+R('aw_v','Base','FY33')+R('aw_v','Base','FY34')+R('aw_v','Base','FY35')+R('aw_v','Base','FY36'))/10000:p}} | {{(4526.5+4461.1+R('aw_v','Bull','FY27')+R('aw_v','Bull','FY28')+R('aw_v','Bull','FY29')+R('aw_v','Bull','FY30')+R('aw_v','Bull','FY31')+R('aw_v','Bull','FY32')+R('aw_v','Bull','FY33')+R('aw_v','Bull','FY34')+R('aw_v','Bull','FY35')+R('aw_v','Bull','FY36'))/10000:p}} |

The three bull cases cannot all come true. I cut Voyager's bull awards so that they fit beside the other two base cases, with a fifth left for the other five holders.

**Control.** The chief executive holds 62% of the votes. The president sold half of their directly held shares at about $43 in August. In November they were granted 1.0M stock units and 1.5M options. I found no insider buying.

## Starlab: a real option, but the money is missing

I take the station out of every other number here. Partners own 38.9% of it, its cash of $45M can only pay its own bills, and its lenders have no claim on Voyager.

**What it earns depends on what NASA will pay per astronaut-year.** Starlab has published no price. The company's framework is $4B of sales and $1.5B of cash flow a year. My reading is that this needs about $500M per crew-year.

| NASA money for low orbit, a year | $1.0B (its 2022 plan) | $1.5B | $2.1B | $3.0B (all, now) |
|---|---|---|---|---|
| Less crew and cargo flights | $950M | $950M | $950M | $950M |
| Left per crew-year, for four people | $13M | $138M | $288M | $513M |

**The company's price needs NASA to keep spending everything it spends on the present station.** NASA planned to cut that by about $1.3B to $1.8B a year. In my base case investors need about $270M per crew-year just to get their money back. So at the price NASA can afford, the station should not be built.

| | Bear | Base | Bull |
|---|---|---|---|
| First NASA award, about April 2027 | {{K('sl_a','Bear'):p}} | {{K('sl_a','Base'):p}} | {{K('sl_a','Bull'):p}} |
| Then chosen to build | {{K('sl_b','Bear'):p}} | {{K('sl_b','Base'):p}} | {{K('sl_b','Bull'):p}} |
| NASA pays the high price ({{K('sl_ph','Base'):m}}) | {{K('sl_q','Bear'):p}} | {{K('sl_q','Base'):p}} | {{K('sl_q','Bull'):p}} |
| Then the rest of the money is raised | {{K('sl_c','Bear'):p}} | {{K('sl_c','Base'):p}} | {{K('sl_c','Bull'):p}} |
| Launch and start-up work | {{K('sl_d','Bear'):p}} | {{K('sl_d','Base'):p}} | {{K('sl_d','Bull'):p}} |
| **A working station** | **0%** | **{{K('sl_a','Base')*K('sl_b','Base')*K('sl_q','Base')*K('sl_c','Base')*K('sl_d','Base'):p}}** | **{{K('sl_a','Bull')*K('sl_b','Bull')*K('sl_c','Bull')*K('sl_d','Bull'):p}}** |
| Launch year | {{K('sl_ly','Bear'):s}} | {{K('sl_ly','Base'):s}} | {{K('sl_ly','Bull'):s}} |
| Worth per Voyager share | {{(K('other_claims','Bear')-K('oc_core','Bear'))/shares:px}} | {{(K('other_claims','Base')-K('oc_core','Base'))/shares:px}} | {{(K('other_claims','Bull')-K('oc_core','Bull'))/shares:px}} |

**The weighted chance of a working Starlab is about {{.45*K('sl_a','Base')*K('sl_b','Base')*K('sl_q','Base')*K('sl_c','Base')*K('sl_d','Base')+.2*K('sl_a','Bull')*K('sl_b','Bull')*K('sl_c','Bull')*K('sl_d','Bull'):p}}.** In the base case the money comes only if NASA pays the high price. In the bull case it comes at either price. The first award is the easy step. The money is the hard one. The government's auditor counts $1.0B to $1.5B for all stations through 2031 and says it may support only one. Voyager's plan needs about $1B of advance payments from customers. It has received about $9M.

**What outside investors paid.** Outsiders bought small stakes for $82M in 2025, $7M in the first quarter of 2026, $12M in the second and $2M in the third. The filings give no price, so this is my arithmetic from the change in Voyager's stake. The 2025 money valued the venture near $630M, or about $8 per Voyager share. The second-quarter money valued it near $1.2B, or about $13. That was after NASA's March paper, so the paper did not scare these buyers. All the money together averages about $9 per Voyager share.

**I give that price a weight of {{K('sl_w','Base'):p}} in the base case.** It is the only outside price there is. But only $14M came after March, against $2.4B or more still needed. The terms are not public, and some buyers are also suppliers or customers. At full weight in the base case, the weighted value of the stock would be $8.02. With my odds and this weight, the station is worth {{(.35*(K('other_claims','Bear')-K('oc_core','Bear'))+.45*(K('other_claims','Base')-K('oc_core','Base'))+.2*(K('other_claims','Bull')-K('oc_core','Bull')))/shares:px}} a share, weighted.

**Who shares the cost and the value.** New investors must put in about $1.9B in my base case, which cuts Voyager's 61.1% to about 22% at the high price. Voyager's own risk is small: it backs the venture with up to $10M.

## Growth, margins and cash

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| of which Moon | none | {{R('rev_lun','Base','FY26'):m}} | {{R('rev_lun','Base','FY27'):m}} | {{R('rev_lun','Base','FY28'):m}} | {{R('rev_lun','Base','FY31'):m}} | {{R('rev_lun','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

History includes the station; my forecast does not. That alone improves EBITDA by about $7M a quarter.

**The next quarter is at the low end.** The company guides to $108M to $128M. I have {{R('rev','Base','Q4 FY26'):m}}. Firm contracts due in the quarter were $94M.

**Overhead is the lever.** Head office cost went from $9M to $28M a quarter in a year. I cut overhead by about a sixth in 2027 and by {{1-R('sg_a','Base','FY28')/R('sg_a','Base','FY27'):p}} more in 2028. If management does not do this, my base case is too kind.

**Cash.** Outside the station the company holds {{508.3:m}}. A bank covenant locks up at least $100M of it. The rest covers about two years at my 2027 burn of {{-R('fcf','Base','FY27'):m}}. The unused $250M credit line helps little: drawing it does not loosen the covenant, and it ends in May 2029.

**The notes.** The capped calls Voyager bought are useful. Up to $59.58 a share for the 2030 notes and $78.50 for the 2032 notes, conversion costs it no more than face value. So I count the notes as debt up to those prices, not up to $30.98 and $40.82. The earn-out for Astrobotic comes on top: up to $59M is still owed, and I count all of it, once. In the base case I let new notes refinance {{R('draw_new','Base','FY30'):m}} in 2030, which is generous for a company earning about {{R('ebitda_adj','Base','FY30'):m}} of EBITDA. New shares cover the rest, and the count reaches {{R('sh','Base','FY31'):n}}M in 2031.

![Free cash flow and net cash by scenario](charts/cash.png){2.9}

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five exit value. The discount rate is {{K('wacc'):p1}}, the same as for Intuitive Machines. Stock pay counts as a real cost. The station is added separately.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| Year-five exit, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |

**One cent means nothing left.** In bear and base, the cash flows do not cover the notes, so the cash flow value is really below zero. The exit value is above zero because a buyer pays for the business as it stands in 2031. The bull case uses 18x EBITDA on the same average margin, or {{K('ex5_core','Bull'):x}} sales. L3Harris trades at 13.9x and Lockheed at 16.0x trailing EBITDA. For 2031, my Firefly model uses 1.8x sales for defence software and 1.1x for landers.

| | What happens | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Griffin-1 is lost. NASA picks another station. Interceptor design work goes to rivals. No lender helps in 2030 | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Orders grow and Pueblo opens. Margins improve slowly. Griffin-1 lands. Starlab has one chance in three of being picked to build | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | The company keeps most of its promises: core growth above 25% a year, EBITDA break-even at the end of 2027, and defence gross margin above 30% before depreciation. NASA picks Starlab | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: the company missed its margin guide in the third quarter and cut the next one, missed on 2025 EBITDA, and owns a lander maker that has lost its only mission. Bull at {{V('prob','Bull'):p}}: it needs margins, interceptor production, a Moon landing and the station to go right together.

**What moves the value.** I ran each change separately on 24 December (tab Stress).

| One change | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| As it stands | $0.01 | $0.89 | $35 | $7.38 |
| 2031 value on that year's EBITDA only | $0.01 | $0.25 | $34 | $6.84 |
| Station worth nothing, in any case | $0.01 | $0.34 | $20 | $4.13 |
| Base station at the full price outsiders paid | $0.01 | $2.31 | $35 | $8.02 |
| NASA pays only what it can afford | $0.01 | $0.80 | $26 | $5.49 |
| Orders as in the bull case (base) | $0.01 | $8.51 | $35 | $10.81 |
| Kinder base: orders, margins, overhead | $0.01 | $14.92 | $35 | $13.69 |
| Big interceptor slips past 2031 (base) | $0.01 | $0.14 | $35 | $7.04 |
| Griffin-1 fails (base) | $0.01 | $0.35 | $35 | $7.14 |

Nothing here brings the weighted value near the price. Orders matter most in the base case. A discount rate of 10% or 13% gives $7.99 or $6.48.

**What I changed, step by step.** The first full run gave {{10.91:px2}}. I published $8.70. After an outside review it is {{V('val','W'):px2}}. Each figure is the weighted value after that step, in the order I made them.

| First version | Value | After the review | Value |
|---|---|---|---|
| First full run | $10.91 | As published | $8.70 |
| Base and bear costs cut, base margin up | $11.08 | Earn-out counted in full | $8.66 |
| Bull costs cut to break even in 2027 | $11.63 | 2027 sales cover the firm contracts | $8.65 |
| Final margins cut (base 7.5%, bull 13%) | $11.42 | 2031 multiple tied to the margin | $7.77 |
| Base 2031 multiple 1.75x sales, not 2.1x | $11.01 | Bull Moon awards fit the NASA ceiling | $7.39 |
| Bull station price $350M, not $420M | $9.89 | Base lander margin cut to 10% | $7.23 |
| Station running cost $150M higher | $8.98 | Station funding odds follow the price | $7.24 |
| Bull odds of the high price 70%, not 80% | $8.72 | Outside investors' price gets a quarter | $7.53 |
| Working capital and new-share prices | $8.70 | New shares sold at the lower prices | $7.38 |

Three station judgments took $2.29 off the first version, more than all the other steps. The verdict was Avoid throughout. The reviewer's own estimate is $10 to $12, which is also Avoid.

**Sum of the parts.** At 2.5 times next year's sales for defence and the price paid for Astrobotic, plus my station value, less net debt and the losses to break-even, the parts come to about $4 a share. High multiples and my bull station value give about $31. Low ones give nothing. At today's price you pay about $1.1B beyond the middle figure. Voyager trades at {{C('EV / sales'):x}} trailing sales, against a peer median of {{C('EV / sales','peer'):x}}. Kratos trades at 3.1x.

## Catalysts and entry

- **Any day:** a first production order for the big interceptor.
- **About March 2027:** fourth-quarter results and the 2027 guide. The test is a mid-teens gross margin.
- **About 15 April 2027:** NASA's first station awards.
- **2027:** first units from the Pueblo plant in the spring, then Griffin-1 to the Moon.

**Chart.** The stock is {{abs(T['price']/T['sma200']-1):p}} below its 200-day average and close to its 50-day average of {{T['sma50']:px}}. The low this year was {{T['lo52']:px}}. My start-buying range is below that low.

## Main risks to owning it

- **The 2030 notes.** If the business is not earning money by 2029, shareholders pay them with new shares at a low price.
- **The station** wins a first award, then runs out of money. Good headlines, little value.
- **One customer.** About 88% of sales come from the US government.
- **Betting against it is risky too.** 24% of the free float is short. The stock rose 19% on 18 December.

**It is three years on and the stock is down more than 80%. What happened?** Griffin-1 was lost in 2027. In April NASA gave Starlab a first award, the stock jumped, and then NASA chose another builder. Interceptor design work ended without production. Revenue stuck near {{R('rev','Bear','FY28'):m}}, and gross margin stayed below 10% through 2029. Free cash flow was {{R('fcf','Bear','FY27'):m}} in 2027 and {{R('fcf','Bear','FY28'):m}} in 2028. By the end of 2029 the company was selling shares at under $4, with $460M due in a year. In my bear case it raises {{R('raise_x','Bear','FY30'):m}} in 2030, mostly to repay the notes, and the share count passes {{300:n}}M.

**What would change my mind (up).** Two quarters of gross margin above 20%. A signed interceptor production contract of $100M a year or more. NASA names Starlab to build and signs a price. Griffin-1 lands upright. Any two would move weight from bear to base.

**What I would sell on, if I owned it.** A 2027 revenue guide below $440M. Fourth-quarter gross margin below 12%. No first NASA award. A Griffin-1 failure. New shares or notes sold before EBITDA is positive.

## What I could not verify

- **Whether Starlab bid.** Bids were due on 14 December. I found no public word.
- **Starlab's prices and running cost,** which are my judgments, and the price and terms outside investors paid. My figures for those come from rounded ownership shares.
- **What triggers the Astrobotic earn-out.** It is not disclosed.
- **Growth without purchases, and profit by business.** Neither is disclosed. I hold ExoTerra and Estes at their 2025 sales, and the Astrobotic margin is my estimate.
- **Management's remarks** come from third-party call transcripts. I could not load the discussion section of the third-quarter filing.
- **The $160M NASA lander award, the April date, the short interest and two old balance sheets** rest on press or data services.

_(Sources are in the Sources, Inputs, Starlab and Frontier tabs of model.xlsx, in data/research.md and in data/spot_check.md. This is research, not personal financial advice.)_
