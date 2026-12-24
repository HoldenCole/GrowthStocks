# Beam Therapeutics (BEAM): the best drug in its class, priced as if the company were free to run

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds of gene editing becoming a normal way to prevent heart and liver disease. Confidence: medium that the price is too high, low on the exact value, because most of it rests on one drug whose key trial reads out in 2028. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year. The figure in the table is the return on the average price, which the bull case lifts.

**How exact is this?** Not very. The bull case supplies {{V('prob','Bull')*V('val','Bull')/V('val','W'):p}} of the weighted value. Moving five points of odds from base to bull adds about {{.05*(V('val','Bull')-V('val','Base')):px}}. A quarter more or less on the BEAM-302 price moves the answer to {{R('t_px+','Base','FY26'):px}} or {{R('t_px-','Base','FY26'):px}}.

**Why Avoid and not Watch?** The price is {{price/ZV('start',2)-1:p}} above the top of my start-buying range, and no single dated event would close that gap on my numbers.

The value comes from a drug-by-drug model. Each drug's cash flows are multiplied by its chance of getting that far. This is called risk-adjusted net present value, or rNPV.

{{BUYZONE}}

## The case in five points

1. **BEAM-302 is the company.** One infusion fixes the faulty gene behind alpha-1 antitrypsin deficiency (AATD), an inherited lung and liver disease. Every patient on the 60 mg dose is above the protective level, the chief executive says. It is {{R('v_aat','Base','FY26')/shares:px}} of a base value of {{R('x_g2','Base','FY26'):px}} a share, which includes cash and leaves out company costs.
2. **The price leaves out the cost of running Beam.** The market pays {{R('x_need','Base','FY26'):m}} for the business after cash. My base value of all the drugs is {{R('x_gross','Base','FY26'):m}}. Staff, overhead, stock pay, tax and capital then cost {{R('x_ovh','Base','FY26'):m}}.
3. **Risto-cel works but earns little.** It would be the third gene therapy for sickle cell disease. I expect {{R('w_h_ris','Base','FY26'):n}} US patients in its best year. Its edge is speed, not proven better results.
4. **The cash runway is conditional.** Mid-2029 counts $200M of loans not yet drawn. I expect share sales of about $350M in 2028 and {{R('raise_x','Base','FY29')+R('raise_x','Base','FY30')+R('raise_x','Base','FY31'):m}} more by 2031.
5. **Good trial results alone do not get me to the price.** If BEAM-302 were certain to be approved, the weighted value would be {{R('t_sure','Base','FY26'):px}}. If it fails, {{R('t_fail','Base','FY26'):px}}.

![Value per share by scenario against today's price](charts/value.png){4.4}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $50, in a range of $26 to $80. Buyers see two drugs that work in patients, an agreed fast route at FDA and over $1B of cash.

**To 2030 we agree.** Consensus revenue for 2030 is $592M. Mine is {{R('rev','Base','FY30'):m}}, because I multiply each drug by its odds. If both lead drugs are approved, my base has {{R('ris_u','Base','FY30')+R('aat_u','Base','FY30')+R('rev_lic','Base','FY30'):m}}. So consensus looks like my base case with success assumed. On profit I am close too: a loss of {{-R('ni','Base','FY27'):m}} in 2027 against $567M, and {{-R('eps','Base','FY30'):px}} a share in 2030 against $1.81.

**After 2030 we do not.** I found peak sales estimates for BEAM-302 of $1.9B, $2.5B and about $4B. Mine is {{R('aat_u','Base','FY34'):m}} in 2034 if approved, or {{R('w_k_aat','Base','FY26'):m}} in 2026 dollars. The outside figures come from press and search summaries, not the notes themselves.

**Why the market may be right.**

- **My method can run low.** It charges a full company to four drugs until 2050. A large buyer would drop most of that. To such a buyer the weighted value is {{R('x_g3w','Base','FY26'):px}} a share, before its own costs. The current price therefore looks like a bet on a sale. You would need about {{(price-V('val','W'))/(R('x_g3w','Base','FY26')-V('val','W')):p}} odds of one at that full value.
- **Diagnosis could rise.** About 100,000 Americans have the severe form and only 10,000 to 15,000 know it. A one-time fix gives doctors a reason to test.
- **The market already knows how to be harsh.** It pays $127M for Wave and $956M for Intellia after cash. It pays {{R('x_need','Base','FY26'):m}} for Beam because BEAM-302 has the best human data in its field.

For today's price to be fair on my three cases, the bull needs odds of {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}. I give it {{V('prob','Bull'):p}}.

**What BEAM-302 must do to earn {{price:px}}.** With all else as in my base case, a peak of $1.9B gives {{R('x_a1900','Base','FY26'):px}} a share, $2.5B gives {{R('x_a2500','Base','FY26'):px}} and $4.0B gives {{R('x_a4000','Base','FY26'):px}}. Today's price fits a peak near {{R('x_pk0','Base','FY26'):m}}, or {{R('x_m0','Base','FY26'):n1}} times my sales in every year. That is about {{R('x_pt0','Base','FY26'):n}} US patients in the best year at my price. If you trust the $2.5B estimate, my base case alone covers the price. I do not, for the reasons under "The business".

## If the future arrives: one letter of DNA, changed once, for millions of people

Suppose editing single letters of DNA in the liver becomes a normal way to prevent heart attacks and liver disease. Beam owns two or three of the drugs. By 2041 it sells {{FR('rev'):m}} a year at a {{FR('mg'):p}} margin. That could mean about 139,000 US patients a year at $45,000 each, or 0.8% of the 17 million Americans with artery disease whose cholesterol is above target, plus sales abroad.

| If it happens | |
|---|---|
| Share price in 2041 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for fifteen years, from almost no lasting revenue |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**Beam sold its place at the front of this race.** It sold its three heart targets to Lilly in 2023. Lilly bought Verve, whose one-time edit cut LDL cholesterol by up to 62% in 35 people. CRISPR Therapeutics has its own candidate. Beam keeps only payments of up to about $300M and some royalties. It would need new targets, long safety records and its own large trials.

So I give it {{FR('me'):p}}, against 3% for CRISPR Therapeutics: a 25% chance that liver edits prove safe enough for common disease, 20% that Beam owns a leader, and 40% that payers fund it at this scale. That lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it is {{FR('v10'):px}}. The outcome is worth less today than my bull case because it is fifteen years away and needs more shares.

**What would raise my odds by 2029:** clean long-term safety for BEAM-302, a new Beam programme in a common disease, FDA accepting LDL as the goal for an edit, and Lilly showing that doctors will use one.

## The business

Beam changes single letters of DNA without cutting both strands. It has no approved product. Revenue so far is partner money.

| Drug | Stage | Chance of approval if funded | Base peak sales, 2026 dollars | Best year, US patients | Base value per share |
|---|---|---|---|---|---|
| Risto-cel (sickle cell) | Pivotal goal met, filing due | {{R('w_p_ris','Base','FY26'):p}} | {{R('w_k_ris','Base','FY26'):m}} | {{R('w_h_ris','Base','FY26'):n}} | {{R('v_ris','Base','FY26')/shares:px}} |
| BEAM-302 (AATD) | Pivotal group being dosed | {{R('w_p_aat','Base','FY26'):p}} | {{R('w_k_aat','Base','FY26'):m}} | {{R('w_h_aat','Base','FY26'):n}} | {{R('v_aat','Base','FY26')/shares:px}} |
| BEAM-301 (glycogen storage disease) | Phase 1/2, six patients | {{R('w_p_gsd','Base','FY26'):p}} | {{R('w_k_gsd','Base','FY26'):m}} | {{R('w_h_gsd','Base','FY26'):n}} | {{R('v_gsd','Base','FY26')/shares:px}} |
| BEAM-304 (PKU) | First patient due early 2027 | {{R('w_p_pku','Base','FY26'):p}} | {{R('w_k_pku','Base','FY26'):m}} | {{R('w_h_pku','Base','FY26'):n}} | {{R('v_pku','Base','FY26')/shares:px}} |

Chances are weighted across the three cases. Industry averages for these stages are 93%, 57%, 25% and 16%. I sit above them for BEAM-302 because it already works in people.

![Patients treated a year in each case](charts/patients.png){5.4}

**BEAM-302: a strong drug in a small pool.**

- **The level is not fading.** The mean for the 60 mg group went from 16.1 to 14.4 uM. The chief executive says a different lab test explains it. The protective level is 11.
- **The fast route rests on Beam's word.** Beam says FDA will accept a year of blood levels in about 50 patients. Wave reports a similar deal. FDA has published no rule that confirms it. A result from Grifols on whether raising the protein protects lungs is due any day.
- **Few people take today's treatment.** About 8,000 to 9,000 Americans get weekly infusions. Medicare users have been flat for five years, and Medicare paid $99,565 for each in 2025.
- **A one-time price is hard to collect.** My base price is {{1000*R('a_px','Base','FY26')/1e6:m}} after discounts. An insurer needs about {{R('a_be','Base','FY26'):n}} years to earn that back, longer than many patients stay with one insurer. Five yearly payments would be worth only {{R('a_five','Base','FY26'):p}} as much to Beam. Hemgenix, a one-time drug in a similar spot, has treated about 100 paying patients.
- **Cures use up their patients.** My base case treats {{R('a_cum','Base','FY26'):p}} of everyone diagnosed by 2040.
- **Rivals are coming.** Serapha makes the same edit and runs about a year behind. Prime won a ruling in July that its rival drug is within its rights. Wave, Tessera, AIRNA and CRISPR Therapeutics are in or near trials. I give Beam half of patients from 2035.

**Risto-cel: faster, not proven better.** The pivotal goal was met, but Beam gave no response rate. The chief executive aims "to be at least competitive" with rivals at 89% to 90%. All three use harsh chemotherapy, and one Beam patient died of lung injury after it. The edge is time: about 4.5 months from first collection to infusion, against 9 to 12 months for Casgevy by Beam's account.

**The market is real but slow.** Casgevy was infused in about 128 people in nine months of 2026, worldwide and for two diseases. Lyfgenia, its rival, had treated 76 people in the US since launch by May. Beam says 10,000 Americans could be treated and the whole category could peak at $1B to $2B. I tested that:

| US sickle cell, all brands | Bear | Base | Bull |
|---|---|---|---|
| Peak sales, 2026 dollars | {{R('s_catb','Base','FY26'):m}} | {{R('s_cat','Base','FY26'):m}} | {{R('s_catu','Base','FY26'):m}} |
| Patients Beam treats in its best year, if approved | {{max(R('ris_n','Bear','FY33'),R('ris_n','Bear','FY34'),R('ris_n','Bear','FY35'),R('ris_n','Bear','FY36')):n}} | {{max(R('ris_n','Base','FY33'),R('ris_n','Base','FY34'),R('ris_n','Base','FY35'),R('ris_n','Base','FY36')):n}} | {{max(R('ris_n','Bull','FY33'),R('ris_n','Bull','FY34'),R('ris_n','Bull','FY35'),R('ris_n','Bull','FY36')):n}} |

Beam's range is fair, but base needs {{R('s_pk','Base','FY26'):n}} patients a year, more than four times this year's pace. The figures fit my CRISPR Therapeutics model if US sickle cell is about {{R('s_ck','Base','FY26'):p}} of Casgevy infusions in 2034. Discount rate, price growth and patent fade are the same. Beam keeps all of the profit and loss on its drug, while CRISPR Therapeutics has 40%.

**Early research: cost and value side by side.** Beam also pays for work that has no named drug yet.

| Per share | Bear | Base | Bull |
|---|---|---|---|
| Cost of early research to 2036 | {{R('v_res','Bear','FY26')/shares:px}} | {{R('v_res','Base','FY26')/shares:px}} | {{R('v_res','Bull','FY26')/((R('v_ops','Bull','FY26')+R('v_cash','Bull','FY26')+R('v_oth','Bull','FY26')+R('v_debt','Bull','FY26'))/V('val','Bull')):px}} |
| Value it creates | {{R('v_plat','Bear','FY26')/shares:px}} | {{R('v_plat','Base','FY26')/shares:px}} | {{R('v_plat','Bull','FY26')/((R('v_ops','Bull','FY26')+R('v_cash','Bull','FY26')+R('v_oth','Bull','FY26')+R('v_debt','Bull','FY26'))/V('val','Bull')):px}} |

In base each dollar creates a dollar of value. If research creates nothing, the weighted value falls to {{R('t_nov','Base','FY26'):px}}. Beam has lost $2.0B to date, about what the market pays for the business today.

**Management.** John Evans has led Beam since 2017. They have met most dates they set. They sold 200,000 shares over the past year. I found no open-market purchases by insiders since the start of 2025.

## Growth, margins and cash

![Revenue in the base case, weighted by the chance of approval](charts/revenue.png){4.0}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| R&D | {{HA('Research and development','2025-12-31'):m}} | {{R('rnd','Base','FY26'):m}} | {{R('rnd','Base','FY27'):m}} | {{R('rnd','Base','FY28'):m}} | {{R('rnd','Base','FY31'):m}} | {{R('rnd','Base','FY36'):m}} |
| Operating income | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Cash at year end | {{HA('Cash, restricted cash and marketable securities','2025-12-31'):m}} | {{R('cash','Base','FY26'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY31'):m}} | {{R('cash','Base','FY36'):m}} |

These are expected values. A drug with a 68% chance adds 68% of its sales. No real year will look like this. Revenue of $114M in the last quarter of 2025 was old deals ending. It was $0.3M last quarter.

![Base case cash with and without share sales and new loans](charts/runway.png){4.0}

**The runway hangs on risto-cel.** Beam held {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} on 30 September.

- **First $100M:** needs FDA to accept the filing by a date Beam does not disclose.
- **Second $100M:** needs approval by another undisclosed date.
- **Without a share sale:** my base cash runs out in the first half of 2029, close to Beam's own guidance. Without the loans too, it nears the loan minimum late in 2028.
- **The price of the loan:** about 10.6% a year, repaid in 2033. It also requires up to $125M of cash if market value falls below $1.75B.

**Royalties are a guess.** Harvard, Broad and Editas are each owed a share of sales, given only as ranges. I use {{K('roy'):p}}, plus 1% on BEAM-302. At 5% the weighted value is {{R('t_roy5','Base','FY26'):px}} and at 12% it is {{R('t_roy12','Base','FY26'):px}}.

## Valuation and scenarios

![Base case value per share, part by part](charts/parts.png){5.0}

The discount rate is {{K('wacc'):p}}, the same as for CRISPR Therapeutics. Trial risk is in the odds. Net cash is {{R('x_g1','Base','FY26'):px}} a share.

| | What happens | BEAM-302 net price | BEAM-302 sales 2033 if approved | Free cash flow 2028 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | FDA sends risto-cel back. The sickle cell market stays small. FDA then wants lung scans for BEAM-302, which moves launch to 2032. Neither drug is worth its remaining cost, so Beam stops both in 2028 | {{1000*R('a_pxb','Base','FY26')/1e6:m}} | none | {{R('fcf','Bear','FY28'):m}} |
| Base ({{V('prob','Base'):p}}) | Risto-cel is approved at the end of 2027. BEAM-302 launches in 2029, on management's timetable. Rivals take half of patients | {{1000*R('a_px','Base','FY26')/1e6:m}} | {{R('aat_u','Base','FY33'):m}} | {{R('fcf','Base','FY28'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Payers accept a high price. Testing nearly doubles the yearly number of new patients. Rivals stumble | {{1000*R('a_pxu','Base','FY26')/1e6:m}} | {{R('aat_u','Bull','FY33'):m}} | {{R('fcf','Bull','FY28'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: it needs both a slow sickle cell market and a harder FDA. Each is about an even risk, and they are partly linked. Bull at {{V('prob','Bull'):p}}: a high price, faster testing and weak rivals must come together.

**Why bear is near zero with $1B in the bank.** Boards rarely stop early. By the end of 2028 my bear has {{R('cash','Bear','FY28'):m}} of cash, {{R('debt','Bear','FY28'):m}} of debt and $144M of leases. After about $75M of closing costs, winding up then would leave holders nothing.

| One change, in all three cases | Weighted value |
|---|---|
| BEAM-302 price 25% higher / 25% lower | {{R('t_px+','Base','FY26'):px}} / {{R('t_px-','Base','FY26'):px}} |
| BEAM-302 two years late, with more trial cost | {{R('t_late','Base','FY26'):px}} |
| Risto-cel sells twice as much, same fixed cost | {{R('t_ris2','Base','FY26'):px}} |
| Risto-cel never reaches the market | {{R('t_ris0','Base','FY26'):px}} |
| Overhead and stock pay cut in half | {{R('t_half','Base','FY26'):px}} |
| Discount rate 9% / 13% | {{R('x_d9','Base','FY26'):px}} / {{R('x_d13','Base','FY26'):px}} |

A standard ten-year cash flow model gives {{V('dcf','Bear'):px}}, {{V('dcf','Base'):px}} and {{V('dcf','Bull'):px}} for the three cases. It uses the same forecasts, so it is not independent proof. The usual reverse cash flow test is of no use here, because past revenue was old partner money.

**I changed inputs after seeing results.** The first full run gave $21.59. Its bull case put every BEAM-302 input at its best at once, and its bear put every one at its worst. I pulled both in, and added a decision point where Beam stops a drug that no longer pays. That gave $15.93. Letting a smaller Beam cut more cost, and cutting faster in bear, gave {{V('val','W'):px}}.

## Catalysts and entry

- **Any day to early 2027:** risto-cel filing, then FDA's answer on accepting it, which unlocks the first $100M.
- **Any day to early 2027:** the Grifols lung result and Wave's higher-dose data.
- **First half of 2027:** last patient dosed in the BEAM-302 pivotal group.
- **Third quarter or December 2027:** FDA decision on risto-cel.
- **First half of 2028:** BEAM-302 pivotal data, the event that matters most.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its July high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It has bounced from $20.44 in November, just above the top of my start-buying range. Trading brought it close to my range five weeks ago, so patience is realistic.

## Main risks to owning it

- **One drug.** If BEAM-302 fails, the base case is worth almost nothing.
- **FDA policy.** A demand for lung scans would add years.
- **Safety.** A second dose caused a severe liver enzyme rise in one of three patients, so a weak first dose may be hard to top up.
- **Price and payment.** See above. This is the least certain input.
- **Dilution.** Weighted shares rose from 77M in 2023 to 105M last quarter.
- **Patents.** Fights with Prime and Serapha are live.

**It is three years on and the stock is down 70%. What happened?** FDA sent risto-cel back over manufacturing, and the second loan was lost. Casgevy and Lyfgenia took the few patients there were. In 2028 FDA asked for lung scans before approving BEAM-302, and Serapha caught up. Beam had spent {{HQ('Cash, restricted cash and marketable securities','2026-09-30')-R('cash','Bear','FY28')+100:m}} by the end of 2028, including new loans, and had no good way to raise more. The cash figure comes from my bear case. The events are my illustration.

**What would make me change my mind (up).** A price inside my start-buying range. A signed payer deal for BEAM-302 near $1.3M. New diagnoses above 1,000 a year. Or a bid.

**What I would sell on, if I owned it.** FDA asking for a longer BEAM-302 trial. Protein levels below 11 uM in patients after two years. A serious liver event at the 60 mg dose. A missed loan condition.

## What I could not verify

- **BEAM-302's price, its FDA agreement and its main trial goal in detail.** Beam keeps them private.
- **Risto-cel's response rate and the filing.** I found no notice of a filing by 24 December.
- **Spending by drug.** Beam does not split it. My split is a guess that adds up to the reported total.
- **Loan deadlines and royalty rates.** Both undisclosed.
- **US sickle cell patients.** Vertex gives no split by country or disease. My 2026 figure of 155 is an estimate.
- **Peak sales estimates.** I could not open the analyst notes.
- **Stock pay.** Unvested awards are in the share count and also in future cost. Counting them once adds about {{R('x_ov','Base','FY26'):px}}.
- **Tax.** A past or future change of ownership could limit the use of old losses. I count no value for priority review vouchers, since I found no designation.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
