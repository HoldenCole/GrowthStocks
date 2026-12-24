# Intellia Therapeutics (NTLA): one bet on two gene-editing drugs, at a price that is about fair

> **Verdict: START BUYING at {{price:px2}}, but only a small first position.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds of the big idea below. My bear and base cases, {{V('prob','Bear')+V('prob','Base'):p}} of the odds together, lose most of your money. The bull case supplies {{V('prob','Bull')*V('val','Bull')/V('val','W'):p}} of the value. Confidence: low. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year. The figure in the table is the return on the average price, which the bull case lifts.

**How exact is this?** Not very. It is close to a view on one number, the odds of the bull case. At 10% bull odds the weighted value is {{.45*V('val','Bear')+.45*V('val','Base')+.1*V('val','Bull'):px}}. At 30% it is {{.25*V('val','Bear')+.45*V('val','Base')+.3*V('val','Bull'):px}}. Today's price needs {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}. I give it {{V('prob','Bull'):p}}. I cannot prove either number.

The value comes from a drug-by-drug model. Each drug's cash flows are multiplied by its chance of getting that far. This is called risk-adjusted net present value, or rNPV.

{{BUYZONE}}

**How to act on it.** The weighted value without the big idea is {{V('val','W'):px}}, a little below the price. So there is no margin of safety today. Size the first position as money you can lose. The FDA decision on 10 March 2027 is close. On approval my value moves to {{R('z_r_ok','Base','FY26'):px}}. On a final rejection it falls to {{R('z_r_crl','Base','FY26'):px}}. Approval adds little because I already expect it. If you wait, the cost is whatever the price does on the day.

**What would flip the signal.** The price sits well inside the range, but small changes move it out.

| One change at a time | Price is above the range if | Price is in the buy-more range if |
|---|---|---|
| Share price | above {{ZV('start',2):px2}} | at or below {{ZV('start',0):px2}} |
| Odds of the bull case, now {{V('prob','Bull'):p}} | below {{R('z_f_bull0','Base','FY26'):p1}} | above {{R('z_f_bull1','Base','FY26'):p1}} |
| Lonvo-z net price, now ${{K('lz_price'):n2}}M in base | below ${{K('lz_price')*R('z_f_lzpx0','Base','FY26'):n2}}M | above ${{K('lz_price')*R('z_f_lzpx1','Base','FY26'):n2}}M |
| Lonvo-z patients from 2028 | {{1-R('z_f_lzup0','Base','FY26'):p}} fewer | {{R('z_f_lzup1','Base','FY26')-1:p}} more |
| Nex-z odds of winning its heart trial | {{1-R('z_f_nxod0','Base','FY26'):p}} lower | {{R('z_f_nxod1','Base','FY26')-1:p}} higher |

## The case in five points

1. **Lonvo-z works.** One infusion cut swelling attacks in hereditary angioedema (HAE) by 87% against placebo. The FDA date is 10 March 2027, with priority review and no advisory meeting planned. I give {{R('z_w_lz','Base','FY26'):p}} odds of approval.
2. **It can be used once per patient, in a market with good drugs.** About 7,500 Americans are treated for HAE. I expect about {{R('z_pt_lz','Base','FY26'):n}} to take lonvo-z in its best year and peak US sales of {{R('z_pk_lz','Base','FY26'):m}} in 2026 dollars.
3. **The heart drug, nex-z, is the larger prize and the longer shot.** A drug with the same target failed its heart trial this year. I give nex-z a {{R('z_b_cm','Base','FY26'):p}} chance in my base case.
4. **The company costs more than the drugs earn unless one goes very well.** In the base case the drugs, platform and tax savings are worth {{R('z_x_gross0','Base','FY26'):m}}. Research, overhead and stock pay cost {{R('z_x_ovh','Base','FY26'):m}}.
5. **More shares are likely.** Without new money, base case cash falls to {{R('z_run27','Base','FY26'):m}} at the end of 2027 and runs out in 2028.

![Value per share by scenario against today's price](charts/value.png){4.0}

## Where I differ from the market, and why the market may be right

**The market's view.** The median analyst target is $15 on one site and $13 on another. The range is $8 to $49. The market pays {{R('z_x_need','Base','FY26'):m}} for the business after cash. Bank of America cut its target to $14 in December.

**On sales, I am close to consensus for two years, then well below.**

| Revenue | FY27 | FY28 | FY29 | FY30 |
|---|---|---|---|---|
| Consensus | $82M | $210M | $595M | $1.3B |
| Mine, base | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY30'):m}} |
| Mine, bull | {{R('rev','Bull','FY27'):m}} | {{R('rev','Bull','FY28'):m}} | {{R('rev','Bull','FY29'):m}} | {{R('rev','Bull','FY30'):m}} |

The FY30 mean rests on five analysts, from $462M to $3.9B. It counts success in full. Mine is multiplied by the odds. My bull case is above it, so the bull is not a cautious one. Evercore put lonvo-z at up to $500M at its peak, close to my base.

**On profit, we agree in dollars at first.** I have a loss of {{-R('eps','Base','FY27'):px}} a share in 2027 against $2.96, and {{-R('eps','Base','FY28'):px}} in 2028 against $2.21. My losses are spread over more shares, because I assume the company sells stock.

**Why the market may be right.**

- **A buyer would drop much of the cost.** If a buyer removed half of research, overhead and stock pay, the weighted value would be {{R('z_g4w','Base','FY26'):px}}. A buyer that already sells HAE drugs could justify about {{R('z_g5w','Base','FY26'):px}}. Lilly paid about $0.94B in cash for Verve, an earlier-stage gene editor, in 2025.
- **I give a sale of the company {{R('z_ps','Base','FY26'):p}} odds in base and {{R('z_psb','Base','FY26'):p}} in bear.** This is a judgment. Counting it would lift the weighted value to {{R('z_psw','Base','FY26'):px}}, and the signal would not change. In bear it adds nothing. I leave it out because the CRSP and Beam models do.
- **My averages hide a limit on losses.** Shareholders cannot lose more than everything. If I stop the loss at zero in each heart-trial outcome, not on the average, the weighted value is {{R('z_nest','Base','FY26'):px}}.
- **Against that, new shares.** Selling $368.5M of stock at today's price would lower the weighted value to {{R('z_rs368','Base','FY26'):px}}. In the bear case the new money is lost too. The two points about cancel.

**The base case is worth less than net cash.** Cash less the loan is {{R('z_g1','Base','FY26'):px}} a share. My base is {{V('val','Base'):px}}. That is a view on spending: I assume the company runs on alone and pays for research I give little credit for. A sale of the company is the main way the base case could be too low.

## If the future arrives: one infusion replaces a lifetime of shots, in two diseases

Suppose nex-z becomes the main treatment for this heart disease and lonvo-z sells as well as in my bull case. By 2038 Intellia sells {{FR('rev'):m}} a year at a {{FR('mg'):p}} margin. Nex-z makes up about $9B of that. In 2026 dollars that is about 60% of the roughly $12B a year that all drugs for the disease sell now.

| If it happens | |
|---|---|
| Share price in 2038 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs, on top of my three cases | {{FR('odds'):p1}} |

**I give it {{FR('me'):p}}.** Nex-z reaches the heart market in {{R('z_s_cm','Base','FY26'):p}} of my weighted outcomes. I give it a 10% chance of then taking most of the market, because it arrives fourth and after generics. Lonvo-z must also do well, at 50%. The top of my bull case already holds a little of this, so the 1% is not all extra. That lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 5% it would be {{FR('v5'):px}}.

**What would raise my odds by 2029:** two years of paid lonvo-z use with no serious liver event, a nex-z heart trial that finishes on a sound plan, and Regeneron choosing to co-sell.

## The business

Intellia makes drugs that edit genes inside the liver. Nothing is on sale. Revenue today is Regeneron paying a quarter of the nex-z trial cost.

| Drug | Stage | Chance of approval, weighted | Industry rate | Chance it stays on sale, weighted | Base peak sales, 2026 dollars | Base value per share |
|---|---|---|---|---|---|---|
| Lonvo-z (HAE) | FDA review | {{R('z_w_lz','Base','FY26'):p}} | 94% | {{R('z_s_lz','Base','FY26'):p}} | {{R('z_pk_lz','Base','FY26'):m}} | {{R('v_lz','Base','FY26')/shares:px}} |
| Nex-z, heart (ATTR-CM) | Phase 3 | {{R('z_w_cm','Base','FY26'):p}} | 46% | {{R('z_s_cm','Base','FY26'):p}} | {{R('z_pk_cm','Base','FY26'):m}} | {{R('v_cm','Base','FY26')/shares:px}} |
| Nex-z, nerves (ATTRv-PN) | Phase 3, full | {{R('z_w_pn','Base','FY26'):p}} | 57% | {{R('z_s_pn','Base','FY26'):p}} | {{R('z_pk_pn','Base','FY26'):m}} | {{R('v_pn','Base','FY26')/shares:px}} |

The two chance columns differ because my bear case stops all three drugs after 2028, or before launch, when they do not pay their way. Nex-z sales are worldwide and before Regeneron's quarter.

### Lonvo-z

**The price is not set.** Yearly preventive drugs cost more than $700,000 a year at list. The company tests two to five times that with payers. Its finance chief expects "a lot of resistance" at the top. I use a net price of ${{K('lz_price','Bear'):n1}}M, ${{K('lz_price'):n1}}M and ${{K('lz_price','Bull'):n1}}M in the three cases. At ${{K('lz_price'):n1}}M the drug pays back in about three years against today's $641,000 of yearly care.

**The speed of switching is the key unknown.** About 20% of patients on yearly drugs change drug each year. I assume lonvo-z wins about a quarter of them at its peak. Company-paid surveys say 44% of patients would pick it first. I treat that as my bull case. Few patients who only treat attacks will want a permanent edit.

**Hemgenix is the warning.** It is a one-time liver treatment for haemophilia B, also with good rivals. It passed 100 patients worldwide 3.7 years after approval. I estimate that is about {{R('z_hem','Base','FY26'):p}} of eligible Americans.

| Share of eligible US patients treated about four years after approval | |
|---|---|
| Lonvo-z, bear, if it stayed on sale | {{R('z_pen30_bear','Base','FY26'):p}} |
| Lonvo-z, base | {{R('z_pen30','Base','FY26'):p}} |
| Hemgenix, my estimate | {{R('z_hem','Base','FY26'):p}} |
| Lonvo-z, bull | {{R('z_pen30_bull','Base','FY26'):p}} |

So my base assumes lonvo-z sells at about the Hemgenix pace. Lonvo-z should be easier: a four-hour infusion with no virus. But Hemgenix also had a supply gap, and BioMarin withdrew its own one-time drug, Roctavian, in February 2026.

![Lonvo-z patients treated in each case](charts/lonvo.png){5.0}

The bear line shows the pace if lonvo-z stayed on sale. In my bear case it is dropped after 2028.

### Nex-z

**The failed trial matters.** Eplontersen lowers the same protein, by 77%. Its heart trial missed. Patients already on a stabiliser pill, such as tafamidis, did no better (rate ratio 1.14). Those not on one did (0.71). About 80% of nex-z trial patients take a stabiliser. The company says it planned for that.

**How I set the odds.** I pooled that trial with the winning vutrisiran trial. Reading them by stabiliser use gives nex-z a {{R('z_o_lo','Base','FY26'):p}} chance of winning. Ignoring stabilisers gives {{R('z_o_hi','Base','FY26'):p}}. My bear, base and bull use the low, the middle and the high. The industry rate is 55%. Two trials are thin evidence.

**Liver safety.** A patient died in November 2025 after a severe liver injury and other illness. The FDA held the trials for up to four months. The worst liver rises were in people with one gene type, HLA-C*05:01, which 10% to 12% carry. The trial now tests for it and lets carriers decide. I assume carriers will not take the drug once it is on sale. The company says the marker is specific to nex-z.

**Timing.** Management gives no date. The registry says December 2027, but the trial runs until enough events happen, and about half of the patients may still be needed. My base launch year is {{K('cm_launch'):s}}. Generic tafamidis may arrive in June 2031.

**Regeneron** pays about 25% of nex-z costs and takes 25% of profit. It has no share of lonvo-z.

**People.** The chief medical officer joined in October 2026, five months before the FDA date. A director bought $1.4M of stock at $9.35 in January 2026, more than the chief executive and finance chief sold under set plans.

## Growth, margins and cash

| Base case | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating income | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Cash at year end | {{HA('Cash, restricted cash and marketable securities','2025-12-31'):m}} | {{R('cash','Base','FY26'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY31'):m}} | {{R('cash','Base','FY36'):m}} |

These are expected values. A drug with a 20% chance adds a fifth of its sales. No real year will look like this.

- **Cash.** Intellia held $614.8M on 30 September and used $85.4M in the quarter. It says this lasts "at least into 2028" without lonvo-z sales or more loans. My model agrees.
- **Launch cost is already here.** Overhead rose from $30.5M to $46.1M a quarter in a year. I put the 2027 launch team at {{R('lz_fix','Base','FY27'):m}} before sales start in the third quarter.
- **The loan.** OrbiMed lent $75M at about 11%, due September 2031. Another $75M comes with approval. The loan is secured on everything, patents included.
- **Share sales.** The base case sells {{R('raise_s','Base','FY27')+R('raise_s','Base','FY28')+R('raise_x','Base','FY28')+R('raise_x','Base','FY29')+R('raise_x','Base','FY30')+R('raise_x','Base','FY31'):m}} of stock through 2031. Diluted shares go from {{shares:n}}M to {{R('sh','Base','FY31'):n}}M. That needs more than the 240M now authorised, so holders would have to vote.

![Free cash flow and net cash by scenario](charts/cash.png){5.2}

## Valuation and scenarios

![Base case value per share, part by part](charts/parts.png){5.6}

The discount rate is {{K('wacc'):p1}}, the same as for CRISPR Therapeutics (CRSP). At 9% the weighted value is {{R('z_d9','Base','FY26'):px}}. At 13% it is {{R('z_d13','Base','FY26'):px}}. That spread sets the buying range, so the range understates how much I do not know.

| | What happens | US patients 2030 | Lonvo-z net price | Nex-z heart odds | Free cash flow 2028 |
|---|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Doctors wait for longer data. The sales team does not pay for itself, so lonvo-z is dropped after 2028. The heart trial stops too. The cash is gone | none | ${{K('lz_price','Bear'):n1}}M | stopped | {{R('fcf','Bear','FY28'):m}} |
| Base ({{V('prob','Base'):p}}) | On-time approval, uptake like Hemgenix. Nex-z finishes its trial with modest odds | {{R('lz_pts','Base','FY30'):n}} | ${{K('lz_price'):n1}}M | {{R('z_b_cm','Base','FY26'):p}} | {{R('fcf','Base','FY28'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Management delivers on time. Lonvo-z peaks near {{R('z_pk_lz_bull','Base','FY26'):m}}. Nex-z is clean and has about even odds in the trial itself | {{R('lz_pts','Bull','FY30'):n}} | ${{K('lz_price','Bull'):n1}}M | {{K('cm_p1','Bull')*K('cm_p2','Bull')*K('cm_p3','Bull'):p}} | {{R('fcf','Bull','FY28'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: slow launches are normal for one-time drugs whose patients already have good options, and nex-z has had a death. Bull at {{V('prob','Bull'):p}}: it needs a fast launch and a clean heart trial together.

**The bear is close to zero, and I checked it.** Closing the company at the end of 2028 leaves {{R('z_wind','Base','FY26'):px}} for shareholders after the loan, leases and closing costs. Selling lonvo-z to a rival at that point leaves {{R('z_wsale','Base','FY26'):px}}.

**What today's price needs, starting from my base case.** One of these:

- Lonvo-z sells {{R('z_x_kl','Base','FY26'):n1}} times my forecast every year, a peak near {{R('z_x_kls','Base','FY26'):m}}.
- Nex-z has an {{R('z_x_kp','Base','FY26'):p}} chance of reaching heart patients, not {{R('z_b_cm','Base','FY26'):p}}.
- Nex-z, if approved, sells {{R('z_x_kn','Base','FY26'):n1}} times my forecast.

**What moves the weighted value of {{V('val','W'):px}}.** Each line reruns the whole model with one change.

| Change | Weighted value |
|---|---|
| Lonvo-z: 50% more patients in every case | {{R('z_t_win_up','Base','FY26'):px}} |
| Lonvo-z: half as many patients in every case | {{R('z_t_win_dn','Base','FY26'):px}} |
| Lonvo-z: net price $2.8M in every case | {{R('z_t_p_hi','Base','FY26'):px}} |
| Lonvo-z: net price $1.4M in every case | {{R('z_t_p_lo','Base','FY26'):px}} |
| Lonvo-z: one year late | {{R('z_t_late','Base','FY26'):px}} |
| Nex-z wins in the heart (case odds moved to fit) | {{R('z_r_nx1','Base','FY26'):px}} |
| Nex-z fails in the heart (case odds moved to fit) | {{R('z_r_nx0','Base','FY26'):px}} |
| Nex-z: heart trial at the 55% industry rate in every case | {{R('z_t_nxb','Base','FY26'):px}} |
| Nex-z: price 40% higher in every case | {{R('z_t_nx_px','Base','FY26'):px}} |
| Second patent licence at 8% of sales in every case | {{R('z_t_lic','Base','FY26'):px}} |
| Research, overhead and stock pay 25% lower from 2028 | {{R('z_t_cut','Base','FY26'):px}} |

**Patents.** Intellia's core rights come from the University of California side, through Caribou, for a low to mid single-digit royalty. I use {{K('roy1'):p}}. In March 2026 the US patent board again ruled for the Broad Institute. I found no Broad licence. I add a second royalty of {{K('roy2','Bear'):p}}, {{K('roy2'):p}} and zero in the three cases.

**Against the CRSP model.** The discount rate, the case odds, the success-rate source and price growth match. Company costs are charged in full in both. Three things differ. Intellia pays the US tax rate of {{K('tax_rate'):p}}, not the Swiss 13%. I let past losses offset {{K('nol_lim'):p}} of profit, below the US legal limit of 80%, because share sales can restrict their use. Swiss losses have no such cap but expire. At 80% the weighted value is {{R('z_t_nol','Base','FY26'):px}}. Research also fades faster, because Intellia has two late-stage drugs and no large early pipeline. CRSP was still being corrected as I wrote, so check this again.

**What I changed after the first result.** A draft of this model gave $8.60 before the big idea. I rebuilt it separately and checked it for faults found in the Beam model. I fixed these: the patient pool shrank too slowly, unvested awards were counted twice, working capital was never paid back, and loss-making last years were kept. The bear also kept selling drugs that lost money. The fixes give {{V('val','W'):px}}. The big idea was smaller than the bull case, so I rebuilt it and cut its odds from 3% to {{FR('me'):p}}.

The standard ten-year cash flow model gives {{V('dcf','Bear'):px}}, {{V('dcf','Base'):px}} and {{V('dcf','Bull'):px}}. It assumes sales last forever, so I give it no weight. The usual reverse cash flow test starts from Regeneron's payments, so I do not rely on it.

## Catalysts and entry

- **10 March 2027:** FDA decision on lonvo-z. The price should follow within weeks.
- **Third quarter 2027:** first real lonvo-z sales. I have {{R('rev_lz','Base','FY27'):m}} for the year.
- **23 April 2027 and second half 2027:** three rival HAE drugs report results or reach FDA.
- **2027:** heart trial finishes enrolment, and Regeneron's co-selling choice comes closer.

**Chart.** The trend is down. The stock is {{abs(T['dd_high']):p}} below its July high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It sits above its December low of $8.79. The chart gives no reason to hurry.

## Main risks to owning it

- **Uptake.** A drug taken once, in place of drugs that work, may sell far more slowly than doctors say in surveys.
- **Another liver event.** Both drugs use a similar delivery particle. One more death could end nex-z and frighten HAE patients.
- **Dilution.** $368.5M of stock can be sold at any time.
- **Rivals.** Twice-yearly HAE injections report in the second half of 2027.
- **Debt and patents.** A secured lender ranks ahead of you, and a second licence may be needed.

**It is three years on and the stock is down 90%. What happened?** The FDA approved lonvo-z on time. Payers asked patients to fail other drugs first. Only {{R('lz_pts','Bear','FY28'):n}} people were treated in 2028. Two rivals launched six-monthly shots. The heart trial stopped after another liver case. Intellia sold {{R('raise_s','Bear','FY27')+R('raise_s','Bear','FY28')+R('raise_x','Bear','FY28')+R('raise_x','Bear','FY29'):m}} of new shares through 2029 at falling prices, and the loan still ranked first. The numbers come from my bear case. The events are my illustration.

**What would make me buy more.** More than 30 patients treated by the end of 2027 at a net price near $2M (my base has {{R('lz_pts','Base','FY27'):n}}), with no new liver signal. Or a price inside the buy-more range with the FDA approval in hand.

**What I would sell on.** A rejection. A serious liver event in any lonvo-z patient. Fewer than 10 patients treated by the end of 2027. Or a large share sale below $7 before the end of 2027. My base case sells shares at about {{price*.9:px}} in 2027 and lower after that, so a cheap sale in 2028 or later is already in my numbers.

## What I could not verify

- **The lonvo-z price, discounts and cost to make.** None is public.
- **How many heart trial patients are left, how many events are needed, and whether there is an early look.** Management's comments do not fit together neatly.
- **Hemgenix patients in the US.** The split of about two thirds comes from a search summary. I could not open the page.
- **A Broad licence and the exact Caribou rate.** I found neither.
- **Any share sales since 18 November.** Those would appear in the February filing.
- **Nex-z price and peak sales.** These are my own estimates.
- **Transcripts.** Call comments come from third-party pages, so wording may not be exact.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
