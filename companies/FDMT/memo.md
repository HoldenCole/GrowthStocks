# 4D Molecular Therapeutics (FDMT): two trials in 2027 decide almost everything

> **Verdict: WATCH at {{price:px2}}, for one dated event only.** On price alone the shares are too dear. My weighted value is {{V('val','W'):px2}}. I would start buying at **{{ZV('start',0):px2}} to {{ZV('start',2):px2}}** and buy more at **{{ZV('more',0):px2}} to {{ZV('more',2):px2}}**. The price is {{price/ZV('start',2)-1:p}} above the start range. The event is 4FRONT-1, a final-stage trial due in the second quarter of 2027. I give it a {{R('z_p1_w','Base','FY26'):p}} chance of a win. After a win my start range would be {{R('z_aw1l','Base','FY26'):px2}} to {{R('z_aw1t','Base','FY26'):px2}}, which holds today's price. After a miss it would be {{R('z_al1l','Base','FY26'):px2}} to {{R('z_al1t','Base','FY26'):px2}}. **The word is thin: if the drug sold for 4% less than I assume, it would be Avoid.** Confidence: low. Prices as of {{date:d}}.

**My first run said Start buying, at $11.13. The first draft I handed in said Watch, at $7.18.** A sceptical review then found faults, and I ran the model once more. A corrected list of real launches took off $1.04. A lower price for the shares sold after a win took off $0.73. A better average trial gap and lower spending after a miss gave back $0.20. All steps are in data/spot_check.md and review.md.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear')*100:n1}}% | {{V('prob','Base')*100:n1}}% | {{V('prob','Bull')*100:n1}}% | |
| Net price an eye at launch | {{K('px0','Bear')*1000:px}} | {{K('px0')*1000:px}} | {{K('px0','Bull')*1000:px}} | |
| Chance 4FRONT-1 wins | {{R('z_p1_be','Base','FY26'):p}} | {{R('z_p1','Base','FY26'):p}} | {{R('z_p1_bu','Base','FY26'):p}} | {{R('z_p1_w','Base','FY26'):p}} |
| Chance of approval | {{R('z_p_be','Base','FY26'):p}} | {{R('z_p','Base','FY26'):p}} | {{R('z_p_bu','Base','FY26'):p}} | {{R('z_p_w','Base','FY26'):p}} |
| Value per share today | {{V('val','Bear'):px2}} | {{V('val','Base'):px2}} | {{V('val','Bull'):px2}} | {{V('val','W'):px2}} |
| If 4FRONT-1 wins | {{R('z_win_be','Base','FY26'):px2}} | {{R('z_win','Base','FY26'):px2}} | {{R('z_win_bu','Base','FY26'):px2}} | {{R('z_win_w','Base','FY26'):px2}} |
| If 4FRONT-1 misses | {{R('z_lose_be','Base','FY26'):px2}} | {{R('z_lose','Base','FY26'):px2}} | {{R('z_lose_bu','Base','FY26'):px2}} | {{R('z_lose_w','Base','FY26'):px2}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px2}} | {{V('p5','Base'):px2}} | {{V('p5','Bull'):px2}} | {{V('p5','W'):px2}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How to read it.** {{R('z_p1_w','Base','FY26'):p}} of the time you hold something worth {{R('z_win_w','Base','FY26'):px2}} today, and otherwise {{R('z_lose_w','Base','FY26'):px2}}. Together that is {{V('val','W'):px2}}. The average win counts the bull more, because a win is likelier there. The bull case alone supplies {{V('prob','Bull')*V('val','Bull')/V('val','W'):p}} of the value. This is a small chance of a large gain, not a cheap stock.

{{BUYZONE}}

**Which test is nearer the truth?** The strict test draws patients and price apart. My case odds come from a launch record that measures the two multiplied. If all sales inputs move as one draw at that record's own odds, and trials, buyers and the lung drug stay apart, the value is {{R('z_tsw','Base','FY26'):px2}} and the start range {{R('z_tsl','Base','FY26'):px2}} to {{R('z_tst','Base','FY26'):px2}}. For total sales I think that is nearer the truth. I found no source that ties a higher price to more use. In this field cheap drugs win. So the strict figure keeps the common rule. Even after a 4FRONT-1 win it gives only {{R('z_aSl','Base','FY26'):px2}} to {{R('z_aSt','Base','FY26'):px2}}. No version reaches today's price.

**What to do.** Buy nothing now. A fall to {{ZV('start',2):px2}} would allow a small first position. A win in 4FRONT-1 could lift the shares past my range before you can act.

## The case in five points

1. **The fair comparison so far is tiny and slightly negative.** In 51 people, the dose that goes forward read 1.8 letters behind Eylea. Only 10 were on Eylea. A lower dose read 1.8 ahead. The error is about five letters, so it proves nothing.
2. **The test is harder than freedom from injections.** Both trials must show that sight is no worse than on Eylea, within 4.5 letters. EyePoint failed that test twice in 2026, by 3.8 and 3.7 letters. Yet 54% of its patients in the first trial needed no extra shot.
3. **The effect fades.** In the broad early group 77% needed no extra injection at 24 weeks, 57% at one year and 46% at two. In recent patients, who look most like the final trials, it was 80% and then 66%.
4. **The price must stay well under $100,000.** At $60,000, one shot takes {{R('z_yb_va','Base','FY26'):n1}} years to pay for itself against Vabysmo. Cheap copies of Eylea stretch that further.
5. **The money lasts until both answers, but not to a launch.** I count {{R('z_nr1','Base','FY26'):m}} at the end of 2027 with no new shares. It runs out in the first half of 2028 if launch work starts.

![Value per share today after each pair of trial results](charts/futures.png){3.0}

## Where I differ from the market, and why the market may be right

**Analysts.** Fourteen have an average target of $28.77, from $18 to $37. That is about three times the price. They count success more fully than I do.

| | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Analysts: sales, $M | 15.1 | 18.7 | 48.3 | 188.7 | 395.4 |
| Mine: base, after the odds | {{R('rev','Base','FY26'):n1}} | {{R('rev','Base','FY27'):n1}} | {{R('rev','Base','FY28'):n1}} | {{R('rev','Base','FY29'):n1}} | {{R('rev','Base','FY30'):n1}} |
| Mine: base, if approved | {{R('rev','Base','FY26'):n1}} | {{R('sale_w','Base','FY27'):n1}} | {{R('sale_w','Base','FY28'):n1}} | {{R('sale_w','Base','FY29'):n1}} | {{R('sale_w','Base','FY30'):n1}} |

- **Sales.** Some analysts seem to have a launch in 2028. I see the second result in late 2027, a filing by mid-2028 and a year of review, so sales from spring 2029. Only four analysts look past 2028.
- **Losses.** For 2026 they expect a loss of $4.20 a share, and I have {{-R('ni','Base','FY26')/72.3:px2}}. For 2027 they have $4.33, and I have about {{-R('ni','Base','FY27')/80:px2}} on 80M shares. I expect trial costs to fall once 4FRONT ends, as the cash guidance also needs.

**What today's price needs.** A price for the drug, or a number of patients, {{R('z_n_px','Base','FY26')-1:p}} higher than mine. Or a share price of {{R('z_n_win1','Base','FY26'):px2}} on the day of a first win, where the middle of my range is {{R('z_aw1m','Base','FY26'):px2}}. Better trial odds alone cannot do it. With two certain wins and the case odds unmoved, my value is {{R('z_t_sure0','Base','FY26'):px2}}, and with approval certain too it is $7.54.

**Why the market may be right.** Kodiak, a rival, rose 178% on the day its September trial won and is now worth about $7.4B without its cash. If 4DMT were priced that way after a win, the shares are cheap today. Against that, Ocular fell 21% on the day of its win in February and is worth $0.8B. Outlook won approval in July for its Avastin and is worth $0.09B. After two wins I value the business at {{R('z_evw','Base','FY26'):m}} in base and {{R('z_evw_bu','Base','FY26'):m}} in bull. Short sellers hold 12.7M shares, so a win could send the shares far above my {{R('z_aw1t','Base','FY26'):px2}} for a time.

## If the future arrives: a big idea I leave out

4D-150 becomes the standard first treatment across eye disease and sells $5B a year. One of 11 retina drugs has done that: the Eylea family sold $5,968M in 2024. None of 16 gene therapies has passed $1.35B. With my chance of approval that gives odds of about 2%.

| How I count it | Worth if it comes | Weighted value | Start range up to | After a 4FRONT-1 win, up to | Word |
|---|---|---|---|---|---|
| **Left out** | | {{R('z_id0v','Base','FY26'):px2}} | {{R('z_id0t','Base','FY26'):px2}} | {{R('z_id0e','Base','FY26'):px2}} | **Watch (event)** |
| 2% out of the bull, first terms | {{R('z_id1d','Base','FY26'):px2}} | {{R('z_id1v','Base','FY26'):px2}} | {{R('z_id1t','Base','FY26'):px2}} | {{R('z_id1e','Base','FY26'):px2}} | Watch (event) |
| 2% out of the bull, bull terms | {{R('z_id2d','Base','FY26'):px2}} | {{R('z_id2v','Base','FY26'):px2}} | {{R('z_id2t','Base','FY26'):px2}} | {{R('z_id2e','Base','FY26'):px2}} | Watch (event) |
| 3% out of all cases, bull terms | {{R('z_id3d','Base','FY26'):px2}} | {{R('z_id3v','Base','FY26'):px2}} | {{R('z_id3t','Base','FY26'):px2}} | {{R('z_id3e','Base','FY26'):px2}} | Watch (price) |

First terms: 45% margin, 125M shares. Bull terms: 63% and 131M. My old reason, that it was no bigger than the bull, is gone: on fair terms it is bigger. The reason now is that the one drug behind it already counts in the bull's odds. In my first draft, taking it from all cases would have given Start buying. Today no version does.

## The business

4DMT has nothing on sale. 4D-150 is one injection into the eye. A harmless virus shell carries a gene, and the eye then makes aflibercept, the drug in Eylea. A second part of the gene blocks VEGF-C, a related signal. That could help sight, but no controlled trial has shown it. It treats **wet AMD**, leaky vessels that destroy central sight. Today patients need a shot every one to four months, for life.

### Will the trials win?

Two trials, both full, compare 4D-150 with Eylea given every eight weeks. 4FRONT-1 has 523 people and reports in the second quarter of 2027. 4FRONT-2 has 531 and reports in the second half. Sight must be no worse than on Eylea by more than 4.5 letters in the US, and 4.0 in Europe and Japan. With this many people, the measured gap must be better than about 2.4 letters behind.

**How I set the odds.** One chain, each step counted once.

1. **What similar drugs did.** Nine programmes ran this kind of trial. They averaged {{R('z_l9','Base','FY26'):n1}} letters, with a spread of {{R('z_l9s','Base','FY26'):n1}}. Five passed. EyePoint failed twice, Kodiak failed once and then passed, and Outlook missed its second trial. Abicipar passed and was then refused for inflammation.
2. **What the public record says.** 51.2% of eye drugs go from final trial to filing, and 46.7% to approval. A true gap centred on -2.1 letters gives those figures back in my chain ({{R('z_ty','Base','FY26'):p}}).
3. **My centre.** Between the two: {{R('z_muw','Base','FY26'):n1}} on average, and {{R('z_mu_be','Base','FY26'):n1}}, {{R('z_mu','Base','FY26'):n1}} and {{R('z_mu_bu','Base','FY26'):n1}} in the three cases.
4. **4DMT's own data** move this by less than 0.1 letter. Ten people on Eylea are too few.
5. **The FDA.** It approves 91.1% of eye filings. I take off a little more for the chance of a rare harm.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Both trials win | {{R('z_ww_be','Base','FY26'):p}} | {{R('z_ww','Base','FY26'):p}} | {{R('z_ww_bu','Base','FY26'):p}} | {{R('z_ww_w','Base','FY26'):p}} |
| One wins and one misses | {{R('z_mix_be','Base','FY26'):p}} | {{R('z_mix','Base','FY26'):p}} | {{R('z_mix_bu','Base','FY26'):p}} | {{R('z_mix_w','Base','FY26'):p}} |
| Both miss | {{R('z_ll_be','Base','FY26'):p}} | {{R('z_ll','Base','FY26'):p}} | {{R('z_ll_bu','Base','FY26'):p}} | {{R('z_ll_w','Base','FY26'):p}} |
| Approval after two wins | {{R('z_p3_be','Base','FY26'):p}} | {{R('z_p3','Base','FY26'):p}} | {{R('z_p3_bu','Base','FY26'):p}} | {{R('z_p3_w','Base','FY26'):p}} |
| Approval after one win, one miss | {{R('z_q1_be','Base','FY26'):p}} | {{R('z_q1','Base','FY26'):p}} | {{R('z_q1_bu','Base','FY26'):p}} | {{R('z_q1_w','Base','FY26'):p}} |
| Approval | {{R('z_p_be','Base','FY26'):p}} | {{R('z_p','Base','FY26'):p}} | {{R('z_p_bu','Base','FY26'):p}} | {{R('z_p_w','Base','FY26'):p}} |

**One win and one miss** is worth {{R('z_mixv_w','Base','FY26'):px2}} a share today, against {{R('z_wwv_w','Base','FY26'):px2}} for two wins and {{R('z_llv_w','Base','FY26'):px2}} for two misses. It can still lead to approval: Syfovre passed in 2023 that way, and Lytenava in 2026. But the FDA refused Lytenava three times first. If the FDA always wants two wins, my value is {{R('z_t_two','Base','FY26'):px2}}. If one is always enough, {{R('z_t_one','Base','FY26'):px2}}. After a first win, the second trial wins {{R('z_p2w_w','Base','FY26'):p}} of the time. After a first miss, {{R('z_p2l_w','Base','FY26'):p}}.

### The rivals' results come first

| | Regenxbio wins | Regenxbio misses | Lilly wins | Lilly misses |
|---|---|---|---|---|
| Chance | {{R('z_rv_rgx_w_chance','Base','FY26'):p}} | {{R('z_rv_rgx_l_chance','Base','FY26'):p}} | {{R('z_rv_art_w_chance','Base','FY26'):p}} | {{R('z_rv_art_l_chance','Base','FY26'):p}} |
| 4FRONT-1 then wins | {{R('z_rv_rgx_w_p1','Base','FY26'):p}} | {{R('z_rv_rgx_l_p1','Base','FY26'):p}} | {{R('z_rv_art_w_p1','Base','FY26'):p}} | {{R('z_rv_art_l_p1','Base','FY26'):p}} |
| 4D-150 approved | {{R('z_rv_rgx_w_P','Base','FY26'):p}} | {{R('z_rv_rgx_l_P','Base','FY26'):p}} | {{R('z_rv_art_w_P','Base','FY26'):p}} | {{R('z_rv_art_l_P','Base','FY26'):p}} |
| My value | {{R('z_rv_rgx_w_val','Base','FY26'):px2}} | {{R('z_rv_rgx_l_val','Base','FY26'):px2}} | {{R('z_rv_art_w_val','Base','FY26'):px2}} | {{R('z_rv_art_l_val','Base','FY26'):px2}} |

**Regenxbio and AbbVie** test the same idea in two trials, given by surgery. I found no result by 25 December. **Lilly** bought Adverum's drug, which is given in the clinic and makes the same medicine as 4D-150. Its trial of 311 people had a planned finish date of 22 December 2026. A rival's win would take patients from 4DMT, but it would also show that eyes can make enough medicine. I judge the second effect larger.

### Is it safe?

**Known.** Of 71 people on the final dose, 2 had mild inflammation, both within 28 weeks. Some have been followed for over four years. Management says over 400 people have been treated and nothing has changed its view, but the final trials are still blinded.

**Not known.** What happens once in 1,000 eyes. What happens after year four. Whether a gene that cannot be switched off does harm later. The two-year sight figures. In 2021 Adverum's similar drug left 3 of 12 diabetic eyes with dangerously low pressure. If my extra safety risk were four times as large, my value would be {{R('z_t_safd','Base','FY26'):px2}}.

### Who pays, and who loses income

About 90% of these patients are on Medicare, whose Part B pays the clinic for the drug.

| One year of a treated eye | Medicare pays a dose | Saved a year | Years to earn back $60,000 |
|---|---|---|---|
| Vabysmo | $1,879 | {{R('z_sv_va','Base','FY26'):px}} | {{R('z_yb_va','Base','FY26'):n1}} |
| Pavblu, a copy of Eylea | $1,497 | {{R('z_sv_pv','Base','FY26'):px}} | {{R('z_yb_pv','Base','FY26'):n1}} |
| Lytenava, an approved Avastin | $485, list | {{R('z_sv_ly','Base','FY26'):px}} | {{R('z_yb_ly','Base','FY26'):n1}} |
| Lucentis, after copies | $78, from $132 | {{R('z_sv_lu','Base','FY26'):px}} | Never |

This counts {{R('z_shots','Base','FY26'):n1}} shots a year and 80% of them saved. The truth is less kind. In a US registry study of 226,767 patients, eyes got 7.2 shots in the first year and 4.2 to 4.6 from the third. In its sight group, 38.8% of eyes stopped altogether. An 80-year-old lives another 8 to 9.5 years on average. So I use {{K('px0','Bear')*1000:px}}, {{K('px0')*1000:px}} and {{K('px0','Bull')*1000:px}}, not the "south of $100,000" that management names. At $45,000, $70,000 and $90,000 my value is {{R('z_t_px457','Base','FY26'):px2}}. At $99,000 in every case it is {{R('z_t_px99','Base','FY26'):px2}}.

**The doctor.** Medicare pays the average price plus a markup, about 4.3% after budget cuts. Vabysmo then earns a clinic {{R('z_dr1','Base','FY26'):px}} a year per treated eye. 4D-150 at $60,000 earns {{R('z_dr2','Base','FY26'):px}} once. That is {{R('z_dry','Base','FY26'):n1}} years of income, and the clinic must buy the drug first.

### How many patients

| US wet AMD at peak | Bear | Base | Bull |
|---|---|---|---|
| New patients a year | {{K('new','Bear'):n}} | {{K('new'):n}} | {{K('new','Bull'):n}} |
| Open to a branded one-time drug | {{K('open','Bear'):p}} | {{K('open'):p}} | {{K('open','Bull'):p}} |
| Of those, a gene therapy | {{K('cls','Bear'):p}} | {{K('cls'):p}} | {{K('cls','Bull'):p}} |
| Of those, 4D-150 | {{K('shr','Bear'):p}} | {{K('shr'):p}} | {{K('shr','Bull'):p}} |
| Eyes a year, with switchers | {{R('z_peak_be','Base','FY26'):n}} | {{R('z_peak','Base','FY26'):n}} | {{R('z_peak_bu','Base','FY26'):n}} |
| Sales at launch price | {{R('z_pkus_be','Base','FY26'):m}} | {{R('z_pkus','Base','FY26'):m}} | {{R('z_pkus_bu','Base','FY26'):m}} |

- **The count is management's.** It says 160,000, and I found no independent count. As a stress test, 70,000 gives {{R('z_t_n70','Base','FY26'):px2}}.
- **Management's own research is close to mine.** It says about 20% of new patients "may be considered" for a therapy like 4D-150. My cases give all gene therapies 6.6%, 13.6% and 24.5% of new patients. My bull is above that 20%. Doctors also named 30% to 40% of their patients in another question. At 20% in the bull my value is {{R('z_t_b20','Base','FY26'):px2}}.
- **Cheap drugs hold the floor.** Avastin had 29.8% of US eye injections in 2025. Vabysmo reached 18.9% by its fourth year, Eylea HD 12.7% by its second.

### The rest, each counted once

| | How it enters | Effect on my value |
|---|---|---|
| Diabetic eye swelling | 4SIGHT, 514 people, data from January 2029. {{K('q_d'):p}} chance once wet AMD is approved. Seven of nine early patients needed more shots | {{R('z_t_d1','Base','FY26'):px2}} if it wins, {{R('z_t_d0','Base','FY26'):px2}} if it fails |
| Otsuka, Asia-Pacific | $85M already paid. I add {{sum([5,10,20,15,10,5,5,5,5]):m}} of a possible $335.5M in milestones, a low-teens royalty, and $28.5M of shared trial costs | {{R('z_t_ot1','Base','FY26'):px2}} with all milestones, {{R('z_t_ot0','Base','FY26'):px2}} with nothing more from Otsuka or Europe |
| Lung drug, 4D-710 | {{K('lu'):m}} in base. Only three people have lung data, and the update promised for 2026 has not come | {{R('z_t_lu0','Base','FY26'):px2}} without it |

## Would a buyer come?

- **What eye deals paid up front.** Iveric $5.9B, Apellis $5.6B, Spark $4.3B, Ollin $2.2B, EyeBio $1.3B, Nightstar and Gyroscope $0.8B each, Alkeus $450M, Perfuse $300M. Adverum fetched about $75M. The middle is {{R('z_dmid','Base','FY26'):m}}.
- **Most winners stay alone.** Of about eleven eye companies with a late win, I count two bought within two years.
- **What I use.** After two wins, a strong buyer comes {{K('q_to','Bear'):p}}, {{K('q_to'):p}} or {{K('q_to','Bull'):p}} of the time. It pays what the drug is worth to it in that case: {{R('z_bp_be','Base','FY26'):m}}, {{R('z_bp','Base','FY26'):m}} or {{R('z_bp_bu','Base','FY26'):m}}, on top of the cash. If none ever comes my value is {{R('z_t_nob','Base','FY26'):px2}}. If one always does, {{R('z_t_buy','Base','FY26'):px2}}.

## Growth, margins and cash

**The growth test.** Sales are close to zero, so a growth rate from today means nothing. I judge the size of sales if the drug is approved, and the pace from 2031 to 2036. Base grows {{R('z_gr','Base','FY26'):p}} a year over that time, above the 15% floor for this list. Past revenue came from partners and shows no trend.

| All income if approved | 2029 | 2030 | 2031 | 2033 | 2036 | 2043, after copies |
|---|---|---|---|---|---|---|
| Bear | {{R('z_sl2029_be','Base','FY26'):m}} | {{R('z_sl2030_be','Base','FY26'):m}} | {{R('z_sl2031_be','Base','FY26'):m}} | {{R('z_sl2033_be','Base','FY26'):m}} | {{R('z_sl2036_be','Base','FY26'):m}} | {{R('z_sl2043_be','Base','FY26'):m}} |
| Base | {{R('z_sl2029','Base','FY26'):m}} | {{R('z_sl2030','Base','FY26'):m}} | {{R('z_sl2031','Base','FY26'):m}} | {{R('z_sl2033','Base','FY26'):m}} | {{R('z_sl2036','Base','FY26'):m}} | {{R('z_sl2043','Base','FY26'):m}} |
| Bull | {{R('z_sl2029_bu','Base','FY26'):m}} | {{R('z_sl2030_bu','Base','FY26'):m}} | {{R('z_sl2031_bu','Base','FY26'):m}} | {{R('z_sl2033_bu','Base','FY26'):m}} | {{R('z_sl2036_bu','Base','FY26'):m}} | {{R('z_sl2043_bu','Base','FY26'):m}} |
| Base cash result | {{R('z_eb2029','Base','FY26'):m}} | {{R('z_eb2030','Base','FY26'):m}} | {{R('z_eb2031','Base','FY26'):m}} | {{R('z_eb2033','Base','FY26'):m}} | {{R('z_eb2036','Base','FY26'):m}} | |

Of the base's 2036 income, {{R('z_us36','Base','FY26'):m}} is US wet AMD, {{R('z_dm36','Base','FY26'):m}} is diabetic eyes after their odds, and {{R('z_pt36','Base','FY26'):m}} is partners. Syfovre sold $275M and $612M in its first two years and then slipped. My base starts more slowly, because clinics must learn a new payment code. Running costs are about {{R('z_cs36','Base','FY26'):p}} of sales in 2036, in base and in bull. Catalyst, a listed company with a few drugs, spends 35%.

**Cash.** The company has $375.0M and says it lasts "at least into the second half of 2028", with launch costs left out. I count them. With no new shares I get {{R('z_nr1','Base','FY26'):m}} at the end of 2027 and {{R('z_nr2','Base','FY26'):m}} a year later if both trials win. The Hercules loan has $20M drawn and $30M open until June 2027.

### New shares and staff shares

| If both win, no buyer | Bear | Base | Bull |
|---|---|---|---|
| Sold before the result | $30M | $30M | $30M |
| Sold just after a first win | None | {{R('z_r1','Base','FY26'):m}}: {{R('z_n1','Base','FY26'):n1}}M shares at {{R('z_pr1','Base','FY26'):px2}} | {{R('z_r1_bu','Base','FY26'):m}}: {{R('z_n1_bu','Base','FY26'):n1}}M shares at {{R('z_pr1_bu','Base','FY26'):px2}} |
| Sold in 2028 to 2036 | Sold or closed instead | {{R('z_r3','Base','FY26'):m}} | {{R('z_r3_bu','Base','FY26'):m}} |
| Shares at end 2031 | About 80M, then sold | {{R('z_n5','Base','FY26'):n}}M | {{R('z_n5_bu','Base','FY26'):n}}M |

On 18 December the company filed to sell up to $300M of new shares, and the stock fell 7.3% that day. It has called the 2027 results the "logical" time to raise. **The price after a win.** New holders will not pay my full bull value that week, because they cannot know the price or the number of patients yet. Nine eye drug companies won a final trial since 2020. On the fifth day their shares stood at 0.95 (lower quarter), 1.04 (middle) and 1.52 (upper quarter) times the price before. I use these in bear, base and bull, and never more than the case is worth. At twice today's price in every case my value is {{R('z_t_iss2','Base','FY26'):px2}}.

**After a first miss** I let the board stop $25M of spending in late 2027. EyePoint cut 53% of its staff.

I count {{R('z_n0','Base','FY26'):n1}}M shares: 56.4M common, 16.0M already paid for but not issued, and 2.0M staff awards. The 11.6M options at $13.36 do not count today. They count in every future where the price passes that.

## Valuation and scenarios

Each case has four futures, one for each pair of trial results. In each, the board takes the best route open to it: a strong buyer, going on alone, a cheap sale, or closing. A win is never worth less than a miss.

| | What happens |
|---|---|
| Bear ({{V('prob','Bear')*100:n1}}%) | The drug trails Eylea by about {{-K('mu','Bear'):n1}} letters. Few clinics want a drug they must buy for {{K('px0','Bear')*1000:px}}. Sales peak near {{R('z_sl2036_be','Base','FY26'):m}}, which cannot pay for the company. Even a win ends in a cheap sale or closure |
| Base ({{V('prob','Base')*100:n1}}%) | It trails by about {{-K('mu'):n1}} letters. On sale in spring 2029. {{R('z_ey36','Base','FY26'):n}} eyes treated in 2036. A buyer comes one time in four after two wins |
| Bull ({{V('prob','Bull')*100:n1}}%) | The gap is under one letter. One shot becomes the first choice for a third of open patients. Sales reach {{R('z_sl2036_bu','Base','FY26'):m}}, more than twice the best year of any gene therapy so far |

**Where the case odds come from.** I listed every new retina injection sold in the US since 2011 and every gene therapy with a public sales figure, 27 in all. Each goes to the case whose 2036 sales it is nearest, by its best year. Of 11 retina injections, {{R('z_lc_r_be','Base','FY26'):n}} were small, {{R('z_lc_r','Base','FY26'):n}} middle and {{R('z_lc_r_bu','Base','FY26'):n}} large. Of 16 gene therapies, {{R('z_lc_g_be','Base','FY26'):n}} were small, {{R('z_lc_g','Base','FY26'):n}} middle and none large. 4D-150 is both, so each group has half the say. That puts approved worlds at {{R('z_lc_n_be','Base','FY26'):p}}, {{R('z_lc_n','Base','FY26'):p}} and {{R('z_lc_n_bu','Base','FY26'):p}}. A win is likelier in the better cases, so I divide by each case's chance of approval.

**This list matters more than anything else.** Retina injections alone would give {{R('z_t_o1','Base','FY26'):px2}} and Start buying. Gene therapies alone would give {{R('z_t_o2','Base','FY26'):px2}}. Without copies of older drugs it is {{R('z_t_o4','Base','FY26'):px2}}. Casgevy, at $397M, sits just over the line of about $390M. My first list counted Lyfgenia and Zynteglo at $436M as one drug. That was the total of a company with three, so each now has its own line.

The discount rate is {{K('wacc'):p}}. For the market's price of the business in 2034 I use {{K('x_m','Bear'):n1}}, {{K('x_m'):n1}} and {{K('x_m','Bull'):n1}} times sales, averaged with the cash it earns after that. Six listed companies trade at 1.8 to 19.7 times, with a middle of 5.3.

**What moves the weighted value of {{V('val','W'):px2}}, and what flips the word.** One change to all cases at a time. The price is {{price:px2}}. The word is Watch if the price is within 25% of the start range, or if a 4FRONT-1 win would lift the range over it.

| Change | Weighted value | Top of start range | Top after a 4FRONT-1 win | Word |
|---|---|---|---|---|
| **Certain success** (both win, FDA approves) | {{R('z_t_sure','Base','FY26'):px2}} | {{R('z_t_sure_t','Base','FY26'):px2}} | | Buy more |
| Twice as many patients | {{R('z_t_cld','Base','FY26'):px2}} | {{R('z_t_cld_t','Base','FY26'):px2}} | {{R('z_t_cld_e','Base','FY26'):px2}} | Buy more |
| Odds from retina drugs alone | {{R('z_t_o1','Base','FY26'):px2}} | {{R('z_t_o1_t','Base','FY26'):px2}} | {{R('z_t_o1_e','Base','FY26'):px2}} | Start buying |
| 4FRONT-1 wins | {{R('z_t_w1','Base','FY26'):px2}} | {{R('z_t_w1_t','Base','FY26'):px2}} | | Start buying |
| Drug price 39% higher | $8.31 | $9.48 | $14.78 | Start buying |
| Price or patients 12% higher | {{R('z_t_pxu','Base','FY26'):px2}} | {{R('z_t_pxu_t','Base','FY26'):px2}} | {{R('z_t_pxu_e','Base','FY26'):px2}} | Watch (event) |
| **As modelled** | {{V('val','W'):px2}} | {{ZV('start',2):px2}} | {{R('z_aw1t','Base','FY26'):px2}} | **Watch (event)** |
| 2027 costs $30M more | {{R('z_t_b27','Base','FY26'):px2}} | {{R('z_t_b27_t','Base','FY26'):px2}} | {{R('z_t_b27_e','Base','FY26'):px2}} | Watch (event), by cents |
| Price or patients 6% lower | {{R('z_t_pxd','Base','FY26'):px2}} | {{R('z_t_pxd_t','Base','FY26'):px2}} | {{R('z_t_pxd_e','Base','FY26'):px2}} | Too dear |
| New shares at today's price | {{R('z_t_iss1','Base','FY26'):px2}} | {{R('z_t_iss1_t','Base','FY26'):px2}} | {{R('z_t_iss1_e','Base','FY26'):px2}} | Too dear |
| Launch a year later | {{R('z_t_late','Base','FY26'):px2}} | {{R('z_t_late_t','Base','FY26'):px2}} | {{R('z_t_late_e','Base','FY26'):px2}} | Too dear |
| 4FRONT-1 misses | {{R('z_t_l1','Base','FY26'):px2}} | {{R('z_t_l1_t','Base','FY26'):px2}} | | Too dear |
| Certain failure: both miss | {{R('z_t_ll','Base','FY26'):px2}} | {{R('z_t_ll_t','Base','FY26'):px2}} | | Too dear |

## Catalysts and entry

| When | What | Start range after a good or a bad result |
|---|---|---|
| Any day now | Regenxbio and AbbVie | {{R('z_rv_rgx_w_low','Base','FY26'):px2}} to {{R('z_rv_rgx_w_top','Base','FY26'):px2}}, or {{R('z_rv_rgx_l_low','Base','FY26'):px2}} to {{R('z_rv_rgx_l_top','Base','FY26'):px2}} |
| First half of 2027 (my estimate) | Lilly's ARTEMIS | {{R('z_rv_art_w_low','Base','FY26'):px2}} to {{R('z_rv_art_w_top','Base','FY26'):px2}}, or {{R('z_rv_art_l_low','Base','FY26'):px2}} to {{R('z_rv_art_l_top','Base','FY26'):px2}} |
| **Second quarter of 2027** | **4FRONT-1** | **{{R('z_aw1l','Base','FY26'):px2}} to {{R('z_aw1t','Base','FY26'):px2}}, or {{R('z_al1l','Base','FY26'):px2}} to {{R('z_al1t','Base','FY26'):px2}}** |
| Second half of 2027 | 4FRONT-2, if the first won | {{R('z_awwl','Base','FY26'):px2}} to {{R('z_awwt','Base','FY26'):px2}}, or {{R('z_amixl','Base','FY26'):px2}} to {{R('z_amixt','Base','FY26'):px2}} |

A Regenxbio or Lilly win would help, but neither would lift my range to today's price.

## Main risks

**If I am wrong, this is how.** It is July 2027. 4FRONT-1 read level with Eylea, and two thirds of patients needed no other shot. Regenxbio had already won. The shares are above $25. I gave too much weight to small launches in rare diseases.

**If a buyer today is wrong.** It is July 2027. The gap was 3 letters. Patients were happy with fewer shots, and the trial still missed, as at EyePoint. The company has $2 to $3 of cash a share and wants to wait for the second trial. The shares are near $1.50.

**What would change my mind.**

- A fall to {{ZV('start',2):px2}} or less with the facts unchanged.
- Regenxbio wins both trials and the shares are under {{R('z_rv_rgx_w_top','Base','FY26'):px2}}.
- 4FRONT-1 wins with a gap better than 1 letter, and no eye loses sight to inflammation.

**If you own it, sell** if 4FRONT-1 misses and the board does not cut spending at once, if a treated eye loses sight to inflammation, if the company sells more than $100M of new shares below $7 before the result, or if the result has not come by the end of September 2027. None of these happens in my base case.

## What I could not verify

- The number of new US patients. Every current count traces back to management.
- Nine of the 27 sales figures, which come from news reports or a trade list, and today's sales of Lyfgenia and Zynteglo apart.
- The two-year sight results, the safety counts in the blinded trials, and the exact Otsuka royalty.
- How many shares were sold after 30 September, if any.

**Sources.** Company filings with the US regulator, company releases and calls, the US trial registry, Medicare price files, the BIO success-rate report, a US eye registry, and price pages. Links are in the workbook and in data/research.md.
