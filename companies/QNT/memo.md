# Quantinuum (QNT): the best error rates, at a price that needs far more

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that it becomes the main supplier of useful quantum computers. Confidence: medium that the stock is overpriced, low on the exact value. Nearly all the value sits after 2032 and depends on machines nobody has built. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | n/a, half is sold in 2029 | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**What changed on 26 December 2026.** The project now takes year-five sale prices from what past companies with the same growth and margins sold for, moved part of the way toward what quantum companies fetch today. My prices were 18 times sales in the base and 24 in the bull, taken from IonQ. Both are now {{K('exit_s5','Base'):n1}}. The price paid in a sale of the company follows, from $4.0B to {{K('bu_t'):m}}. The weighted value fell from $8.26 to {{V('val','W'):px}}. The start range was $10.06 to $13.41 and is now {{ZN('start')}}. The verdict did not change, and it would be the same on my old multiples.

**How exact is this?** Not at all. Treat it as a map of what must go right. Small changes in the year the machines pay, or in the size of the market, move the value several times over. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}. {{HALF}} My base case also ends below half of today's price. The five and ten-year lines leave out the sale of the company that sits in the bear and base values.

The market values the company at about {{mktcap:m}}. Data sites that count only Class A stock (43M to 46M shares) miss 222M Class B shares, which swap one for one. I use {{shares:n1}}M, including stock units and options. The 2.4M shares issued to the US Commerce Department are already inside Class A.

{{BUYZONE}}

These ranges sit below the November low close of $27.74. The stock may never get there.

## The case in five points

1. **The technology lead is real.** Quantinuum publishes the lowest error rates of any commercial machine. In October it reported a memory error of about 5 in a million, and errors fell 12-fold with each step up in code size. That result is the company's own preprint, not yet peer reviewed.
2. **The business is tiny.** Sales over twelve months were {{ttm:m}}. It has booked one machine sale ever: $16.5M from RIKEN in early 2025. Hardware revenue in 2026 is zero. Two thirds or more of revenue is public money.
3. **The next year is well covered; the years after are not.** Firm backlog doubled to $149.4M in the third quarter. About $70M of it should turn into revenue within twelve months. (The $89.6M in the filing is nine months of new orders, not the backlog. The company said about $104M on its call and has not explained the gap.)
4. **The value sits after 2032.** In my base case the company still burns cash in 2036, even after I let the board trim research. Everything depends on when error-corrected machines do work that customers pay for, how big that market gets, and what share Quantinuum keeps.
5. **The price needs an extreme result.** In my bull case the 2029 machine is on time and the 2036 market is about three times the independent forecast. Even then a buyer today earns {{V('irr5','Bull'):p}} a year over five years and {{V('irr10','Bull'):p}} over ten. I give that case {{V('prob','Bull'):p}}. It is worth {{V('val','Bull'):px}} today.

![Value per share by scenario against today's price](charts/value.png){3.3}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $73 and the median $65. All 14 analysts are positive. Buyers see the best error rates, $1.94B of cash and a road map to a useful machine in 2029. The stock has more than doubled since 20 November.

**On the next two years we agree.** I am a little above consensus for 2027 because signed work alone would bring about $74M if nothing slips.

| | Consensus | My base | My bull |
|---|---|---|---|
| Revenue 2026 (guidance $31M to $34M) | $32.9M | {{R('rev','Base','FY26'):m}} | {{R('rev','Bull','FY26'):m}} |
| Revenue 2027 (guidance: more than double) | $66.9M | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Free cash flow 2026 | -$417M | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Bull','FY26'):m}} |
| EBITDA before stock pay, 2027 | -$364M (one broker, second hand) | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Bull','FY27'):m}} |

**We differ on the 2030s.** I found no published forecasts past 2027. There are three gaps.

- **The market.** The figure behind most stories is $850B by 2040. That is value to users. The same BCG paper puts sales by all hardware and software vendors at $1B to $2B in 2030 and $90B to $170B in 2040. Quantum Insider counts vendor sales of $1.79B in 2025, $5.4B in 2030 and $15.2B in 2035. My base case follows that path to about {{R('mk_t','Base','FY36'):m}} in 2036.
- **The date.** The company says 2029. I use 2032 as the first full year of paid work. Singapore's machine has slipped from late 2026 to spring 2027. The goal for the 2029 machine, Apollo, went from "hundreds" of logical qubits in the filing to "100+" on a December call. The company's own paper with SoftBank expects chemistry accurate enough for real use only from Lumos, the machine after Apollo, due by 2033. BCG dates "broad quantum advantage" to 2030 to 2040 and "full-scale fault tolerance" to after 2040. So the buyers in 2032 would mostly be governments, national labs and early testers, not drug makers with a proven use.
- **Cash.** Management says cash is "more than sufficient" to reach break-even around 2030. At the third quarter's pace the cash lasts under four years. My spending uses {{abs(R('fcf','Base','FY27')+R('fcf','Base','FY28')):m}} in 2027 and 2028 alone. Cash falls to {{R('cash','Base','FY28'):m}} by the end of 2028, and I assume a {{R('raise_s','Base','FY29'):m}} share sale in 2029.

**What the price needs.** To earn {{K('wacc'):p}} a year from here, the company must be worth about {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36'):m}} at the end of 2036, on my bull case share count of {{R('sh','Bull','FY36'):n}}M.

| If buyers in 2036 pay | 6x sales | 9x sales | 12x sales |
|---|---|---|---|
| Revenue needed in 2036 | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/6:m}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/9:m}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/12:m}} |
| Growth a year for ten years | {{(price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/6/ttm)**.1-1:p}} | {{(price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/9/ttm)**.1-1:p}} | {{(price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/12/ttm)**.1-1:p}} |
| Share of Quantum Insider's $18.7B for 2036 | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/6/18688:p}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/9/18688:p}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/12/18688:p}} |

Nvidia trades at 9.4x sales, ASML at 11.1x and IBM at 4.7x. My bull case reaches 27%, so 6x to 7.5x is the fairer guide. Quantinuum had under 2% of vendor sales in 2025.

**How often has anyone grown like this?** Of US companies that started with sales up to $325M, 2.1% grew faster than 45% a year for ten years. That comes from Credit Suisse's Base Rate Book. It counts only companies that lasted ten years, and it includes growth that was bought. The price needs far more than 45%. Even my base case needs {{(R('rev','Base','FY36')/ttm)**.1-1:p}} a year and my bull {{(R('rev','Bull','FY36')/ttm)**.1-1:p}}. So the base is already a rare success, not a cautious case. I keep it because sales start from almost nothing and signed work covers most of the next two years. But I give it only {{V('prob','Base'):p}} and the bear {{V('prob','Bear'):p}}.

**Why the market may be right.**

- The company kept its 2020 promise to raise quantum volume, a test of machine power, tenfold a year for five years.
- Error correction improves in steps. If each step keeps cutting errors 12-fold, useful machines could come sooner than I think.
- IBM talks of $30B a year from quantum within a decade, and McKinsey of $43B to $71B for the whole market in 2035. If they are right, the independent forecast I use is far too low.

## If the future arrives: the main supplier of useful quantum computers

Take the bull case: machines on time, a {{R('mk_t','Bull','FY36'):m}} market in 2036, and the same costs. Now give Quantinuum a quarter of that market, not a seventh. That is {{FR('rev'):m}} of revenue. This is the market size and date that my Infleqtion memo uses.

I value it with the same model as the other cases, not with a separate multiple. It gives $66 a share on cash flows and $39 on a year-five sale at 12 times sales. On the way the company sells $2.0B of new stock in 2028 at about $56 a share. The count reaches {{FR('sh'):n}}M in 2036, fewer than in the bull case, because each new share brings in more.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | more than certainty |

**The price needs more than this.** Even if this outcome were certain, it would be worth {{FR('pv'):px}} today, below the price. I give it {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 20% the value is {{FR('v20'):px}}. "Watch" would need near certainty.

**Why {{FR('me'):p}}?** I see one chance in four that the market is this big by 2036, the same as for Infleqtion. McKinsey's $43B to $71B is for 2035, and the article I can read does not say what it counts. BCG puts its $90B to $170B at 2040. Then Quantinuum must hold a quarter of it against IBM, Google, IonQ and PsiQuantum. I give that one in five. Infleqtion gets one in twelve for 5% of it plus a win in sensors, because its computers are further behind. All of this is judgment. The {{FR('me'):p}} came out of the bull case, so nothing is counted twice.

**What would raise my odds by 2029.** Sol ships in 2027 with the promised error rate. Someone shows magic states that improve with code size; that is a step full error correction needs, and nobody has shown it. A customer signs for an Apollo machine at $200M or more. The US defence research agency moves Quantinuum into its final stage. A paying customer solves a useful problem that ordinary computers cannot.

## The business

| Line | Last twelve months | What it is | Quality |
|---|---|---|---|
| Machines sold | none | Helios-class systems. One is being installed in Singapore, one is sold to Oracle for late 2027 | Lumpy. Prices not disclosed |
| Cloud, research and support | {{ttm:m}} | Paid access to three machines in Colorado, government research, software | 75% adjusted gross margin in the third quarter, before stock pay and amortization |

**What a machine sells for.** The finance chief puts the "system value" of a Helios in the "high tens of millions" of dollars and Apollo "well north of hundreds of millions". That is what a machine may bring in by cloud or sale, not a price list. Rival sales cluster lower: IonQ sold one to South Korea for $33M and QuEra one to Japan for about $41M. The Oracle order and others signed with it came to $75M at most. I use {{R('pre_p','Base','FY27'):m}} for a Helios, rising to {{R('pre_p','Base','FY32'):m}}, and {{K('ap_p'):m}} for an Apollo.

**What it costs is not disclosed.** The company moved $8.1M of cost into inventory for one unfinished machine. Early build costs run through research spending, so past margins flatter the business. The company aims for more than 50% gross margin over time. My base ends at {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} in 2036.

**Rivals are many and well funded.** IonQ expects over $500M of revenue this year, partly bought. IBM has a $10B plan and its own machine due in 2029. IonQ, IBM, Microsoft, PsiQuantum, Atom and Diraq are already in the last stage of the US defence programme, worth up to $300M each. Quantinuum is one stage behind.

**Ordinary computers keep improving.** In January researchers reported solving a standard model of the nitrogen-fixing enzyme, long quantum chemistry's showcase, on ordinary machines. BCG said its own early forecasts "proved optimistic".

**Control.** Honeywell holds 124.6M shares, 47% of the votes, and all of them are registered for resale. That is almost three times the freely traded Class A count. Honeywell plans to explain what it will do early in 2027. Cambridge Quantum Holdings, linked to founder Ilyas Khan, held 82.9M shares at the listing, about 31%. The lock-ups ended on 2 December. Directors and officers bought $24.7M of stock at the $60 listing price. The chief executive sold $1.3M in December under a plan set in September.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){3.2}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| New Helios and Sol orders delivered | none | none | none | {{R('pre_n','Base','FY28'):n1}} | {{R('pre_n','Base','FY31'):n1}} | {{R('pre_n','Base','FY36'):n1}} |
| Error-corrected machines sold | none | none | none | none | none | {{R('ap_u','Base','FY36'):n1}} |
| Error-corrected machines rented out | none | none | none | none | none | {{R('fl_n','Base','FY36'):n1}} |
| Share of all vendor sales | 1.7% | {{R('mk_s','Base','FY26'):p1}} | {{R('mk_s','Base','FY27'):p1}} | {{R('mk_s','Base','FY28'):p1}} | {{R('mk_s','Base','FY31'):p1}} | {{R('mk_s','Base','FY36'):p1}} |
| Cash R&D | {{HA('Research and development','2025-12-31'):m}} | n/a | {{R('rd_d','Base','FY27'):m}} | {{R('rd_d','Base','FY28'):m}} | {{R('rd_d','Base','FY31'):m}} | {{R('rd_d','Base','FY36'):m}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

The Oracle machine, in signed backlog, adds {{R('bk_m','Base','FY27'):m}} in 2027 and is not in the orders row.

**Backlog.** The filing expects 47% of the $149.4M within a year, 83% within two and 94% within three. I take {{R('bk_s','Base','FY27')+R('bk_m','Base','FY27'):m}} of it in 2027 and {{R('bk_s','Base','FY28')+R('bk_m','Base','FY28'):m}} in 2028. New contracts must then replace it.

**Research spending is the main cost, and success does not make it small.** Without stock pay it runs at about $282M a year. IBM and others will not stop, so I take the core to $330M a year in 2029. When Apollo misses 2029, the board in my base trims 15% of research and about 10% of overheads. I add 12% of error-corrected sales on top.

**Two uses of cash are easy to miss.** The company pays the tax when staff shares vest: $131M in nine months, and about {{R('buyback','Base','FY27'):m}} a year from here in my numbers. Free cash flow leaves that out. It also owes $10M a year for ten years on a licence. I count that as debt.

**The tax agreement matters most in a sale.** Former owners receive 85% of certain cash tax savings, "several billions of dollars" over about 25 years by the company's estimate. While the company carries on, I count neither the savings nor the payments. A change of control is different. The prospectus says it brings "an immediate cash payment" for the expected future savings, which "could amount to billions of dollars". I take {{K('tra_p','Base'):p}} of the equity price off each sale in the model. That rate is my estimate.

**Stock units** not yet vested are in my share count and in future stock pay. That costs about $0.20 to $0.40 a share.

![Free cash flow and net cash by scenario](charts/cash.png){3.3}

## Valuation and scenarios

I give equal weight to a cash flow value and a year-five sale of the shares at a multiple of sales. In the bear case half the weight is a sale of the company at the end of 2029, and half is carrying on. In the base case there is a {{K('sale_p','Base'):p}} chance that a larger group buys the company by the end of 2028. About 5% of listed US companies are bought each year, and Honeywell wants cash for its stake. The discount rate is {{K('wacc'):p}}, the same as for Infleqtion, the other quantum company in this project. Stock pay counts as a real cost.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Company sold, after the tax payment | {{V('cust','Bear'):px}} | {{((K('bu_t','Base')+R('cash','Base','FY28')-R('debt','Base','FY28')+K('other_claims','Base')-K('bu_c','Base'))*(1-K('tra_p','Base'))/R('sh','Base','FY28')/(1+K('wacc'))**(739/365)):px}} | n/a |
| Cash flows on the full market curve | n/a | {{((V('cust','Base')*(1+K('sale_p','Base'))/2-K('sale_p','Base')*((K('bu_t','Base')+R('cash','Base','FY28')-R('debt','Base','FY28')+K('other_claims','Base')-K('bu_c','Base'))*(1-K('tra_p','Base'))/R('sh','Base','FY28')/(1+K('wacc'))**(739/365)))*2/(1-K('sale_p','Base'))):px}} | {{V('cust','Bull'):px}} |
| Year-five sale, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Standard cash flow model (not used) | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |

**Why the two methods differ.** In 2031 buyers pay {{K('exit_s5','Base'):n1}}x sales in both cases. A formula fitted on 1,864 past prices gives 7.6x for my growth and margins. Five quantum companies sell at 4.6 times what it gives for them. In the past about a third of such a gap lasted, so I add 26%, the most the method allows. **The band is very wide.** Quantinuum still loses money in 2031 in both cases, and half of past companies like that sold between 5.8x and 15.6x. That range alone moves the weighted value from about $4.25 to $6.65. My own cash flows support about 10x and 12x. If you trust only cash flows, the base case is worth {{((V('cust','Base')*(1+K('sale_p','Base'))/2-K('sale_p','Base')*((K('bu_t','Base')+R('cash','Base','FY28')-R('debt','Base','FY28')+K('other_claims','Base')-K('bu_c','Base'))*(1-K('tra_p','Base'))/R('sh','Base','FY28')/(1+K('wacc'))**(739/365)))*2/(1-K('sale_p','Base'))):px}}.

**What a buyer pays.** Base: {{K('bu_t'):m}} for the technology, contracts and staff, plus the cash left. That is my own 2031 value for the business, taken back three years, plus a premium. It looks low beside PsiQuantum at about $7B. At $4.0B, as before, the weighted value would be about $5.60. Each $1B more adds about $0.60 to the base. Bear: $0.9B, a third of IQM's market value today. After the tax payment holders get about $8.60 and $4.00 a share.

**Why not the standard model.** It lets growth start at 20% at most after 2036, when the base market is still growing about 65%. I follow the market curve to 2051 instead.

| | What happens | Revenue 2031 | Revenue 2036 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Apollo slips past 2032. Ordinary computers keep winning. The board halves spending. Half the weight is a sale in 2029, half is carrying on as a small government supplier | {{R('rev','Bear','FY31'):m}} | {{R('rev','Bear','FY36'):m}} |
| Base ({{V('prob','Base'):p}}) | Useful machines two years late. The market follows the independent forecast. Quantinuum wins {{K('ft_sh','Base'):p}} of the error-corrected part, and the board trims costs | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Apollo on time in 2029. The market reaches {{R('mk_t','Bull','FY36'):m}} in 2036. Quantinuum wins {{K('ft_sh','Bull'):p}} | {{R('rev','Bull','FY31'):m}} | {{R('rev','Bull','FY36'):m}} |

**Why these odds.** I start from one view of the market. There is one chance in four that vendors sell $57B or more in 2036. I give Quantinuum about 60% to be one of the two or three leaders then. That makes 15%: {{V('prob','Bull'):p}} for the bull and {{FR('me'):p}} for the big idea. The bear has {{V('prob','Bear'):p}}, because a needed step is still unproven, ordinary computers keep taking the best problems, and at least eight funded rivals chase the same buyers. Of my three cases, only the bull has management on time.

**The year and the market size decide everything.** The table shows cash flow value per share from full model runs, without the year-five multiple. The columns are the size the yearly market for error-corrected machines grows toward. "$0" means the cash flows never pay for the spending, so it is worth its cash at most.

**Base costs, 10% share** (my base is 2032 and $70B)

| First full year customers pay | $35B | $70B | $115B | $170B |
|---|---|---|---|---|
| 2030 | $0 | $8.24 | $16.11 | $25 |
| 2032 | $0 | $4.14 | $10.64 | $17.92 |
| 2034 | $0 | $1.03 | $6.47 | $12.53 |
| 2036 | $0 | $0 | $3.25 | $8.34 |

**On bull costs with a 14% share** (my bull is 2030 and $115B), the $115B column gives $28 for 2030, $15.89 for 2032, $7.37 for 2034 and $1.10 for 2036. The full table is on the ArrivalGrid tab.

Each two years of delay costs $1 to $17 a share wherever there is value to lose. No pair reaches {{price:px2}}. To get there on bull costs with machines paying in 2030, Quantinuum needs about 25% of a $115B market or about 17% of a $170B one, the top of BCG's 2040 range. 

**What moves the base value.** One change at a time, from {{V('val','Base'):px}}. Delay, market size and share look mild here only because the year-five price and the sale of the company do not see them. If buyers in 2031 saw a delay coming, they would pay less.

| Change | Base value | Cash flows only |
|---|---|---|
| Machines pay two years sooner (2030) | $7.43 | $8.24 |
| Machines pay two years later (2034) | $3.53 | $1.03 |
| Market half as big, or share 5% instead of 10% | $3.14 | $0 |
| Share 20% instead of 10% | $8.38 | $13.98 |
| Fixed R&D a further 20% lower | $5.49 | $5.64 |
| Twice as many Helios and Sol orders | $6.35 | $6.09 |
| No chance of a sale of the company | $3.97 | $4.14 |
| Year-five buyers pay 5.8x sales, or 15.6x | $4.23, or $5.44 | $4.14 |

**Other yardsticks.**

- Cash is about {{HQ('Cash, restricted cash and marketable securities','2026-09-30')/shares:px}} a share. IonQ's multiple of about 16x expected sales, on my 2027 forecast, adds about {{16.3*R('rev','Base','FY27')/shares:px}}. Together that is about ${{(HQ('Cash, restricted cash and marketable securities','2026-09-30')+16.3*R('rev','Base','FY27'))/shares:n}}.
- Investors paid $26.77 a share in late 2025. The Commerce Department paid $42.20 in September.
- PsiQuantum is valued at about $7B, or {{7000/shares:px}} on Quantinuum's share count.

Leaving out the Commerce price, these point to about $12 to $27, above my start-buying range.

## Catalysts and entry

- **Early 2027:** Honeywell explains its plan for 124.6M shares. A sale could bring the price down.
- **February or March 2027:** results and 2027 guidance. Orders above $120M for 2026 would help.
- **Spring 2027:** Singapore's machine should enter service. A second slip would hurt.
- **Second half of 2027:** Sol launches and Oracle's machine is delivered. Sol best tests the 2029 date.

**Chart.** The stock is {{abs(T['price']/T['sma50']-1):p}} above its 50-day average and {{abs(T['dd_high']):p}} below its July high. It moves about {{T['atr_pct']:p}} on an average day. My ranges need a fall of about {{abs(ZV('start',2)/price-1):p}}.

## Main risks to owning it

- **Share sales.** The base case sells {{R('raise_s','Base','FY29')+R('raise_x','Base','FY32')+R('raise_x','Base','FY33')+R('raise_x','Base','FY34')+R('raise_x','Base','FY35')+R('raise_x','Base','FY36'):m}} of new stock by 2036. The count goes from {{shares:n}}M to {{R('sh','Base','FY36'):n}}M.
- **Rivals and public money.** IBM or IonQ could sell an error-corrected machine first. Budget cuts would hit most of revenue.
- **Large holders.** Honeywell and Cambridge Quantum held about three quarters of the shares. Both may now sell. In a sale of the company, the tax agreement is paid first.

**Before I buy, I imagine it failed.** It is 2030, and no buyer has come. Apollo is "two years away". IBM has a working machine. Revenue is {{R('rev','Bear','FY30'):m}}, cash is down to {{R('cash','Bear','FY30'):m}}, and the board has cut research by half. The stock trades near {{V('p5','Bear'):px}}.

**What would change my mind.** Two of these three by the end of 2028: Sol working at its promised error rate with paying users, an Apollo order at $200M or more, firm backlog above $400M.

**If you own it, sell if** Sol slips past mid-2028, a rival gets there first, or firm backlog falls below $100M.

## What I could not verify

- **Short record.** Only two audited years (2024 and 2025) and seven quarters exist, and some interim balance sheets are missing.
- **Prices, costs and orders.** The company has not explained the gap between $104M and $89.6M of orders. Contract values, the cost to build a machine, cloud prices and the budget to 2029 are not disclosed.
- **Second-hand figures.** The filing gives no amount for the tax payment on a sale. My rate starts from a second-hand $3.0B if every unit were swapped at $54. McKinsey's and Morgan Stanley's numbers are second hand too.
- **Outside check.** An outside reader raised twelve objections to my first result. See review.md.
- **The discount rate.** At 10% the weighted value would be about $7.20, and at 13% $4.45.

_(Sources: company filings to 11 December 2026, earnings calls, SEC data and the pages listed in data/research.md. The model is model.xlsx.)_
