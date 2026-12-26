# Lyell (LYEL): the best early numbers in its class, at a price that needs the last trial to win

> **Verdict: AVOID at ${{price:raw}}. It is too dear.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. The price is {{price/ZV('start',2):n1}} times the top of my start range. It is a closer call than that sounds: a yes from the FDA in 2028 would lift the top of my range to {{R('z_e_yes_h','Base','FY26'):px2}}, just under today's price. Confidence: low. Prices as of {{date:d}}.

**What this is.** Lyell makes ronde-cel, a one-time cell treatment for a fast blood cancer. Doctors take a patient's own immune cells, change them so they hunt the cancer, and put them back. Two such drugs already sell well: Yescarta and Breyanzi. They look for one mark on the cancer. Ronde-cel looks for two.

**Why not buy now?** The early results are very good, and I think approval is likely. But approval alone does not pay. In my base case ronde-cel as a third choice for the sickest patients loses money every year. It needs the larger group of earlier patients. For that it must beat Yescarta and Breyanzi in a direct trial. I give that {{R('z_ph_w','Base','FY26'):p}}. Until then the company will sell many new shares.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| **Value per share today** | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Chance that the head-to-head trial wins | {{R('z_ph_be','Base','FY26'):p}} | {{R('z_ph','Base','FY26'):p}} | {{R('z_ph_bu','Base','FY26'):p}} | {{R('z_ph_w','Base','FY26'):p}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

{{HALF}} The {{V('irr5','W'):p}} in the table is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}. **The bull case holds {{V('prob','Bull')*V('val','Bull')/V('val','W'):p}} of the value.** Counting every possible end, {{R('z_d_up','Base','FY26'):p}} of them are worth more than today's price, and {{R('z_d_nil','Base','FY26'):p}} are worth less than $1.

**How to read the word.** A stock can also earn "Watch" if one dated event within three years could lift my range to the price. The best candidate is the FDA answer, due in mid to late 2028. A first yes has a {{R('z_e_yes_c','Base','FY26'):p}} chance. My start range would then be {{R('z_e_yes_l','Base','FY26'):px2}} to {{R('z_e_yes_h','Base','FY26'):px2}}. That misses today's price by {{(price/R('z_e_yes_h','Base','FY26')-1):p}}. **The miss is thin.** Four points more on the head-to-head odds, or 4% more patients, would close it. Four points less, or 4% fewer, would widen it as easily. A win in the head-to-head trial would do far more, but I expect that result at the end of 2030, and between the end of 2029 and the end of 2031 across my cases. That is too far away to count.

{{BUYZONE}}

**What changed after the review.** A second reader attacked my first version. It gave $7.98 and the word Watch, resting on the head-to-head trial. I now use faster growth of the class, but a smaller share after a win, higher selling costs and a lower price for new shares. The value is {{V('val','W'):px2}}. My very first run, before that version, gave $3.95 because of faults of logic. On price the stock was too dear every time.

## The case in five points

1. **The data are strong.** In people whose cancer came back at least twice, 79% of 75 had no cancer left on the scan. Yescarta's label shows 51% and Breyanzi's 54%. The older trials had sicker patients, so the true gap is smaller.
2. **It fades a little as more people are counted.** From November to December the share of those people still clear at 12 months slipped from 75% to 71%. Severe nerve side effects rose from 9% to 13%. The stock fell 15.7% that day. The typical follow-up is 12 months for growth of the cancer, but only eight for the people who were clear.
3. **The FDA is a fair bet, not a sure one.** I give a first yes {{K('pok'):p}} after good data.
4. **The money is in earlier patients, and there ronde-cel is level so far.** At 12 months, 63% are alive with no growth of the cancer. Breyanzi had 63% in its own trial.
5. **You will own less of it.** There are {{R('z_n0','Base','FY26'):n1}}M shares today. I expect about {{R('z_NA0','Base','FY26'):n}}M after an approval at the end of 2028.

## Where I differ from the market

**Brokers are far above me.** Their average target is $38.33, from $12 to $49. That is near the top of my range on the day after a head-to-head win. It prices the win as if it were already in hand. Bank of America is nearer to me, with a target of $12 and a rating of sell.

**The market pays about $240M for the drugs.** Its value is about $475M, and cash after loans is about $235M at the end of 2026. That looks cheap next to past deals. Gilead paid $11.9B for Kite and $7.8B for Arcellx. Celgene paid $9B for Juno, the firm behind Breyanzi, before its main result. But those buyers had no cell drug for the same cancer. The natural buyers of ronde-cel, Gilead and Bristol Myers, each sell a rival already. My weighted value, {{V('val','W')*R('z_n0','Base','FY26'):m}}, is only a little more than the cash. The cash itself will be spent.

**Where the market may be right.** The best number in the class may be a real sign, not luck. If ronde-cel wins the head-to-head trial as often as cancer trials win on average, 53%, my value is {{R('z_tw_ph53','Base','FY26'):px2}}. That still does not reach the price. More odds alone do not close the gap. It also takes more patients or a larger share.

## If the future arrives

**I count no big idea.** The large dream is LYL273, cells against colon cancer. In a US trial 6 of 12 patients responded, and one died from the treatment. Suppose it sells {{FR('rev'):m}} a year by 2036. The share price would be {{FR('px'):px}}, worth {{FR('pv'):px}} today. I found no source for the odds, so I use zero, and the word is the same without it. I already count {{K('l273'):m}} for LYL273 in base and {{K('l273','Bull'):m}} in bull.

**Is this a frontier company?** I would say no. Ronde-cel is a better version of a product that exists. The newer way is cells made inside the body, with one infusion and no factory. Legend showed 9 of 9 people clear at one dose in December. Lyell has shown nothing like it.

## The business

Lyell has about 160 people, a finished plant in Bothell, Washington, and nothing on sale. Its own early drugs failed. It bought ronde-cel in 2024 for $30M in cash and 1.9M shares.

- **PiNACLE** is the main trial. About 100 people get the drug, with no comparison group. Full data come in mid-2027.
- **PiNACLE-H2H** is the head-to-head trial. It has 400 people, one to one against Yescarta or Breyanzi. The registry says December 2029.

### Will the FDA say yes?

| Fact | Points which way |
|---|---|
| Of 20 new cell and gene drugs tested without a comparison group, the FDA said yes to 14 the first time, refused 3 over the plant and 3 over the data (2023 to December 2026) | My starting point: 70% |
| On 22 December 2026 it approved Gilead's Zenddmya on one trial of 117 people, with two similar drugs on sale | Up |
| The head-to-head trial is already running, which the FDA wants to see | Up |
| In December 2025 FDA leaders wrote that randomized trials "should generally form the basis of initial approval" for new drugs of this kind, unless the group is rare or heavily treated | Down |
| In January 2026 it refused tab-cel, another cell drug. It said a trial of 44 people was not adequate | Down, but far smaller |

I use {{K('pok'):p}} for yes, {{K('ppl'):p}} for a refusal over the plant that costs a year, and {{K('prt'):p}} for "bring the randomized trial first". Together with a {{K('pd'):p}} chance of good main data, {{R('z_papp_w','Base','FY26'):p}} get a first approval by the end of 2029. It would most likely be the conditional kind. The FDA can take that back if the later trial fails.

**If the randomized trial must come first,** sales wait until 2031 to 2033, and the company needs about {{300:m}} more. By the record of refused companies it would be worth about $156M that day. It cannot sell shares for twice its own worth. So I count what holders of such companies got: {{R('z_e_trial_m','Base','FY26'):px2}} a share on the day.

### Will it beat Yescarta and Breyanzi?

Of 791 randomized cancer trials, 53% met their goal. Most of those faced weaker care. Here the rival arm is itself a strong cell drug. I found no win rate for trials against a strong active drug, so this is judgment: {{R('z_ph_be','Base','FY26'):p}}, {{R('z_ph','Base','FY26'):p}} and {{R('z_ph_bu','Base','FY26'):p}}.

| Alive with no growth at 12 months | Ronde-cel | Breyanzi | Yescarta |
|---|---|---|---|
| After two or more treatments | 64% | 44% | 44% |
| After one treatment | 63% (86% hard to treat) | 63% (73% hard to treat) | not compared |

These are different trials, so they only hint. Ronde-cel's clock starts at treatment. Breyanzi's 63% starts earlier, when people were assigned to a group, and some got worse while waiting. That flatters ronde-cel. Its harder patients work the other way.

The odds cut both ways in the record. Brukinsa beat the leading drug in its class. Gazyva and Kyprolis each lost such a trial against an older drug.

### How much could it sell?

This is what moves my value most, so I went back to the sales reports.

| US, by quarter | 4Q24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|
| Yescarta, $M | 161 | 160 | 162 | 123 | 151 | 120 | 132 | 114 |
| Breyanzi, $M | 209 | 204 | 255 | 251 | 284 | 291 | 354 | 359 |
| Doses, both (my sum) | 768 | 717 | 803 | 718 | 836 | 758 | 878 | 853 |

Sales of the last four quarters rose 18%. Two fifths of that was price. **Doses rose 11%**, after about 16% in 2025. Part of it comes from new uses of Breyanzi in other blood cancers. No company says how sales split between earlier and later patients. Lyell says it is about half and half.

I start from {{K('dose'):n}} doses a year for this lymphoma. Later patients shrink a little, because cells are given earlier. So the growth is in earlier patients. In the bull the whole class keeps growing 10% a year to 2031. The base has two thirds of that pace. The bear has a fifth, because antibodies from the shelf may take patients. Epkinly's world sales grew 48% in the first half of 2026. In the US it is cleared only for later patients today. After 2031 the class stops growing, and cells made in the body start to take patients.

| | Bear | Base | Bull |
|---|---|---|---|
| Earlier patients, doses a year to 2031 | {{K('g2','Bear'):pp}} | {{K('g2'):pp}} | {{K('g2','Bull'):pp}} |
| Later patients, doses a year | {{K('g3','Bear'):pp}} | {{K('g3'):pp}} | 0% |

| Ronde-cel, if approved on time | Bear | Base | Bull |
|---|---|---|---|
| Best share after two treatments, before the result | {{K('s3','Bear'):p}} | {{K('s3'):p}} | {{K('s3','Bull'):p}} |
| Share of all patients after a win | {{K('sw','Bear'):p}} | {{K('sw'):p}} | {{K('sw','Bull'):p}} |
| US sales in 2030 | {{R('z_us2030_be','Base','FY26'):m}} | {{R('z_us2030','Base','FY26'):m}} | {{R('z_us2030_bu','Base','FY26'):m}} |
| US sales in 2034 after a win | {{R('z_us2034_be','Base','FY26'):m}} | {{R('z_us2034','Base','FY26'):m}} | {{R('z_us2034_bu','Base','FY26'):m}} |
| US sales in 2032 after a loss | {{R('z_lus32_be','Base','FY26'):m}} | {{R('z_lus32','Base','FY26'):m}} | {{R('z_lus32_bu','Base','FY26'):m}} |
| Cells made in the body take patients from | {{K('yi','Bear'):raw}} | {{K('yi'):raw}} | {{K('yi','Bull'):raw}} |

![Sales depend on the head-to-head trial](charts/sales.png){4.6}

**Later patients alone do not pay.** At a 30% share the base loses money every year. After a lost trial it would break even near a 39% share, about 360 doses a year. Before the result it would need about 47%, because research costs more.

**No odds are counted twice.** The table shows sales after a yes. The odds are applied once, to the outcomes.

### Price and cost of a dose

From January 2027 Medicare pays $578,675 for Yescarta and $590,570 for Breyanzi. That is the average price plus 6%. I use ${{K('px')*1000:n}} after discounts. The company wants to make a dose for $100,000. I do not use that. My plant costs {{K('fix'):m}} a year, and each dose adds ${{K('vc')*1000:n}}. In base that is ${{R('z_cd30','Base','FY26'):n}},000 a dose in 2030, when the plant is almost empty, and ${{R('z_cd34','Base','FY26'):n}},000 in 2034. After royalties of {{K('roy'):p}} the gross margin in 2034 is {{R('z_gm34','Base','FY26'):p}}. Legend made 58% on Carvykti in the third quarter, and Autolus 57% on its drug. The company's cost goal would give {{R('z_tw_vc100','Base','FY26'):px2}}.

### Growth

**It has no product on sale, so growth cannot be measured.** Only the bull would be a growth company. It passes $1B of US sales in 2032. In that case and in the base, sales peak around 2034 to 2035.

## New shares: what they cost you

The company says its cash lasts "into 2028". That is before a likely FDA answer in mid to late 2028. So more shares are coming.

| Step | Money | Price | Shares after |
|---|---|---|---|
| Today, with awards and shares that may still go to a partner | about $255M at the end of 2026 | | {{R('z_n0','Base','FY26'):n1}}M |
| After good data, mid-2027 | {{150:m}} | {{R('z_p1','Base','FY26'):px2}} after fees | {{R('z_N1','Base','FY26'):n1}}M at the end of 2028 |
| After approval | {{200:m}} | {{200/R('z_n20','Base','FY26'):px2}} on average | {{R('z_NA0','Base','FY26'):n1}}M |

- **The price of new shares.** After good data I sell at 1.07 times today's price. Good data already have 92% odds here, so good news adds little if today's price is fair. In the record 25 similar sales came at 1.18 times. At a quarter under today's price my value is {{R('z_tw_r0','Base','FY26'):px2}}.
- **November was not kind.** The company sold 7.4M shares at $10.77, the day before the new data came out. The stock then closed at $15.43. Old holders gave up 23% of the company.
- **Loans.** It borrowed $20M and can draw more after good news. The lender comes before you. The loan also asks for a minimum of cash after certain events. The company does not give the size.
- **Options** cost $35.97 on average, so most do not count. I found no warrants.
- **Old tax losses** of $869M help little. After so many share sales a yearly limit likely applies. The filing gives none. I use {{K('nola'):m}} a year. All of them would add 33 cents.

![My range after each result](charts/events.png){4.4}

## What if it fails, or a buyer comes?

- **Weak main data:** about {{R('z_v_weak_w','Base','FY26'):px2}} a share. In 12 drug companies that fell below their cash, holders got 48% of it on average.
- **Head-to-head trial lost:** {{R('z_e_lose_l','Base','FY26'):px2}} to {{R('z_e_lose_h','Base','FY26'):px2}}. In base the drug is then worth about as much as the loans, and no more.
- **Approved, but few doctors use it (bear):** {{R('z_v_ota_be','Base','FY26'):px2}}. This is less than after weak data. The company does not know which case is true, so it spends its cash on a launch that fails. Averaged over the cases, approval is worth far more: {{R('z_e_yes_m','Base','FY26'):px2}} on the day against {{R('z_e_weak_m','Base','FY26'):px2}}.
- **A buyer:** I give {{K('pb'):p}} within two years of approval, at what the drug is worth in each case. Two of 10 late-stage cell companies were bought at a high price around their win. Juno was bought even earlier. Without any buyer my value is {{R('z_tw_buy0','Base','FY26'):px2}}. At 40% it is {{R('z_tw_buy40','Base','FY26'):px2}}.

## Valuation and what moves it

I value six outcomes in each case: weak data, approval on time or a year late, each with or without a buyer, and "trial first". Each has its own yearly table to 2042. The discount rate is {{K('wacc'):p}}. A second calculation in plain Python gives the same values.

| Change | Weighted value | Top of my start range |
|---|---|---|
| As modelled | {{R('z_tw_base','Base','FY26'):px2}} | {{R('z_tt_base','Base','FY26'):px2}} |
| Class growth as in my first version, or faster (18% and 22% for earlier patients) | {{R('z_tw_g-','Base','FY26'):px2}} or {{R('z_tw_g+','Base','FY26'):px2}} | {{R('z_tt_g-','Base','FY26'):px2}} or {{R('z_tt_g+','Base','FY26'):px2}} |
| Patients a quarter more, or fewer | {{R('z_tw_d+','Base','FY26'):px2}} or {{R('z_tw_d-','Base','FY26'):px2}} | {{R('z_tt_d+','Base','FY26'):px2}} or {{R('z_tt_d-','Base','FY26'):px2}} |
| Share after a win a quarter higher, or lower | {{R('z_tw_sw+','Base','FY26'):px2}} or {{R('z_tw_sw-','Base','FY26'):px2}} | {{R('z_tt_sw+','Base','FY26'):px2}} or {{R('z_tt_sw-','Base','FY26'):px2}} |
| Head-to-head odds 10 points higher, or lower | {{R('z_tw_ph+','Base','FY26'):px2}} or {{R('z_tw_ph-','Base','FY26'):px2}} | {{R('z_tt_ph+','Base','FY26'):px2}} or {{R('z_tt_ph-','Base','FY26'):px2}} |
| Sales to earlier patients start a year sooner | {{R('z_tw_lag1','Base','FY26'):px2}} | {{R('z_tt_lag1','Base','FY26'):px2}} |
| Selling costs like Autolus | {{R('z_tw_sga','Base','FY26'):px2}} | {{R('z_tt_sga','Base','FY26'):px2}} |
| No head-to-head win, ever | {{R('z_tw_ph0','Base','FY26'):px2}} | {{R('z_tt_ph0','Base','FY26'):px2}} |
| Net price 10% higher, or lower | {{R('z_tw_px+','Base','FY26'):px2}} or {{R('z_tw_px-','Base','FY26'):px2}} | {{R('z_tt_px+','Base','FY26'):px2}} or {{R('z_tt_px-','Base','FY26'):px2}} |
| Bull weight 35%, or 15% | {{R('z_tw_bull+','Base','FY26'):px2}} or {{R('z_tw_bull-','Base','FY26'):px2}} | {{R('z_tt_bull+','Base','FY26'):px2}} or {{R('z_tt_bull-','Base','FY26'):px2}} |
| In-body cells never come, or come twice as fast | {{R('z_tw_er0','Base','FY26'):px2}} or {{R('z_tw_er2','Base','FY26'):px2}} | {{R('z_tt_er0','Base','FY26'):px2}} or {{R('z_tt_er2','Base','FY26'):px2}} |
| The FDA always says yes the first time | {{R('z_tw_pok1','Base','FY26'):px2}} | {{R('z_tt_pok1','Base','FY26'):px2}} |
| Plant and dose costs a quarter higher | {{R('z_tw_cost+','Base','FY26'):px2}} | {{R('z_tt_cost+','Base','FY26'):px2}} |

**What flips the word.** One change at a time. The third column is the thin one: it shows what would make an FDA yes enough for Watch.

| | Mine | Watch through an FDA yes | Watch on price alone | Start buying from |
|---|---|---|---|---|
| Share price | ${{price:raw}} | {{R('z_e_yes_h','Base','FY26'):px2}} | {{ZV('start',2)*1.25:px2}} | {{ZV('start',2):px2}} |
| Weight of the bull case | {{V('prob','Bull'):p}} | {{R('z_fl_bull_event','Base','FY26'):p}} | {{R('z_fl_bull_watch','Base','FY26'):p}} | {{R('z_fl_bull_start','Base','FY26'):p}} |
| Head-to-head odds, points added | 0 | {{R('z_fl_ph_event','Base','FY26')*100:n}} | {{R('z_fl_ph_watch','Base','FY26')*100:n}} | {{R('z_fl_ph_start','Base','FY26')*100:n}} |
| Share of doses, against mine | 0% | {{R('z_fl_sw_event','Base','FY26')-1:pp}} | {{R('z_fl_sw_watch','Base','FY26')-1:pp}} | {{R('z_fl_sw_start','Base','FY26')-1:pp}} |
| Cell patients, against mine | 0% | {{R('z_fl_dose_event','Base','FY26')-1:pp}} | {{R('z_fl_dose_watch','Base','FY26')-1:pp}} | {{R('z_fl_dose_start','Base','FY26')-1:pp}} |
| Net price, against mine | 0% | {{R('z_fl_px_event','Base','FY26')-1:pp}} | {{R('z_fl_px_watch','Base','FY26')-1:pp}} | {{R('z_fl_px_start','Base','FY26')-1:pp}} |
| FDA says yes the first time | {{K('pok'):p}} | not even at 100% | not even at 100% | not even at 100% |

It goes the other way as easily. With my first growth rates an FDA yes gives a top of $11.31. With Autolus's selling costs it gives $12.76. In the stricter test above it gives $5.91.

**How I set the case weights.** My list has 12 later drugs in classes that others opened. Four did very well, two fairly, six poorly. That would make the bull 33%. I use {{V('prob','Bull'):p}}, because all four winners had a large owner or partner, and three had already won a randomized trial, which I count apart. With the raw list my value is {{R('z_tw_list','Base','FY26'):px2}} and the top {{R('z_tt_list','Base','FY26'):px2}}. On price that is still too dear. But an FDA yes would then lift the top to $16.99, and the word would be Watch.

## Catalysts and entry

| When | What | Chance | My start range on that day |
|---|---|---|---|
| Mid-2027 | Main data good | {{R('z_e_data_c','Base','FY26'):p}} | {{R('z_e_data_l','Base','FY26'):px2}} to {{R('z_e_data_h','Base','FY26'):px2}} |
| | Main data weak | {{R('z_e_weak_c','Base','FY26'):p}} | {{R('z_e_weak_l','Base','FY26'):px2}} to {{R('z_e_weak_h','Base','FY26'):px2}} |
| **Mid to late 2028** | **FDA says yes** | **{{R('z_e_yes_c','Base','FY26'):p}}** | **{{R('z_e_yes_l','Base','FY26'):px2}} to {{R('z_e_yes_h','Base','FY26'):px2}}** |
| | Refused over the plant | {{R('z_e_plant_c','Base','FY26'):p}} | {{R('z_e_plant_l','Base','FY26'):px2}} to {{R('z_e_plant_h','Base','FY26'):px2}} |
| | Randomized trial first | {{R('z_e_trial_c','Base','FY26'):p}} | {{R('z_e_trial_l','Base','FY26'):px2}} to {{R('z_e_trial_h','Base','FY26'):px2}} |
| End of 2029 to end of 2031 | Head-to-head won | {{R('z_e_win_c','Base','FY26'):p}} | {{R('z_e_win_l','Base','FY26'):px2}} to {{R('z_e_win_h','Base','FY26'):px2}} |
| | Head-to-head lost | {{R('z_e_lose_c','Base','FY26'):p}} | {{R('z_e_lose_l','Base','FY26'):px2}} to {{R('z_e_lose_h','Base','FY26'):px2}} |

The last two rows cover holders who are still there. In the rest a buyer came first, the data were weak, or the board had already sold out.

**How to act on it.** Waiting costs little. The stock closed at $7.51 on 13 October, inside my range. I would start there, at {{ZV('start',2):px2}} or less. If the price falls below {{R('z_e_yes_h','Base','FY26'):px2}} the word becomes Watch, because an FDA yes could then make it a buy. A good result in 2027 will likely come with a share sale. That may be a second chance.

## Main risks

**If this goes wrong, this is how.** The main data are good in 2027 and the stock jumps. The FDA says yes at the end of 2028. Hospitals already know Breyanzi, and few change. The plant runs almost empty. In my base case the launch loses about $200M in 2029 and $156M in 2030. At the end of 2030 the head-to-head trial ends level. By then there are more than 60M shares, and the lender is paid first.

- **Follow-up is short.** The full data may show more relapses.
- **One plant, one drug.** The plant has never passed an FDA approval.
- **The medical chief changed in August,** ten months before the main result.

**If you own it, sell** if the full data show fewer than 60% of complete responders clear at 12 months, if the FDA asks for the randomized trial before approval, or if the head-to-head trial is not full by the end of 2029. None of these happens in my base case.

## What I could not verify

- Any written word from the FDA on one trial, and the response rate the trial must reach.
- How many people have joined the head-to-head trial, and how large a gain it is built to show.
- How sales of the two rivals split by use and by earlier or later patients. No company gives it.
- Exact royalty rates, the final loan fee, the yearly limit on old tax losses, and whether 0.6M more shares are owed for ronde-cel. Those shares would take about 10 cents off.
- Call transcripts were read on a data site. The 53% win rate comes from a search summary of the study.

**Sources.** Links: data/research.md, data/spot_check.md, Sources tab. Research, not personal advice.
