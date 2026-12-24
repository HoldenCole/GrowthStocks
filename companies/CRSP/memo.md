# CRISPR Therapeutics (CRSP): real science, but the cash is already being spent

> **Verdict: AVOID at {{price:px2}}.** Buy below **{{buy:px}}**. Confidence: medium that the stock is overpriced, low on the exact value, because most of it rests on trials that have not started and on costs the company does not disclose. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is {{.5*V('val','Bear')+.4*V('val','Base')+.1*V('val','Bull'):px}} to {{V('val','W')+R('x_tail5','Base','FY26')+R('x_opt','Base','FY26'):px}}. The low end uses 50% bear and 10% bull odds. The high end adds a 5% chance of a result better than my bull case, plus better contract terms on Casgevy. Nothing in that range gets near {{price:px}}.

The value comes from a programme-by-programme model. Each drug's cash flows are multiplied by its chance of getting that far. This is called risk-adjusted net present value, or rNPV. A normal cash flow model does not suit a company with almost no revenue.

## The case in five points

1. **Cash is the largest asset.** The company held {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} on 30 September. Take off the $600M convertible and that is about {{R('x_g1','Base','FY26'):px}} a share. So {{(1-R('x_g1','Base','FY26')/price):p}} of the price is a bet on the science.
2. **Overhead and research eat that cash.** In my base case, costs that belong to no single drug take {{R('x_ovh','Base','FY26'):m}} off the value. That is about as much as the net cash of {{HQ('Cash, restricted cash and marketable securities','2026-09-30')-600:m}}.
3. **Casgevy is growing but does not earn money for CRSP yet.** Vertex sold $99M in the third quarter, nearly six times a year earlier. CRSP was still charged $41M for its 40% share of the loss. I expect the first profit in 2030.
4. **Two outside trials hurt the pipeline in seven weeks.** Milvexian failed to prevent strokes, which weakens CTX611. Pelacarsen lowered Lp(a) by 78% and patients did no better, which removes most of the reason for CTX321.
5. **The price needs far more than I can support.** With my pipeline odds, Casgevy must peak near {{R('x_kcs','Base','FY26'):m}} a year. With my Casgevy forecast, every chance of approval must be {{R('x_kp','Base','FY26'):n1}} times higher, which puts most of them above 100%.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** The median analyst target is about $80. Buyers see the first approved CRISPR drug, several drugs with strong early data, and enough cash for years. The market pays about {{R('x_need','Base','FY26'):m}} for the business after cash.

**On revenue, consensus looks wrong rather than different.** The analyst mean is $121M for 2027 and $491M for 2028. I have {{R('rev','Base','FY27'):m}} and {{R('rev','Base','FY28'):m}}. Estimates for 2027 run from $2M to $532M. I think some analysts count CRSP's share of Casgevy sales as revenue. CRSP does not report it that way: Vertex books the sales, and CRSP books 40% of the loss as an expense.

**On profit, the gap is real.** For 2028, consensus is a loss of $1.98 a share. I have a loss of {{-R('eps','Base','FY28'):px}}. Consensus seems to assume Casgevy turns profitable by then. I still have a {{R('cost_cg','Base','FY28'):m}} loss share that year, because programme costs were about $202M last quarter and Vertex says it is building factories ahead of demand. For 2026 I am in line. I ignored the means for 2029 and 2030, since one estimate of $32B distorts them.

**Why the market may be right.**

- **A buyer would not keep the overhead.** Remove every company-level cost and my weighted value is {{R('x_g2w','Base','FY26'):px}} a share, and {{R('x_g2','Base','FY26'):px}} in the base case. Lilly paid about $1B for Verve at a similar stage, and $3.25B upfront for Kelonia. This is the best argument for the stock, and it still does not reach {{price:px}}.
- **Peers trade at similar levels.** At Beam's enterprise value, CRSP would be worth {{R('x_beam','Base','FY26'):px}} a share. At Intellia's, {{R('x_ntla','Base','FY26'):px}}.
- **My cases leave out a clean sweep.** If the bull company also won approval for CTX310, CTX611 and both uses of zugo-cel, it would be worth {{R('x_tail','Base','FY26'):px}} a share. A 5% chance of that adds {{R('x_tail5','Base','FY26'):px}} to the weighted value.
- **Casgevy could surprise.** More than 750 people have started treatment and only about 200 have received their cells. The queue is real.

For today's price to be fair on my three cases, the bull case would need odds of {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}. I give it {{V('prob','Bull'):p}}.

## The business

CRSP edits genes to treat disease. It has one approved product, sold by a partner, and seven programmes I value one at a time.

| Programme | Stage | CRSP share | Weighted chance of approval | Base peak sales | Base value per share |
|---|---|---|---|---|---|
| Casgevy (sickle cell, beta thalassemia) | On sale | 40% | n/a | {{max([R('cg_sales','Base','FY34'),R('cg_sales','Base','FY35')]):m}} | {{R('v_casg','Base','FY26')/shares:px}} |
| CTX310 (severe high triglycerides) | Phase 1b | 100% | {{R('x_wt','Base','FY26'):p}} | {{R('w_pk_c310','Base','FY26'):m}} | {{R('v_c310','Base','FY26')/shares:px}} |
| CTX611 (blood clots) | Phase 2 | 50% | {{R('w_p_fxi','Base','FY26'):p}} | {{R('w_pk_fxi','Base','FY26'):m}} | {{R('v_fxi','Base','FY26')/shares:px}} |
| Zugo-cel (lymphoma) | Phase 1/2 | 100% | {{R('w_p_zon','Base','FY26'):p}} | {{R('w_pk_zon','Base','FY26'):m}} | {{R('v_zon','Base','FY26')/shares:px}} |
| Zugo-cel (autoimmune) | Phase 1 | 100% | {{R('w_p_zai','Base','FY26'):p}} | {{R('w_pk_zai','Base','FY26'):m}} | {{R('v_zai','Base','FY26')/shares:px}} |
| CTX340 (blood pressure) | Phase 1/2 | 100% | {{R('w_p_c340','Base','FY26'):p}} | {{R('w_pk_c340','Base','FY26'):m}} | {{R('v_c340','Base','FY26')/shares:px}} |
| CTX460 (alpha-1 deficiency) | Phase 1/2 | 100% | {{R('w_p_c460','Base','FY26'):p}} | {{R('w_pk_c460','Base','FY26'):m}} | {{R('v_c460','Base','FY26')/shares:px}} |
| CTX321 (Lp(a)) | Preclinical | 25% assumed | {{R('w_p_lpa','Base','FY26'):p}} | {{R('w_pk_lpa','Base','FY26'):m}} | {{R('v_lpa','Base','FY26')/shares:px}} |

A value near zero does not mean a bad drug. It means the expected profit about equals the cost of finding out.

**My odds are not harsh.** Industry records from 2011 to 2020 show that 6.6% of hormone and metabolic drugs in Phase 1 reach the market, and 15% of those in Phase 2. I give CTX310 {{R('x_wt','Base','FY26'):p}}. The rNPV tab shows every programme beside its industry rate.

**Casgevy.** The treatment works: all 45 sickle cell patients followed for a year were free of crises. The problem is the process, which takes months and needs harsh chemotherapy. About 64 people were infused in 2025 and about 128 in the first nine months of 2026. Sales must reach roughly {{R('cg_be','Base','FY27'):m}} a year at 2027 costs before CRSP makes a cent. Then half of my assumed profit share goes to repay $222M of deferred costs to Vertex.

**CTX310.** One infusion cut triglycerides by 63% at day 30 in ten patients. But olezarsen, which needs regular dosing, already cuts pancreatitis attacks by 85%, and plozasiran has an approval date of 2 May 2027. Olezarsen sold only $9M in the US last quarter, and its maker cut its 2026 guidance to about $50M. A permanent edit must persuade doctors who are slow to use a reversible drug.

**CTX611.** The knee surgery result is due any day. I found none by 24 December. Earlier Factor XI drugs matched or beat the standard drug in knee surgery, so a good result matters less than it seems. The money is in stroke and heart rhythm patients. Of the four large trials of this class I found, one worked. Milvexian has just failed in 12,523 stroke patients.

**Zugo-cel.** It is a cell therapy made from donors, so it is ready to use. Ten of 15 lymphoma patients had a complete response at the best dose. Severe immune reactions hit 18%. Breyanzi, made from the patient's own cells, sold $526M last quarter.

**Management.** Samarth Kulkarni is both chief executive and chair. The finance chief resigned in October. About 31% of votes opposed the pay plan in June. I found no open-market purchases by insiders from March to November.

## Growth, margins and cash

![Casgevy sales in each case against the level needed to break even](charts/casgevy.png)

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| R&D | {{HA('Research and development','2025-12-31'):m}} | {{R('rnd','Base','FY26'):m}} | {{R('rnd','Base','FY27'):m}} | {{R('rnd','Base','FY28'):m}} | {{R('rnd','Base','FY31'):m}} | {{R('rnd','Base','FY36'):m}} |
| Operating income | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Cash at year end | {{HA('Cash, restricted cash and marketable securities','2025-12-31'):m}} | {{R('cash','Base','FY26'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY31'):m}} | {{R('cash','Base','FY36'):m}} |

These are expected values. A drug with a 20% chance adds a fifth of its sales. No real year will look like this.

- **Revenue is noise for now.** $12.3M of the $12.7M booked last quarter was a one-time release when Vertex dropped an option.
- **Runway is long, but the convertible shortens it.** $600M falls due on 1 March 2031. The notes convert at $76.56, so I count them as debt in every case where the price stays below that.
- **I expect a share sale by 2029.** The base case raises {{R('raise_s','Base','FY29'):m}} then. Without it, cash falls to {{R('cash','Base','FY33')-R('raise_s','Base','FY29'):m}} in 2033. If every late-stage trial goes ahead, it runs out around the time the notes fall due. The Runway tab shows this year by year.
- **Phase 3 cost is a guess.** The company has not said how large its trials will be. I used 1,000 to 1,500 patients for CTX310 and 6,000 to 10,000 for CTX611.

![Free cash flow and net cash by scenario](charts/cash.png)

## Valuation and scenarios

![Base case value per share, part by part](charts/parts.png)

The discount rate is {{K('wacc'):p1}}. Trial risk is already in the odds, so the rate covers business and funding risk only. Practitioners use about 10% to 13% for such assets. At 9% the weighted value is {{R('x_d9','Base','FY26'):px}}, and at 13% it is {{R('x_d13','Base','FY26'):px}}.

| | What happens | Casgevy sales 2031 | CTX310 chance | Free cash flow 2028 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Beam's rival takes new patients from 2028. CTX611 most likely stops. CTX310 meets a safety limit or a crowded market. Research is halved by 2029 and CRSP swaps its Casgevy share for a royalty | {{R('cg_sales','Bear','FY31'):m}} | {{K('c310_p1','Bear')*K('c310_p2','Bear')*K('c310_p3','Bear'):p}} | {{R('fcf','Bear','FY28'):m}} |
| Base ({{V('prob','Base'):p}}) | Casgevy reaches {{R('cg_sales','Base','FY35'):m}} in the mid 2030s. The pipeline has roughly average luck | {{R('cg_sales','Base','FY31'):m}} | {{K('c310_p1')*K('c310_p2')*K('c310_p3'):p}} | {{R('fcf','Base','FY28'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Gentler preparation takes Casgevy past $3B. CTX310 and zugo-cel enter late-stage trials with clean safety. The notes convert | {{R('cg_sales','Bull','FY31'):m}} | {{K('c310_p1','Bull')*K('c310_p2','Bull')*K('c310_p3','Bull'):p}} | {{R('fcf','Bull','FY28'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: two outside trials have already gone wrong, a Casgevy rival files about now, and a patient died after a similar liver-directed edit at Intellia. Bull at {{V('prob','Bull'):p}}: it needs Casgevy to grow about eightfold from today's rate and most of the pipeline to go well.

**Why is the value below net cash?** I assume the company keeps spending. In my view the drugs in hand do not earn back the cost of the company around them. In the bear case, winding up at the end of 2028 would return about {{R('x_wind','Base','FY26'):px}} a share in today's money, more than the {{V('val','Bear'):px}} I use. Boards rarely do this in time. My buy price of {{buy:px}} is below net cash for the same reason.

**Other methods.** The standard ten-year cash flow model gives {{V('dcf','Bear'):px}}, {{V('dcf','Base'):px}} and {{V('dcf','Bull'):px}} for bear, base and bull. The year-five exit value gives {{V('pvexit','Bear'):px}}, {{V('pvexit','Base'):px}} and {{V('pvexit','Bull'):px}}. Both have zero weight. They use the same forecasts, so their agreement is not independent proof.

**What today's price needs.** Starting from my base case, it needs something like one of these:

- Casgevy sells {{R('x_kc','Base','FY26'):n1}} times my forecast every year, with a peak near {{R('x_kcs','Base','FY26'):m}}. Sales now run at about $400M a year.
- Every pipeline drug, if approved, sells {{R('x_ks','Base','FY26'):n1}} times my forecast.
- Every chance of approval is {{R('x_kp','Base','FY26'):n1}} times mine. That is impossible for five of the seven.
- A mix: Casgevy at twice my forecast and four times the odds on every other drug gives {{R('x_mix','Base','FY26'):px}}, which is close.

The usual reverse cash flow test says revenue must grow about {{REV(2)['g']:p}} a year for ten years. It ignores the losses on the way and starts from one-time revenue, so I do not rely on it.

**What changes the answer most.** First, Casgevy's peak. Doubling it adds {{R('x_cg2','Base','FY26'):px}} to the base value. Second, spending that belongs to no drug: {{-R('v_urd','Base','FY26')/shares:px}} a share. Third, Casgevy's fixed cost, which nobody discloses. A contract right to swap the 40% share for a royalty could add {{R('x_opt','Base','FY26'):px}} to the base value. The filing does not say whether it still applies to an approved drug.

**I changed the inputs once after seeing results.** My first run gave $0.01, $3.32 and $47.77, or $11.05 weighted. I then let research spending fall sooner, let Casgevy's fixed cost fall as it matures, and gave the bear case the royalty swap. Each made the assumptions more consistent. Together they raised the value.

## Catalysts and entry

- **Any day to early 2027:** CTX611 knee surgery result.
- **Early 2027:** Beam files its sickle cell therapy, fourth-quarter results, and Vertex's 2027 guidance.
- **First quarter 2027:** milvexian's heart rhythm trial. A win would revive the best CTX611 market.
- **10 March 2027:** FDA date for Intellia's drug, which would be the first approved CRISPR edit done inside the body.
- **2027:** up to three late-stage trial starts, and first data for CTX340 and CTX460.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its July high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. The trend is down. Support sits just below today's price, near $39. The chart gives no reason to act early.

## Main risks to owning it

- **Trial failure.** Most drugs at this stage fail, and one bad result can take a large part off the price in a day.
- **Class safety.** CTX310, CTX340 and CTX460 all edit genes in the liver. A death at Intellia led to an FDA hold of about four months.
- **Partner control.** Vertex runs Casgevy, sets the budget, and sends CRSP the bill.
- **Competition.** Casgevy, CTX310, CTX611 and CTX460 each face a rival that is further ahead or easier to use.
- **Dilution.** $557M of shares can be sold at any time under the existing programme.
- **Patents and claims.** US patent rulings favour the Broad Institute. A licensor dispute carries an $18M reserve and could cost much more.

**It is three years on and the stock is down 70%. What happened?** CTX611 passed its knee trial, but regulators asked for a stroke trial twice the planned size and the programme stopped. A liver signal limited CTX310 to the sickest patients. Beam's therapy launched in 2028, and new Casgevy patients fell. Casgevy sold {{R('cg_sales','Bear','FY29'):m}} in 2029. CRSP had burned through {{HQ('Cash, restricted cash and marketable securities','2026-09-30')-R('cash','Bear','FY29'):m}} by then and still owed $600M. Buyers priced it at less than its cash. The sales and cash figures come from my bear case. The events are my illustration of how it could happen.

**What would make me change my mind (up).** Casgevy above $200M in a quarter with CRSP's charge below $20M. Milvexian winning in heart rhythm patients. Or a partner paying more than $500M upfront for CTX310 or zugo-cel. A price near net cash, about {{R('x_g1','Base','FY26'):px}}, would also earn a fresh look.

**What I would sell on, if I owned it.** Two quarters of falling Casgevy patient starts. A serious liver event in any CRSP trial. Three late-stage trials started at once without a partner. A share sale below $35.

## What I could not verify

- **Casgevy's costs.** Neither company gives cost of goods, net price, or the split of spending. I inferred total cost from CRSP's 40% charge. My 32% variable cost is weakly supported.
- **The yearly cap on repaying Vertex.** The filing says a maximum exists and gives no figure. I assumed half of CRSP's profit.
- **Phase 3 size, cost and timing.** Not disclosed. Peak sales are my own estimates, not taken from published forecasts.
- **CTX611 patents.** I assumed 11 years of protection.
- **Early platform value.** The {{K('plat'):m}} in the base case is a judgment, not a calculation. It is {{R('v_plat','Base','FY26')/V('val','Base')/shares:p}} of base value.
- **Long-term Casgevy consensus.** I found only pages that copy each other with no named source, so I did not use them.
- **The success rates** for cell therapy and siRNA rest on small samples.
- **Tax.** The three statements do not expire old losses. The rNPV does, over seven years.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
