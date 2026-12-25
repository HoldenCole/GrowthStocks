# Beam Therapeutics (BEAM): the best drug in its class, for too few patients to carry this price

> **Verdict: AVOID at {{price:px2}}. Too dear.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds of gene editing becoming a normal way to prevent heart and liver disease. The price is {{price/ZV('start',2)-1:p}} above the top of the start range. Watch ends at 25%. Confidence: medium that the price is too high, low on the exact value, because most of it rests on one drug. Prices as of {{date:d}}.

**This was Watch until 25 December 2026. I had one input wrong.** I assumed 500 / 800 / 1,500 new alpha-1 patients a year in the US (bear / base / bull). No source supports that, and I had let nobody die. The evidence gives 150 / 300 / 600 a year net of deaths. The weighted value falls from $17.22 to {{V('val','W'):px2}} and the top of the start range from $21.70 to {{ZV('start',2):px2}}. The price move of 15 cents since the first memo played almost no part.

**How firm is Avoid?** Firm on my numbers. Watch starts only below {{1.25*ZV('start',2):px2}}. It is Avoid with the big idea ({{price/ZV('start',2)-1:p}} above the range) or without it (83%). No single dated event would change the word: if the BEAM-302 data hold in 2028, the top of the range rises to about $18. Even FDA approval lifts it only to about $25. To get back to Watch at today's price I would need about 750 new patients a year in base and 1,410 in bull, or bull odds of 30% and not {{V('prob','Bull'):p}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year. The figure in the table is the return on the average price, which the bull case lifts.

**How exact is this?** Not very. The bull case supplies {{V('prob','Bull')*V('val','Bull')/V('val','W'):p}} of the weighted value, so the verdict is mostly a view on its {{V('prob','Bull'):p}} odds. Five points of odds moved from base to bull add about {{.05*(V('val','Bull')-V('val','Base')):px}}. A quarter more or less on the BEAM-302 price moves the answer to {{R('t_px+','Base','FY26'):px}} or {{R('t_px-','Base','FY26'):px}}. My case odds rest on judgment, not on a list of similar companies.

The value comes from a drug-by-drug model. Each drug's cash flows are multiplied by its chance of getting that far. This is called risk-adjusted net present value, or rNPV.

{{BUYZONE}}

## The case in five points

1. **BEAM-302 is a good drug for too few patients.** One infusion fixes the faulty gene behind alpha-1 antitrypsin deficiency (AATD), an inherited lung and liver disease. Every patient on the 60 mg dose is above the protective level, the chief executive says. But a cure is sold once. After the known patients are treated, sales depend on how many new ones are found.
2. **In my base case the drug does not pay for the company around it.** Keeping BEAM-302 and launching it makes Beam worth {{R('t_keep','Base','FY26'):px2}} a share. Selling it after good data and cutting the company makes {{R('t_sell','Base','FY26'):px2}}. The model takes the better one, so base has a sale in 2028. The gap is small, and the verdict is the same either way.
3. **Risto-cel works but earns little.** It would be the third gene therapy for sickle cell disease. I expect {{R('w_h_ris','Base','FY26'):n}} US patients in its best year. Its edge is speed, not proven better results.
4. **The cash runway is conditional.** Mid-2029 counts $200M of loans not yet drawn. I expect share sales of about $350M in 2028. If Beam keeps BEAM-302, it needs about $425M more by 2031.
5. **Good news no longer gets me to the price.** News also changes the odds of my cases, so I reweight them:

| News | Chance today | Weighted value after it |
|---|---|---|
| BEAM-302 data hold (first half of 2028) | {{R('ep_hold','Base','FY26'):p}} | {{R('ev_hold','Base','FY26'):px}} |
| BEAM-302 is approved in 2029, and Beam still owns it | {{R('ep_appr','Base','FY26'):p}} | {{R('ev_appr','Base','FY26'):px}} |
| BEAM-302 is not approved, or bear, where Beam stops it | {{R('ep_nappr','Base','FY26'):p}} | {{R('ev_nappr','Base','FY26'):px}} |
| Risto-cel is approved by the end of 2027 | {{R('ep_rist','Base','FY26'):p}} | {{R('ev_rany','Base','FY26'):px}} to {{R('ev_rist','Base','FY26'):px}} |

The last row is a range because three cases are a coarse picture. The low figure keeps the bear case alive. The high figure rules it out, though one approval says little about the other drug.

![Value per share by scenario against today's price](charts/value.png){4.0}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $50, in a range of $26 to $80. Buyers see two drugs that work in patients, an agreed fast route at FDA and over $1B of cash.

**To 2030 we agree on the drugs.** Consensus revenue for 2030 is $592M. If both lead drugs are approved and Beam keeps them, my base has {{R('ris_u','Base','FY30')+R('aat_u','Base','FY30')+R('rev_lic','Base','FY30'):m}}. So consensus looks like my base case with success assumed. My own 2030 figure is {{R('rev','Base','FY30'):m}}, because I multiply by the odds and base has sold BEAM-302 by then. My 2027 loss is {{-R('ni','Base','FY27'):m}} against $567M.

**After 2030 we do not.** I found peak sales estimates for BEAM-302 of $1.9B, $2.5B and about $4B. Mine is {{R('aat_u','Base','FY34'):m}} in 2034 if approved, or {{R('w_k_aat','Base','FY26'):m}} in 2026 dollars. The outside figures come from press and search summaries, not the notes themselves.

**Why the market may be right.**

- **My method can run low.** It charges a full company to four drugs. A buyer who kept BEAM-302 and removed half of those costs would see about $21 a share before its own costs. That is the test I use for CRISPR Therapeutics too. Even a certain sale at that value would not match today's price.
- **My sale price for BEAM-302 may be low.** I use $127M, what the market pays for all of Wave. If a buyer paid half of what the drug is worth in each case, the weighted value would be {{R('t_saleh','Base','FY26'):px2}}. Still Avoid.
- **Testing could rise.** About 100,000 Americans have the severe form and only 10,000 to 15,000 know it. The next section takes this up.
- **The market already knows how to be harsh.** It pays $127M for Wave and $956M for Intellia after cash. It pays {{R('x_need','Base','FY26'):m}} for Beam because BEAM-302 has the best human data in its field.

For today's price to be fair on my three cases, the bull needs odds of {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}. I give it {{V('prob','Bull'):p}}.

**What BEAM-302 must do to earn {{price:px}}.** If Beam keeps it, with all else as in my base case, a peak of $1.9B gives {{R('x_a1900','Base','FY26'):px}} a share, $2.5B gives {{R('x_a2500','Base','FY26'):px}} and $4.0B gives {{R('x_a4000','Base','FY26'):px}}. Today's price fits a peak near {{R('x_pk0','Base','FY26'):m}}, or {{R('x_m0','Base','FY26'):n1}} times my sales in every year. That is about {{R('x_pt0','Base','FY26'):n}} US patients in the best year at my price. If you trust the $2.5B estimate, my base case alone covers the price. The chief executive leans that way. At a UBS event an analyst took 1,000 patients, 10% of those treated today, at $1M each, and he called that "conservative". I am not there, for the reasons below.

## Would a much better drug make doctors find more patients?

This is the one question that could raise my number, so I checked it before I saw any new value. I set a rule first: a step up goes in only if the yearly count of new diagnoses rose clearly after a much better drug arrived, in at least half of the diseases with a count and in those most like alpha-1. I looked at 13 diseases, successes and failures. Only five had a usable count.

- **For:** new cases of transthyretin heart disease in US Medicare reached 2.9 times the old level within four years. But a scan replaced the heart biopsy in the same years, and finds had been growing 15% a year since 2010.
- **Closest match, against:** hepatitis C has a cheap blood test, and pills began to cure it in one course at the end of 2013. Testing rose by about a quarter in four years, and it was growing before. Finds did not clearly rise.
- **Alpha-1 itself:** the blood test already exists and is often free. The hurdle is that doctors do not order it.

**My answer: not shown, so it is not in the value.** The record is thin: "not shown" is not "shown to be false". Newborn screening could change this, but it finds babies, not adults who need a lung drug. My Wave model should follow the same rule. As what-ifs, if finds rose from the year after launch:

| Yearly finds in the US | Weighted value | Top of start range | Word at {{price:px2}} |
|---|---|---|---|
| As modeled | {{V('val','W'):px2}} | {{ZV('start',2):px2}} | Avoid |
| A quarter higher | {{R('t_np_s25','Base','FY26'):px2}} | $16.66 | Avoid |
| Double | {{R('t_np_s2','Base','FY26'):px2}} | $20.00 | Avoid, close to Watch |
| 2.9 times | {{R('t_np_s29','Base','FY26'):px2}} | $24.04 | Watch |
| My old numbers, 500 / 800 / 1,500 | {{R('t_np_old','Base','FY26'):px2}} | $21.54 | Watch |
| 150 in every case | {{R('t_np_lo','Base','FY26'):px2}} | $13.84 | Avoid |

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

So I give it {{FR('me'):p}}, against 3% for CRISPR Therapeutics: a 25% chance that liver edits prove safe enough for common disease, 20% that Beam owns a leader, and 40% that payers fund it at this scale. That lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it is {{FR('v10'):px}}. The outcome sits on top of my bull case: it includes about $9B left from the existing drugs by then, after $6B for new trials.

**What would raise my odds by 2029:** clean long-term safety for BEAM-302, a new Beam program in a common disease, FDA accepting LDL as the goal for an edit, and Lilly showing that doctors will use one.

## The business

Beam changes single letters of DNA without cutting both strands. It has no approved product. Revenue so far is partner money.

| Drug | Industry average | My chance if funded | Chance Beam sells it, all cases | Base peak sales, 2026 dollars | Best year, US patients | Base value per share |
|---|---|---|---|---|---|---|
| Risto-cel, filing due | 93% | {{R('w_p_ris','Base','FY26'):p}} | {{R('w_s_ris','Base','FY26'):p}} | {{R('w_k_ris','Base','FY26'):m}} | {{R('w_h_ris','Base','FY26'):n}} | {{R('v_ris','Base','FY26')/shares:px}} |
| BEAM-302, in pivotal trial* | 57% | {{R('w_p_aat','Base','FY26'):p}} | {{R('w_s_aat','Base','FY26'):p}} | {{R('w_k_aat','Base','FY26'):m}} | {{R('w_h_aat','Base','FY26'):n}} | {{(R('v_aat','Base','FY26')+R('v_sale','Base','FY26'))/shares:px}} |
| BEAM-301, Phase 1/2 | 25% | {{R('w_p_gsd','Base','FY26'):p}} | {{R('w_s_gsd','Base','FY26'):p}} | {{R('w_k_gsd','Base','FY26'):m}} | {{R('w_h_gsd','Base','FY26'):n}} | {{R('v_gsd','Base','FY26')/shares:px}} |
| BEAM-304, starting | 16% | {{R('w_p_pku','Base','FY26'):p}} | {{R('w_s_pku','Base','FY26'):p}} | {{R('w_k_pku','Base','FY26'):m}} | {{R('w_h_pku','Base','FY26'):n}} | {{R('v_pku','Base','FY26')/shares:px}} |

*Base sells BEAM-302 in 2028, so the last figure is the sale less the trial cost. If Beam kept it, the drug would be worth $9.55 a share before company costs. Peak sales and patients are for a launch.

BEAM-301 treats glycogen storage disease and BEAM-304 treats PKU, both rare liver diseases. The value contains the third number, not the second. In bear Beam stops all four drugs because they no longer pay.

![Patients treated a year in each case](charts/patients.png){4.8}

**BEAM-302: a strong drug in a small pool.**

- **The level is not fading.** The mean for the 60 mg group went from 16.1 to 14.4 uM. The chief executive says a different lab test explains it. The protective level is 11.
- **The fast route rests on Beam's word.** Beam says FDA will accept a year of blood levels in about 50 patients. Wave reports a similar deal. FDA has published no rule that confirms it. A result from Grifols on whether raising the protein protects lungs is due any day.
- **Few new patients are found.** About 8,000 to 9,000 Americans get weekly infusions. Medicare users rose from 1,542 in 2020 to 1,638 in 2025. The largest US test program found about 400 severe cases a year at its 2017 pace, and about 375 of the known patients die each year. So I use 300 net in base. Beam gives no yearly number.
- **Today's therapy sets the price.** Medicare paid $99,565 for each user in 2025.
- **The price is the largest judgment.** My base price is {{1000*R('a_px','Base','FY26')/1e6:m}} after discounts: twelve years of weekly therapy less 20%. Medicare's $99,565 includes people who start or stop part-way. A full year at the label dose for a 75 kg patient costs about 18% more, which would lift the value to {{R('t_dose','Base','FY26'):px}}.
- **A one-time price is hard to collect.** An insurer needs about {{R('a_be','Base','FY26'):n}} years to earn it back, longer than many patients stay. Five yearly payments would be worth only {{R('a_five','Base','FY26'):p}} as much to Beam. Hemgenix, a one-time drug in a similar spot, has treated about 100 paying patients. Canada's drug agency found that weekly therapy needs a price cut of at least 93% to be worth its cost. With no sales abroad the value is {{R('t_noex','Base','FY26'):px}}.
- **Cures use up their patients.** If the drug launches, {{R('a_cum','Base','FY26'):p}} of everyone diagnosed is treated by 2040 in base.
- **Rivals are coming.** Serapha makes the same edit and runs about a year behind. Prime won a ruling in July that its rival drug is within its rights. Wave, Tessera, AIRNA and CRISPR Therapeutics are in or near trials. I give Beam half of patients from 2035. In 2036 my base has {{R('aat_t','Base','FY36'):n}} US patients treated by all brands. My CRISPR Therapeutics model has that company at about 360 a year at its later peak, so both fit only if most of the other rivals fail.

**Risto-cel: faster, not proven better.** The pivotal goal was met, but Beam gave no response rate. The chief executive aims "to be at least competitive" with rivals at 89% to 90%. All three use harsh chemotherapy, and one Beam patient died of lung injury after it. The edge is time: about 4.5 months from first collection to infusion, against 9 to 12 months for Casgevy by Beam's account.

**The market is real but slow.** Casgevy was infused in about 128 people in nine months of 2026, worldwide and for two diseases. Lyfgenia, its rival, had treated 76 people in the US since launch by May. Beam says 10,000 Americans could be treated and the whole category could peak at $1B to $2B. I tested that:

| US sickle cell, all brands | Bear | Base | Bull |
|---|---|---|---|
| Peak sales, 2026 dollars | {{R('s_catb','Base','FY26'):m}} | {{R('s_cat','Base','FY26'):m}} | {{R('s_catu','Base','FY26'):m}} |
| Patients Beam treats in its best year, if approved | {{max(R('ris_n','Bear','FY33'),R('ris_n','Bear','FY34'),R('ris_n','Bear','FY35'),R('ris_n','Bear','FY36')):n}} | {{max(R('ris_n','Base','FY33'),R('ris_n','Base','FY34'),R('ris_n','Base','FY35'),R('ris_n','Base','FY36')):n}} | {{max(R('ris_n','Bull','FY33'),R('ris_n','Bull','FY34'),R('ris_n','Bull','FY35'),R('ris_n','Bull','FY36')):n}} |

Beam's range is fair, but base needs {{R('s_pk','Base','FY26'):n}} patients a year, more than four times this year's pace. The figures fit my CRISPR Therapeutics model if US sickle cell is about {{R('s_ck','Base','FY26'):p}} of Casgevy infusions in 2034.

**Early research.** Beam also pays for work that has no named drug yet. In base that costs {{-R('v_res','Base','FY26')/shares:px}} a share to 2036 and creates {{R('v_plat','Base','FY26')/shares:px}} of value: each dollar earns its cost back and no more. The bull value now matches my CRISPR Therapeutics bull, about $900M, because both rest on the same two takeovers. If research creates nothing, the weighted value falls to {{R('t_nov','Base','FY26'):px}}. Beam has lost $2.0B to date, about what the market pays for the business today.

**Management.** John Evans has led Beam since 2017. They have met most dates they set. They sold 200,000 shares over the past year. I found no open-market purchases by insiders since the start of 2025.

## Growth, margins and cash

![Revenue in the base case, weighted by the chance of approval](charts/revenue.png){3.5}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| R&D | {{HA('Research and development','2025-12-31'):m}} | {{R('rnd','Base','FY26'):m}} | {{R('rnd','Base','FY27'):m}} | {{R('rnd','Base','FY28'):m}} | {{R('rnd','Base','FY31'):m}} | {{R('rnd','Base','FY36'):m}} |
| Operating income | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Cash at year end | {{HA('Cash, restricted cash and marketable securities','2025-12-31'):m}} | {{R('cash','Base','FY26'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY31'):m}} | {{R('cash','Base','FY36'):m}} |

These are expected values. A drug with a 68% chance adds 68% of its sales. No real year will look like this. The 2028 bar includes {{R('aat_x','Base','FY28'):m}} for the sale of BEAM-302. Revenue of $114M in the last quarter of 2025 was old deals ending. It was $0.3M last quarter.

![Base case cash with and without share sales and new loans](charts/runway.png){3.5}

**The runway hangs on risto-cel.** Beam held {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} on 30 September.

- **First $100M:** needs FDA to accept the filing by a date Beam does not disclose.
- **Second $100M:** needs approval by another undisclosed date.
- **Without a share sale:** cash runs out in the first half of 2029 if Beam keeps BEAM-302, close to Beam's own guidance. In my base case, which sells the drug and cuts costs, it lasts into 2031.
- **The price of the loan:** about 10.6% a year, repaid in 2033. It also requires up to $125M of cash if market value falls below $1.75B.

**Royalties are a guess.** Harvard, Broad and Editas are each owed a share of sales, given only as ranges. I use {{K('roy'):p}}, plus 1% on BEAM-302. At 5% the weighted value is {{R('t_roy5','Base','FY26'):px}} and at 12% it is {{R('t_roy12','Base','FY26'):px}}.

## Valuation and scenarios

![Base case value per share, part by part](charts/parts.png){4.4}

The discount rate is {{K('wacc'):p}}. Trial risk is in the odds.

**Why base is worth less than the cash in the bank.** Net cash is {{R('x_g1','Base','FY26'):px}} a share and base is {{V('val','Base'):px}}. Even with both lead drugs approved, base is only {{R('t_both','Base','FY26'):px}}. If Beam keeps BEAM-302, its drugs are worth about $1.3B before company costs, and running the company, tax and capital take about $1.9B. If it sells, the costs shrink but so do the drugs. That is a view on spending and patient numbers, not on the science. It assumes that nobody bids. A board or a buyer might not accept that for long.

| | What happens | BEAM-302 net price, 2026 dollars | BEAM-302 sales 2033 if approved, 2033 dollars | Free cash flow 2028 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | FDA sends risto-cel back. Few sickle cell patients are treated. FDA wants lung scans for BEAM-302, so launch moves to 2032. Beam stops both in 2028 and sells BEAM-302 for $127M, Wave's market price, if the data hold | {{1000*R('a_pxb','Base','FY26')/1e6:m}} | none | {{R('fcf','Bear','FY28'):m}} |
| Base ({{V('prob','Base'):p}}) | Risto-cel is approved at the end of 2027. BEAM-302 data hold, but too few new patients pay for the company, so Beam sells it in 2028. A launch in 2029 is worth slightly less | {{1000*R('a_px','Base','FY26')/1e6:m}} | {{R('aat_u','Base','FY33'):m}} for the new owner | {{R('fcf','Base','FY28'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Payers accept a high price. New patients come at the best pace on record, 600 a year. Rivals stumble | {{1000*R('a_pxu','Base','FY26')/1e6:m}} | {{R('aat_u','Bull','FY33'):m}} | {{R('fcf','Bull','FY28'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: it needs both a slow sickle cell market and a harder FDA. Each is about an even risk, and they are partly linked. Bull at {{V('prob','Bull'):p}}: a high price, more new patients and weak rivals must come together. I kept the odds when I corrected the patient numbers. They are judgment and rest on no list, which is a weakness of this model.

**Why bear is near zero with $1B in the bank.** Boards rarely stop early. By the end of 2028 my bear has {{R('cash','Bear','FY28'):m}} of cash, {{R('debt','Bear','FY28'):m}} of debt and $144M of leases. After about $75M of closing costs, winding up then would leave holders about {{R('x_wind','Base','FY26'):px2}} a share.

| One change, in all three cases | Weighted value |
|---|---|
| BEAM-302 price 25% higher | {{R('t_px+','Base','FY26'):px}} |
| BEAM-302 price 50% higher | {{R('t_px50','Base','FY26'):px}} |
| BEAM-302 two years late, with more trial cost | {{R('t_late','Base','FY26'):px}} |
| Risto-cel sells twice as much, same fixed cost | {{R('t_ris2','Base','FY26'):px}} |
| Risto-cel never reaches the market | {{R('t_ris0','Base','FY26'):px}} |
| Overhead and stock pay cut in half | {{R('t_half','Base','FY26'):px}} |
| Discount rate 9% / 13% | {{R('x_d9','Base','FY26'):px}} / {{R('x_d13','Base','FY26'):px}} |

**Beam against CRISPR Therapeutics: where my two models differ.** Discount rate, price growth, patent fade, success-rate source and unvested stock are treated the same. Unvested units stay in the share count, and their unbooked cost comes out of future stock pay. In both, working capital is collected at the end and payables shrink with costs.

**Company costs follow BEAM-302 here. In my CRISPR Therapeutics model they do not.** I think each fits its company. BEAM-302 is about 79% of what Beam's drugs are worth in base, if it keeps them. Risto-cel pays for its own plant and launch team but earns little more, so it cannot carry the rest. A board that lost BEAM-302 would have to cut, and I assume 90%. CRISPR Therapeutics already sells a drug and has seven others, so no single failure removes the reason for its staff. If Beam cut only half, its weighted value would be {{R('t_cut50','Base','FY26'):px}}. With no cut it would be {{R('t_nocut','Base','FY26'):px}}. Both leave the stock further from Watch.

Two smaller differences remain. Early research is worth {{R('v_plat','Bear','FY26'):m}} / {{R('v_plat','Base','FY26'):m}} / {{R('v_plat','Bull','FY26'):m}} here (bear, base, bull) and $50M / $250M / $900M there. My base figure moves with Beam's spending, and it matches CRISPR Therapeutics now because base cuts research after 2028. Old losses can shelter 80% of profit here under US law, and all of it there under Swiss law.

A standard ten-year cash flow model gives {{V('dcf','Bear'):px}}, {{V('dcf','Base'):px}} and {{V('dcf','Bull'):px}} for the three cases. It uses the same forecasts, so it is not independent proof.

**I changed inputs after seeing results.** The first full run gave $21.59, because bull and bear put every BEAM-302 input at its best or worst at once. Pulling both in, and letting Beam stop drugs and cut costs, gave $16.42 and an Avoid. A skeptical review then found errors in both directions. Fixing them gave $17.21 and a Watch. Correcting the patient numbers on 25 December gives {{V('val','W'):px2}} and an Avoid. I wrote the new numbers and the answer on testing down before I ran them. See review.md.

**A stricter test points the same way.** If I link only the things that really cause each other, the weighted value is $7.89 and I would start buying at $8.03 to $10.70.

## Catalysts and entry

- **Any day to early 2027:** risto-cel filing. If FDA accepts it, the first $100M opens up.
- **Any day to early 2027:** the Grifols lung result and Wave's higher-dose data.
- **First half of 2027:** last patient dosed in the BEAM-302 pivotal group.
- **Third quarter or December 2027:** FDA decision on risto-cel.
- **First half of 2028:** BEAM-302 pivotal data, the event that matters most. If they hold, the value becomes about {{R('ev_hold','Base','FY26'):px}}.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its July high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. The low of the past year was $20.44 in November, about 30% above the top of my start-buying range. So I may never get my price.

## Main risks to owning it

- **One drug.** If BEAM-302 is not approved, the base case is worth {{R('t_fbase','Base','FY26'):px}}.
- **FDA policy.** A demand for lung scans would add years.
- **Safety.** A second dose caused a severe liver enzyme rise in one of three patients, so a weak first dose may be hard to top up.
- **Dilution.** Weighted shares rose from 77M in 2023 to 105M last quarter.
- **Patents.** Fights with Prime and Serapha are live.

**It is three years on and the stock is down 70%. What happened?** FDA sent risto-cel back over manufacturing, and the second loan was lost. Casgevy and Lyfgenia took the few patients there were. In 2028 FDA asked for lung scans before approving BEAM-302, and Serapha caught up. Beam had spent {{HQ('Cash, restricted cash and marketable securities','2026-09-30')-R('cash','Bear','FY28')+R('aat_x','Bear','FY28')+100:m}} by the end of 2028, including new loans, and had no good way to raise more. The cash figure comes from my bear case. The events are my illustration.

**What would make me change my mind (up).** A price inside my start-buying range. A payer deal for BEAM-302 near $1.4M, half more than my base price. With prices up by half in every case, the value is {{R('t_px50','Base','FY26'):px}} and the word goes back to Watch. About 1,100 severe cases found a year, against 675 in my base case. Or a bid.

**What I would sell on, if I owned it.** FDA asking for a longer BEAM-302 trial. Protein levels below 11 uM in patients after two years. A serious liver event at the 60 mg dose. A missed loan condition.

## What I could not verify

- **New US alpha-1 patients.** Nobody publishes a yearly count. My 300 comes from Medicare users, plasma use and one large test program.
- **BEAM-302's price, its FDA agreement and its main trial goal in detail.** Beam keeps them private.
- **Risto-cel's response rate and the filing.** I found no notice of a filing by 24 December.
- **Spending by drug.** Beam does not split it. My split is a guess that adds up to the reported total.
- **Loan deadlines and royalty rates.** Both undisclosed.
- **US sickle cell patients.** Vertex gives no split by country or disease. My 155 for 2026 is an estimate.
- **Tax.** A past or future change of ownership could limit the use of old losses.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
