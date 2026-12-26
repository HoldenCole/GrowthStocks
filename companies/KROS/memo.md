# Keros (KROS): cash, a royalty Takeda pays for, and a muscle drug that costs you

> **Verdict: START BUYING at {{price:px2}}, with a small first position. This is a cheap special case, not a frontier company:** cash, a royalty on another company's drug, and a long shot. Start buying at **{{ZN('start')}}**, buy more at **{{ZN('more')}}**. Confidence: low. The chance of losing half in five years is about {{HALFN}}. Prices as of {{date:d}}.

**How firm is the word? Less than before. The strict test now says Watch.** Its range ends at {{R('z_st_t','Base','FY26'):px2}}, {{price-R('z_st_t','Base','FY26'):px2}} under the price. The middle version below says Start buying. The chance that the shares are worth less than you pay is {{R('z_d_below','Base','FY26'):p}}. Buy more is {{price-ZV('start',0):px2}} away. It takes an {{R('z_f_qr0','Base','FY26'):p}} chance that the board pays out (I use {{.31:p}}), a {{R('z_f_share0','Base','FY26')-1:p}} larger market share, bull odds of {{R('z_f_bull0','Base','FY26'):p}} (I use {{V('prob','Bull'):p}}), or {{1-R('z_f_spend0','Base','FY26'):p}} less spending. Watch takes a {{R('z_f_ren1','Base','FY26')*R('z_pw','Base','FY26'):p}} chance that the main trial works (I use {{R('z_pw','Base','FY26'):p}}), or {{1-R('z_f_share1','Base','FY26'):p}} less share.

**What is it?** Keros holds about {{R('z_c_nowps','Base','FY26'):px2}} of cash a share today, more than the price. Takeda runs and pays for its blood drug, elritercept, and owes Keros payments and a royalty if it works. Keros spends its own money on rinvatercept, a drug for a fatal muscle disease, with no patient data yet. Nothing is on sale.

| Per share | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| **Value today** | {{V('val','Bear'):px2}} | {{V('val','Base'):px2}} | {{V('val','Bull'):px2}} | {{V('val','W'):px2}} |
| Against the price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Average share price in 5 years | {{V('p5','Bear'):px2}} | {{V('p5','Base'):px2}} | {{V('p5','Bull'):px2}} | {{V('p5','W'):px2}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The last column is the return on the average price. The average of the three five-year returns, by their odds, is {{V('irr5avg','W'):p}} a year.

{{BUYZONE}}

**What changed after two reviews.** The draft said Buy more, at $13.88. The first review took it to $12.36, the second to {{V('val','W'):px2}}. It found a rival pill, an October buyback I had not paid for, and one event counted twice in the board's odds. Details: review.md.

## The case in five points

1. **The cash is real, but over half of it goes before the results.** September's cash, plus Takeda's November payment and less October's buyback, was {{R('z_c0_w','Base','FY26'):px2}} a share. Today it is about {{R('z_c_nowps','Base','FY26'):px2}}. From the first figure I take {{-R('z_spent_w','Base','FY26'):px2}} for trials, overhead and new shares, net of interest. Closing costs and waste take {{-R('z_close_w','Base','FY26')-R('z_waste_w','Base','FY26')-R('z_sh_w','Base','FY26'):px2}} more.
2. **Elritercept is most of the value.** It adds {{R('z_elr_w','Base','FY26'):px2}} a share, or {{R('z_eall_w','Base','FY26'):m}} in all. Eight of nine trials of its kind worked.
3. **The muscle drug is worth about nothing after its odds, and its spending is the largest cost.** If Keros stopped it today, the shares would be worth {{R('z_stop_same','Base','FY26'):px2}} with the board paying out by my odds, and {{R('z_stop_all','Base','FY26'):px2}} if it surely paid out. Both start from today's cash.
4. **So the board matters as much as the science.** It returned $375M in 2025. I give a {{.31:p}} chance that it closes the muscle drug and pays out after bad data.
5. **The price asks for a little less than I expect.** It is fair if elritercept is worth {{R('z_n_em','Base','FY26'):p}} of my figure, or if its main trial has a {{R('z_n_ren','Base','FY26'):p}} chance. I use {{R('z_pw','Base','FY26'):p}}.

![From cash today to my value, US$ a share](charts/bridge.png){3.6}

## Where I differ from the market

**Brokers.** Seven have an average target of $20, from $16 to $25. That is near my value if RENEW, the main blood trial, works and the board returns the cash ({{R('z_g_BRW','Base','FY26'):px2}}).

| Base case, odds counted | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Revenue, brokers | $38M | $16M | $51M | $71M | $120M |
| Revenue, mine | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY30'):m}} |
| Earnings a share, brokers | -$3.64 | -$5.28 | -$4.28 | -$3.50 | -$1.45 |
| Earnings a share, mine | {{R('eps','Base','FY26'):px2}} | {{R('eps','Base','FY27'):px2}} | {{R('eps','Base','FY28'):px2}} | {{R('eps','Base','FY29'):px2}} | {{R('eps','Base','FY30'):px2}} |

Nine months of 2026 already brought $40.4M. After that I find no Takeda payment due before 2029. The contract hides its triggers. The brokers' later numbers fit a win with little weight on failure. Mine count every future, and in many the muscle spending has stopped.

**Why the market may be right.** No holder can easily make the board stop. Its seats are in three classes, and only the directors left can fill an empty one. Two activists were bought out and promised to stay quiet until after the 2028 meeting. The company's own plan uses nearly all the cash by about the end of 2028. The main blood result is nearly two years away. Reblozyl's owner is buying a pill for the same disease. The finance chief left in August, and no successor is named. If holders got only {{R('z_n_kr','Base','FY26'):p}} of the cash whatever the board does, the shares would be worth today's price.

**Where I may be too low.** The best argument: I cut elritercept at 11% on top of its trial odds, which is a lot for a royalty that Takeda pays for. At 9% on that part alone the value is {{R('z_t_el9','Base','FY26'):px2}}, and the start range is {{R('z_r_el9l','Base','FY26'):px2}} to {{R('z_r_el9t','Base','FY26'):px2}}. The word stays the same. My peak sales are also under Takeda's hope in every case. And Bristol just agreed to pay $1.8B for an earlier drug in this disease. I have {{R('z_eall_w','Base','FY26'):m}} for all that Takeda owes Keros.

## If the future arrives: I count no big idea on top

Elritercept is a second drug on a proven idea, and Keros no longer runs it. The only frontier part is rinvatercept. Approval in Duchenne is in my cases, at {{.05:p}}. A standard muscle drug for Duchenne and ALS, with {{1500:m}} of sales, would be worth {{FR('pv'):px2}} a share today. No source supports it, so I give it zero.

## The business

### Elritercept: a clear second, paid for by Takeda

The drug helps bone marrow make red blood cells. Bristol Myers sells the first of its kind, Reblozyl, at a pace of $3.0B a year, up 22%.

| | Elritercept | Reblozyl | Ofirnoflast, a pill |
|---|---|---|---|
| 8 weeks without blood | 39% (30 of 77) | 38% (58 of 153) | 56% (10 of 18) |
| Heavy; lighter users | 29%; about 61% | about 20%; 80% | not found |
| How often it is given | every 4 weeks | every 3 weeks | 5 days in 7 |
| Stopped: side effects | 17.7% in one trial | 9.6%; 4.5% in two | not found |
| Typical time on it | 13.8 months | 9.6; 11.6 months | 32 weeks at most |
| Placebo group | none | in one of them | none |

These are different trials. Next to Reblozyl it looks like a copy, on the sickest perhaps better. More people stopped it, but they took it for longer. No trial compares them, and none is planned.

- **Three final-stage trials are running, and Takeda pays for all.** RENEW treats second-line patients with a bone marrow disease called MDS. Its main date is 15 September 2028. A first-line trial follows in April 2029 and one in myelofibrosis, a scarring of the marrow, in December 2029.
- **What Takeda still owes, at most:** $40M for trials, $280M for approvals and launches, $740M for sales, and a royalty from "low double-digits to high teens". It has paid $250M. The bands are secret. I assume 11% on the first $500M a year, rising to 18% above $2B, until patents end in {{K('exy'):i}}. For China, where Hansoh holds the rights, I count {{V('val','W')-R('z_t_cn0','Base','FY26'):px2}} a share.
- **My odds in base.** RENEW works {{K('ren'):p}} of the time. After a win, the first-line trial works {{K('p1w'):p}} and the myelofibrosis trial {{K('pmw'):p}}. Eight of nine MDS trials like it met their goal, and none of two in myelofibrosis.
- **Copies of Reblozyl come soon after.** Sandoz aims at 2033 in the US. Enbrel, a rival of Humira with its own patents, lost half its sales in four years when copies of Humira came. My base case loses {{1-K('keep'):p}}.
- **Bristol is buying a rival pill.** On 10 December it agreed to pay $1.8B in cash for Halia, which owns ofirnoflast. I give the pill a 34% chance, the record of blood drugs at that stage, US sales from 2034, and 14% of patients, the average of my eight later drugs. That costs {{R('z_t_pl0','Base','FY26')-V('val','W'):px2}} a share. If it surely wins and takes a third, the value is {{R('z_t_pl3','Base','FY26'):px2}}, still Start buying. The deal cuts both ways. The price says this disease is worth a lot. But Reblozyl's owner would then hold the pill too.
- **Takeda can leave at any time.** If it left now, the shares would be worth {{R('z_t_tk','Base','FY26'):px2}} on my numbers.

Takeda said $2B to $3B at peak in 2024. In December 2026 it said "under $3B". Both leave out the risk of failure. My price in the US is about Reblozyl's, near ${{K('usp'):n}},000 a year.

| If approved for all three uses | Bear | Base | Bull |
|---|---|---|---|
| Share of the class at its best | {{K('share','Bear'):p}} | {{K('share'):p}} | {{K('share','Bull'):p}} |
| Takeda's sales in 2036 | {{R('x_sale','Bear','FY36'):m}} | {{R('x_sale','Base','FY36'):m}} | {{R('x_sale','Bull','FY36'):m}} |
| Best year | {{R('z_pk_be','Base','FY26'):m}} | {{R('z_pk','Base','FY26'):m}} | {{R('z_pk_bu','Base','FY26'):m}} |
| Income to Keros in 2036, before tax | {{R('z_i36_be','Base','FY26'):m}} | {{R('z_i36','Base','FY26'):m}} | {{R('z_i36_bu','Base','FY26'):m}} |

![Elritercept sales if all three uses are approved](charts/sales.png){3.2}

**A loose check against real deals.** Royalty Pharma paid $6M to $18M per royalty point and $1B of peak sales for drugs in final trials. On my own weighted peak of {{R('z_pk_w','Base','FY26')*1000:m}} that gives {{R('z_rc_lo','Base','FY26'):m}} to {{R('z_rc_hi','Base','FY26'):m}}, on Takeda's hopes $110M to $540M. I have {{R('z_roy_pv','Base','FY26'):m}} for the royalty alone, before tax.

### Rinvatercept: a long shot with your money

Rinvatercept blocks signals that hold back muscle. Of six earlier drugs of this kind that reached controlled trials, one worked, in another disease. In Duchenne none of three did. First data come in the first half of 2027. They show safety and scans, not whether boys walk better.

- **My odds.** {{.60:p}} for the first data, {{.35:p}} for the one-year data, {{.28:p}} for a controlled trial and {{.85:p}} for approval. Together {{.05:p}}. The published rate for nerve drugs from this stage is 12.3%. I stay under half of that because three drugs of this kind failed in Duchenne and none worked.
- **What it costs.** About $110M for a controlled trial, and $45M a year to run the company. That needs new shares. A trial in ALS starts in 2027. I count its cost to 2028 and no value.
- **What it is worth after two good results.** About {{R('z_malo0','Base','FY26'):m}} if Keros goes on alone. A buyer would pay perhaps $450M, and I give that a {{.25:p}} chance. If no buyer comes, I let the board stop or find a partner half the time. Half is a guess. Never or always moves the value by 9 cents.

## Growth and cash

**The growth test.** For a company with nothing on sale I look at ten years in the bull case. After the odds, revenue goes from {{R('rev','Bull','FY26'):m}} in 2026 to {{R('rev','Bull','FY36'):m}} in 2036, or {{(R('rev','Bull','FY36')/R('rev','Bull','FY26'))**.1-1:p}} a year. That misses 15%, even with one-time sales payments that fall in 2036. Royalties reach {{R('rev_roy','Bull','FY36'):m}} in the bull case, {{R('rev_roy','Base','FY36'):m}} in base and {{R('rev_roy','Bear','FY36'):m}} in bear. The base case does not grow.

| Base, all futures | 2025 actual | 2026 | 2027 | 2028 | 2030 | 2033 | 2036 |
|---|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY30'):m}} | {{R('rev','Base','FY33'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating result | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY30'):m}} | {{R('ebit','Base','FY33'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY30'):m}} | {{R('fcf','Base','FY33'):m}} | {{R('fcf','Base','FY36'):m}} |

**Cash if Keros keeps going.** The company has made three statements. On 8 September and 5 November its money would last "into the second half of 2028". On 16 November it said "into 2029". All three hold only if it uses $28.8M to $30.5M a quarter. Since 2023 it has used 89% of what its statements implied, on average, from 53% to 114%. So I take 89% of the middle: $26.4M a quarter, net of interest. That leaves {{R('z_c27','Base','FY26'):m}} in mid-2027 and {{R('z_c28','Base','FY26'):m}} at the end of 2028, with no new shares. At the company's own pace the value is {{R('z_t_co','Base','FY26'):px2}}. At the pace of last quarter it is {{R('z_t_q3','Base','FY26'):px2}}.

**Buybacks, new shares and tax.** Keros owes holders 25% of Takeda's cash received to the end of 2028. About $6M of buybacks is left. If the first muscle data are good, I assume $45M of new shares at {{R('z_rp','Base','FY26'):px2}}: 25 of 51 small companies sold shares after a good final trial, at 1.18 times the old price before fees. Staff get 2.5% a year, the average since 2022 after leavers. At the plan's top rate of 4% the value is {{R('z_t_st4','Base','FY26'):px2}}. A foreign tax of about 2% has come off Takeda's payments, and I count it.

## Valuation and scenarios

The cases differ in how good elritercept is. Cash, the board, the muscle drug and new shares are the same in all three. Within each case I value 18 futures.

| Worth today | Chance | RENEW works ({{R('z_pw','Base','FY26'):p}}) | RENEW fails ({{1-R('z_pw','Base','FY26'):p}}) | Either |
|---|---|---|---|---|
| Bad first data, cash returned | {{R('z_g_BRp','Base','FY26'):p}} | {{R('z_g_BRW','Base','FY26'):px2}} | {{R('z_g_BRL','Base','FY26'):px2}} | {{R('z_g_BRx','Base','FY26'):px2}} |
| Bad first data, keeps spending | {{R('z_g_BKp','Base','FY26'):p}} | {{R('z_g_BKW','Base','FY26'):px2}} | {{R('z_g_BKL','Base','FY26'):px2}} | {{R('z_g_BKx','Base','FY26'):px2}} |
| Good, bad; cash returned | {{R('z_g_FRp','Base','FY26'):p}} | {{R('z_g_FRW','Base','FY26'):px2}} | {{R('z_g_FRL','Base','FY26'):px2}} | {{R('z_g_FRx','Base','FY26'):px2}} |
| Good, bad; keeps spending | {{R('z_g_FKp','Base','FY26'):p}} | {{R('z_g_FKW','Base','FY26'):px2}} | {{R('z_g_FKL','Base','FY26'):px2}} | {{R('z_g_FKx','Base','FY26'):px2}} |
| Good twice, a buyer comes | {{R('z_g_ASp','Base','FY26'):p}} | {{R('z_g_ASW','Base','FY26'):px2}} | {{R('z_g_ASL','Base','FY26'):px2}} | {{R('z_g_ASx','Base','FY26'):px2}} |
| Good twice, no buyer; stops | {{R('z_g_ACp','Base','FY26'):p}} | {{R('z_g_ACW','Base','FY26'):px2}} | {{R('z_g_ACL','Base','FY26'):px2}} | {{R('z_g_ACx','Base','FY26'):px2}} |
| Good twice, goes on alone | {{R('z_g_AGp','Base','FY26'):p}} | {{R('z_g_AGW','Base','FY26'):px2}} | {{R('z_g_AGL','Base','FY26'):px2}} | {{R('z_g_AGx','Base','FY26'):px2}} |
| **All** | 100% | {{R('z_g_allW','Base','FY26'):px2}} | {{R('z_g_allL','Base','FY26'):px2}} | **{{R('z_g_allx','Base','FY26'):px2}}** |

**Good first muscle data lower my value. That is not a mistake.** After bad data the board may stop and pay out. After good data it spends for two more years on poor odds. The price will probably jump that day all the same. I would use the jump to sell some.

**Loss of half.** {{HALF}} That sum is the same for every company. Drawing this company's own drug results and cash many times is milder. There I count a {{R('z_d_half','Base','FY26'):p}} chance that the shares are worth half of today's price or less: {{R('z_d_hBe','Base','FY26'):p}} in bear, {{R('z_d_hBa','Base','FY26'):p}} in base and {{R('z_d_hBu','Base','FY26'):p}} in bull. The chance they are worth less than you pay is {{R('z_d_below','Base','FY26'):p}}. The chance of a double is {{R('z_d_dbl','Base','FY26'):p}}. The middle outcome is {{R('z_d_med','Base','FY26'):px2}}, below the price.

**Why these odds.** I listed blood drugs from another company, on a proven target, at least four years behind. Losers are in. Shares are of worldwide sales, over 2025 and the last quarter.

| Later drug | First drug | Share of the group | Case |
|---|---|---|---|
| Brukinsa; Calquence | Imbruvica | {{R('z_sd_Bru','Base','FY26'):p}}; {{R('z_sd_Cal','Base','FY26'):p}} | Bull |
| Ojjaara; Doptelet | Jakafi; Promacta | {{R('z_sd_Ojj','Base','FY26'):p}}; {{R('z_sd_Dop','Base','FY26'):p}} | Base |
| Sarclisa; Jaypirca; Inrebic; Vonjo | Darzalex; Imbruvica; Jakafi | 5%; {{R('z_sd_Jay','Base','FY26'):p}}; 2%; 2% | Bear |

The list says 50%, 25% and 25%. I move three points for each fact. Two take six points from bull to base: no proof that it is safer, and no trial against Reblozyl. One takes three from bear to base: most of the bear drugs may be sold only to narrow groups. At the list's own odds the value is {{R('z_t_lst','Base','FY26'):px2}}, still Start buying.

**What the board will do.** Of 15 drug companies that sat below their cash in June 2022 and then lost, four stopped with much of the cash left: {{R('z_bd_rec','Base','FY26'):p}}. A wider list gives 21%. I add 9 points because this board cut staff and paid out $375M in 2025, as I do for Prothena's. I take off 5 for the promise of quiet to 2028, the three classes and the ALS trial. That gives {{.31:p}}. The steps are my judgment. At 27% the value is {{R('z_t_qr27','Base','FY26'):px2}}, at 40% {{R('z_t_qr40','Base','FY26'):px2}}, at 55% {{R('z_t_qr55','Base','FY26'):px2}}: all Start buying. Closing costs $52M in 2027: leases, bills, orders, severance and 11 months of overhead. Holders get {{.90:p}} of what is left. If the board keeps going, I count 40 cents on the dollar: five companies that went on or merged averaged {{R('z_bd_on','Base','FY26'):p}}.

**A middle version.** My cases tie share, trials, prices, copies and dates together. The strict test draws all five apart and says Watch. If I tie only what the quality of the drug causes (share, trials and copies), the value is {{R('z_mi_w','Base','FY26'):px2}} and the start range {{R('z_mi_l','Base','FY26'):px2}} to {{R('z_mi_t','Base','FY26'):px2}}: Start buying.

**Rates.** I cut the drug's cash flows at {{K('wacc'):p}} a year, as for the other drug companies here, and cash and spending to 2028 at the 3.8% the cash earns. With 11% on everything the value is {{R('z_t_r11','Base','FY26'):px2}}. A hard test, with no cash back, 20 cents for a kept dollar, half my share and no sales payments, gives {{R('z_t_hard','Base','FY26'):px2}}.

**What moves the weighted value,** one change at a time.

| Change | Weighted | Change | Weighted |
|---|---|---|---|
| Board never returns the cash | {{R('z_t_qr0','Base','FY26'):px2}} | First-line trial fails | {{R('z_t_one0','Base','FY26'):px2}} |
| Holders get the list's 48% | {{R('z_t_rec','Base','FY26'):px2}} | Myelofibrosis trial fails | {{R('z_t_mf0','Base','FY26'):px2}} |
| All of the cash is lost | {{R('z_t_burn','Base','FY26'):px2}} | Half the share of the market | {{R('z_t_sh5','Base','FY26'):px2}} |
| Spending 20% higher to 2028 | {{R('z_t_spend','Base','FY26'):px2}} | Net prices 25% lower | {{R('z_t_px','Base','FY26'):px2}} |
| Only $200M of tax losses count | {{R('z_t_nol2','Base','FY26'):px2}} | Copies leave only 25% of sales | {{R('z_t_cp25','Base','FY26'):px2}} |
| Every launch a year late | {{R('z_t_late','Base','FY26'):px2}} | Royalty two points lower; higher | {{R('z_t_t-2','Base','FY26'):px2}}; {{R('z_t_t+2','Base','FY26'):px2}} |
| Published trial odds for RENEW | {{R('z_t_bio','Base','FY26'):px2}} | Hospital owed its share; nothing | {{R('z_t_mg1','Base','FY26'):px2}}; {{R('z_t_mg0','Base','FY26'):px2}} |
| Takeda leaves 30% of the time | {{R('z_t_tk7','Base','FY26'):px2}} | No sales payments ever | {{R('z_t_nosm','Base','FY26'):px2}} |
| Every muscle trial works | {{R('z_t_mx','Base','FY26'):px2}} | All three blood trials work | {{R('z_t_allw','Base','FY26'):px2}} |

**What flips the signal at today's price.** One change at a time, in all cases. "x mine" means times my figure. The size of the tax losses cannot flip it.

| | Now | To Buy more | To Watch | To Avoid | Range top if certain |
|---|---|---|---|---|---|
| Odds of the bull case | {{V('prob','Bull'):p}} | {{R('z_f_bull0','Base','FY26'):p1}} | {{R('z_f_bull1','Base','FY26'):p1}} | cannot | {{R('z_f_bulls','Base','FY26'):px2}} |
| RENEW odds, x mine | 1.00 | cannot | {{R('z_f_ren1','Base','FY26'):n2}} | {{R('z_f_ren2','Base','FY26'):n2}} | {{R('z_f_rens','Base','FY26'):px2}} |
| Market share, x mine | 1.00 | {{R('z_f_share0','Base','FY26'):n2}} | {{R('z_f_share1','Base','FY26'):n2}} | {{R('z_f_share2','Base','FY26'):n2}} | n/a |
| Board pays out | 31% | {{R('z_f_qr0','Base','FY26'):p}} | cannot | cannot | {{R('z_f_qrs','Base','FY26'):px2}} |
| Worth of a dollar kept | 40% | {{R('z_f_kk0','Base','FY26'):p}} | {{R('z_f_kk1','Base','FY26'):p}} | cannot | {{R('z_f_kks','Base','FY26'):px2}} |
| First muscle data good | 60% | {{R('z_f_m10','Base','FY26'):p}} | cannot | cannot | {{R('z_f_m1s','Base','FY26'):px2}} |
| One-year data good | 35% | {{R('z_f_m20','Base','FY26'):p}} | cannot | cannot | {{R('z_f_m2s','Base','FY26'):px2}} |
| Muscle drug buyer | 25% | {{R('z_f_sale0','Base','FY26'):p}} | cannot | cannot | {{R('z_f_sales','Base','FY26'):px2}} |
| Spending, x mine | 1.00 | {{R('z_f_spend0','Base','FY26'):n2}} | {{R('z_f_spend1','Base','FY26'):n2}} | {{R('z_f_spend2','Base','FY26'):n2}} | n/a |
| Lost to a pill, after odds | 5% | cannot | {{R('z_f_pil1','Base','FY26'):p}} | cannot | n/a |
| Takeda stays | 95% | cannot | {{R('z_f_tk1','Base','FY26'):p}} | {{R('z_f_tk2','Base','FY26'):p}} | {{R('z_f_tks','Base','FY26'):px2}} |
| Share price | {{price:px2}} | {{ZV('start',0):px2}} | {{ZV('start',2):px2}} | {{1.25*ZV('start',2):px2}} | n/a |

## Catalysts and entry

| When | What | What it could change |
|---|---|---|
| By 11 March 2027 | FDA decides on Reblozyl in myelofibrosis | A yes gives the rival the third market early. {{R('z_t_mf0','Base','FY26'):px2}} if elritercept's trial there fails |
| First half of 2027 | First Duchenne data | My start range: {{R('z_e_good_low','Base','FY26'):px2}} to {{R('z_e_good_top','Base','FY26'):px2}} if good. If bad, {{R('z_e_badR_low','Base','FY26'):px2}} to {{R('z_e_badR_top','Base','FY26'):px2}} when the cash comes back and {{R('z_e_badK_low','Base','FY26'):px2}} to {{R('z_e_badK_top','Base','FY26'):px2}} when it does not |
| 15 September 2028 | RENEW, main date | {{R('z_e_win_low','Base','FY26'):px2}} to {{R('z_e_win_top','Base','FY26'):px2}} if it works, {{R('z_e_lose_low','Base','FY26'):px2}} to {{R('z_e_lose_top','Base','FY26'):px2}} if not |
| October 2028 | The rival pill's next trial, main date | {{R('z_t_pl1','Base','FY26'):px2}} if sure to be approved, {{R('z_t_pl0','Base','FY26'):px2}} if it fails |
| Any time | Sale of the royalty, a finance chief, a new activist | Takeda must get notice and may join a royalty sale. It cannot block one |

Ranges are in money of the day. From 2 to 24 December the shares fell 20%, and a biotech fund fell 4%. On 10 December, the day of the Halia deal, it was 6% and 3%. Keros filed nothing with the SEC that month. I do not know the cause. About $3M trades a day: use small orders.

## Main risks

**If this goes wrong, this is how.** The first Duchenne scans in 2027 looked good. Keros sold shares and spent for two more years. In August 2028 the boys walked no better. RENEW then missed, because the harder patients did not answer. Takeda gave the drug back. {{R('z_c28r','Base','FY26'):m}} was left, and the board bought a new drug. The shares were at $2.

- **Safety across the family.** Keros stopped its lung drug after fluid gathered around patients' hearts. Merck's Winrevair now carries that warning. None is reported for elritercept, but it has no controlled data yet. I give {{.05:p}} to one harm that ends both drugs.
- **A bad deal, and a thin top.** With $350M of securities ready to sell and a price below cash, any new purchase would hurt. The founder is 70. There is no finance chief and no president.

**If you own it, sell** if RENEW fails, if Takeda hands the drug back, if the board buys a new drug or sells more than $60M of shares below $10, or if cash is under $140M at the end of 2027 with nothing paid out. My path has $151M then, without new shares. Bad muscle data alone are no reason to sell.

## What I could not verify

- The royalty bands, sales levels and payment triggers. They are blacked out. A Boston hospital may be owed a share. The 2020 prospectus ties its license to another drug, so I give it {{.02:p}}.
- Seen only in search summaries, trade press or data sites: third-quarter sales of Calquence, Sarclisa and Jaypirca, J&J's US part of Imbruvica in 2025, Inrebic, the terms of the Rain and Theseus sales, and elritercept's 17.7%.
- My own estimates: Reblozyl patients by use, the split of Imbruvica's third quarter, LianBio's equity (it holds up the 90% payout; 80% would cost 11 cents), 2,500 US boys on a muscle drug, prices outside the US, and Europe a year later.
- The cost of a Duchenne trial, a buyer's odds and price, the tax losses and the board's choices are my judgment. The 10-K does not say why Australia taxes Keros. A second script matches to a cent, but I wrote both on the same inputs and tree.

**Sources.** Links: data/research.md, data/spot_check.md, Sources tab. Research, not personal advice.
