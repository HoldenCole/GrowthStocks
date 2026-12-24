# Twist Bioscience (TWST): real growth, priced for more than Illumina's 2008-2018 run

> **Verdict: AVOID at {{price:px2}}.** Buy below **{{buy:px}}**. Confidence: medium that the stock is overpriced, low on the exact value, because the company does not yet earn a profit and {{V('tvs','Base'):p}} of base cash flow value sits beyond year 10. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

Twist makes DNA on silicon chips and sells it to drug makers, test makers and labs. The business is getting better. The share price has run far ahead of it: the stock is up 269% in a year in which sales rose 22%.

## The case in five points

1. **Growth is real and speeding up.** Sales grew 17%, 19%, 23% and 28% over the four quarters of FY26 (year to 30 September). Every quarter beat the top of guidance.
2. **AI customers supply almost half of it.** They brought in $59.1M, or 13% of sales, but 45% of the added dollars. That figure comes from calls, not filings. Twist has promised to report it only through FY27.
3. **"Breakeven" leaves out stock pay.** Adjusted EBITDA was +$2.2M last quarter. After $19.5M of stock compensation it was -$17.3M. For the year it was -$105.8M.
4. **The closest rival is growing faster and earns far more.** GenScript's life science unit grew 28.8% in the first half of 2026. It earned 29% of sales before stock pay. Twist lost about 14%.
5. **The price needs an exceptional run.** To earn {{K('wacc'):p1}} a year from here, sales must grow about {{REV(2)['g']:p}} a year for ten years and end at a 25% operating margin. Illumina, from almost the same size, grew 19% a year from 2008 to 2018.

![Value per share by scenario against today's price](charts/value.png){5.7}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $129. Buyers see AI labs and drug makers designing millions of proteins, each of which has to be made and tested. Leerink called Twist the "single most important beneficiary" of Anthropic's biology push. Management says AI is "not a demand question. It's a capacity question."

**My view.** I agree with the near term. My FY27 sales of {{R('rev','Base','FY27'):m}} sit just above guidance of $550-560M, and my FY28 is {{R('rev','Base','FY28')/660.5-1:p}} above consensus. My losses are a little deeper: {{abs(R('ni','Base','FY27')):m}} against $86M in FY27, and {{abs(R('ni','Base','FY28')):m}} against $59M in FY28. We part after that. For FY31 I have {{R('rev','Base','FY31'):m}} of sales against $1.3B, and {{R('ni','Base','FY31'):m}} of net profit against $152M. Those distant figures rest on three or four analysts. Even if they are right, today's price is {{price/2.43:n}} times the profit they expect five years from now.

**Why the market may be right.**

- Twist can sell more per design as it moves from DNA (about $50) to protein ($200) to test data ($300-500).
- The cash is in the bank for enough plant to support over $1B of sales.
- The company's own $1B estimate for AI-linked demand in 2030 may be far too low. It says later models put it "significantly larger".
- Peers with AI exposure are also expensive. GenScript trades at 12.6 times sales and Natera at 15.3. At GenScript's multiple Twist would be worth about {{(12.6*ttm+630.5)/shares:px}}, still below the price.

**What none of my cases contain.** A tail exists in which every AI design becomes a paid test and Twist becomes the default lab. If I gave a $300 value today a 5% chance, and shrank my other odds to fit, weighted value would rise by about {{0.05*(300-V('val','W')):px}}. To make today's price fair, the tail would need a 10% chance of being worth about {{(price-0.9*V('val','W'))/0.1:px}} a share.

![Growth needed to justify today's price at different final margins](charts/reverse.png){4.4}

## The business

Twist reports sales by product and by type of customer. AI is spoken of only on calls. I combined the three to get five lines. The split of the last three is my inference: it puts all diagnostics sales in sequencing, and all AI sales in therapeutics.

| Line | FY26 sales | Growth | How I model it |
|---|---|---|---|
| AI drug discovery | $59M | +175% | Large accounts and other accounts, each times spend |
| Diagnostics (sequencing) | $164M | +13% | Ten largest accounts, then other adopted accounts |
| Research and partner sequencing | $73M | +17% | Customers times spend |
| Therapeutics outside AI | $103M | +16% | Genes shipped times revenue per gene |
| Other DNA synthesis | $60M | +3% | Same |

**Outside AI, sales grew 12.7%.** That is a good business. It is not one that trades at {{C('EV / sales'):x}} sales.

**AI: large, lumpy and thinly disclosed.** Management says it serves "dozens" of accounts with "some degree of concentration", and that it once depended on "only a handful of customers, very lumpy". Pilots cost $10-100K. Repeat discovery work runs $250K to $1M per target. Orders to build training data run into millions and do not have to repeat. That last group is where demand may have been pulled forward. No AI customer has a disclosed contract. I assume five accounts made up about half of FY26 AI sales. That is a guess, and the 10-K only tells us none reached 10% of company sales.

**Without AI, my base case barely makes money.** In FY31, AI adds about {{R('rev_ai','Base','FY31')*(1-R('v_ai','Base','FY31')-R('sg_v','Base','FY31')):m}} of the {{R('ebitda_adj','Base','FY31'):m}} of EBITDA before stock pay, if fixed costs stay put.

**Genes and prices.** Genes shipped rose 43% to 1.34 million. Sales per gene fell from $180 to $165. Shorter antibody genes explain part of it. Lower prices probably explain the rest: Twist's advertised entry price of $0.07 a base is already half of GenScript's.

**Orders give little warning.** Contracted work was $21.6M at year end, about 15 days of sales.

**Diagnostics is concentrated too.** Ten customers made up 36% to 48% of sequencing sales in each of the last eight quarters, or about a fifth of the company.

**Management and insiders.** Emily Leproust is both chief executive and chair. Insiders sold about $158M of stock in twelve months and I found no open-market purchase. Leproust sold $104M. That includes $56.3M on 17 September, three weeks before the peak, under a trading plan adopted on 15 June. The filings I checked cite pre-set plans or tax. Votes in favour of pay fell to about 76% from 98%.

**Short sellers.** Scorpion Capital and Bear Cave have both published this year. I could not read either report in full. A 2022 class action was settled for $17.05M, of which insurers pay most.

## Twist against GenScript

| Share of sales, before stock pay | GenScript life science, first half 2026 | Twist FY26 |
|---|---|---|
| Growth | 28.8% | 22.0% |
| Gross margin | 57.8% | 53.7% |
| Selling and overhead | 20.0% | 53.3% |
| Research and development | 8.2% | 14.0% |
| Operating margin | 29.5% | -13.6% |

The gross margin gap is real but small, and tariff rebates helped GenScript by an undisclosed amount. **The large gap is selling and overhead.** Twist spends more than half its sales there, and that spending grew 24% in FY26, faster than sales. The good reading is that Twist has room to improve. The bad reading is that small orders from 4,100 customers cost a lot to win. My base case takes the good reading most of the way.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png){5.2}

| Base case, US$ | FY26 actual | FY27 | FY28 | FY29 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2026-09-30'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2026-09-30')/HA('Total revenue','2026-09-30'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2026-09-30')/HA('Total revenue','2026-09-30'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2026-09-30'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY29'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| EBITDA after stock pay | {{HA('EBITDA (after stock comp)','2026-09-30'):m}} | {{R('ebitda','Base','FY27'):m}} | {{R('ebitda','Base','FY28'):m}} | {{R('ebitda','Base','FY29'):m}} | {{R('ebitda','Base','FY31'):m}} | {{R('ebitda','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2026-09-30'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY29'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

FY26 figures include $7.2M of lawsuit cost, which the company leaves out of adjusted EBITDA.

- **Each new dollar of sales earns less than claimed.** Management says 75% to 80% drops through to gross profit. In FY26 it was about 60%. New machines cost $15M a year in depreciation, so gross margin is guided to only 52.5-53%.
- **Stock pay is a real cost.** It was $69.9M, or 15% of sales. Awards in FY26 were valued at about $33 a share. Granting the same number at today's price would cost nearly four times as much. I assume Twist grants fewer shares.
- **Cash is not a worry.** Twist sold 3.59M shares at $96 in August, raising $345M ($328M after costs), and $97M more at market prices. Both are already in the $582M of cash and in the 68.2M shares. The well-timed sale is good for the company. New holders paid for it: the share count rose 11.5% in a year.
- **Net debt is not the risk; time is.** After stock pay, my base case shows an operating loss through FY30.

![Free cash flow and net cash by scenario](charts/cash.png){5.2}

## Valuation and scenarios

I weight a ten-year cash flow model, with ten more years of fading growth, equally with a year-five exit value. Stock pay counts as a cost. The discount rate is {{K('wacc'):p1}}, about 5.5 points over the 10-year Treasury.

| | What happens | AI sales FY31 | Total sales FY31 | EBITDA before stock pay FY31 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Three of five large AI accounts finish their data sets and stop in FY28. A top-ten diagnostics account leaves. Rivals cut DNA prices as Twist's new plant opens | {{R('rev_ai','Bear','FY31'):m}} | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | AI beats the $100M guide a little and grows more than threefold by FY31. The rest grows about 13%, slowing to 10%. Selling and overhead, before stock pay, falls to a third of sales | {{R('rev_ai','Base','FY31'):m}} | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Testing every design becomes standard. Cancer-recurrence tests take off. Twist earns the margins GenScript earns now | {{R('rev_ai','Bull','FY31'):m}} | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: orders are short, nothing is contracted, and GenScript, Danaher and Ansa are all adding capacity. Base at {{V('prob','Base'):p}}: 18% growth a year follows four years of 20% to 28%. Bull at {{V('prob','Bull'):p}}: sales would grow 21% a year for ten years, faster than Illumina managed. If you prefer 20% bear and 30% bull, weighted value is {{0.2*V('val','Bear')+0.5*V('val','Base')+0.3*V('val','Bull'):px}}.

![Revenue in my three cases against analyst consensus](charts/scenarios.png){4.4}

### The two methods disagree, and here is why

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | {{V('dcf','Bear'):px}} | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| Year-five exit, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |

The exit value borrows today's rich peer multiples: {{K('exit_eb5'):n}} times EBITDA before stock pay in the base case. I reach that by putting 31 times on the AI third and 22 times on the rest. After stock pay it is about {{K('exit_eb5')*R('ebitda_adj','Base','FY31')/R('ebitda','Base','FY31'):n}} times. The cash flow model does not assume that buyers stay that generous. In the bear case it is worth less than the cash Twist holds now, because losses use up part of that cash.

**What moves the answer.** One point on the discount rate moves the base cash flow value by about 15% to 20%. Four points of final margin move it by about 14%. Three points of extra growth every year add about 36%. No single change of that size gets the base case near {{price:px}}.

**Market share.** My base case needs {{R('rev','Base','FY30')/13000:p}} of the company's own $13B estimate for 2030, against {{459.433/13000:p1}} if today's sales are set against the same figure. It also needs {{R('rev_ai','Base','FY30')/1000:p}} of the $1B AI portion, and the bull case needs {{R('rev_ai','Bull','FY30')/1000:p}}. Against outside estimates, base sales would be about {{(R('rev_ai','Base','FY30')+R('rev_tx','Base','FY30')+R('rev_ot','Base','FY30'))/5290:p}} of the gene synthesis market and {{(R('rev_dx','Base','FY30')+R('rev_nr','Base','FY30'))/4100:p}} of sequencing preparation in 2030. I saw those estimates in search summaries only. The base case is plausible. The bull case needs the AI market to be much larger than Twist itself has published.

**Sum of the parts.** At peer sales multiples on FY27 revenue, the pieces come to about {{(R('rev_ai','Base','FY27')*5+(R('rev_dx','Base','FY27')+R('rev_nr','Base','FY27'))*3+(R('rev_tx','Base','FY27')+R('rev_ot','Base','FY27'))*2+630.5)/shares:px}} to {{(R('rev_ai','Base','FY27')*17.5+(R('rev_dx','Base','FY27')+R('rev_nr','Base','FY27'))*7.5+(R('rev_tx','Base','FY27')+R('rev_ot','Base','FY27'))*5+630.5)/shares:px}} a share, with {{(R('rev_ai','Base','FY27')*12+(R('rev_dx','Base','FY27')+R('rev_nr','Base','FY27'))*5+(R('rev_tx','Base','FY27')+R('rev_ot','Base','FY27'))*3+630.5)/shares:px}} in the middle. My buy price sits at the low end because it carries a 25% margin of safety, and I do not trust multiples set in this year's AI rally. If you do trust them, the middle figure is the one to argue for. It is still far below today's price.

## Catalysts and entry

- **13 January 2027:** J.P. Morgan conference. Twist pre-announced sales around this date in 2026.
- **About 1 February 2027:** first-quarter results. Guidance is $130-132M. I expect {{R('rev','Base','Q1 FY27'):m}}.
- **May and August 2027:** two flat quarters of AI sales would be the first sign of pull-forward.
- **About November 2027:** FY28 guidance, and whether Twist keeps reporting AI sales.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its October high, sits on its 50-day average, and is {{T['price']/T['sma200']-1:p}} above its 200-day average. It moves about {{T['atr_pct']:p}} on an average day. Support near $103 and $85 is far above my buy price. The stock was last near {{buy:px}} on 31 December 2025, when twelve-month sales were about 15% lower than now.

## Main risks to owning it

- **AI orders dry up or move.** Better models may need fewer tests. Large buyers can split orders with GenScript or robot labs.
- **Price.** Sales per gene fell 8% in FY26. New plant across the industry could make that worse.
- **A large diagnostics customer leaves.** It has not happened, but one account held back growth in early FY26.
- **Cost control.** Selling and overhead, with stock pay, grew 22% in FY26, the same as sales. I assume {{R('sga','Base','FY27')/301.2-1:p}} in FY27, about half the pace of sales. FY26 gives no sign of that.
- **Dilution.** Another $100M of shares can be sold at any time, and 4.7M unvested awards are already in my count.

**It is three years on and the stock is down 80%. What happened?** This is my bear case. Three AI labs finished building their training sets in 2028 and did not reorder. Sales fell from {{R('rev','Bear','FY27'):m}} to {{R('rev','Bear','FY28'):m}} just as the new machines arrived. Gross margin fell to {{R('gp','Bear','FY28')/R('rev','Bear','FY28'):p}}. Twist cut staff and stopped the second half of its building plan. It never ran out of money, with {{R('cash','Bear','FY28'):m}} still in the bank. But buyers who had paid 18 times sales for growth would now pay two or three.

**What would make me change my mind (up).** AI sales above $140M in FY27, with signed volume contracts and disclosed concentration. Or four quarters in which 75% of new sales reaches gross profit while selling cost grows at half the pace of sales. Either would lift my odds of the bull case. A price below {{buy:px}} with the facts unchanged would also do it.

**What I would sell on, if I owned it.** AI sales flat for two quarters. Twist stops reporting AI. Gross margin under 51% for two quarters. Selling cost growing faster than sales in FY27. A second share sale within a year.

## What I could not verify

- **AI sales, accounts and concentration.** The totals come from a third-party call transcript. The number of accounts and the split between large and small are my estimates.
- **Margins by product.** Twist reports one segment. My variable costs by line are guesses fitted to the total.
- **Tax losses.** Federal losses are $1.14B. A past ownership change limits some of them, but the amount is not given. I use $1.05B, and give no value to any left after year ten.
- **Shares sold after 11 November 2026,** and why the share count rose by 0.37M between year end and that date. I assume awards vested.
- **The short reports,** and whether the court has given final approval to the class action settlement.
- **A possible bias.** This memo was drafted with an AI model made by Anthropic, which used Twist as a test lab for its protein designs. I give that link no value beyond what is in guidance.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
