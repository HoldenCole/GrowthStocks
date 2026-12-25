# Kyverna (KYTX): even a yes from the FDA is worth less than today's price

> **Verdict: AVOID at ${{price:raw}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. Confidence: low. Prices as of {{date:d}}.

**Every test gives the same word.**

| Test | My start range | Word at ${{price:raw}} |
|---|---|---|
| Price today | {{ZV('start',0):px2}} to {{ZV('start',2):px2}} | Avoid |
| Stricter test, with the inputs drawn apart | {{R('z_st_l','Base','FY26'):px2}} to {{R('z_st_h','Base','FY26'):px2}} | Avoid |
| The FDA says yes on 15 June 2027 ({{R('z_ac_yes','Base','FY26'):p}} chance) | {{R('z_al_yes','Base','FY26'):px2}} to {{R('z_ah_yes','Base','FY26'):px2}} | Avoid, if the price stays the same |
| The FDA refuses that day ({{R('z_ac_letter','Base','FY26'):p}}) | {{R('z_al_letter','Base','FY26'):px2}} to {{R('z_ah_letter','Base','FY26'):px2}} | Avoid, if the price stays the same |
| After a yes, the myasthenia trial wins in 2028 | {{R('z_al_winy','Base','FY26'):px2}} to {{R('z_ah_winy','Base','FY26'):px2}} | Avoid, if the price stays the same |

**What has changed.** My first draft said Watch, at $3.55. A reviewer showed that my model let the board know in June 2027 how well the drug would sell. Without that the value was $1.62. A second round then checked three inputs against what comparable companies got, and the value rose to {{V('val','W'):px2}}: money raised before the FDA day, what a refused company fetches, and the price of new shares after a yes. Those three together add 99 cents.

**How firm is it?** I changed the inputs {{R('z_n_all','Base','FY26'):n}} times, nearly always one at a time. On price, {{R('z_n_av','Base','FY26'):n}} runs say Avoid, none says Watch, and one says Start buying. That one assumes that everything works. **The range after a trial win is closer.** It would reach today's price in {{R('z_n_ev','Base','FY26'):n}} of the runs. A bull weight of {{R('z_ev_bull','Base','FY26'):p}}, not 25%, is enough. But only one future in ten has a yes, a win and shares that still trade.

**What you pay for.** Kyverna turns a patient's own immune cells into a one-time treatment. Its drug, miv-cel, is filed for stiff person syndrome, a rare nerve disease. The market value is {{mktcap:m}}, counting share awards. Cash is $171M and lasts to about the end of 2027. **The cash is a thin floor.** On the FDA day about {{R('z_cd','Base','FY26'):m}} is left, with $60M of new money in it, against a $40M loan, $20M of bills and the cost of closing. Closing that day would pay about 48 cents a share.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| **Value per share today** | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Sales in 2032, if both uses are approved on time | {{R('z_i32_be','Base','FY26'):m}} | {{R('z_i32','Base','FY26'):m}} | {{R('z_i32_bu','Base','FY26'):m}} | |
| The company alone, once sales show the case, both approved | {{R('z_ka_be','Base','FY26'):m}} | {{R('z_ka','Base','FY26'):m}} | {{R('z_ka_bu','Base','FY26'):m}} | |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**Why are the three cases worth nearly the same?** They differ in how well the drug sells, and nobody can know that in 2027. The board, the buyers of new shares and a bidder see only the average. In most futures the company is sold, or its holders are diluted, before the sales show. So the bull's {{R('z_ka_bu','Base','FY26'):m}} mostly goes to others. The bear is only a cent below the base, because it treats fewer patients and so risks fewer deaths.

{{BUYZONE}}

**How to act on it.** Do nothing. Look again after the FDA decision, or if the price falls into the range.

## The case in five points

1. **The effect looks real.** In 26 patients, walking was 46% faster after 16 weeks, and 24 of 26 were off long-term drugs after a year. But there was no control group, and everyone knew they had the drug. The one blinded trial of another drug in this disease failed, because placebo patients also felt better.
2. **The first disease is small.** I count {{R('z_dia_be','Base','FY26'):n}} to {{R('z_dia_bu','Base','FY26'):n}} diagnosed Americans with the right antibody. The company says 6,000. About {{R('z_rc','Base','FY26'):n}} can be treated at the start in my base case. A one-time drug uses them up.
3. **Alone, it does not pay for a company.** In all three cases its sales to 2036 never cover the plant, the sales team, overhead and the myasthenia trial.
4. **So myasthenia gravis must work.** The proof is seven patients. Ten approved brands treat the disease already, without chemotherapy.
5. **One death can stop it.** Three rivals in this field had deaths, and each stopped or paused its trials.

## The day of a yes

It comes with no patient treated for money and about {{R('z_cd','Base','FY26'):m}} in the bank.

| US$ M, no safety event so far | Pays today's holders | Chance |
|---|---|---|
| A good buyer comes | {{R('z_yGd','Base','FY26'):m}} | {{R('z_yqg','Base','FY26'):p1}} |
| Only one bidder comes | {{R('z_yWk','Base','FY26'):m}} | {{R('z_yqw','Base','FY26'):p1}} |
| Nobody comes, and the company goes on | {{R('z_yGo','Base','FY26'):m}} | {{R('z_yList','Base','FY26'):p1}} |
| **Average** | **{{R('z_yV','Base','FY26'):m}}, or {{R('z_yps','Base','FY26'):px2}} a share** | |

**What new shares would fetch.** The company needs about $200M before the myasthenia result. All cases together are worth {{R('z_yA','Base','FY26'):m}} with that money in it. Of 11 approvals of a cell or gene drug at a small company, six were followed by a share sale within 30 days. On average the price was 1.08 times the price before the approval. The range was wide: bluebird got a third, Inovio 1.4 times. So in 6 of 11 futures I let the first $150M be sold at {{R('z_yPm','Base','FY26'):px2}} after fees. Then a share is worth {{R('z_yMk','Base','FY26'):px2}} if the company goes on. In the others new shares sell at {{R('z_yPx','Base','FY26'):px2}}, what all cases leave less 25%, and a share is worth {{R('z_yLo','Base','FY26'):px2}}. Three of the five sales old enough to judge had lost money a year later. The buyers paid, and the older holders gained.

**After a refusal** I now use the record. Small refused companies traded three to six months later at 2.95 times their cash less loans if the factory was the problem, and at 2.11 times if the data were. That is seven companies in each group, from 0.5 to 5.4 times. None went bankrupt in that time, but Applied Therapeutics lost 96%. For Kyverna it gives {{R('z_av_plant','Base','FY26'):px2}} and {{R('z_av_data','Base','FY26'):px2}} a share. My own estimate was a few cents before. It is a market price at which you could sell, not what I think the rest is worth. A check: refused companies kept {{R('z_rc_p','Base','FY26'):p}} of their price on average, and Kyverna keeps {{R('z_rc_c','Base','FY26'):p}} of my value.

**Can you still buy after a win?** Mostly not. After a yes and a trial win, the shares still trade in {{R('z_ai_winy','Base','FY26'):p}} of the futures. In the others the board sold or closed in 2027.

![My start range after each result, against today's price](charts/events.png){5.0}

## Where I differ from the market

**The brokers.** Six of them have an average target of $32, six times the price. They expect sales of $115M in 2028, $394M in 2029 and $610M in 2030. If approved on time, my base has {{R('z_i28','Base','FY26'):m}}, {{R('z_i29','Base','FY26'):m}} and {{R('z_i30','Base','FY26'):m}}. My bull has {{R('z_i28_bu','Base','FY26'):m}}, {{R('z_i29_bu','Base','FY26'):m}} and {{R('z_i30_bu','Base','FY26'):m}}. Only two analysts give numbers for 2029 and 2030. $610M needs about 870 patients in a year. Stiff person syndrome cannot supply them, and myasthenia cannot be approved before 2029.

**The market.** It pays about twice my fair value. The two meet only at a bull weight of {{R('z_fl_bullf','Base','FY26'):p}}. The market may lean on the short interest of 27% of the free float, on the good news of December, or on a buyer. Gilead owns 6.8%, and both leaders came from its cell unit Kite. If a good buyer always came, fair value would be {{R('z_tw_buy','Base','FY26'):px2}}. That is still Avoid.

## What each use is worth

US$ M, in today's money, if approved on time. Costs are shown apart because no use pays them alone.

| | Bear | Base | Bull |
|---|---|---|---|
| Stiff person syndrome, sales less doses and royalties | {{R('z_u_sp_be','Base','FY26'):m}} | {{R('z_u_sp','Base','FY26'):m}} | {{R('z_u_sp_bu','Base','FY26'):m}} |
| Myasthenia gravis, the same, if approved | {{R('z_u_mg_be','Base','FY26'):m}} | {{R('z_u_mg','Base','FY26'):m}} | {{R('z_u_mg_bu','Base','FY26'):m}} |
| Plant and yearly minimums | {{R('z_u_fx_be','Base','FY26'):m}} | {{R('z_u_fx','Base','FY26'):m}} | {{R('z_u_fx_bu','Base','FY26'):m}} |
| Research, sales team and overhead | {{R('z_u_ov_be','Base','FY26'):m}} | {{R('z_u_ov','Base','FY26'):m}} | {{R('z_u_ov_bu','Base','FY26'):m}} |
| **Both, after all costs to 2036** | **{{R('z_u_net_be','Base','FY26'):m}}** | **{{R('z_u_net','Base','FY26'):m}}** | **{{R('z_u_net_bu','Base','FY26'):m}}** |

A large owner would pay only part of those costs. That is why a sale beats going on alone.

**What gets nothing.** Rheumatoid arthritis (6 patients) has no plan. The lupus and sclerosis trials were ended. The cheaper version KYV-102 was put aside in November, and the donor version KYV-201 is not in people yet. **Progressive multiple sclerosis** has 8 patients in two university trials. I count $25M in the bull only.

## Stiff person syndrome

I listed every first FDA answer from January 2023 to December 2026 on a cell or gene drug tested without a control group. There are 20.

| First answer | Count | On the list | Mine, with no new death | After a serious safety event |
|---|---|---|---|---|
| Yes | 14 | {{R('z_d_yes','Base','FY26'):p}} | {{R('z_my_y','Base','FY26'):p}} | 55% |
| Refused over the factory: a delay | 3 | {{R('z_d_fac','Base','FY26'):p}} | 17% | 20% |
| Refused over the data | 3 | {{R('z_d_dat','Base','FY26'):p}} | 16% | 25% |

I take three points off the list. Two are for the factory and one is for the small trial. All odds together give {{R('z_ch_yes','Base','FY26'):p}} for a yes on time. ElevateBio makes the drug near Boston. In November 2025 it said the FDA had never audited it, and I found no sign of an inspection since. Of seven cell and gene drugs held up by a factory, six were approved, after a middle delay of {{R('z_lat','Base','FY26'):n}} months.

| United States | Bear | Base | Bull |
|---|---|---|---|
| Diagnosed, with the antibody | {{R('z_dia_be','Base','FY26'):n}} | {{R('z_dia','Base','FY26'):n}} | {{R('z_dia_bu','Base','FY26'):n}} |
| Not helped enough by today's drugs | {{R('z_nh_be','Base','FY26'):n}} | {{R('z_nh','Base','FY26'):n}} | {{R('z_nh_bu','Base','FY26'):n}} |
| Fit and willing to have chemotherapy | {{R('z_ft_be','Base','FY26'):n}} | {{R('z_ft','Base','FY26'):n}} | {{R('z_ft_bu','Base','FY26'):n}} |
| **Within reach of a center: the pool on day one** | **{{R('z_rc_be','Base','FY26'):n}}** | **{{R('z_rc','Base','FY26'):n}}** | **{{R('z_rc_bu','Base','FY26'):n}}** |
| New ones for the pool each year | {{R('z_nw_be','Base','FY26'):n}} | {{R('z_nw','Base','FY26'):n}} | {{R('z_nw_bu','Base','FY26'):n}} |
| Treated in 2028 / 2030 / 2036 | {{R('z_s28_be','Base','FY26'):n}} / {{R('z_s30_be','Base','FY26'):n}} / {{R('z_s36_be','Base','FY26'):n}} | {{R('z_s28','Base','FY26'):n}} / {{R('z_s30','Base','FY26'):n}} / {{R('z_s36','Base','FY26'):n}} | {{R('z_s28_bu','Base','FY26'):n}} / {{R('z_s30_bu','Base','FY26'):n}} / {{R('z_s36_bu','Base','FY26'):n}} |

Bear starts from Denmark, which counts every case: 1,350 when scaled to the US. Bull starts from the company's 6,000, less a quarter without the antibody. In a Colorado study only 59 of 273 people with the billing code truly had the disease.

![Patients if approved: the first pool runs down, then myasthenia must take over](charts/patients.png){5.4}

- **The launch will be slow.** Bluebird started 26 patients in 2023. Zevaskyn treated 15 in about half a year. My bull treats {{R('z_s28_bu','Base','FY26'):n}} in 2028, which would be one of the best starts for a small company.
- **Price.** I use $500,000, $640,000 and $760,000 net. Cancer drugs of this kind list at $504,000 to $594,000. The company wants a "significant premium".
- **Hospitals.** Medicare pays about $333,500 for the stay, plus part of very high costs. By my sum a hospital is about $125,000 short until extra pay can start in October 2028.
- **Cost of a dose.** Peers now reach decent margins. In the third quarter Autolus kept 57% of sales, Abeona 58% and Iovance 60%. My first draft had the first two far too low, at -18% and 30%, from a data site that adds research to the cost. I now use $120,000 to $190,000 a dose plus $21M to $27M a year for the plant. The base margin is {{R('z_gm32','Base','FY26'):p}} in 2032.

## Myasthenia gravis

**The proof.** All seven patients gained after a year, and six were off immune drugs. The final trial has about 60 people, half on the new drug and half on usual care. Both groups know what they get. I expect the result in the third quarter of 2028. The registry says September 2027, but the last patients join in mid-2027 and the test is 24 weeks later.

**The odds: 69% for a trial win, then 85% for approval.** Half the weight is on all final trials in nerve, rare and immune disease, which win 59% of the time. The other half is on the trials most like this one. Final placebo trials in this disease won 13 of 17. Trials of CAR-T against usual care won 4 of 5. The Odds tab links each one. My first draft said "11 of 12" without a list. Over all paths, {{R('z_ch_mg','Base','FY26'):p}} reach approval.

**Why 69% here and 52% for Cartesian, in the same disease?** Cartesian must beat a dummy drug, and 44% to 52% of dummy patients improved in two recent trials. Kyverna is compared with usual care, and both sides know who got the cells. That makes a win likelier and the proof weaker.

**The market.** I use the same facts as in my Cartesian memo: about 13,300 Americans a year start a branded drug. Cartesian's cells need no chemotherapy, and I give them 1.8%, 4% and 7.5% of those people. Kyverna gets 0.8%, 2.2% and 4%, because it is a last step. That is {{R('z_g36_be','Base','FY26'):n}}, {{R('z_g36','Base','FY26'):n}} and {{R('z_g36_bu','Base','FY26'):n}} patients in 2036.

## Safety: one cause that moves many lines

Novartis stopped eight trials in August after three deaths. Cabaletta had one death, and on 22 December the FDA put all its trials on hold. Bristol Myers paused after a death from infection. **Kyverna reports no deaths in just over 100 people, but that cannot rule out a rate of 1% to 3%.** Nobody publishes a death rate for the class.

The risk grows with the patients treated. So I give a serious event 27% in bear, 29% in base and 37% in bull, {{R('z_ch_safe','Base','FY26'):p}} on average. It lowers the odds of approval, cuts patients by 35%, delays myasthenia by nine months and halves the chance of a buyer, all at once. With no event my value is {{R('z_tw_s0','Base','FY26'):px2}}. With one it is {{R('z_tw_s1','Base','FY26'):px2}}.

## Money, new shares and buyers

- **Money before the FDA day.** Of 17 companies with about a year of cash, 11 sold shares in the six months before their FDA date, on average 28% of their market value. Six did not, bluebird, Iovance and Precigen among them. So I add $60M, chance times size, 15% under today's price. The average deal was about 2% under the market, plus fees, but Kyverna's own last one was 27% under. With no sale fair value would be {{R('z_tw_r00','Base','FY26'):px2}}.
- **New shares.** In December 2025 the company sold 13.3M shares at $7.50, three days after its best news. The price the day before was $10.24, a discount of {{R('z_disc','Base','FY26'):p}}. After the FDA day I use 25%, except for the sale just after a yes.
- **Loan.** It has a cash floor from 28 February 2027. The amount is blacked out, so I keep $40M aside, the whole loan.
- **Share count.** I use {{shares:n1}}M: 63.2M shares, 2.1M stock units, and options at what they are worth at today's price.
- **Buyers.** I count 17 companies with one main cell or gene drug that was approved or close to it. Four were bought at a high price: Kite, AveXis, Spark and Arcellx. So a good buyer has a {{K('qto'):p}} chance. Otherwise the board finds a single bidder 60% of the time, at half of the worth. At 40% for a good buyer, fair value would be {{R('z_tw_b40','Base','FY26'):px2}}.

## How I set the case odds

The list holds 20 cell and gene drugs that small companies got approved in the US since 2010, winners and losers, cancer drugs too. A drug counts as bear, base or bull by its sales in the fifth year or the latest pace. The lines are $60M and $296M a year. I took them from my first draft's sales, after I had seen a value, and have not moved them since.

| Another way to count | Bear, base, bull | Weighted value | Start range, top |
|---|---|---|---|
| **Mine** | **45 / 30 / 25** | **{{R('z_tw_today','Base','FY26'):px2}}** | **{{ZV('start',2):px2}}** |
| My first draft, before I saw a value | 50 / 30 / 20 | {{R('z_tw_p20','Base','FY26'):px2}} | {{R('z_tt_p20','Base','FY26'):px2}} |
| Papzimeos ($292M) counts as bull | 45 / 25 / 30 | {{R('z_tw_p30','Base','FY26'):px2}} | {{R('z_tt_p30','Base','FY26'):px2}} |
| Without cancer drugs (14 names) | 50 / 36 / 14 | {{R('z_tw_noca','Base','FY26'):px2}} | {{R('z_tt_noca','Base','FY26'):px2}} |
| Only drugs made for each patient, any owner | 25 / 31 / 44 | {{R('z_tw_own','Base','FY26'):px2}} | {{R('z_tt_own','Base','FY26'):px2}} |
| The same without cancer drugs (6 names) | 50 / 33 / 17 | {{R('z_tw_ownn','Base','FY26'):px2}} | {{R('z_tt_ownn','Base','FY26'):px2}} |

**The list is thin.** One name moves the odds by five points, and 5 winners in 20 fit any true share from about 9% to 49%. But no way of counting reaches today's price. I leave out the ordinary drugs that I count for Cartesian. Patients refill those, and any clinic can give them. This one is given once, after chemotherapy, in a special hospital.

## If the future arrives: one infusion resets the immune system

Suppose cells wipe out the harmful antibodies, healthy ones grow back, and a single visit replaces years of drugs in many immune diseases. By 2038 Kyverna sells {{FR('rev'):m}} a year, what Vyvgart sold in two diseases in 2025. The share price would be {{FR('px'):px}}, worth {{FR('pv'):px}} today.

**I do not count it.** I found no source for the odds. Each 1% would add about 52 cents. **Is it a frontier company? By its idea, yes. By growth, only in the bull.** With no sales today no rate can be measured. If approved, bull sales grow {{R('z_gr_bu','Base','FY26'):p}} a year from 2028 to 2036, but only {{R('z_gr30_bu','Base','FY26'):p}} from 2030, when the first pool is used up. My base reaches {{R('z_i36','Base','FY26'):m}} in 2036.

## What moves the value

Each case runs through 24 futures: the FDA answer, its repair, the safety event, the myasthenia trial and its approval. The discount rate is {{K('wacc'):p}}. A second calculation in plain Python gives the same values.

| Change | Weighted value | Top of my start range |
|---|---|---|
| **As modeled** | **{{R('z_tw_today','Base','FY26'):px2}}** | **{{ZV('start',2):px2}}** |
| The FDA says yes on time, for certain | {{R('z_tw_yes','Base','FY26'):px2}} | {{R('z_tt_yes','Base','FY26'):px2}} |
| Myasthenia approved, or failed, for certain | {{R('z_tw_mgy','Base','FY26'):px2}} or {{R('z_tw_mgn','Base','FY26'):px2}} | {{R('z_tt_mgy','Base','FY26'):px2}} or {{R('z_tt_mgn','Base','FY26'):px2}} |
| Net price 20% higher, or lower | {{R('z_tw_pxu','Base','FY26'):px2}} or {{R('z_tw_pxd','Base','FY26'):px2}} | {{R('z_tt_pxu','Base','FY26'):px2}} or {{R('z_tt_pxd','Base','FY26'):px2}} |
| Myasthenia patients a quarter more, or fewer | {{R('z_tw_shu','Base','FY26'):px2}} or {{R('z_tw_shd','Base','FY26'):px2}} | {{R('z_tt_shu','Base','FY26'):px2}} or {{R('z_tt_shd','Base','FY26'):px2}} |
| Stiff person patients a quarter more, or fewer | {{R('z_tw_ptu','Base','FY26'):px2}} or {{R('z_tw_ptd','Base','FY26'):px2}} | {{R('z_tt_ptu','Base','FY26'):px2}} or {{R('z_tt_ptd','Base','FY26'):px2}} |
| Research and selling 20% lower, or higher | {{R('z_tw_exd','Base','FY26'):px2}} or {{R('z_tw_exu','Base','FY26'):px2}} | {{R('z_tt_exd','Base','FY26'):px2}} or {{R('z_tt_exu','Base','FY26'):px2}} |
| Myasthenia result in early 2028 | {{R('z_tw_t5','Base','FY26'):px2}} | {{R('z_tt_t5','Base','FY26'):px2}} |
| A good buyer always comes, or never | {{R('z_tw_buy','Base','FY26'):px2}} or {{R('z_tw_nob','Base','FY26'):px2}} | {{R('z_tt_buy','Base','FY26'):px2}} or {{R('z_tt_nob','Base','FY26'):px2}} |
| No new money before the FDA day, or $97M | {{R('z_tw_r00','Base','FY26'):px2}} or {{R('z_tw_r0x','Base','FY26'):px2}} | {{R('z_tt_r00','Base','FY26'):px2}} or {{R('z_tt_r0x','Base','FY26'):px2}} |
| A refused company worth only its cash less the loan | {{R('z_tw_rcash','Base','FY26'):px2}} | {{R('z_tt_rcash','Base','FY26'):px2}} |
| After a yes the sale near the market always works, or never | {{R('z_tw_mk1','Base','FY26'):px2}} or {{R('z_tw_mk0','Base','FY26'):px2}} | {{R('z_tt_mk1','Base','FY26'):px2}} or {{R('z_tt_mk0','Base','FY26'):px2}} |
| All three as in the version before | {{R('z_tw_v2','Base','FY26'):px2}} | {{R('z_tt_v2','Base','FY26'):px2}} |
| Everything works | {{R('z_tw_all','Base','FY26'):px2}} | {{R('z_tt_all','Base','FY26'):px2}} |

**What flips the signal, one input at a time.**

| | Mine | Watch from | Start buying from |
|---|---|---|---|
| Share price | ${{price:raw}} | {{ZV('start',2)*1.25:px2}} | {{ZV('start',2):px2}} |
| Weight of the bull case | {{V('prob','Bull'):p}} | {{R('z_fl_bullw','Base','FY26'):p}} | {{R('z_fl_bulls','Base','FY26'):p}} |
| Net price, times mine | 1.0 | {{R('z_fl_pxw','Base','FY26'):n1}} | {{R('z_fl_pxs','Base','FY26'):n1}} |
| Myasthenia patients, times mine | 1.0 | {{R('z_fl_shw','Base','FY26'):n1}} | {{R('z_fl_shs','Base','FY26'):n1}} |
| Stiff person patients, times mine | 1.0 | {{R('z_fl_spw','Base','FY26'):n1}} | {{R('z_fl_sps','Base','FY26'):n1}} |
| Chance of a yes, or of a trial win | 67%, 69% | not even at 100% | not even at 100% |

## Dates to watch

| When | What | My start range on that day | Average of all such futures* |
|---|---|---|---|
| January to March 2027 | Cartesian's trial in the same disease | It moves my odds | |
| **15 June 2027** | **FDA: yes on time** ({{R('z_ac_yes','Base','FY26'):p}}) | {{R('z_al_yes','Base','FY26'):px2}} to {{R('z_ah_yes','Base','FY26'):px2}} | {{R('z_av_yes','Base','FY26'):px2}} |
| | Refused at first ({{R('z_ac_letter','Base','FY26'):p}}) | {{R('z_al_letter','Base','FY26'):px2}} to {{R('z_ah_letter','Base','FY26'):px2}} | {{R('z_av_letter','Base','FY26'):px2}} |
| **Third quarter of 2028** | **Myasthenia trial wins, after a yes** | {{R('z_al_winy','Base','FY26'):px2}} to {{R('z_ah_winy','Base','FY26'):px2}}, if still listed | {{R('z_aa_winy','Base','FY26'):px2}} |
| | It fails, after a yes | {{R('z_al_losey','Base','FY26'):px2}} to {{R('z_ah_losey','Base','FY26'):px2}}, if still listed | {{R('z_aa_losey','Base','FY26'):px2}} |

*Sold and closed companies are in, at what they paid. This is not a price to trade at. **How to read it:** the range is only for shares that still trade that morning, and most of the good sales have left that group by 2028.

The trend is down. The price is 29% under its 200-day average and rose 10% in a month, off a low of $3.88 on 14 December.

## Main risks to this view

- **A buyer.** This is the real risk. A good buyer on the day of a yes would pay about {{R('z_yGd','Base','FY26'):m}}, or $6 a share. I give it {{R('z_yqg','Base','FY26'):p}}.
- **A hopeful market.** The shares may jump on a yes, whatever they are worth. If every sale after a yes found the market price, the top of my range after a trial win would be {{R('z_evh_mk1','Base','FY26'):px2}}, just above today's price.
- **My records may be wrong for Kyverna.** They are short lists, and the two values after a refusal are market prices, while the value after a yes is my own. That flatters the refusal. The first drug may do better than I say: the walking gains are large and no other drug is approved.
- **For holders,** a death would hit approval, patients, buyers and share sales together. The heads of finance, sales, factory and law all changed in the year of the filing.

**What would change my mind.** A clean inspection of ElevateBio, a clear win for Cartesian, a buyer in talks, or more than 50 patients treated in 2028. **If you own it,** today's price is higher than my range after a yes, and after a trial win. Only a good buyer would pay more.

## What I could not verify

- Whether the FDA has inspected ElevateBio, or wants an outside panel.
- The yearly minimums in the factory contract, the loan's floors, the list price and the cost of a dose.
- Whether the last $15M of the loan was drawn and Kite was paid. Both are due by 31 December.
- How many Americans have the disease. Sources run from 1,350 to 6,000. Some sales of other drugs and the broker targets come from data sites and press.

**Sources.** Links: data/research.md, data/spot_check.md, Sources tab. Research, not personal advice.
