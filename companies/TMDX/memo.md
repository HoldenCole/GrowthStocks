# TransMedics (TMDX): a good company in a small market, and not yet cheap

> **Verdict: WATCH at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. My weighted value is {{V('val','W'):px}}. Confidence: medium. The accounts are clear and sales are real. The value rests on case odds, on exit multiples, and on donor numbers that nobody can forecast. No big idea is counted. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A fair range for the weighted value is $55 to $85. In the base case the cash flow model gives {{V('dcf','Base'):px}} and the 2031 sale price gives {{V('pvexit','Base'):px}}. The last column is the return on the average price. The average of the three yearly returns is {{V('irr5avg','W'):p}}, because the bear case loses so much.

**What changed since the first run.** The first run gave $76.54 and Watch. My rules for exit prices brought it to $73.60. A review then found an error in the FDA record, a court ruling I had missed, and case odds that leaned on a guess. New odds took $5.80 off, and all other fixes together added $1.50. The signal was Watch every time.

{{BUYZONE}}

**The signal at other odds, by both methods.**

| Bear / base / bull odds | Published method, start buying | Strict test, start buying |
|---|---|---|
| **My written rule, 42 / 34 / 24** | **{{ZN('start')}}: Watch** | {{R('z_w_snow_lo','Base','FY26'):px}} to {{R('z_w_snow_hi','Base','FY26')+.04:px}}: too dear |
| The reviewer's, 32 / 40 / 28 | {{R('z_w_o_rev_lo','Base','FY26'):px}} to {{R('z_w_o_rev_hi','Base','FY26'):px}}: Watch | {{R('z_w_s_rev_lo','Base','FY26'):px}} to {{R('z_w_s_rev_hi','Base','FY26'):px}}: Watch |
| My first draft, 35 / 40 / 25 | {{R('z_w_o_old_lo','Base','FY26'):px}} to {{R('z_w_o_old_hi','Base','FY26'):px}}: Watch | {{R('z_w_s_old_lo','Base','FY26'):px}} to {{R('z_w_s_old_hi','Base','FY26'):px}}: too dear |
| First draft's rule without its guess, 29 / 41 / 30 | {{R('z_w_o_raw_lo','Base','FY26'):px}} to {{R('z_w_o_raw_hi','Base','FY26'):px}}: **Start buying** | {{R('z_w_s_raw_lo','Base','FY26'):px}} to {{R('z_w_s_raw_hi','Base','FY26'):px}}: Watch |

Half way between the two methods, my odds give $57 to $76: also too dear. So Watch rests on the published method.

## The case in five points

1. **The machine works and hospitals pay for it.** TransMedics keeps donor livers, hearts and lungs warm and working on the way to the patient. US cases rose from 2,347 in 2023 to 5,139 in 2025. I estimate about 6,150 in 2026.
2. **Growth now comes from one organ.** Livers were 81% of US transplant sales in the third quarter. The company does "mid to high 40%s" of US livers. I estimate that OrganOx, its closest rival, has {{R('z_ox_sh','Base','FY26'):p}}. That leaves about {{R('z_room','Base','FY26'):p}} for ice and all other methods. Each further gain will be harder.
3. **There are fewer donors.** US deceased donors fell 2.5% in 2025 and about 6% in the third quarter of 2026. Livers used still rose, because machines save livers that surgeons once refused. That cannot go on for ever.
4. **Costs arrived before the sales.** The operating margin was 18% in 2025 and 11.9% over the last four quarters. The company cut its 2026 margin guide in August. Its 30% target no longer has a date.
5. **The price needs new uses to work.** It asks for about {{REV(2)['g']:p}} growth a year for ten years at a 24% margin. My base case has {{(R('rev','Base','FY36')/R('rev','Base','FY26'))**(1/10)-1:p}} a year.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market

| US$ millions | 2027 sales | 2028 sales | 2029 sales | 2027 / 2028 / 2029 operating profit |
|---|---|---|---|---|
| My base case | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} | {{R('rev','Base','FY29'):n}} | {{R('ebit','Base','FY27'):n}} / {{R('ebit','Base','FY28'):n}} / {{R('ebit','Base','FY29'):n}} |
| My three cases, weighted | {{V('prob','Bear')*R('rev','Bear','FY27')+V('prob','Base')*R('rev','Base','FY27')+V('prob','Bull')*R('rev','Bull','FY27'):n}} | {{V('prob','Bear')*R('rev','Bear','FY28')+V('prob','Base')*R('rev','Base','FY28')+V('prob','Bull')*R('rev','Bull','FY28'):n}} | {{V('prob','Bear')*R('rev','Bear','FY29')+V('prob','Base')*R('rev','Base','FY29')+V('prob','Bull')*R('rev','Bull','FY29'):n}} | {{V('prob','Bear')*R('ebit','Bear','FY27')+V('prob','Base')*R('ebit','Base','FY27')+V('prob','Bull')*R('ebit','Bull','FY27'):n}} / {{V('prob','Bear')*R('ebit','Bear','FY28')+V('prob','Base')*R('ebit','Base','FY28')+V('prob','Bull')*R('ebit','Bull','FY28'):n}} / {{V('prob','Bear')*R('ebit','Bear','FY29')+V('prob','Base')*R('ebit','Base','FY29')+V('prob','Bull')*R('ebit','Bull','FY29'):n}} |
| Brokers, average | 906 | 1,046 | 1,150 | 137 / 197 / 226 |
| Brokers, lowest | 888 | 985 | 1,106 | |

**The weighted line is under the lowest broker, and that is a real difference.** I give 42% to a case in which sales fall from 2028. No broker publishes such a case. Base alone matches the brokers for 2027 and falls 9% short by 2029. Their average for 2029 needs about 63% of US livers. I have {{R('lv_s','Base','FY29'):p}}, because each year's gain is getting smaller.

**Why the market may be right.** Big centres use the machine on 90% to 95% of livers, the company says. A share of 65% in base would lift the weighted value to {{R('z_w_lv65_w','Base','FY26'):px}}. Management speaks of 20% to 25% growth in 2027, and it beat its first guide in 2024 and 2025 and should in 2026. At peer multiples in full, the weighted value is {{R('z_w_peer_w','Base','FY26'):px}}.

## Is this a frontier company that could be much bigger?

**No. It is a good company in a small market.** The number of donors sets the limit.

| Every organ on a TransMedics machine, at today's prices | Sales a year |
|---|---|
| All US livers, hearts and lungs (19,833) | $2.4B |
| All US kidneys, used or thrown away (about 30,000) | $1.8B |
| All deceased-donor livers, hearts and lungs in wider Europe (14,664) | $1.5B |
| **Total** | **$5.7B** |

Ten times today's value would need about $7.6B of sales. Every organ in the table would not be enough.

**I tested a big idea and left it out.** In it, 60% of US livers, hearts and lungs, 45% of US kidneys and 40% of European organs travel on its machines in 2036. Sales reach {{R('z_idea_rev','Base','FY26'):m}} at a 30% margin. The share would be worth {{R('z_idea_px','Base','FY26'):px}} then and {{R('z_idea_pv','Base','FY26'):px}} today. That is {{R('z_idea_x','Base','FY26'):x}} my bull case. I set the bar at 1.5 times before I ran the model. The bull case already holds most of this idea, so counting it again would be wrong.

**The growth test, and a borderline name.** The list asks for 15% growth a year for five years. My bull case has {{R('z_g5_bull','Base','FY26'):p}} and passes. Base has {{R('z_g5_base','Base','FY26'):p}} and fails. Bear shrinks by {{-R('z_g5_bear','Base','FY26'):p}} a year. So TransMedics is a borderline name for a list of fast growers: it fits only if the bull case comes true. The share could double or triple in five years. Ten times is not supported by anything I found.

## The business

**What it sells.** Most customers buy the whole service. TransMedics supplies the machine, a surgeon, trained staff and a flight on one of its 22 planes.

| US sales per case, $000 | 2023 | 2024 | 2025 | Q3 2026 |
|---|---|---|---|---|
| Machine set (product) | 68.5 | 69.2 | 69.2 | 69.2, assumed |
| Flights | 4.8 | 20.2 | 21.7 | 26.6 |
| Surgeons and staff | 21.0 | 23.5 | 22.8 | 24.7 |

Product price has not moved in three years. The rise per case came from flights, and part of it is a fuel charge: the finance chief named "pricing adjustments to offset higher fuel cost". The size is not disclosed. I let flight sales per case fall about 4% by 2028. I also take 2% off the product price in 2029, when Medicare starts its cost checks.

**Three businesses, three margins.** Product earns 79% and service 32%. The company does not split service. A listed flight broker, Strata, earned 21% on organ flights in the third quarter. If TransMedics earns the same, surgeons earn about 51%. The German charter firm it bought in July earns about 5%. I model each one apart.

**Why did donors fall?** The registry study for 2025 shows two opposite moves. Donors after brain death fell 14%. Donors whose heart had stopped rose 11%. Donors aged 19 to 30 fell 17%. The fall began in the summer of 2025. It came with fewer overdose deaths, critical press, tighter federal oversight and people leaving donor registers. The authors cannot prove a cause.

| US deceased donors | 2025 | 2027 | 2031 | Why |
|---|---|---|---|---|
| Bear | 16,550 | {{R('don','Bear','FY27'):n}} | {{R('don','Bear','FY31'):n}} | Distrust lasts, and up to 35 regional agencies change hands |
| Base | 16,550 | {{R('don','Base','FY27'):n}} | {{R('don','Base','FY31'):n}} | Flat for two years, then up 1% a year |
| Bull | 16,550 | {{R('don','Bull','FY27'):n}} | {{R('don','Bull','FY31'):n}} | Trust returns and the new rules push weak agencies out |

**No case uses more organs than exist.** The OrganCeiling tab counts them. Even if every trial wins, the bull case never passes {{R('z_maxliv','Base','FY26'):p}} of livers or 56% of hearts.

**Rivals are gaining strength.**

- **OrganOx** sells another warm liver machine. Terumo of Japan bought it for $1.5B in 2025. Terumo expects sales up about 40% this year, and it now offers flights through partners.
- **Paragonix**, owned by Getinge, sells cold boxes at $10,000 to $20,000 against about $65,000 for a TransMedics set.
- **XVIVO** hopes to bring a cold heart pump to the US in late 2027. My XVIVO file has it in 27% of US hearts by 2036 in its bull case. Together with this bull case (56% if the trial wins) and Paragonix's 27%, that is more than all the hearts there are. Both bulls cannot come true. The two base cases fit. **Bridge to Life** has a cheap cold liver pump, cleared in January 2026.
- **Pumping blood inside the donor** touched about 41% of livers from donors whose heart had stopped, from 2021 to 2025. New US safety rules start on 7 January 2027 and may slow it.

Lung is the warning. OCS Lung won approval in 2018. In 2025 it did 88 cases, about 2% of the market. Approval alone does not bring use.

**Management.** Waleed Hassanein founded the company, runs it and owns 4.3%. The finance chief, the top lawyer and the commercial chief all changed in 2026. The company gave no reason for the finance change.

## The three new bets

| | Odds I use, all cases together | Base sales in 2036, after odds | Weighted value if it fails / wins |
|---|---|---|---|
| Heart: 2,131 US hearts a year now go on ice for under four hours | {{R('z_win_h','Base','FY26'):p}} | {{R('ht_n','Base','FY36')*R('ht_u','Base','FY36')*K('p_ht','Base')*R('case_r','Base','FY36')/1000:m}} | {{R('z_w_ht0_w','Base','FY26'):px}} / {{R('z_w_ht1_w','Base','FY26'):px}} |
| Lung | {{R('z_win_l','Base','FY26'):p}} | {{R('lg_n','Base','FY36')*R('lg_u','Base','FY36')*K('p_lg','Base')*R('case_r','Base','FY36')/1000:m}} | {{R('z_w_lg0_w','Base','FY26'):px}} / {{R('z_w_lg1_w','Base','FY26'):px}} |
| Kidney: first patients in late 2027 | {{R('z_win_k','Base','FY26'):p}} | {{R('rev_kid','Base','FY36'):m}} | {{R('z_w_kd0_w','Base','FY26'):px}} / {{R('z_w_kd1_w','Base','FY26'):px}} |

Each number is my chance that the trial works times 82%. The US regulator had approved 111 of 136 similar device files by March 2026. My first draft used 104, which was wrong.

**Read the trials with care.** In both, the other arm is the company's own cold box, not a rival's. A win would not show that the warm machine beats Paragonix or XVIVO. That box is not cleared for sale yet either.

**Europe matters more than any one trial.** The full service opens in Italy, the Netherlands and Belgium in the first half of 2027. I have {{R('rev_eu','Base','FY31'):m}} of sales outside the US in 2031, against about $24M in 2026. If Europe stays small, the weighted value falls to {{R('z_w_eu0_w','Base','FY26'):px}}.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| US cases | 5,139 | about 6,150 | {{R('us_c','Base','FY27'):n}} | {{R('us_c','Base','FY28'):n}} | {{R('us_c','Base','FY31'):n}} | {{R('us_c','Base','FY36'):n}} |
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

**Growth is strong but uneven.** Sales grew 41% in the third quarter, or 35% without the German firm. US product sales grew 22%, 15% and 27% on the year in the last three quarters. They rose 0.8% from the second quarter to the third, which is usually a weak one: it fell 8% a year earlier.

**Margins.** Research spending nearly doubled in a year, to $29M a quarter. I hold it there. I expect a base margin of {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} in 2031. At 30% that year the weighted value would be {{R('z_w_m30_w','Base','FY26'):px}}.

**Two large bills fall due by mid-2028.** The company has $493M of free cash. It owes $460M on notes due 1 June 2028. It can buy its new headquarters for $374.6M until 31 December 2027, and its accounts assume that it will.

| | The building, by 31 December 2027 | The notes, 1 June 2028 | Cash at end of 2027 / 2028 |
|---|---|---|---|
| Bear | Not bought. Rent of $23.9M a year from 2028 | The case is worth about $9 a share then: $460M paid in cash, with a new $100M loan | {{R('cash','Bear','FY27'):m}} / {{R('cash','Bear','FY28'):m}} |
| Base | Bought, with a new $150M loan | About $89 a share, just under $94: paid in cash, with a further $200M loan | {{R('cash','Base','FY27'):m}} / {{R('cash','Base','FY28'):m}} |
| Bull | Bought with cash | About $207 a share: turned into {{R('z_cv_sh','Base','FY26'):n2}}M new shares | {{R('cash','Bull','FY27'):m}} / {{R('cash','Bull','FY28'):m}} |

**Base is a close call.** Holders take shares only above $94.00. If they did so in base, the weighted value would be {{R('z_w_conv_w','Base','FY26'):px}}, so it hardly matters. What matters is that the company can borrow $350M. Without a loan, base would have to sell new shares in 2028. I count the notes once: as debt up to $141.88 a share, where the company's hedge ends, and as shares above that.

## Valuation and scenarios

Cash flow and a 2031 sale price carry 42.5% each. The last 15% is a sale of the whole company at a 30% premium. Five of nine makers of organ machines were sold in ten years, and 23% of similar US companies were taken over within five. I stay below both, because the natural buyers own its rivals. The discount rate is {{K('wacc'):p}}.

| | What happens | US livers on the machine, 2031 | Revenue 2031 | Operating margin 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Donors fall. OrganOx undercuts it with flights through partners. Hospitals stop buying part of the bundle. Medicare's checks press on price. Kidney work stops | {{R('lv_s','Bear','FY31'):p}} | {{R('rev','Bear','FY31'):m}} | {{R('ebit','Bear','FY31')/R('rev','Bear','FY31'):p}} |
| Base ({{V('prob','Base'):p}}) | Liver share climbs and then levels off. Price barely moves. Europe opens. New uses count at their odds | {{R('lv_s','Base','FY31'):p}} | {{R('rev','Base','FY31'):m}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} |
| Bull ({{V('prob','Bull'):p}}) | Liver share heads for 70%. The heart and lung trials probably win. Kidney probably sells from 2030 | {{R('lv_s','Bull','FY31'):p}} | {{R('rev','Bull','FY31'):m}} | {{R('ebit','Bull','FY31')/R('rev','Bull','FY31'):p}} |

**Why these odds.** I took 481 cases of US companies with sales of $500M to $1.2B that had grown 20% to 60% a year. Bankrupt ones count as bear. Companies taken over count at their growth up to the sale. Growth bought with cash is taken off. I weighed them by how 2027 is likely to go for TransMedics. **Sorted by sales growth they give 26 / 34 / 40. Sorted by profit they give 58 / 34 / 8.** A case needs both, so I set the average as the rule before I saw the second count. Sales growth alone would give {{R('z_w_o_a_w','Base','FY26'):px}} and Start buying. Companies with gross margins above 40% give 40 / 30 / 30 and {{R('z_w_o_gm_w','Base','FY26'):px}}, so my odds may lean low.

**Exit multiples.** I set a rule before the first run: halfway between what each case's own later cash flows are worth and what peers fetch. The 17 peers include six that lose money. Base comes out at {{K('exit_eb5','Base'):x}} EBITDA before stock pay, or {{K('exit_eb5','Base')*R('ebitda_adj','Base','FY31')/R('ebitda','Base','FY31'):x}} after it. The middle peer trades at {{C('EV / EBITDA','peer'):x}} after stock pay, and TransMedics at {{C('EV / EBITDA'):x}}. Base is sold in 2031 at {{V('p5','Base')*R('sh','Base','FY31')/R('ni','Base','FY31'):x}} that year's earnings. Cash flow alone, with no sale price and no buyer, gives {{R('z_w_dcfo_w','Base','FY26'):px}} and Avoid.

**The bear is severe.** Its future cash flows are worth {{V('ev','Bear'):m}}, less than the $376M that its planes, machines and plant stand at in the books. So it pays nothing for the business itself. A milder bear adds about $3 to the weighted value.

| What would flip the signal: one change at a time | Weighted value | Signal |
|---|---|---|
| As it stands | {{V('val','W'):px}} | Watch |
| Case odds 29 / 41 / 30 | {{R('z_w_o_raw_w','Base','FY26'):px}} | Start buying |
| A 2027 guide of $924M or more | {{R('z_w_gd_hi_w','Base','FY26'):px}} | Start buying |
| Exit prices at peer multiples in full | {{R('z_w_peer_w','Base','FY26'):px}} | Watch, by $2 |
| Exit multiples 25% higher / lower | {{R('z_w_m_hi_w','Base','FY26'):px}} / {{R('z_w_m_lo_w','Base','FY26'):px}} | Watch / Avoid |
| Heart, lung and kidney all certain to win | {{R('z_w_win3_w','Base','FY26'):px}} | Watch |
| Donors in base grow / fall 3% a year | {{R('z_w_don_up_w','Base','FY26'):px}} / {{R('z_w_don_dn_w','Base','FY26'):px}} | Watch / Avoid |
| Liver share stops at 50% in base | {{R('z_w_lv50_w','Base','FY26'):px}} | Avoid |
| **The bundle ends: 30% of flight and surgeon sales per case go in every case from 2028** | {{R('z_w_bund_w','Base','FY26'):px}} | Avoid |
| Flights and surgeons bring in 10% less per case | {{R('z_w_svc10_w','Base','FY26'):px}} | Avoid, by little |
| Product price 10% lower in every case | {{R('z_w_px_dn_w','Base','FY26'):px}} | Avoid |
| Europe stays small | {{R('z_w_eu0_w','Base','FY26'):px}} | Avoid |
| Discount rate 12% | {{R('z_w_r12_w','Base','FY26'):px}} | Avoid |

**Watch has little room on the low side.** Below about $66 of weighted value the signal is Avoid, and several single changes get there.

## Catalysts and entry

- **Late February 2027: the first sales guide for 2027.** This is the one near event that can move the signal. Good means a middle of $924M or more, 20% above 2026. The chief executive said in November that the first guide is expected at 20% to 25%, "inclusive of everything". The first guides for 2025 and 2026 were both set at exactly that range. Against that, they also promised to be "conservative", and flights were down in October. I give it 63%.

| After the guide | Chance | Weighted value | Start buying |
|---|---|---|---|
| $924M or more | 63% | {{R('z_w_gd_hi_w','Base','FY26'):px}} | {{R('z_w_gd_hi_lo','Base','FY26'):px}} to {{R('z_w_gd_hi_hi','Base','FY26'):px}} |
| Less | 37% | {{R('z_w_gd_lo_w','Base','FY26'):px}} | {{R('z_w_gd_lo_lo','Base','FY26'):px}} to {{R('z_w_gd_lo_hi','Base','FY26'):px}} |

The two average back to today's value. The low figure is for all weaker guides together. One just short of the mark, say 17% growth, would hurt far less.

| Later dates | Good: weighted value, start buying | Bad: weighted value, start buying |
|---|---|---|
| First half of 2027 to 2028: Europe opens | Twice my cases: {{R('z_w_eu2_w','Base','FY26'):px}}, {{R('z_w_eu2_lo','Base','FY26'):px}} to {{R('z_w_eu2_hi','Base','FY26'):px}} | Stays small: {{R('z_w_eu0_w','Base','FY26'):px}}, {{R('z_w_eu0_lo','Base','FY26'):px}} to {{R('z_w_eu0_hi','Base','FY26'):px}} |
| 2028: heart trial, then the FDA | {{R('z_w_ht1_w','Base','FY26'):px}}, {{R('z_w_ht1_lo','Base','FY26'):px}} to {{R('z_w_ht1_hi','Base','FY26'):px}} | {{R('z_w_ht0_w','Base','FY26'):px}}, {{R('z_w_ht0_lo','Base','FY26'):px}} to {{R('z_w_ht0_hi','Base','FY26'):px}} |
| No date: the bundling case | Nothing changes: {{V('val','W'):px}}, {{ZN('start')}} | Bundle ends: {{R('z_w_bund_w','Base','FY26'):px}}, {{R('z_w_bund_lo','Base','FY26'):px}} to {{R('z_w_bund_hi','Base','FY26'):px}} |

**Chart.** The price is {{abs(T['price']/T['sma200']-1):p}} above its 200-day average and {{abs(T['dd_high']):p}} below its January high. It rose 44% in six months. The trend is up, but it runs away from my range. If I wait and the February guide is good, my range rises with it to include today's price. The cost of waiting is a jump on the day.

## Main risks to owning it

- **Fewer donors, OrganOx and price.** OrganOx wants the same livers and has a richer owner. A full bill is about $120,000 a case, and Medicare and hospitals have reasons to push back.
- **The lawsuit, and the bundle behind it.** Holders who bought between February 2023 and January 2025 are suing. On 21 July 2026 the judge let one claim go on: that the chief executive falsely denied making hospitals buy flights and surgeons in order to get the machine. The order says his repeated denials support an inference of intent or "a high degree of recklessness". It is not a finding that this happened. The judge threw out the four other groups of statements. The larger risk is not the fine. Flights and surgeons are 39% of third-quarter sales. I count $20M of cost in base, and $76M plus a fifth of those sales in bear.
- **The short sellers.** About 27% of the shares are sold short. Part may be a hedge by note holders.

**Two old accusations, facts only.** In February 2024 a member of Congress, Paul Gosar, wrote to the company with accusations about its flights and prices. The company called them "grossly inaccurate". I found no open inquiry into the company and no finding. In January 2025 Scorpion Capital, a short seller, alleged kickbacks, billing fraud, unreported failures and organs steered to some centres. The company said this was without merit and hired a law firm. It later said that none of 21 claims was proven. I have read them only as the court quotes them.

**It is three years on and the stock is down 90%. What happened?** Donors kept falling. OrganOx sold its box for less, with a partner's plane. TransMedics let hospitals use their own surgeons and flights, and cut its price to hold them. Liver share slipped to {{R('lv_s','Bear','FY29'):p}}. Sales in 2029 were {{R('rev','Bear','FY29'):m}}, below 2026. The shares were under $94 in June 2028, so the notes took $460M of cash and left {{R('cash','Bear','FY28'):m}}.

**What would change my mind (up).** Liver share above 55% with a steady price. Two quarters in which US cases grow 5% or more. A 2027 guide with a middle of $924M or more. Or a price inside my range.

**What I would sell on, if I owned it.** Any ruling, settlement or company step that lets hospitals buy the machine without its flights and surgeons. US product sales down for two quarters in a row. A cut of more than 5% in the product price per case. Donors down more than 5% for a full year again in 2027. A 2027 guide below $850M.

## What I could not verify

- **Cases per quarter and by organ in 2026.** The company gives them once a year. My quarterly figures assume a flat product price, so a price cut would hide in them.
- **OrganOx's US price and share.** The {{R('z_ox_sh','Base','FY26'):p}} rests on two guesses: $40,000 a liver, and 85% of its sales in North America. At $70,000 it would be about 17%.
- **The margin on flights, surgeons and Europe.** My split leans on one outside company.
- **What the headquarters will cost to fit out, and how it will be paid for.** I assume $50M.
- **The fuel charge, and the sales lost if the bundle ends.** The 4%, 20% and 30% are my guesses.
- **Call transcripts, 2026 donor figures and some rival figures** come from third parties. The public register still shows an older plan for both trials.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx, in data/spot_check.md and in data/research.md. This is research, not personal financial advice.)_
