# Quantinuum (QNT): the best error rates, at a price that needs far more

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that it becomes the main supplier of useful quantum computers. Confidence: medium that the stock is overpriced, low on the exact value. Nearly all the value sits after 2032 and depends on machines nobody has built. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not at all. Treat it as a map of what must go right. Small changes in the year the machines pay, or in the size of the market, move the value several times over. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}.

The market values the company at about {{mktcap:m}}. Data sites that count only Class A stock (43M to 46M shares) miss 222M Class B shares, which swap one for one. I use {{shares:n1}}M, including stock units and options. The 2.4M shares issued to the US Commerce Department are already inside Class A.

{{BUYZONE}}

These ranges sit below the November low close of $27.74. The stock may never get there.

## The case in five points

1. **The technology lead is real.** Quantinuum publishes the lowest error rates of any commercial machine. In October it reported a memory error of about 5 in a million, and errors fell 12-fold with each step up in code size. That result is the company's own preprint, not yet peer reviewed.
2. **The business is tiny.** Sales over twelve months were {{ttm:m}}. It has booked one machine sale ever: $16.5M from RIKEN in early 2025. Hardware revenue in 2026 is zero. Two thirds or more of revenue is public money.
3. **The next year is well covered; the years after are not.** Firm backlog doubled to $149.4M in the third quarter. About $70M of it should turn into revenue within twelve months. (The $89.6M in the filing is nine months of new orders, not the backlog. The company said about $104M on its call and has not explained the gap.)
4. **The value sits after 2032.** In my base case the cash flows to 2036 are worth less than zero, and the company still burns cash in 2036. Everything depends on when error-corrected machines do work that customers pay for, how big that market gets, and what share Quantinuum keeps.
5. **The price needs an extreme result.** In my bull case the 2029 machine is on time and the 2036 market is about three times the independent forecast. Even then a buyer today earns only {{V('irr5','Bull'):p}} to {{V('irr10','Bull'):p}} a year. That is a fair return, not a good one, and I give that case {{V('prob','Bull'):p}}. My bull value of {{V('val','Bull'):px}} is lower than the price because half of it rests on cash flows alone, with no buyer paying a high multiple.

![Value per share by scenario against today's price](charts/value.png){3.9}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $73 and the median $65. All 14 analysts are positive. Buyers see the best error rates, $1.94B of cash and a road map to a useful machine in 2029. The stock has more than doubled since 20 November. Press reports tie that to US warnings about encryption and to an error-correction result, not to sales.

**On the next two years we agree.** I am a little above consensus for 2027 because signed work alone would bring about $74M if nothing slips.

| | Consensus | My base | My bull |
|---|---|---|---|
| Revenue 2026 (guidance $31M to $34M) | $32.9M | {{R('rev','Base','FY26'):m}} | {{R('rev','Bull','FY26'):m}} |
| Revenue 2027 (guidance: more than double) | $66.9M | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Free cash flow 2026 | -$417M | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Bull','FY26'):m}} |
| EBITDA before stock pay, 2027 | -$364M (one broker, second hand) | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Bull','FY27'):m}} |

**We differ on the 2030s.** I found no published forecasts past 2027. There are three gaps.

- **The market.** The figure behind most stories is $850B by 2040. That is value to users. The same BCG paper puts sales by all hardware and software vendors at $1B to $2B in 2030 and $90B to $170B in 2040. Quantum Insider counts vendor sales of $1.79B in 2025, $5.4B in 2030 and $15.2B in 2035. My base case follows that path to about {{R('mk_t','Base','FY36'):m}} in 2036.
- **The date.** The company says 2029. I use 2032 as the first full year of paid work. Singapore's machine has slipped from late 2026 to spring 2027. The goal for the 2029 machine, Apollo, went from "hundreds" of logical qubits in the filing to "100+" on a December call. The company's own paper with SoftBank expects chemistry accurate enough for real use only from Lumos, the machine after Apollo.
- **Cash.** Management says cash is "more than sufficient" to reach break-even around 2030. At the third quarter's pace the cash lasts under four years. My spending uses {{abs(R('fcf','Base','FY27')+R('fcf','Base','FY28')):m}} in 2027 and 2028 alone. Cash falls to {{R('cash','Base','FY28'):m}} by the end of 2028, and I assume a {{R('raise_s','Base','FY29'):m}} share sale in 2029.

**What the price needs.** To earn {{K('wacc'):p}} a year from here, the company must be worth about {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36'):m}} at the end of 2036, on my bull case share count of {{R('sh','Bull','FY36'):n}}M.

| If buyers in 2036 pay | 6x sales | 9x sales | 12x sales |
|---|---|---|---|
| Revenue needed in 2036 | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/6:m}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/9:m}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/12:m}} |
| Growth a year for ten years | {{(price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/6/ttm)**.1-1:p}} | {{(price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/9/ttm)**.1-1:p}} | {{(price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/12/ttm)**.1-1:p}} |
| Share of Quantum Insider's $18.7B for 2036 | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/6/18688:p}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/9/18688:p}} | {{price*(1+K('wacc'))**10.02*R('sh','Bull','FY36')/12/18688:p}} |

Nvidia trades at 9.4x sales, ASML at 11.1x and IBM at 4.7x. The first two keep 66% and 39% of sales as operating profit. My bull case reaches 27%, so 6x to 7.5x is the fairer guide. Quantinuum had under 2% of vendor sales in 2025. I have no sourced example of a company growing at this pace for ten years.

**Why the market may be right.**

- The company kept its 2020 promise to raise quantum volume, a test of machine power, tenfold a year for five years. It also shipped Helios on time.
- Error correction improves in steps. If each step keeps cutting errors 12-fold, useful machines could come sooner than I think.
- IBM talks of $30B a year from quantum within a decade, and McKinsey of $43B to $71B for the whole market in 2035. If they are right, the independent forecast I use is far too low.

## If the future arrives: the main supplier of useful quantum computers

Suppose error-corrected machines arrive on time and become a standard tool for drugs, materials and finance. The market reaches $71B, the top of McKinsey's range, and Quantinuum leads with a quarter of it. That is {{FR('rev'):m}} of revenue at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet.** Today's price needs roughly a {{FR('odds'):p}} chance of this. I give it {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% the value is {{FR('v10'):px}}, and at 20% it is {{FR('v20'):px}}. My three cases leave this outcome out. It supplies about half of the fair value I use, so the buying ranges rest heavily on a guess.

**Why only {{FR('me'):p}}?** I see about a one in four chance that the market is that big that early. Then Quantinuum must lead it, ahead of IBM, Google, IonQ and PsiQuantum. I give that about one in four too. Both numbers are judgment.

**What would raise my odds by 2029.** Sol ships in 2027 with the promised error rate. Someone shows magic states that improve with code size; that is a step full error correction needs, and nobody has shown it. A customer signs for an Apollo machine at $200M or more. The US defence research agency moves Quantinuum into its final stage. A paying customer solves a useful problem that ordinary computers cannot.

## The business

| Line | Last twelve months | What it is | Quality |
|---|---|---|---|
| Machines sold | none | Helios-class systems. One is being installed in Singapore, one is sold to Oracle for late 2027 | Lumpy. Prices not disclosed |
| Cloud, research and support | {{ttm:m}} | Paid access to three machines in Colorado, government research, software | 75% adjusted gross margin in the third quarter, before stock pay and amortization |

**What a machine sells for.** The chief executive puts Helios in the "high tens of millions" of dollars and Apollo "well north of hundreds of millions". Rival sales cluster lower: IonQ sold one to South Korea for $33M and QuEra one to Japan for about $41M. The Oracle order and others signed with it came to $75M at most. I use {{R('pre_p','Base','FY27'):m}} for a Helios, rising to {{R('pre_p','Base','FY32'):m}}, and {{K('ap_p'):m}} for an Apollo.

**What it costs is not disclosed.** The company moved $8.1M of cost into inventory for one unfinished machine. Early build costs run through research spending, so past margins flatter the business. The company aims for more than 50% gross margin over time. My base ends at {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} in 2036.

**Rivals are many and well funded.** IonQ expects over $500M of revenue this year, partly bought. IBM has a $10B plan and its own machine due in 2029. IonQ, IBM, Microsoft, PsiQuantum, Atom and Diraq are already in the last stage of the US defence programme, worth up to $300M each. Quantinuum is one stage behind. Its machines are the most accurate, but their gates are slow.

**Ordinary computers keep improving.** In January researchers reported solving a standard model of the nitrogen-fixing enzyme, long the showcase problem for quantum chemistry, on ordinary machines. BCG said its own early forecasts "proved optimistic", partly because of stronger rivals in ordinary computing and AI.

**Control.** Honeywell holds 124.6M shares, 47% of the votes, and all of them are registered for resale. That is almost three times the freely traded Class A count. Honeywell plans to explain what it will do early in 2027. Directors and officers bought $24.7M of stock at the $60 listing price. The chief executive sold $1.3M in December under a plan set in September.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){3.9}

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

The Oracle machine, in signed backlog, adds {{R('bk_m','Base','FY27'):m}} in 2027 and is not in the orders row. New orders between years are averages, so 2.4 means about twelve machines in five years.

**Backlog.** The filing expects 47% of the $149.4M within a year, 83% within two and 94% within three. I take {{R('bk_s','Base','FY27')+R('bk_m','Base','FY27'):m}} of it in 2027 and {{R('bk_s','Base','FY28')+R('bk_m','Base','FY28'):m}} in 2028. New contracts must then replace it.

**Research spending is the main cost, and success does not make it small.** Without stock pay it runs at about $282M a year. IBM and others will not stop, so I keep the core near $335M a year in the base case and add 12% of error-corrected sales.

**Two uses of cash are easy to miss.** The company pays the tax when staff shares vest: $131M in nine months, and about {{R('buyback','Base','FY27'):m}} a year from here in my numbers. Free cash flow leaves that out. It also owes $10M a year for ten years on a licence. I treat the $60M on the balance sheet as debt.

**Two points on tax and shares.** Former owners receive 85% of certain cash tax savings, "several billions of dollars" over about 25 years by the company's estimate. I count neither the savings nor the payments. Unvested stock units are in my share count, and their remaining cost is also in future stock pay. That small double count costs about $0.60 a share.

![Free cash flow and net cash by scenario](charts/cash.png){4.0}

## Valuation and scenarios

I give equal weight to a cash flow value and a year-five sale at a multiple of sales. In the bear case I replace the cash flow value with a sale of the company at the end of 2029. The discount rate is {{K('wacc'):p}}, the same as for Infleqtion, the other quantum company in this project. Stock pay counts as a real cost.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flows on the full market curve (bear: company sold) | {{V('cust','Bear'):px}} | {{V('cust','Base'):px}} | {{V('cust','Bull'):px}} |
| Year-five sale, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Standard cash flow model (not used) | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |

**Why the two methods differ.** In 2031 I let buyers pay {{K('exit_s5','Base'):n}}x sales in the base case and {{K('exit_s5','Bull'):n}}x in the bull. IonQ trades at 35.8x today, or about 16x expected sales. My own cash flows support only about 7x and 13x. So half of my value assumes buyers still pay up for the story in 2031. If you trust only cash flows, the base case is worth {{V('cust','Base'):px}}.

**Why not the standard model.** It lets growth start at 20% at most after 2036. The base market is still growing about 65% in 2036. I follow the same market curve to 2051 instead. That raises the base value and lowers the bull value.

| | What happens | Revenue 2031 | Revenue 2036 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Apollo slips past 2032. Ordinary computers keep winning. The board halves spending and sells the company | {{R('rev','Bear','FY31'):m}} | {{R('rev','Bear','FY36'):m}} |
| Base ({{V('prob','Base'):p}}) | Useful machines two years late. The market follows the independent forecast. Quantinuum wins {{K('ft_sh','Base'):p}} of the error-corrected part | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Apollo on time in 2029. The market reaches {{R('mk_t','Bull','FY36'):m}} in 2036. Quantinuum wins {{K('ft_sh','Bull'):p}} | {{R('rev','Bull','FY31'):m}} | {{R('rev','Bull','FY36'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: a needed step is still unproven, ordinary computers keep taking the best problems, and at least eight funded rivals chase the same buyers. Shareholders lose about {{abs(V('UP','Bear')):p}}, because five years of spending uses up the cash. Bull at {{V('prob','Bull'):p}}: the date, the market and the share must all go right. With the {{FR('me'):p}} for the big idea on top, I give about one chance in five to a market of $57B or more by 2036 with Quantinuum near or at the front. That is generous. Of my three cases, only the bull has management on time.

**The year and the market size decide everything.** I ran the full model for each pair on 24 December. The tables show cash flow value per share, without the year-five multiple. The columns are the size the yearly market for error-corrected machines grows toward. "$0" means the cash flows never pay for the spending.

**Base costs, 10% share** (my base is 2032 and $70B)

| First full year customers pay | $35B | $70B | $115B | $170B |
|---|---|---|---|---|
| 2030 | $0 | $6.97 | $15.15 | $25 |
| 2032 | $0 | $2.29 | $9.44 | $16.85 |
| 2034 | $0 | $0 | $5.02 | $11.23 |
| 2036 | $0 | $0 | $1.63 | $6.85 |

**Bull costs and orders, 14% share** (my bull is 2030 and $115B)

| First full year customers pay | $35B | $70B | $115B | $170B |
|---|---|---|---|---|
| 2030 | $0 | $7.06 | $28 | $53 |
| 2032 | $0 | $0 | $15.89 | $36 |
| 2034 | $0 | $0 | $7.36 | $24 |
| 2036 | $0 | $0 | $1.10 | $14.85 |

Each two years of delay costs $2 to $17 a share wherever there is value to lose. No cell reaches {{price:px2}}. To get there on bull costs with machines paying in 2030, Quantinuum needs about 24% of a $115B market or about 16% of a $170B one, the top of BCG's 2040 range. Costs do not adjust in these runs. In real life the board would cut spending, so read "$0" as "worth its cash at most".

**What moves the base value.** One change at a time, from $5.60. Delay, market size and share look mild here only because half the value is a year-five sale that does not see them. If buyers in 2031 saw a delay coming, they would not pay {{K('exit_s5','Base'):n}}x sales.

| Change | Base value | Cash flows only |
|---|---|---|
| Machines pay two years sooner (2030) | $12.15 | $6.97 |
| Machines pay two years later (2034) | $4.46 | $0 |
| Market half as big | $4.46 | $0 |
| Share 5% instead of 10% | $4.46 | $0 |
| Share 20% instead of 10% | $10.89 | $12.88 |
| Fixed R&D 20% lower | $6.91 | $4.33 |
| Twice as many Helios and Sol orders | $9.80 | $4.62 |
| Year-five buyers pay 9x sales, not 18x | $3.53 | $2.29 |
| Year-five buyers pay 27x sales, not 18x | $7.66 | $2.29 |

**Other yardsticks.**

- Cash is about {{HQ('Cash, restricted cash and marketable securities','2026-09-30')/shares:px}} a share. IonQ's multiple of about 16x expected sales, on my 2027 forecast, adds about {{16.3*R('rev','Base','FY27')/shares:px}}. Together that is about ${{(HQ('Cash, restricted cash and marketable securities','2026-09-30')+16.3*R('rev','Base','FY27'))/shares:n}}.
- Investors paid $26.77 a share in the last private round, in late 2025. The Commerce Department paid $42.20 in September.
- PsiQuantum, with no public working system of note, is valued at about $7B. On Quantinuum's share count that is about {{7000/shares:px}} a share.

Leaving out the Commerce price, these point to about $12 to $27. My start-buying range sits inside that.

## Catalysts and entry

- **Early 2027:** Honeywell explains its plan for 124.6M shares. A sale changes no value but could bring the price down.
- **February or March 2027:** results and 2027 guidance. Orders above $120M for 2026, on the filing's count, would support the company.
- **Spring 2027:** Singapore's machine should enter service. A second slip would hurt.
- **Second half of 2027:** Sol launches and Oracle's machine is delivered. Sol best tests the 2029 date.

**Chart.** The stock is {{abs(T['price']/T['sma50']-1):p}} above its 50-day average and {{abs(T['dd_high']):p}} below its July high. It moves about {{T['atr_pct']:p}} on an average day. My ranges need a fall of about {{abs(ZV('start',2)/price-1):p}}. The stock did fall {{abs(T['maxdd']):p}} from its highest to its lowest close this year, but it stopped well above my ranges.

## Main risks to owning it

- **Share sales.** The base case sells {{R('raise_s','Base','FY29')+R('raise_x','Base','FY32')+R('raise_x','Base','FY33')+R('raise_x','Base','FY34')+R('raise_x','Base','FY35')+R('raise_x','Base','FY36'):m}} of new stock by 2036. The count goes from {{shares:n}}M to {{R('sh','Base','FY36'):n}}M.
- **Rivals and public money.** IBM or IonQ could sell an error-corrected machine first. Budget cuts would hit two thirds or more of revenue.
- **Supply.** Several parts have one source. SkyWater, one of its chip makers, now belongs to IonQ.
- **Honeywell** can sell its whole stake.

**Before I buy, I imagine it failed.** It is 2030. Sol came a year late and Apollo is "two years away". IBM has a working machine in its own cloud. Revenue is {{R('rev','Bear','FY30'):m}}, cash is down to {{R('cash','Bear','FY30'):m}}, and the board has cut research by half. The stock trades near {{V('p5','Bear'):px}}.

**What would change my mind.** Two of these three by the end of 2028: Sol working at its promised error rate with paying users, an Apollo order at $200M or more, firm backlog above $400M.

**If you own it, sell if** Sol slips past mid-2028, a rival sells an error-corrected machine first, or firm backlog falls below $100M.

## What I could not verify

- **Short record.** Only two audited years (2024 and 2025) and seven quarters exist, against the three years and eight quarters I normally check. Full balance sheets are not published for the 2025 interim quarters or March 2026. Everything published balances and ties.
- **Prices, costs and orders.** The company has not explained the gap between $104M and $89.6M of orders. The Oracle and Singapore contract values, the cost to build a machine, the price of cloud time and the spending budget to 2029 are not disclosed.
- **Second-hand figures.** McKinsey's and Morgan Stanley's numbers come through other writers.
- **What I changed after the first result.** I replaced the standard cash flow model with the full market curve and matched share sale prices to each case's values. I later cut the year-ten sales multiples from 9x and 11x to {{K('exit_s10','Base'):n}}x and {{K('exit_s10','Bull'):n1}}x, because Quantinuum will not earn Nvidia's margins. That lowers only the ten-year returns. I also corrected two bull inputs that had been rounded up, which took $0.08 off the weighted value.
- **The discount rate.** I tried 11% and went back to {{K('wacc'):p}}, because Infleqtion uses it. The weighted value would be $13 at 10%, $11 at 11% and $8 at 13%, before the big idea. None changes the verdict.

_(Sources: company filings to 11 December 2026, earnings calls, SEC data and the pages listed in data/research.md. The dossier marks what is secondary. The model is model.xlsx in this folder. This is research, not personal financial advice.)_
