# Immunocore (IMCR): a real product at a fair price, with one big trial result ahead

> **Verdict: START BUYING at {{price:px2}}, but only just, and with low confidence. The stricter test says WATCH.** I would start buying at **{{ZV('start',0):px2}} to {{ZV('start',2):px2}}** and buy more at **{{ZV('more',0):px2}} to {{ZV('more',2):px2}}**. My weighted value is {{V('val','W'):px2}}. **How close the word is:** the price is {{ZV('start',2)-price:px2}} under the top of the range, or {{(ZV('start',2)-price)/price:p}} of the price. That is inside the model's error, so the evidence cannot separate Start buying from Watch. The word leans on the case odds most. Three inputs can each turn it alone: **the case odds**, if the bear case has {{R('z_f_bear_w','Base','FY26'):p}} and not {{V('prob','Bear'):p}}. **The pills**, if they take {{R('z_f_pl_w','Base','FY26'):p}} of Kimmtrak's patients in every case. **Net prices**, if they are {{1-R('z_f_px_w','Base','FY26'):p1}} lower. If you buy, start small. In {{R('z_hf','Base','FY26'):p}} of outcomes my own value ends below half of today's price. One trial result, TEBE-AM, is guided for the second quarter of 2027. Prices as of {{date:d}}.

**How this verdict moved.** Draft: {{R('z_d_w','Base','FY26'):px2}}, Start buying. After a first review: $25.24, Watch. After a second review: {{V('val','W'):px2}}, Start buying. I wrote all inputs down first, ran the model once and kept the result. One change turned the word: the case odds. Two short lists set them, and I now use the same rule on both. With the old odds my value would be {{R('z_t_ca_1','Base','FY26'):px2}} and the word Watch.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| **Value per share today** | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Value if TEBE-AM wins ({{R('z_p1','Base','FY26'):p}}) | {{R('z_win_be','Base','FY26'):px}} | {{R('z_win','Base','FY26'):px}} | {{R('z_win_bu','Base','FY26'):px}} | {{R('z_win_w','Base','FY26'):px}} |
| Value if it fails ({{1-K('p1'):p}}) | {{R('z_lose_be','Base','FY26'):px}} | {{R('z_lose','Base','FY26'):px}} | {{R('z_lose_bu','Base','FY26'):px}} | {{R('z_lose_w','Base','FY26'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The sum: {{K('p1'):p}} x {{R('z_win_w','Base','FY26'):px2}} plus {{1-K('p1'):p}} x {{R('z_lose_w','Base','FY26'):px2}} is {{V('val','W'):px2}}. In bear a launch in skin cancer costs more than it brings. So the board licenses the US use instead, and a win adds only {{R('z_win_be','Base','FY26')-R('z_lose_be','Base','FY26'):px2}}.

{{BUYZONE}}

**How to act on it.** A small first purchase fits the range. Waiting for the result is as sound. The shares closed at $28.07 on 16 December, a dollar lower. At that price the word would hold even with the harsher case odds. On 1 July 2027 my start range would be {{R('z_ws0','Base','FY26'):px2}} to {{R('z_ws2','Base','FY26'):px2}} after a win and {{R('z_ls0','Base','FY26'):px2}} to {{R('z_ls2','Base','FY26'):px2}} after a failure. **The odds of losing half are real.** My own value falls below half of today's price in {{R('z_hf','Base','FY26'):p}} of outcomes if my three cases hold: that is the whole bear case. If their parts move apart it is {{R('z_hf_s','Base','FY26'):p}}. {{HALF}} So buy only what you can bear to see at $10.

## The case in five points

1. **Kimmtrak is a real drug with proof.** It helps people with an eye cancer that has spread live longer. After five years 16% were alive, against 8%. It should sell {{R('rev','Base','FY26'):m}} in 2026.
2. **Its first market is nearly full.** About three quarters of the people who can use it already get it. At today's price I count {{R('z_ceil','Base','FY26'):m}} a year in the US and Europe if everyone did.
3. **The price needs little.** Kimmtrak alone, with research closed and the drug run for cash, is worth {{R('z_ro','Base','FY26'):px}} a share in my base case. What holds the shares down is research: about 65 cents of each dollar of sales.
4. **One trial could change the size of the company.** TEBE-AM tests Kimmtrak in skin cancer, in about four times as many people. I give it {{R('z_p1','Base','FY26'):p}}.
5. **The first rival is close.** The FDA decides on IDEAYA's pills by 30 May 2027.

![Value per share in each case if the trial wins or fails](charts/futures.png){4.7}

## Where I differ from the market, and why the market may be right

Brokers' average target is $59, from $33 to $84. Our sales agree for 2026 and then part.

| Sales | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Brokers' average | $437M | $479M | $534M | $732M | $897M |
| Low to high | 434 to 443 | 446 to 538 | 280 to 795 | 639 to 859 | 783 to 1,054 |
| Mine, base, average of a win and a failure | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY30'):m}} |
| Mine, base, if TEBE-AM wins | {{R('rev','Base','FY26'):m}} | {{R('z_ss2027','Base','FY26'):m}} | {{R('z_ss2028','Base','FY26'):m}} | {{R('z_ss2029','Base','FY26'):m}} | {{R('z_ss2030','Base','FY26'):m}} |
| Mine, bull, if it wins | {{R('rev','Bull','FY26'):m}} | {{R('z_ss2027_bu','Base','FY26'):m}} | {{R('z_ss2028_bu','Base','FY26'):m}} | {{R('z_ss2029_bu','Base','FY26'):m}} | {{R('z_ss2030_bu','Base','FY26'):m}} |

- **2027: I am under the lowest broker.** US sales have been flat for four quarters once stocking is put in the right quarter.
- **2029 and 2030: brokers count a win in full.** Even after a win my base is a third lower in 2030, because I expect a slower launch.
- **The market is kinder than I am.** The price needs TEBE-AM to win with a chance of {{R('z_need_w','Base','FY26'):p}}. I say {{R('z_p1','Base','FY26'):p}}.
- **Where I may be too harsh.** Seven companies three months after a big win were worth 2.8 times sales or more, with a middle of {{R('z_evw','Base','FY26'):x}}. My value after a win is {{R('z_evwx_w','Base','FY26'):x}}. Most had larger markets. After a failure my value is {{R('z_evlx_w','Base','FY26'):x}}, and ten like companies had a middle of {{R('z_evf','Base','FY26'):x}}.

## If the future arrives: one engineered protein that points the body's T cells at most solid tumors, or clears HIV

By 2040 Immunocore then sells {{FR('rev'):m}} a year, about what Hemlibra, the largest drug that ties two targets together, sold in 2025. I assume a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2040 | {{FR('px'):px}} |
| Return a year | {{FR('ret'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs, on top of my three cases | {{FR('odds'):p1}} |

**I do not count it.** Each of four early programs has a 5% to 10% chance of approval, so about one in four that any arrives. That one in thirty of those gets this large is my guess, with no list behind it. So I would say 1%, and leave it out. At 1% the start range would be {{R('z_id_l','Base','FY26'):px2}} to {{R('z_id_h','Base','FY26'):px2}}.

## Kimmtrak in eye melanoma

**Who gets it.** It is a weekly drip. It works only in people with one tissue type, HLA-A*02:01, just under half of patients. About 1,000 people a year in the US and Europe have that type and a cancer that has spread.

| 2027, base | US | Europe |
|---|---|---|
| People a year who could use it | {{R('el_us','Base','FY27'):n}} | {{R('el_eu','Base','FY27'):n}} |
| Share who start it, before the pills | {{R('sh_us','Base','FY27'):p}} | {{R('sh_eu','Base','FY27'):p}} |
| Months on the drug | {{R('tod','Base','FY27'):n}} | {{R('tod','Base','FY27'):n}} |
| Net price for a full year | ${{R('px_us','Base','FY27')*1000:n}},000 | ${{R('px_eu','Base','FY27')*1000:n}},000 |
| Sales | {{R('rev_us','Base','FY27'):m}} | {{R('rev_eu','Base','FY27'):m}} |

What payers really pay in the US is about 30% under the list price of $22,050 a dose. The list price rises up to 5% a year. In nine months of 2026 US sales rose 9%. Hospital chargebacks rose 9% too, but those are dollars. After the price rise, volume grew about 4%, and about 1% in the third quarter. Medicare's own file agrees. So growth now is mostly price. The law makes the company pay back rises above inflation to Medicare and Medicaid, so I use inflation, 2.5% a year.

**Why US sales fell in the third quarter,** from $67.3M to $62.2M. Wholesalers had bought $6M ahead of the 1 July price rise. I also count half of an extra week in the year before. That leaves {{R('z_q_g','Base','FY26'):p}} real growth, about the size of the list price rise. The company says about 10%.

### The new rival

IDEAYA's two pills, darovasertib and crizotinib, slowed the cancer for 6.9 months against 3.1. That trial left out people with Kimmtrak's tissue type. In a small group who have it, 13 people lived 27.1 months, but the likely range starts at 8.9 and has no upper end. Kimmtrak's figure is 21.6, from a big trial. The company's release says "metastatic uveal melanoma" and names no tissue type. I wrote before that the filing asks for all patients. The source does not say so. IDEAYA's chief executive called a label for Kimmtrak's group "potential upside" in May. The company will add data on about 100 such people to its filing, and it counts on treatment guidelines too. I give approval 92% and that wider label 45%.

**The danger is after the cancer grows.** Kimmtrak holds the cancer for 3.4 months, yet people stay on it for about 14. So about two thirds of its use comes later, when a doctor can switch. Of 14 people who switched to the pills, 5 responded.

| How I set the loss, if the pills are approved | Patients lost |
|---|---|
| Built up: one in ten new patients and 36% of later use, with a label for all. Without that label, 60% of the later use, through guidelines | {{R('z_pl_r1','Base','FY26'):p}} |
| Record of eight drugs that met a rival, from the year before to the second year after. Five fell, three kept growing | {{R('z_pl_r2','Base','FY26'):p}} |
| **Base: the middle.** After the odds of approval it is {{R('z_pl_x','Base','FY26'):p}} | **{{K('pl'):p}}** |
| Bear: a label for all, and new patients fall by the {{R('z_pl_mf','Base','FY26'):p}} of the middle faller | {{K('pl','Bear'):p}} |
| Bull: a narrow label, and new patients stay | {{K('pl','Bull'):p}} |

**Protection.** Patents end in 2035 in the US, Europe and Australia, in 2032 in Canada and in 2030 elsewhere. The last two are about 5% of sales. US rare-disease protection ends in January 2029 and biologic protection in January 2034. Copies of such small, complex drugs are rare: of 118 US biologics losing protection by 2034, only 12 had one in development. If copies halve sales in 2036, my value is {{R('z_t_kph','Base','FY26'):px}}. My base has sales fall 7% in 2035, 18% in 2036 and 14% a year after that. One case supports a slow fall: Naglazyme, sold since 2005, still sold $485M in 2025. The reviewer's faster fall is in the tables below.

## TEBE-AM: Kimmtrak in skin melanoma

**The trial.** 540 people whose skin melanoma grew on modern immune drugs. One third gets Kimmtrak, one third Kimmtrak with Keytruda, one third the doctor's choice. The goal is longer life. The second quarter of 2027 is guidance. It has slipped four times, and the registry still says March 2028. The company says people die more slowly than planned, in all groups together.

**The other group.** Management expects them to live 10 to 11 months. About a third get a PD-1 drug again, 20% to 25% a BRAF drug, up to 40% chemotherapy, another trial or care. The goal is an improvement of at least 25% to 30%. No early look is planned that I know of. The mix with Keytruda is tested first.

| Step | Odds |
|---|---|
| Start: 495 cancer drugs in final trials | 47.7% |
| This type of drug: 3 of 4 final trials proved longer life. The fourth, catumaxomab, met its goal but not on survival | {{R('z_od1','Base','FY26'):p}} |
| This group of patients: 0 of 2 trials proved longer life | {{R('z_od2','Base','FY26'):p}} |
| Second route: I simulated the trial, with the effects seen in five of those six trials cut in half | {{R('z_od4','Base','FY26'):p}} |
| **The middle** | **{{R('z_p1','Base','FY26'):p}}** |

In the simulation it wins about 45% of the time if the drug cuts the death rate by 20%, and 63% to 69% if by 25%. I took off 7.5 points before because the early trial had no comparison group. That counted one doubt twice: the starting 47.7% already holds such drugs. After a survival win in a second use I give approval 95%. The FDA first refused about 7% of all filings for new uses in 2024. So skin melanoma sales arrive in {{R('z_p_all','Base','FY26'):p}} of outcomes.

| If approved | Bear | Base | Bull |
|---|---|---|---|
| Final share of treated people, US | {{K('sk_us','Bear'):p}} | {{K('sk_us'):p}} | {{K('sk_us','Bull'):p}} |
| Months on the drug | {{K('tsk','Bear'):n}} | {{K('tsk'):n}} | {{K('tsk','Bull'):n}} |
| US patients in 2031 | {{R('z_kn31_be','Base','FY26'):n}} | {{R('z_kn31','Base','FY26'):n}} | {{R('z_kn31_bu','Base','FY26'):n}} |
| European patients in 2031 | {{R('z_ken31_be','Base','FY26'):n}} | {{R('z_ken31','Base','FY26'):n}} | {{R('z_ken31_bu','Base','FY26'):n}} |
| Sales in 2031, after the 95% | {{R('z_sk2031_be','Base','FY26'):m}} | {{R('z_sk2031','Base','FY26'):m}} | {{R('z_sk2031_bu','Base','FY26'):m}} |

- **Pace and share.** Base has approval in mid-2028, and a slower launch than in eye melanoma, because Amtagvi and Tudriqev are there. Opdualag reached about 30% in three years, Amtagvi about 9%.
- **Price.** The same as in eye melanoma. European payers cut it by {{K('cut'):p}}.
- **Medicare.** A new price model runs from January 2027 to March 2032 for a quarter of Medicare patients. It spares drugs with only rare-disease uses, so Kimmtrak is safe today. A win in skin cancer ends that. I count about {{R('z_gls30','Base','FY26'):m}} in 2030 (CMS page and law firm notes; the size is my guess).

**Same patients as in my Immatics file.** I use the same pool, cut to 55%, because Immunocore counts 4,000 people who get treated and Immatics 7,300 who could be. That file gives TEBE-AM 46.5%. I would use 45% in both. Here Immatics takes {{K('an_c'):p}} of Kimmtrak's patients.

![Sales in each case after a win and after a failure](charts/paths.png){5.1}

## The later trials, each on its own

| Program | Chance | Its sales add | Worth more than it costs? | Stop if |
|---|---|---|---|---|
| PRISM, first treatment of skin melanoma, 2029 or later | {{R('z_pr_o','Base','FY26'):p}}. 3 of 9 like trials won | {{V('val','W')-R('z_t_prn','Base','FY26'):px2}} | Yes: {{V('val','W')-R('z_t_pr0','Base','FY26'):px2}} better than stopping | Kimmtrak sales fall as in my bear case |
| ATOM, eye melanoma before it spreads, 2032 | {{K('p_at'):p}} | {{V('val','W')-R('z_t_atn','Base','FY26'):px2}} | No, by my guess of its cost: stopping adds {{R('z_t_at0','Base','FY26')-V('val','W'):px2}} | Not full by the end of 2028 |
| DUET-UVEAL, Kimmtrak with brenetafusp in eye melanoma, 2032 or later | {{K('ep_duet'):p}} | See below | Its two planned trials cost me {{R('z_u4','Base','FY26')-V('val','W'):px2}} net | IDEAYA's pills become the standard |
| Ovarian and other uses of the PRAME drugs | {{K('ep_prame'):p}} | {{V('val','W')-R('z_t_pm0','Base','FY26'):px2}} | See below | No gain of three months in a controlled trial |
| Bowel cancer | {{K('ep_piwil'):p}} | {{V('val','W')-R('z_t_pw0','Base','FY26'):px2}} | See below | No confirmed response in the first 30 people |
| HIV | {{K('ep_hiv'):p}} | {{V('val','W')-R('z_t_hv0','Base','FY26'):px2}} | Costs under $5M a year outside | Fewer than 4 in 10 hold the virus for 24 weeks |
| Diabetes and eczema | {{K('ep_auto'):p}} | {{V('val','W')-R('z_t_au0','Base','FY26'):px2}} | See below | No slower loss of insulin at week 25 |

**DUET-UVEAL and an ovarian trial are planned, without a size or a date.** I count 378 and 200 people at $220,000 each, the cost of TEBE-AM so far, times the odds that they run. **The other early drugs cost more than they bring.** Stopping all four by early 2028 would add {{R('z_t_ne','Base','FY26')-V('val','W'):px2}} a share. The finance chief will look for partners in autoimmune and infectious disease, which would cut the cost. **In PRISM** base takes 15% of patients, half of Opdualag's 30% in the US.

**What would this board stop if TEBE-AM fails?** I looked at 13 companies with a drug on sale after a big setback. Research was {{-R('z_bd2','Base','FY26'):p}} lower after two years in the middle. Eight have four years to show, and there it was {{-R('z_bd3','Base','FY26'):p}} lower on average, with one bankrupt. None stopped at once. My base goes from {{R('z_r26','Base','FY26'):m}} in 2026 to {{R('z_rdf2028','Base','FY26'):m}} in 2028 and {{R('z_rdf2030','Base','FY26'):m}} in 2030, before stock pay. From 2029 that holds $188M for new programs. It buys about two at today's cost. I give each the average odds of the others, 7%, and first sales in 2038. They still take {{R('z_t_n0','Base','FY26')-V('val','W'):px2}} a share off my value.

**Stopping would pay better than going on.** If the board closed research after a failure and ran Kimmtrak for cash, my value would be {{R('z_t_stop','Base','FY26'):px}}, not {{V('val','W'):px}}. No board of the 13 did that, so I do not count it. Two were sold two to three years later. I count only a sale at a poor price as a floor. The three worst of ten setbacks averaged {{R('z_m_l','Base','FY26'):n2}} times sales. With the cash, less the notes and 5% costs, that gives {{R('z_flo_be','Base','FY26'):px2}} in bear.

## Cash, each piece counted once

| 30 September 2026 | $M | A share |
|---|---|---|
| Cash and securities | 901 | $17.14 |
| Notes due 1 February 2030, at face value | -403 | -$7.65 |
| Rebates owed to governments | -177 | -$3.36 |
| **Left** | **{{R('z_nc','Base','FY26'):n}}** | **{{R('z_ncps','Base','FY26'):px2}}** |

- **Rebates.** The company pays about $120M this quarter. After new rebates are added, I have a net outflow of {{-(R('z_rb26','Base','FY26')-176.626):m}}. The other {{R('z_rb26','Base','FY26'):m}} stays owed for as long as the drug sells.
- **Notes.** They turn into shares only above $94.70. Below that they are debt, repaid in cash in February 2030.
- **Stock pay** is a real cost here, about $35M to $40M a year. Leaving it out would add {{R('z_t_sb0','Base','FY26')-V('val','W'):px2}}.

## Growth, margins and what a buyer would pay

**Can sales grow 15% a year?** From 2026 that needs {{R('rev','Base','FY26')*1.15**5:m}} in 2031. Only my bull case after a win gets there, with {{R('z_ss2031_bu','Base','FY26'):m}}, or {{R('z_g5s_bu','Base','FY26'):p}} a year. Base after a win has {{R('z_ss2031','Base','FY26'):m}} ({{R('z_g5s','Base','FY26'):p}} a year), and after a failure {{R('z_fs2031','Base','FY26'):m}} ({{R('z_g5f','Base','FY26'):p}}). **For the list of fast growers** my bull case, both futures averaged, grows {{R('z_g5_bu','Base','FY26'):p1}} a year over five years. That is just under 15%, so today it misses the bar. After the first review it was 15.3%, but the pills now take more in bull. If TEBE-AM fails it is {{R('z_g5f_bu','Base','FY26'):p}}, and the company should come off the list.

**Margins.** In base the operating margin goes from about zero to {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} in 2031, as TEBE-AM and PRISM end.

**What the business is worth in 2031.** I use {{K('ms_s'):x}} sales after a win and {{K('ms_f'):x}} after a failure in base. Ten profitable peers trade at a middle of 4.1 times sales and 10 times profit before depreciation. After a win I pay ten times the profit margin. After a failure one rule sets all three cases: halfway between ten companies three months after a setback (middle {{R('z_evf','Base','FY26'):x}}) and five slow one-drug companies today (middle 1.8). Bear takes the lower quarter of each, {{K('ms_f','Bear'):x}}. Bull takes the upper quarter, {{K('ms_f','Bull'):x}}. That counts for half. The other half is the cash the business earns until 2045. The discount rate is {{K('wacc'):p1}}.

**Buyers.** Nine companies with one or two cancer drugs were sold for a middle of {{R('z_dl_m','Base','FY26'):x}} sales. The three slow ones went for 6.6, 4.7 and 0.5. In base a buyer comes in {{K('q_s'):p}} of outcomes after a win and pays {{R('z_dx_s','Base','FY26'):x}} sales, or in {{K('q_f'):p}} after a failure and pays {{R('z_dx_f','Base','FY26'):x}}. If no buyer ever comes, my value is {{R('z_t_nob','Base','FY26'):px}}.

## How I set the case odds

These odds decide the word, so here are both ends. Two short lists set them. No source says whether drugs of very large owners belong in them. So I use the same rule on both lists, both ways, and take the average.

| | Very large owners out | In both | The average |
|---|---|---|---|
| A second use took off | 2 of 7 | 4 of 9 | |
| First drug grew despite a rival | 3 of 4 | 3 of 8 | |
| Bull: both go well | {{R('z_bull_o','Base','FY26'):p}} | {{R('z_bull_i','Base','FY26'):p}} | {{V('prob','Bull'):p}} |
| Bear: both go badly | {{R('z_bear_o','Base','FY26'):p}} | {{R('z_bear_i','Base','FY26'):p}} | {{V('prob','Bear'):p}} |
| Weighted value, and word | {{R('z_t_ca_o','Base','FY26'):px2}}, Start buying | {{R('z_t_ca_i','Base','FY26'):px2}}, Watch | **{{V('val','W'):px2}}, Start buying** |

**Single names matter too, both ways.** Firdapse met a weak rival, for children only, that left the market. Without it my value is {{R('z_t_ca_f','Base','FY26'):px2}} and the word Watch. Cinryze lost to a drug of its own maker. Without it my value is about $28.12, still Start buying.

## What would change the signal

**One change at a time.** Weighted value now {{V('val','W'):px2}}.

| Change | Weighted value | Signal |
|---|---|---|
| TEBE-AM wins for certain, or fails for certain | {{R('z_t_win','Base','FY26'):px}} or {{R('z_t_lose','Base','FY26'):px}} | Same, or Watch |
| The pills are refused, or take 30% in every case | {{R('z_t_pl0','Base','FY26'):px}} or {{R('z_t_pl30','Base','FY26'):px}} | Same, or Watch |
| Skin melanoma patients a third more, or fewer | {{R('z_t_sku','Base','FY26'):px}} or {{R('z_t_skd','Base','FY26'):px}} | Same, or Watch |
| Running costs 10% lower, or higher, from 2028 | {{R('z_t_csl','Base','FY26'):px}} or {{R('z_t_cst','Base','FY26'):px}} | Same, or Watch |
| Sales fall faster after 2035: 18%, then 32%, then 20% a year | {{R('z_t_kpf','Base','FY26'):px2}} | Same, by two cents |
| Two good things: a third more skin patients, pills refused | {{R('z_t_good','Base','FY26'):px}} | Buy more |
| Two bad things: pills take 30%, no cuts after a failure | {{R('z_t_bad','Base','FY26'):px}} | Watch |

**So most single disappointments make it a Watch.** The exact points where it flips:

| | Now | BUY MORE from | WATCH from | TOO DEAR from |
|---|---|---|---|---|
| Odds that TEBE-AM wins | {{R('z_p1','Base','FY26'):p}} | never | {{R('z_f_p1_w','Base','FY26'):p}} | never |
| Odds of the bull case | {{V('prob','Bull'):p}} | {{R('z_f_bull_m','Base','FY26'):p}} | {{R('z_f_bull_w','Base','FY26'):p}} | {{R('z_f_bull_d','Base','FY26'):p}} |
| Odds of the bear case | {{V('prob','Bear'):p}} | never | {{R('z_f_bear_w','Base','FY26'):p}} | {{R('z_f_bear_d','Base','FY26'):p}} |
| Patients the pills take, all cases | {{K('pl')*K('p_da'):p}} in base | never | {{R('z_f_pl_w','Base','FY26'):p}} | {{R('z_f_pl_d','Base','FY26'):p}} |
| Net price, against mine | 0% | {{R('z_f_px_m','Base','FY26')-1:pp}} | {{R('z_f_px_w','Base','FY26')-1:p1}} | {{R('z_f_px_d','Base','FY26')-1:pp}} |
| Sales multiples, against mine | 0% | {{R('z_f_ms_m','Base','FY26')-1:pp}} | {{R('z_f_ms_w','Base','FY26')-1:pp}} | {{R('z_f_ms_d','Base','FY26')-1:pp}} |
| Costs after a failure, against mine | 0% | {{R('z_f_rf_m','Base','FY26')-1:pp}} | {{R('z_f_rf_w','Base','FY26')-1:pp}} | {{R('z_f_rf_d','Base','FY26')-1:pp}} |

**What the second review changed.** The effects add up from $25.24 to {{V('val','W'):px2}}. The first review's thirteen changes, up and down, are sized in review.md and on the Odds tab.

| | First review | Now | Effect |
|---|---|---|---|
| Case odds, one owner rule on both lists | 31 / 53 / 16 | 26 / 55 / 19 | +$1.79 |
| The pills: label corrected, one window for the record | 39 / 21 / 8% | 41 / 23 / 14% | -$0.78 |
| Sales multiples after a failure, from sourced lists | 1.1 / 1.6 / 3.3 | 1.0 / 2.0 / 3.3 | +$0.28 |
| Lowest value a board accepts | 0.53 | 0.47 | -$0.10 |
| New programs after a failure get a value | none | two, at 7% each | +$0.13 |
| Odds of TEBE-AM | 43% | 45% | +$0.20 |
| PRISM's share of patients, base | 12% | 15% | +$0.25 |

## Main risks

**If a buyer today is wrong.** It is early 2028. TEBE-AM missed. The pills are approved for everyone, and most patients switch when the cancer grows. Management calls PRISM the next big chance and keeps spending $250M a year. The market pays 1.5 times shrinking sales plus the cash, and the shares are near $19.

**If I am too careful.** It is July 2027. Kimmtrak cut the risk of death by a third. The shares opened near $60, because the market paid 6 times what brokers expect for 2028.

- **Prices.** If the Medicare model covered everyone after a win, to 2035, my value would be {{R('z_t_glb','Base','FY26'):px}}. Kimmtrak nets about $812,000 a year in the US and $257,000 in Europe.
- **People.** The head of research left in February 2026 and was not replaced.

**If you own it, sell** if US sales stay under $60M for two quarters in a row, or if TEBE-AM fails and research still runs above $290M in 2028. My base case has {{R('rev_us','Base','FY27')/4:m}} a quarter, and about {{R('z_rdf2028','Base','FY26')+14:m}} of research after a failure. **Buy more** after a win only if the price that day is inside the range above.

## What I could not verify

- The number of deaths that triggers TEBE-AM. The Medicare rule for a drug that gains a second use, as its page was closed to me. Time on the drug for skin melanoma. The cost of each early drug and of ATOM. The size and date of DUET-UVEAL and the ovarian trial.
- Whether my lists of 8 rivals, 13 drugs, 13 boards and 9 trials are complete. My second calculation in Python proves the arithmetic only.

**Sources.** Links and dates are in data/research.md, data/spot_check.md and the Odds, Rivals, Boards and Sources tabs.
