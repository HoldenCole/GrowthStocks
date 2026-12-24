# nLIGHT (LASR): good laser technology, priced for production orders nobody has placed

> **Verdict: AVOID at {{price:px2}}.** Buy below **{{buy:px2}}**. Confidence: medium that the stock is overpriced, low on the exact value, because the company does not disclose revenue by programme and about {{V('tvs','Base'):p}} of base cash flow value sits beyond year 10. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The company is worth about {{mktcap:m}} with every share award counted, and {{ev:m}} after its cash. That is {{C('EV / sales'):x}} trailing sales. The median of listed defence and laser peers is {{C('EV / sales','peer'):x}}.

## The case in five points

1. **The $627M laser weapon award is a ceiling.** Only $44M is funded. The published budget could pay nLIGHT at most about $345M through 2031, on generous assumptions.
2. **Even the full ceiling would add little value.** Most of it is development work that earns about 8%. If every option were exercised, my base value would rise by about $0.50 a share (sensitivity table below). The money is in later production, and management expects no program of record within a year.
3. **The first Army production contract went elsewhere.** AeroVironment won $465M in September 2026 and buys its lasers from Attalon, a rival that now sells nLIGHT's kind of beam combining too.
4. **The business has improved.** Product gross margin went from 1% to 47% in under two years. Defence revenue grew 60% in 2025. The company has $314M of cash and securities and no debt.
5. **Profit is mostly stock pay.** Adjusted EBITDA was $35.6M in nine months of 2026. Stock compensation was $31.8M of that.

![Value per share by scenario against today's price](charts/value.png){4.8}

## Where I differ from the market, and why the market may be right

**The market's view.** All nine analysts rate the stock a buy, with an average target of $57. They see one of two companies chosen for the Pentagon's joint high-power laser, a growing missile sensor business, and a cash pile to fund it.

**My view.** I agree on 2027 sales: {{R('rev','Base','FY27'):m}} against consensus of $376M. After that I am lower, and the gap in profit is wider than the gap in sales.

| | Consensus | My base case | Gap |
|---|---|---|---|
| Revenue FY28 | $443M | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY28')/443-1:pp}} |
| Revenue FY30 | $584M | {{R('rev','Base','FY30'):m}} | {{R('rev','Base','FY30')/583.7-1:pp}} |
| EPS before stock comp FY27 | $0.86 | {{(R('ni','Base','FY27')+R('sbc','Base','FY27'))/R('sh','Base','FY27'):px}} | {{(R('ni','Base','FY27')+R('sbc','Base','FY27'))/R('sh','Base','FY27')/.861-1:pp}} |
| EPS before stock comp FY28 | $1.13 | {{(R('ni','Base','FY28')+R('sbc','Base','FY28'))/R('sh','Base','FY28'):px}} | {{(R('ni','Base','FY28')+R('sbc','Base','FY28'))/R('sh','Base','FY28')/1.13-1:pp}} |

**One data warning.** The FMP consensus for 2026 EBITDA is $62M. Company guidance adds up to $48-54M with a week left in the year. I do not use that series. The consensus for 2026 earnings per share ($0.73) does fit guidance, and so does my model ({{(R('ni','Base','FY26')+R('sbc','Base','FY26')+R('other_opex','Base','FY26'))/R('sh','Base','FY26'):px}}, before restructuring).

**Why the market may be right.**

- Revenue beat the top of guidance in six of the last seven quarters.
- Management says demand exceeds supply. About $15M of orders wait for Chinese optics.
- The Army is ending its own 300 kW laser and moving to the joint programme. That could concentrate spending on two vendors.
- Missile restocking could last longer than I assume. Ten extra points of yearly sensing growth would add about $4 to my base value.
- Third-quarter product margin was well above what my cost model gives. If five points of that last, base value rises by about $2.

These help, but none closes the gap alone. The bull case, where nearly all of them happen together, is worth {{V('val','Bull'):px}}. If you see a 5% chance of an outcome worth $150 today that none of my cases includes, it adds about {{0.05*(150-V('val','W')):px}} a share.

![Growth needed to justify today's price at different final margins](charts/reverse.png){5.6}

To earn {{K('wacc'):p}} a year from here, revenue must grow about {{REV(2)['g']:p}} a year for ten years and end at an 18% operating margin. That is {{REV(2)['rev']:m}} of revenue, about half of the entire laser weapon market that one forecaster expects in 2035. nLIGHT grew about 3.5% a year from 2021 to today.

## The business

| Part | 12 months to Sept 2026 | What it is | Margin |
|---|---|---|---|
| Defence products | {{HQ('Revenue: Defence products','2025-12-31')+HQ('Revenue: Defence products','2026-03-31')+HQ('Revenue: Defence products','2026-06-30')+HQ('Revenue: Defence products','2026-09-30'):m}} | Lasers and amplifiers for weapons, laser sensors for missiles | 47% in Q3, all products |
| Defence development | {{HQ('Revenue: Defence development','2025-12-31')+HQ('Revenue: Defence development','2026-03-31')+HQ('Revenue: Defence development','2026-06-30')+HQ('Revenue: Defence development','2026-09-30'):m}} | Pentagon-funded work, mostly cost plus a fixed fee | About 8% |
| Commercial | {{HQ('Revenue: Commercial (microfabrication, industrial)','2025-12-31')+HQ('Revenue: Commercial (microfabrication, industrial)','2026-03-31')+HQ('Revenue: Commercial (microfabrication, industrial)','2026-06-30')+HQ('Revenue: Commercial (microfabrication, industrial)','2026-09-30'):m}} | Microfabrication and other industrial lasers. Cutting and welding has been closed | 47% in Q3, all products |

**Read the 47% with care.** It is the third-quarter gross margin on all products, defence and commercial together. The company does not split them. The finance chief said some third-quarter benefits will not repeat, and fourth-quarter guidance is 40-46%.

**The mix is turning.** Defence product revenue fell from $34.1M to $26.7M in the third quarter as amplifier shipments for the HELSI-2 megawatt laser ended. Development revenue at 8% margin is taking its place. That is why I have gross margin at {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} in 2027, below {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} this year, while sales grow {{R('rev','Base','FY27')/R('rev','Base','FY26')-1:p}}.

**Backlog did not grow in 2025.** Funded backlog was $162M at the end of 2025 against $167M a year before. The company has not updated it in 2026.

**The budget is not rising.** Four core laser lines total $391M in the 2027 request, down 14% from $456M enacted for 2026. Two rise (the Navy line and prototype development). The two larger cuts are in the lines that fund scaling and research. A separate $452M request for Golden Dome lasers is not enacted, and the stopgap to 19 March 2027 leaves it out.

**Advantages.** nLIGHT makes its own laser diodes, fiber and amplifiers in the US and has built the highest-power combined lasers for the Pentagon. It is a system lead on JLWS, not only a supplier.

**Competition.** Lockheed holds the other JLWS contract. Attalon launched a coherent 70 kW-class laser in August. IPG won a study contract through Lockheed at the December counter-drone trials, where nLIGHT was absent. Those lasers were 3-20 kW, smaller than the 70 kW and up that nLIGHT leads with. EOS of Australia has a named 100 kW export order. nLIGHT has named none.

**Management.** Scott Keeney has run the company since 2000 and chairs the board. Insiders sold about $78M of stock in twelve months. Keeney sold about $65M of it. I found no open-market purchases. Some sales covered tax or used options that expire in June 2027, which softens the signal. The plan behind most of the autumn sales was adopted two weeks after the $87 peak.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png){5.6}

I build defence revenue programme by programme: value times probability times timing. The Programmes tab shows every line.

| Base case, US$ millions | FY27 | FY28 | FY30 | FY31 | FY36 |
|---|---|---|---|---|---|
| Missile laser sensing | {{R('ms_rev','Base','FY27'):n}} | {{R('ms_rev','Base','FY28'):n}} | {{R('ms_rev','Base','FY30'):n}} | {{R('ms_rev','Base','FY31'):n}} | {{R('ms_rev','Base','FY36'):n}} |
| Lasers for other integrators, allies, classified sensing | {{R('od_rev','Base','FY27'):n}} | {{R('od_rev','Base','FY28'):n}} | {{R('od_rev','Base','FY30'):n}} | {{R('od_rev','Base','FY31'):n}} | {{R('od_rev','Base','FY36'):n}} |
| New production orders ({{R('aw_p','Base','FY28'):p}} win rate) | {{R('aw_rev','Base','FY27'):n}} | {{R('aw_rev','Base','FY28'):n}} | {{R('aw_rev','Base','FY30'):n}} | {{R('aw_rev','Base','FY31'):n}} | {{R('aw_rev','Base','FY36'):n}} |
| JLWS, funded and options ({{K('jl_ex'):p}} exercised) | {{R('jl_tot','Base','FY27'):n}} | {{R('jl_tot','Base','FY28'):n}} | {{R('jl_tot','Base','FY30'):n}} | {{R('jl_tot','Base','FY31'):n}} | {{R('jl_tot','Base','FY36'):n}} |
| Production after the prototypes ({{K('por_pr'):p}} chance) | {{R('por_rev','Base','FY27'):n}} | {{R('por_rev','Base','FY28'):n}} | {{R('por_rev','Base','FY30'):n}} | {{R('por_rev','Base','FY31'):n}} | {{R('por_rev','Base','FY36'):n}} |
| Other development (budget lines, Golden Dome) | {{R('core_rev','Base','FY27')+R('gd_rev','Base','FY27'):n}} | {{R('core_rev','Base','FY28')+R('gd_rev','Base','FY28'):n}} | {{R('core_rev','Base','FY30')+R('gd_rev','Base','FY30'):n}} | {{R('core_rev','Base','FY31')+R('gd_rev','Base','FY31'):n}} | {{R('core_rev','Base','FY36')+R('gd_rev','Base','FY36'):n}} |
| Commercial | {{R('rev_comm','Base','FY27'):n}} | {{R('rev_comm','Base','FY28'):n}} | {{R('rev_comm','Base','FY30'):n}} | {{R('rev_comm','Base','FY31'):n}} | {{R('rev_comm','Base','FY36'):n}} |

FY27 also has $1M of final HELSI-2 amplifiers. Commercial falls in FY28 because FY27 includes $12M of delayed orders.

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock comp | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| EBITDA after stock comp | {{HA('EBITDA (after stock comp)','2025-12-31'):m}} | {{R('ebitda','Base','FY26'):m}} | {{R('ebitda','Base','FY27'):m}} | {{R('ebitda','Base','FY28'):m}} | {{R('ebitda','Base','FY31'):m}} | {{R('ebitda','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

FY25 and FY26 EBITDA here is after restructuring ({{HA('Other operating items','2025-12-31'):m}} and {{R('other_opex','Base','FY26'):m}}). The company's adjusted figure adds it back.

- **Dilution.** I count {{shares:n1}}M shares, not the 58.2M on the cover of the filing. The difference is stock awards. Two performance grants pay double if the stock stays far ahead of the Russell 2000, as it is now.
- **Cash.** The February share sale raised $191M at $44.00, close to today's price. No case needs another raise.
- **Last quarter's cash flow was weak.** Operations used $13M as inventory and unbilled work rose.

## Valuation and scenarios

I weight a cash flow model equally with a year-five exit value. The two disagree, and you should see both.

| Per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| Year-five exit value, in today's money | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |

The exit value is higher because it uses multiples investors pay today ({{K('exit_eb5'):n}} times EBITDA before stock comp in the base case). The cash flow model charges for stock comp and asks {{K('wacc'):p}} a year. In the bear case the operating business is worth less than nothing after stock pay, so value is roughly the cash.

| | What happens | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | JLWS builds prototypes and stops. Rivals win the lower-power orders. Missile restocking peaks and microfabrication turns down | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | JLWS options are exercised about as far as the published budget allows. Sensing keeps growing. Some production follows, weighted by its odds | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | A joint program of record in 2030, Golden Dome money, nearly half of new production orders, sensing revenue tripling by 2031 | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: two US Army laser weapons in nLIGHT's power range, DE M-SHORAD and IFPC-HEL, both stopped at prototype. The one US laser weapon that did reach production is a 30 kW system from a rival. Bull at {{V('prob','Bull'):p}}: it needs a program of record, new appropriations and a sensing ramp together. I found no US laser weapon of 50 kW or more that has reached production.

![Free cash flow and net cash by scenario](charts/cash.png){5.6}

**What moves the base value.** These are the inputs to argue about. The figures were measured on the 24 December build by rerunning the model (sensitivity.py). They do not refresh with the rest of this memo.

| Change | Base value moves by about |
|---|---|
| Win rate on new production orders doubled to 50% | +$4.60 |
| Win rate zero | -$4.70 |
| Missile sensing grows 10 points a year faster | +$3.70 |
| Product cost 5 points of sales lower in every year | +$2.30 |
| Production after prototypes certain, not 35% | +$2.20 |
| All $583M of unfunded JLWS options exercised | +$0.50 |
| Discount rate 9%, not 11% | +$3.20 |

**Sum of the parts.** Peer sales multiples on my 2027 revenue, plus cash, give about ${{(R('rev_defp','Base','FY27')*3.5+R('rev_dev','Base','FY27')*0.8+R('rev_comm','Base','FY27')*1.3+V('eq0','Base')-V('ev','Base'))/shares:n}} to ${{(R('rev_defp','Base','FY27')*9+R('rev_dev','Base','FY27')*1.3+R('rev_comm','Base','FY27')*2.3+V('eq0','Base')-V('ev','Base'))/shares:n}} a share, with ${{(R('rev_defp','Base','FY27')*5.5+R('rev_dev','Base','FY27')*1+R('rev_comm','Base','FY27')*1.7+V('eq0','Base')-V('ev','Base'))/shares:n}} in the middle (SumOfParts tab). So my buy price is below the low end. That is the 25% margin of safety plus my doubt that prototype work deserves a production multiple. At ${{(R('rev_defp','Base','FY27')*3.5+R('rev_dev','Base','FY27')*0.8+R('rev_comm','Base','FY27')*1.3+V('eq0','Base')-V('ev','Base'))/shares:n}} to ${{(R('rev_defp','Base','FY27')*5.5+R('rev_dev','Base','FY27')*1+R('rev_comm','Base','FY27')*1.7+V('eq0','Base')-V('ev','Base'))/shares:n}} the stock would be fairly priced against peers, not cheap.

## Catalysts and entry

- **Late February 2027:** results, the first view of 2027, and year-end backlog. Backlog is the key missing number. Below $170M would confirm that awards are not turning into funded work.
- **By March 2027:** the Navy plans about $30M of contracts for the joint laser. That is the first test of money beyond the $44M.
- **19 March 2027:** the stopgap budget ends. Watch the Golden Dome laser line.
- **First half of 2027:** the delayed $15M ships, or slips a third time.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its May high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It has bounced from $28.70 in November. I found no news behind the 42% rise from late November to 21 December. My buy price is far below any support on the chart.

## Main risks to owning it

- **Prototype trap.** The Pentagon keeps paying for lasers that never reach production.
- **Budget.** The US government bought 39% of sales directly last quarter and more through contractors such as RTX (11%).
- **China.** It controls optics that have held up products twice, and its ban on materials for military users stays in force.
- **Mix.** Each ten points of sales moving from products to development costs almost four points of gross margin.
- **Dilution and selling.** Stock pay is 13% of revenue, and insiders sell.

**It is three years on and the stock is down 80%. What happened?** JLWS delivered its prototypes, and the services chose a cheaper mix of missiles and small lasers. JLWS revenue stopped at {{R('jl_tot','Bear','FY27')+R('jl_tot','Bear','FY28')+R('jl_tot','Bear','FY29')+R('jl_tot','Bear','FY26'):m}} in total. Missile orders went flat after restocking. Microfabrication had a normal downturn. Revenue fell to {{R('rev','Bear','FY29'):m}} in 2029 and EBITDA before stock pay to {{R('ebitda_adj','Bear','FY29'):m}}. The stock traded near its cash plus one times sales. The market paid about that in April 2025, when the stock closed at $6.44.

**What would make me change my mind (up).** A funded production contract above $100M with product-level margin. Or JLWS funding above $150M with production quantities named. Or funded backlog above $250M. With any one of these I would raise the bull odds and rerun the numbers.

**What I would sell on, if I owned it.** Year-end funded backlog below $150M. Product gross margin under 40% for two quarters. A 2028 budget request without Army money for JLWS. A third slip on optics.

## What I could not verify

- **Revenue by programme.** nLIGHT does not disclose it. I use sales to RTX as a stand-in for missile sensing, and US government direct sales to estimate HELSI-2 amplifiers. The largest defence product line in my model is a residual with no named orders behind it.
- **Defence margin.** Only a combined product margin is published. My split of fixed and variable cost is fitted to past quarters.
- **Backlog since December 2025, JLWS timing and the cost of the Longmont expansion.** Not disclosed.
- **Budget figures** come from an aggregator and trade press, because the Pentagon sites refused access. Call comments come from third-party transcripts.
- **Market size estimates** vary by a factor of four. I use them only as a sanity check.
- **Why the stock moved** in late March, early June, November and December.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
