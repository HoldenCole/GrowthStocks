# PROCEPT BioRobotics (PRCT): a useful robot, priced for most of the best case

> **Verdict: WATCH at {{price:px2}}, and only because of the February sales guide. On price alone the word is Avoid.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. My weighted value is {{V('val','W'):px}}. The price is {{price/ZV('start',2)-1:p}} above the top of the range, and the rule for Watch stops at 25%. But a good guide would lift the range to {{R('z_w_gd_hi_lo','Base','FY26'):px}} to {{R('z_w_gd_hi_hi','Base','FY26'):px}}, which holds today's price. **A stricter test and my own named peers both say Avoid.** Do not buy before the guide. Confidence: medium to low. The value rests on how often each robot is used, on case odds, and on what buyers will pay in 2031. No big idea is counted. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):p}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A fair range for the weighted value is $15 to $23. In the base case the cash flow model gives {{V('dcf','Base'):px}} and the 2031 price gives {{V('pvexit','Base'):px}}, because buyers have paid more for such companies than my later cash flows support. Cash flow alone gives a weighted {{R('z_w_dcfo_w','Base','FY26'):px}}. The last column is the return on the average price. The price is fair if the bull case has a chance of {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}. I give it {{V('prob','Bull'):p}}.

**What changed on 26 December 2026.** Before: Avoid, value $17, start range $15 to $20. Three things moved. **Sale multiples** for 2031 came from a line through 36 device makers of today. They now follow past companies with the same growth and margins, times {{R('z_ratio_x','Base','FY26'):n2}} because device makers sell below that today: {{ZV('sBear',1):n2}} times sales in bear (was 0.87), {{ZV('sBase',1):n2}} in base (1.65) and {{ZV('sBull',1):n2}} in bull (3.52). That adds $4. **A buyer of the company** no longer pays 40% on top of my own price. That takes $2 off. **The bear's buyer** pays the bear's own 2031 multiple, not 1.3 times sales. **Nothing about the business changed.** The word moved because a good guide now reaches the price.

{{BUYZONE}}

## The case in five points

1. **It is a good operation.** The robot cuts away an enlarged prostate with a jet of water. It equals the standard operation on symptoms, and far fewer men lose ejaculation: 7% against 25%. Medicare patients treated this way rose 58% in 2024, while electric scraping, laser vaporizing, clips and steam all fell.
2. **But the robots are no busier than in 2023.** Each US robot did {{R('z_q4_use','Base','FY26'):n1}} operations a month in the third quarter, against 5.9 a year before. The figure has stayed between 5.1 and 6.4 since 2023. The 500 or so robots from before 2025 did 5.9 a month in 2025, and newer ones about 5.5. So robots do not get busier with age.
3. **New hospitals are slowing.** The company added 42 US robots in the third quarter, against 58 a year before. Swaps of old robots filled the gap. About 350 old ones will be left at the end of 2026.
4. **The last price rise came once.** Handpiece sales rose 21% in the third quarter: units 7%, price 12%. The price rose because the company stopped quarter-end discounts.
5. **The price needs far more.** At a 20% margin it asks for about {{REV(2)['g']:p}} sales growth a year for ten years. My base case has {{(R('rev','Base','FY36')/R('rev','Base','FY26'))**(1/10)-1:p}} a year and my bull case {{R('z_g10_bull','Base','FY26'):p}}.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market

| US$ millions | 2027 sales | 2028 sales | 2030 sales | 2027 / 2028 / 2030 operating profit |
|---|---|---|---|---|
| My base case | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} | {{R('rev','Base','FY30'):n}} | {{R('ebit','Base','FY27')-R('aw','Base','FY27'):n}} / {{R('ebit','Base','FY28')-R('aw','Base','FY28'):n}} / {{abs(R('ebit','Base','FY30')-R('aw','Base','FY30')):n}} |
| My cases, weighted | {{V('prob','Bear')*R('rev','Bear','FY27')+V('prob','Base')*R('rev','Base','FY27')+V('prob','Bull')*R('rev','Bull','FY27'):n}} | {{V('prob','Bear')*R('rev','Bear','FY28')+V('prob','Base')*R('rev','Base','FY28')+V('prob','Bull')*R('rev','Bull','FY28'):n}} | {{V('prob','Bear')*R('rev','Bear','FY30')+V('prob','Base')*R('rev','Base','FY30')+V('prob','Bull')*R('rev','Bull','FY30'):n}} | {{V('prob','Bear')*(R('ebit','Bear','FY27')-R('aw','Bear','FY27'))+V('prob','Base')*(R('ebit','Base','FY27')-R('aw','Base','FY27'))+V('prob','Bull')*(R('ebit','Bull','FY27')-R('aw','Bull','FY27')):n}} / {{V('prob','Bear')*(R('ebit','Bear','FY28')-R('aw','Bear','FY28'))+V('prob','Base')*(R('ebit','Base','FY28')-R('aw','Base','FY28'))+V('prob','Bull')*(R('ebit','Bull','FY28')-R('aw','Bull','FY28')):n}} / {{V('prob','Bear')*(R('ebit','Bear','FY30')-R('aw','Bear','FY30'))+V('prob','Base')*(R('ebit','Base','FY30')-R('aw','Base','FY30'))+V('prob','Bull')*(R('ebit','Bull','FY30')-R('aw','Bull','FY30')):n}} |
| Brokers, average | 473 | 551 | 706 | -67 / -45 / 49 |
| Brokers, lowest | 462 | 509 | 682 | |

Operating profit here follows the company's accounts, with stock pay as a cost.

**Near term I am close. The gap opens after 2028.** My 2027 base sits just under the lowest broker, because I add no rise in use. By 2030 I am {{1-R('rev','Base','FY30')/705.9:p}} below the average. To reach their number, each robot must do about 7.2 operations a month, or new hospitals must join at today's pace until 2029 with use at 5.75. Even with their sales in my base case the weighted value is only {{R('z_w_cons_w','Base','FY26'):px}}. Their average price target was $25.42, also below today's price.

**Why the market may be right.** The new chief executive has cleaned up sales practice, and sales now follow use. Cash burn fell from $41M in the first quarter to $10M in the third. The new robot, HYDROS, is used about 35% more than the old one, and the FDA cleared a "HYDROS PRO" on 10 December. If its users set the pace, use could rise. My bull case has that, at 6.7 a month in 2031.

## Is this a frontier company that could be much bigger?

**No. It is a one-operation device.** All sales come from one benign disease. The only other use in trials is cancer in the same organ, done by the same surgeon. The licenses cover urology only.

**In the bull case sales grow {{R('z_g5_bull','Base','FY26'):p}} a year to 2031**, above the 15% my list asks for. Base grows {{R('z_g5_base','Base','FY26'):p}} and bear shrinks {{-R('z_g5_bear','Base','FY26'):p}}.

**I count no big idea and record no size for one.** It would need about a third of the men with early prostate cancer and 60% of all prostate operations, and I found no source for either share. No trial goes beyond the prostate. So the word on this page does not depend on it.

## The business

**How it earns.** A hospital buys a robot for about $495,000. Each operation uses up one handpiece at $3,570. After the first year the hospital pays about $35,000 a year for service. Handpieces and service bring in about ${{R('z_rep_rob','Base','FY26'):n}},000 a year per robot.

Over the last twelve months US handpieces brought in 51% of sales, US robots 30%, US service 7% and other countries 13%.

**Robots, use and price explain the past.** Handpieces times price come within 3% to 8% of reported sales in each of the last seven quarters. Robots times price fit within 3%, but for one quarter.

| US | 2023 | 2024 | 2025 | Q3 2026 | Base 2027 | Base 2031 | Why |
|---|---|---|---|---|---|---|---|
| Robots added in the year | 148 | 190 | 213 | 42 in the quarter | {{R('base','Base','FY27')-R('base','Base','FY26'):n}} | {{R('base','Base','FY31')-R('base','Base','FY30'):n}} | Large hospitals went first |
| Operations per robot per month | 5.8 | 5.8 | 6.0 | {{R('z_q4_use','Base','FY26'):n1}} | {{R('use','Base','FY27'):n1}} | {{R('use','Base','FY31'):n1}} | Today's level, held flat |
| Price per handpiece | $3,130 | $3,200 | about $3,240 | $3,570 | ${{R('hp_p','Base','FY27'):n}} | ${{R('hp_p','Base','FY31'):n}} | 1.5% a year from 2028 |
| Operations | 16,500 | 27,700 | 43,300 | 13,400 | {{R('proc','Base','FY27'):n}} | {{R('proc','Base','FY31'):n}} | |

**HYDROS and use.** Sites with the newer robot do about 35% more. Management says surgeons move their cases there from hospitals with the older robot. So part of the gain is a shift between hospitals. That is why I hold use flat at the last reported figure.

**Extra handpieces on the shelf.** Hospitals bought about 10,000 more handpieces than they used from 2023 to 2025. Some has been run down. I estimate that about 9,900 remain, or {{R('z_stk_mo','Base','FY26'):n1}} months of use. In base, new robots absorb the extra. In bear, hospitals cut the stock to six a robot, which takes about 3,500 units out of sales.

**The fourth quarter.** The year guide needs $114M to $134M, against $98M in the third quarter. I take {{R('rev','Base','FY26')-275.9:m}}, just under that range. The company needs 5.75 operations per robot a month to do the 15,300 it guides. I use the 5.34 of the third quarter, which gives {{R('proc','Base','FY26'):n}}.

### How long can the price keep rising?

| Medicare, US$ per case | 2026 | 2027, proposed | 2027, final* |
|---|---|---|---|
| Hospital is paid | 9,672 | 10,797 | 10,688 |
| Average cost of a case, from Medicare's claims | 10,342 | 10,652 | 10,652 |
| **Hospital gains or loses** | **{{R('z_gap26','Base','FY26'):n}}** | **+{{R('z_gap27hi','Base','FY26'):n}}** | **+{{R('z_gap27f','Base','FY26'):n}}** |
| Extra pay against laser, after the handpiece | {{R('z_left26','Base','FY26'):n}} | {{R('z_left27hi','Base','FY26'):n}} | {{R('z_left27f','Base','FY26'):n}} |

*Not confirmed: I saw $10,688 only in a search extract. The laser rate is the proposed $6,292 in both 2027 columns.

**Not long.** Even at the higher 2027 rate the average case earns the hospital about nothing. Laser pay rises too, so little is left after the handpiece. I assume cost rises 3%. Private insurers pay more. At Medicare rates alone a robot would take nine to ten years to repay.

I let the handpiece price rise 1.5% a year, less than hospital rates usually rise. At 3% the weighted value is {{R('z_w_px3_w','Base','FY26'):px}}, at 2% {{R('z_w_px2_w','Base','FY26'):px}} and at zero {{R('z_w_px0_w','Base','FY26'):px}}.

## How large can it get?

US hospitals do about 300,000 operations a year that remove prostate tissue. A federal report finds that the rate did not grow from 2016 to 2023. At today's handpiece price that is a market of about $1.1B a year.

| What each case needs | Bear | Base | Bull |
|---|---|---|---|
| Share of those operations, 2031 | {{R('z_sh31_be','Base','FY26'):p}} | {{R('z_sh31_ba','Base','FY26'):p}} | {{R('z_sh31_bu','Base','FY26'):p}} |
| Share of those operations, 2036 | {{R('shr','Bear','FY36'):p}} | {{R('z_sh36_ba','Base','FY26'):p}} | {{R('z_sh36_bu','Base','FY26'):p}} |
| Hospitals with a robot, 2031 | about 30% | {{R('z_hosp31_ba','Base','FY26'):p}} | {{R('z_hosp31_bu','Base','FY26'):p}} |
| US robots, 2031 | {{R('base','Bear','FY31'):n}} | {{R('base','Base','FY31'):n}} | {{R('base','Bull','FY31'):n}} |

In 2025 it had 14%, and about a quarter of 2,700 hospitals now have a robot. Even base doubles the share.

**Rivals can hit price and use together.**

| Medicare patients | 2021 | 2024 | Change in 2024 |
|---|---|---|---|
| **Aquablation, this company** | 1,238 | 8,772 | +58% |
| Electric scraping, the standard | 40,298 | 36,817 | -5% |
| Laser removal | 5,835 | 9,868 | +13% |
| Artery blocking in an office, all organs | 1,192 | 5,656 | +71% |

- **Laser removal** lasts longer, finds hidden cancers and pays the surgeon about 27% more. The hospital buys no $3,570 part.
- **Artery blocking** pays hospitals more than Aquablation does. Radiologists do it, so urologists lose the patient. Several insurers still call it unproven.
- **Intuitive Surgical** robots removed 3,873 large benign prostates in Medicare in 2024. The oldest water jet patents start to lapse in 2028.

If rivals push use to 5.0 a month and take 10% off the handpiece price in base, base is worth {{R('z_w_rival_ba','Base','FY26'):px}} and the weighted value {{R('z_w_rival_w','Base','FY26'):px}}. Teleflex shows how it can end: it paid $725M for a prostate device in 2017 and has written off all the goodwill of that unit.

## Prostate cancer: a real option, but a small one

The WATER IV trial compares the water jet with removal of the prostate in 280 men. **Its main test is leakage and erections at six months. It does not test whether the cancer is gone.** That result is due in May 2027.

| Step | My odds | Why |
|---|---|---|
| The main test succeeds | 75% | A rival heat treatment, TULSA, won the same kind of test in December: 60% of men kept both functions, against 32% after removal |
| Cancer markers at 12 months are good enough | 65% | Due late 2027. A jet can miss cancer at the edge of the gland. |
| The FDA agrees | 82% | 111 of 136 similar device files were approved |
| **All three** | **{{R('z_ca_chain','Base','FY26'):p}}** | My cases weigh back to {{R('z_ca_w','Base','FY26'):p}} |

**Winning the first test changes little.** The weighted value would go to {{R('z_w_cawin_w','Base','FY26'):px}}. If the program works for certain it is {{R('z_w_ca1_w','Base','FY26'):px}}, and if it fails {{R('z_w_ca0_w','Base','FY26'):px}}. In the base case it brings {{R('z_ca_x_ba','Base','FY26'):m}} in 2036 if it works, from 8% of the men suited to it. The trials cost about $12M a year for now.

**The rival's win cuts both ways.** It shows that this test can be won, but a win in May no longer sets the water jet apart.

## Growth, margins and cash

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Diluted shares, millions | | {{R('sh','Base','FY26'):n}} | {{R('sh','Base','FY27'):n}} | {{R('sh','Base','FY28'):n}} | {{R('sh','Base','FY31'):n}} | {{R('sh','Base','FY36'):n}} |

The operating margin here charges stock units at my case's own share price. In the company's own accounts 2027 would be {{(R('ebit','Base','FY27')-R('aw','Base','FY27'))/R('rev','Base','FY27'):p}}.

**Gross margin.** The company reports {{R('z_gm_rep','Base','FY26'):p1}} for nine months. A $3.2M tariff refund helped. Without it the figure is {{R('z_gm_ex','Base','FY26'):p1}}. Base reaches 70% in 2029. The company says two to three years.

**Selling is the problem.** Selling and administration cost about ${{R('z_sg_rob','Base','FY26'):n}},000 per US robot over the last year. Handpieces and service brought in ${{R('z_rep_rob','Base','FY26'):n}},000 per robot, before any cost. Base brings selling cost down to about $230,000 by 2031, as new hospitals slow. Cutting it a further 15% from 2029 with no loss of sales would lift the weighted value to {{R('z_w_sg_dn_w','Base','FY26'):px}}.

**The path to profit is hard, and the record says so.** Of seven surgical and treatment robot makers, one, Intuitive, became a large profitable company. One, Accuray, earned an operating profit in half its years. The other five never did. On a wider list of {{R('z_n_list','Base','FY26'):n}} US device companies, the middle one earned an operating margin of {{R('z_med_m','Base','FY26'):p}} five years after reaching this size. The top quarter earned {{R('z_top_m','Base','FY26'):p}} or more. My base case reaches {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} in 2036.

**Stock pay is a real cost.** It was 15% of sales in nine months. About 5.1M stock units are out. I count the part already earned in today's {{shares:n1}}M shares, and charge the other 4.0M units as future stock pay at each case's own share price. So every unit counts once. New awards are limited: old and new together add at most 4% of shares a year. In base the count rises {{R('z_dil_ba','Base','FY26'):p1}} a year, with the shares sold in 2030 and 2031. Without the limit the weighted value would be {{R('z_w_cap0_w','Base','FY26'):px}}.

**Cash is enough.** The company had $218M free and a $52M loan due on 1 October 2028. I repay it from cash in every case. Cash falls to {{R('cash','Bear','FY28'):m}} in bear and {{R('cash','Base','FY28'):m}} in base at the end of 2028, then grows. No bill needs a share sale. But the count grew 1.32 times in the last five years, so base sells {{R('raise_s','Base','FY30')+R('raise_s','Base','FY31'):m}} of new shares in 2030 and 2031 to match that, and bull grows 1.20 times.

## Valuation and scenarios

In base and bull, cash flow and a 2031 share price carry 40% each, and a sale of the company at the end of 2029 carries 20%. That buyer pays the case's own price, with no premium, because the formula already gives more than the market pays for most device makers today. With 40% on top the value is {{R('z_w_u_prem_w','Base','FY26'):px}} and the word Watch. On my list {{R('z_sale_rec','Base','FY26'):p}} of companies were bought within five years. I use less, because Teleflex is leaving this field at a loss and Boston Scientific owns two rival treatments. The discount rate is {{K('wacc'):p}}.

**In bear the board can sell before it burns the cash.** I give that 30%, because five of 16 stalled makers were bought within about five years. The buyer pays the bear's own 2031 multiple at the end of 2028, or {{R('z_bear_sale','Base','FY26'):px}} a share today. The record is lower: eleven stalled makers fetched 1.3 times sales in the middle, and three went bankrupt. At the 0.6 times paid for Nevro the weighted value is {{R('z_w_be_lo_w','Base','FY26'):px}}.

| | What happens | Use per month, 2031 | Revenue 2031 | Operating margin 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Rivals take patients and hold the price down. New hospitals fall by more than half by 2028. Hospitals run down stock. Cancer probably fails. The board cuts selling cost by a third by 2030 or sells | {{R('use','Bear','FY31'):n1}} | {{R('rev','Bear','FY31'):m}} | {{R('ebit','Bear','FY31')/R('rev','Bear','FY31'):p}} |
| Base ({{V('prob','Base'):p}}) | New hospitals slow each year. Use stays flat. Price rises a little. Cancer counts at its odds | {{R('use','Base','FY31'):n1}} | {{R('rev','Base','FY31'):m}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} |
| Bull ({{V('prob','Bull'):p}}) | About 200 new robots a year until 2029. The new robot lifts use everywhere. Management meets its 2027 plan. Cancer probably works | {{R('use','Bull','FY31'):n1}} | {{R('rev','Bull','FY31'):m}} | {{R('ebit','Bull','FY31')/R('rev','Bull','FY31'):p}} |

Bear earns a little more than base in 2031 because its board has cut selling cost. Only the bull case meets management's goal of about 20% growth in 2027.

**Why these odds.** I took every US device company in six industry codes with sales of $250M to $550M and growth of 15% or more in that year. Failures and companies later sold count: {{R('z_n_list','Base','FY26'):n}} in all. Growth over the next five years, without bought sales, sets the case. The cuts sit halfway between my cases, at {{R('z_cut_lo','Base','FY26'):p1}} and {{R('z_cut_hi','Base','FY26'):p1}} a year. A company that burns cash, with a loss left after stock pay is added back, moves down one case. My odds are the average over small moves of the cuts.

| How I count | Bear / base / bull | Weighted value |
|---|---|---|
| **My rule** | **{{100*V('prob','Bear'):n}} / {{100*V('prob','Base'):n}} / {{100*V('prob','Bull'):n}}** | **{{V('val','W'):px}}** |
| Sales growth alone, losses ignored | 23 / 35 / 42 | {{R('z_w_o_raw_w','Base','FY26'):px}} |
| Any operating loss moves a company down: my rule before the review | 30 / 44 / 26 | {{R('z_w_o_any_w','Base','FY26'):px}} |
| The reviewer's odds | 32 / 42 / 26 | {{R('z_w_o_rev_w','Base','FY26'):px}} |
| Only those that grew 35% or more in the start year (Procept: 37%) | 30 / 15 / 55 | {{R('z_w_o_fast_w','Base','FY26'):px}} |
| Only those that grew 15% to 35% (Procept in 2026: {{R('rev','Base','FY26')/308.1-1:p}}) | 30 / 43 / 26 | {{R('z_w_o_slow_w','Base','FY26'):px}} |

On price, the second and fifth rows give Watch, the others Avoid. I changed the loss rule because the old one put Axonics and Inari in base, though buyers paid 8 to 9 times their sales. Falling use and a cut guide say Procept is weaker than the list. I did not adjust for that, so these odds lean kind.

**The 2031 multiple.** One formula for every company on my list, fitted on 1,864 past prices. It takes the case's growth, gross margin and operating margin, with all planned stock pay as a cost. Then a small industry step: the middle of 36 device makers sells at {{R('z_ratio','Base','FY26'):n2}} times the formula, which counts as {{R('z_ratio_x','Base','FY26'):n2}}. The bear takes 0.8 of the result. **It may be too kind to base, which has no operating profit in 2031.** Past companies with thin margins and slow growth sold for about 0.7 times the formula. With that in base the value is {{R('z_w_thin_w','Base','FY26'):px}} and the word Avoid. The line through today's peers gives 0.87, 1.65 and 3.52, a value of {{R('z_w_peer_w','Base','FY26'):px}}, and Avoid too. The shares trade at {{C('EV / sales'):x}} today, 0.89 of what the formula gives. If Procept keeps that, not the lower mark of its peers, the value is {{R('z_w_own_w','Base','FY26'):px}} and the word Watch.

- **Inspire Medical** is the warning: one device, one operation, once growing 75% a year. It now sells for 1.4 times sales.
- **Some buyers paid far more.** Stryker paid 16 times sales for the knee robot Mako after its use per robot had fallen 8%. If a buyer in the bull case paid about 8 times, as for Inari, the weighted value would be {{R('z_w_bu_8x_w','Base','FY26'):px}}.

| What would change the signal | Weighted value | Start buying up to | Signal |
|---|---|---|---|
| As it stands, on price alone | {{V('val','W'):px}} | {{ZV('start',2):px}} | Avoid |
| **The bull case for certain** | {{R('z_w_o_bull_w','Base','FY26'):px}} | {{R('z_w_o_bull_hi','Base','FY26'):px}} | Buy more |
| **Every case sells for today's multiple, 4.7 times sales, in 2031** | {{R('z_w_m47_w','Base','FY26'):px}} | {{R('z_w_m47_hi','Base','FY26'):px}} | Watch |
| **Four fair changes in its favor**: brokers' sales, odds 23 / 35 / 42, price up 2%, discount rate 10% | {{R('z_w_kind_w','Base','FY26'):px}} | {{R('z_w_kind_hi','Base','FY26'):px}} | Start buying |
| **Four fair changes against it**: use of 5.0, odds 35 / 42 / 23, discount rate 12%, no limit on staff shares | {{R('z_w_harsh_w','Base','FY26'):px}} | {{R('z_w_harsh_hi','Base','FY26'):px}} | Avoid |
| Use goes to 7.0 / 5.0 a month in base | {{R('z_w_use70_w','Base','FY26'):px}} / {{R('z_w_use50_w','Base','FY26'):px}} | {{R('z_w_use70_hi','Base','FY26'):px}} / {{R('z_w_use50_hi','Base','FY26'):px}} | Watch / Avoid |
| New hospitals as in bull / 25% fewer, in base | {{R('z_w_new200_w','Base','FY26'):px}} / {{R('z_w_new_lo_w','Base','FY26'):px}} | {{R('z_w_new200_hi','Base','FY26'):px}} / {{R('z_w_new_lo_hi','Base','FY26'):px}} | Watch / Avoid |
| Exit multiples 25% higher / lower | {{R('z_w_m_hi_w','Base','FY26'):px}} / {{R('z_w_m_lo_w','Base','FY26'):px}} | {{R('z_w_m_hi_hi','Base','FY26'):px}} / {{R('z_w_m_lo_hi','Base','FY26'):px}} | Watch / Avoid |
| Discount rate 9% / 12% | {{R('z_w_r9_w','Base','FY26'):px}} / {{R('z_w_r12_w','Base','FY26'):px}} | {{R('z_w_r9_hi','Base','FY26'):px}} / {{R('z_w_r12_hi','Base','FY26'):px}} | Watch / Avoid |

**I ran 60 tests, one change each, before the guide counts:** 1 says Buy more, 4 Start buying, 19 Watch and 36 Avoid. Only very kind ones reach the price: a certain bull, the kind mix, a base with the bull's robots and use, or a good guide.

## Catalysts and entry

**The February guide decides.** A good one lifts my range to {{R('z_w_gd_hi_lo','Base','FY26'):px}} to {{R('z_w_gd_hi_hi','Base','FY26'):px}}, so {{price:px}} would be Start buying. A weak one takes it to {{R('z_w_gd_lo_lo','Base','FY26'):px}} to {{R('z_w_gd_lo_hi','Base','FY26'):px}}. Weighed by the odds, the two values give my value today, well below the price. So wait for it.

| When | Event | Good: weighted value, start buying | Bad: weighted value, start buying |
|---|---|---|---|
| Late February 2027 | Fourth quarter and the first 2027 sales guide. Good means a middle of $470M or more. I give it 54% (10%, 50% and 90% by case, my guesses) | {{R('z_w_gd_hi_w','Base','FY26'):px}}, {{R('z_w_gd_hi_lo','Base','FY26'):px}} to {{R('z_w_gd_hi_hi','Base','FY26'):px}} | {{R('z_w_gd_lo_w','Base','FY26'):px}}, {{R('z_w_gd_lo_lo','Base','FY26'):px}} to {{R('z_w_gd_lo_hi','Base','FY26'):px}} |
| May 2027 | First WATER IV result. I give a win 75% | {{R('z_w_cawin_w','Base','FY26'):px}}, {{R('z_w_cawin_lo','Base','FY26'):px}} to {{R('z_w_cawin_hi','Base','FY26'):px}} | {{R('z_w_ca0_w','Base','FY26'):px}}, {{R('z_w_ca0_lo','Base','FY26'):px}} to {{R('z_w_ca0_hi','Base','FY26'):px}} |
| Late 2027 | Cancer markers at 12 months | If the FDA then agrees: {{R('z_w_ca1_w','Base','FY26'):px}}, {{R('z_w_ca1_lo','Base','FY26'):px}} to {{R('z_w_ca1_hi','Base','FY26'):px}} | As above |

**Chart.** The price is {{abs(T['price']/T['sma200']-1):p}} above its 200-day average and has risen {{T['ret']['3m']:p}} in three months.

## Main risks

{{HALF}}

**It is the end of 2029 and the stock is down {{1-V('p5','Bear')/(1+K('wacc'))**2/price:p}}. What happened?** Hospitals saw quiet robots next door and bought lasers. New robots fell from about 200 a year to {{R('new','Bear','FY28'):n}} in 2028. Use slid to {{R('use','Bear','FY29'):n1}} a month. Sales in 2029 were {{R('rev','Bear','FY29'):m}}, below 2026. The cancer markers disappointed. The board cut a third of selling cost, and the company lived on as a small supplier with {{R('cash','Bear','FY29'):m}} of cash.

- **Trust.** Holders sued in July 2026. They claim the company hid quarter-end discounts that pushed over 10,000 extra handpieces into hospitals, while it sold stock at $91. Nothing is proven. I charge $8M in base and $25M in bear.
- **Safety.** The company cites 0.2% of men needing blood or a second operation, from voluntary reports. Hospital studies find 1% to 8%.
- **The upside I may be missing.** Use has not risen since 2023, but the new robot is young. If it did rise to 7.0 a month in base, and new hospitals held up, base alone would be worth {{R('z_w_good_ba','Base','FY26'):px}}.

**What would change my mind (up).** Two quarters in a row with 6.0 or more operations a month per US robot. More than 200 robots at new hospitals over four quarters. Selling cost growing less than half as fast as sales for three quarters. Any two would make me redo the base case.

**What I would sell on.** Use below 5.0 for two quarters in a row. Fewer than 130 robots at new hospitals in 2027. A handpiece price that falls for two quarters. Poor cancer markers in late 2027 together with a 2027 guide below $440M. None of these happens in my base case.

## What I could not verify

- **The final 2027 Medicare rates.** The rule text gives only the proposed one.
- **Handpieces on hospital shelves.** Units for one quarter of 2024 are missing.
- **Cost by product, the trial's cost, and all detail outside the US.** These are my estimates.
- **Some history on my lists.** Most deal prices are from search extracts.
- **Call transcripts, broker estimates and peer multiples** come from third parties.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx, in data/spot_check.md and in data/research.md. This is research, not personal financial advice.)_
