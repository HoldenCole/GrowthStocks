# Prothena (PRTA): a cash pile with three tickets, and a company that eats it

> **Verdict: WATCH at {{price:px2}}, on one dated event. The price alone does not earn the word, with or without the big idea below.** The event is a rival's trial in the first half of 2028. The trial that decides the case comes later, in 2029. My weighted value is {{V('val','W'):px2}}. I would start buying at **{{ZV('start',0):px2}} to {{ZV('start',2):px2}}** and buy more at **{{ZV('more',0):px2}} to {{ZV('more',2):px2}}**. Without the big idea the start range is {{R('z_ni_lo','Base','FY26'):px2}} to {{R('z_ni_hi','Base','FY26'):px2}}, and Watch by price ends at {{R('z_ni_w','Base','FY26'):px2}}. If the rival wins (odds 25%), my range that day is about {{R('z_aaml_winl','Base','FY26'):px2}} to {{R('z_aaml_wint','Base','FY26'):px2}}, which holds today's price. If it fails, {{R('z_aaml_losel','Base','FY26'):px2}} to {{R('z_aaml_loset','Base','FY26'):px2}}. Confidence: low. Prices as of {{date:d}}.

**What this is today.** Prothena has nothing on sale. It has {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} of cash, {{price*51.349796:m}} of market value, and claims on three drugs that Roche, Novo Nordisk and Bristol Myers pay for. So the price asks {{R('z_rest','Base','FY26'):m}} for the claims. But the company costs about $50M a year to run, and nothing comes in before 2031.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| What happens | Neither drug is approved | Heart drug approved, Parkinson's drug not | Parkinson's drug approved | |
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px2}} | {{V('val','Base'):px2}} | {{V('val','Bull'):px2}} | {{V('val','W'):px2}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px2}} | {{V('p5','Base'):px2}} | {{V('p5','Bull'):px2}} | {{V('p5','W'):px2}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

_(Money paid back to holders is assumed to earn 7% a year after that.)_

**The average hides the shape.** Only {{R('z_up','Base','FY26'):p}} of the futures I count are worth more today than the price. {{R('z_dbl','Base','FY26'):p}} are worth twice the price. {{R('z_half','Base','FY26'):p}} are worth less than half.

{{BUYZONE}}

**What changed.** An outside review moved my value from $4.51 to {{V('val','W'):px2}}. Better odds for the Parkinson's trial, a fuller list of launches and a market price for a win added most. The word is the same. The file review.md has each step.

## The case in five points

1. **The parts are worth more than the price. The company around them is not.** Cash and the three claims at my odds come to {{R('z_cl_cash','Base','FY26'):px2}} a share. Then come the running costs, the closing costs, and years of waiting. That leaves {{V('val','W'):px2}}.
2. **The Parkinson's drug decides most of it.** Without it the shares are worth {{R('z_noro','Base','FY26'):px2}}. If it is approved, {{V('val','Bull'):px2}}.
3. **That drug has missed twice, the second time narrowly.** The last trial had p = 0.066, where 0.05 is the bar. The final trial takes only the patients who did best, and treats them longer. No drug of this kind has met its main goal in five trials.
4. **Novo owes no royalty.** It owes up to $1.08B if sales pass levels that nobody outside knows. A win in the trial pays nothing by itself.
5. **The board could close much of the gap.** If the whole company were surely sold by the middle of 2028, the shares would be worth {{R('z_t_es','Base','FY26'):px2}} today, or {{R('z_t_es15','Base','FY26'):px2}} to {{R('z_t_es10','Base','FY26'):px2}} across the returns buyers may ask.

![From cash to value](charts/parts.png){5.6}

## Where I differ from the market, and why the market may be right

**What today's price needs.** One change at a time.

| The price is fair if | Needed | Mine |
|---|---|---|
| The Parkinson's trial's chance of a win is | {{R('z_need_p_pra','Base','FY26'):p}} | {{K('p_pra'):p}} |
| Or both final trials are this many times likelier | {{R('z_need_both','Base','FY26'):n1}} | 1 |
| Or the Parkinson's drug sells this many times more | {{R('z_need_sales','Base','FY26'):n1}} | 1 |

The heart trial alone cannot do it. Even a certain win gives {{R('z_t_c100','Base','FY26'):px2}}. To enter my start range without the big idea, the Parkinson's odds must be {{R('z_need_top_pra','Base','FY26'):p}}. From {{R('z_need_w_pra','Base','FY26'):p}} on, the price alone would say Watch.

**Consensus.** The average broker target is $21.40, almost three times the price. BofA says sell at $8. Brokers expect revenue of $101M in 2028 and $236M in 2030. I have nothing in either year. My first approval comes in 2031. On losses we are close: $1.02 a share for 2027 against my {{-R('eps','Base','FY27'):px2}}.

**Why the market may be right.**

- **Roche saw all the data and chose to spend.** It shows peak sales above CHF 3B, before any allowance for failure. If an approved drug sells that much, my value is {{R('z_t_rog','Base','FY26'):px2}} and the shares are a buy.
- **The effect seemed to grow with time.** After two years, movement had got worse by 35% less on the drug. That covers only 56% of the patients.
- **Buyers pay more for such claims than I do.** Royalty Pharma paid for a rival's this summer at odds well above mine. And BioArctic, with a claim like Prothena's on Leqembi, was worth about $2.3B three months after its trial won. Half of that plus Prothena's cash would be about $23 a share. That is one case, so it is only a check.
- **One holder with 12.5% keeps buying.** That holder bought 1.86M shares since May at an average of $8.51.

## If the future arrives: the first drug that slows Parkinson's

More than ten million people have Parkinson's. Today's pills treat the signs. Nothing slows the disease. Suppose Roche's drug does, and most people who start to need treatment take it. It would sell $8.0B in 2037. In today's money that is less than Ocrevus sells now, Roche's drip for another brain disease.

| If it happens | |
|---|---|
| Prothena's royalties in 2037 | {{FR('rev'):m}} |
| US patients it takes | about 165,000 |
| Share price in 2037, counting money paid out by then | {{FR('px'):px}} |
| Times your money | {{FR('x'):n}} |
| Return a year | {{FR('ret'):p}} |
| Worth today | {{FR('pv'):px2}} |
| Chance the current price needs | {{FR('odds'):p}} |

**My odds are {{FR('me'):p}}.** Approval has a chance of {{K('p_pra')*K('f_pra'):p}}. A launch this large: one in four, times one in three. The board must not stop first: 80%. And holders must still own the company and the claim in 2037: 48%, going by the 41 companies below. Together that is 0.9%. It is outside my three cases: their largest launch is 40% of this size. The idea lifts my value from {{V('val','W'):px2}} to {{FR('vme'):px2}}. I do not let it earn the word.

## The business

Prothena finds antibodies and lets large companies test and sell them. Its own two lead drugs failed. The first missed in its last heart trial in May 2025. The second, for Alzheimer's, caused brain swelling and was dropped. The board then cut 63% of the staff.

### Roche: Parkinson's

**The drug is prasinezumab.** It binds a protein that clumps in the brain. Roche pays for everything. Prothena can still get up to $290M for filings, approvals and first sales, up to $330M when sales pass set steps, and a royalty.

**How I set {{K('p_pra'):p}}.** I start with doubt and add what the last trial showed.

- **The doubt.** The three other drugs of this kind all missed. That gives a fresh one a chance of {{R('z_r_p0','Base','FY26'):p1}}. Prasinezumab's own two misses are left out here, because its data come next.
- **The data.** For everyone in the last trial the chance is then {{R('z_r_pa','Base','FY26'):p}}. For the group on levodopa it is {{R('z_r_pl','Base','FY26'):p}}. I take the middle. With no doubt at all it would be 58% and 73%.
- **A check.** Of 17 final brain trials that went on after a missed phase 2, four won: {{R('z_r_24','Base','FY26'):p}}. I do not average this in, because the miss would count twice.

The honest range is 20% to 40%: {{R('z_t_p20','Base','FY26'):px2}} to {{R('z_t_p40','Base','FY26'):px2}}. The levodopa group was named in advance. But in the first trial a different group did best, which is a warning sign of luck. After a win the filing passes {{K('f_pra'):p}} of the time.

**What it would sell.** I count patients, not hopes.

| US | Number | Why |
|---|---|---|
| People with Parkinson's | 1,100,000 | Parkinson's Foundation |
| In the first five years | about 400,000 | 90,000 new cases a year |
| On stable pills and fit for a monthly drip | {{K('pra_pat'):n}} | Half of them |
| Who take it | {{K('pra_sh0'):p}}, {{K('pra_sh1'):p}} or {{K('pra_sh2'):p}} | Odds of 5, 4 and 3 in 12 |
| Net price a year | $30,000 | Between today's two Alzheimer's drugs |
| World sales at the peak, 2026 dollars | {{R('z_pk26_pra0','Base','FY26'):m}}, {{R('z_pk26_pra1','Base','FY26'):m}} or {{R('z_pk26_pra2','Base','FY26'):m}} | Other countries add 30% |

The odds follow twelve drugs from the FDA's file of 465 new drugs, 2015 to 2024. Each treats adults with a brain or spinal cord disease that gets steadily worse, and its main trial measured that. Five stayed small. Four are in the middle. Ocrevus, Spinraza and Evrysdi became large. Size is what each has sold, with no forecast. Kisunla still grows fast. If it counts as large, my value is {{R('z_t_kis','Base','FY26'):px2}}.

My large launch reaches about CHF 3B in 2042. Roche's figure is a hope for an approved drug, not a forecast.

**The royalty.** The contract says "high single-digit to high double-digit royalties in the teens". I read that as 8% on the first $500M a year, then 12%, 15% and 18% above $2B. If each step is one or two points lower, my value is {{R('z_t_rlo','Base','FY26'):px2}}. If one or two higher, {{R('z_t_rhi','Base','FY26'):px2}}. I let it run for twelve years, to 2042. The contract is public, but the term and two step-downs are blacked out. If the royalty ends in 2036, my value is {{R('z_t_l36','Base','FY26'):px2}}. If a fifth is cut, {{R('z_t_rcut','Base','FY26'):px2}}. If both, {{R('z_t_l36c','Base','FY26'):px2}}.

**What a win is worth.** I price it as I price a loss: at what a buyer would pay. Royalty Pharma earns low double digits on approved drugs, so I use {{K('fund_won'):p}}. On that day an average Roche claim is worth about {{R('z_day_ro','Base','FY26'):m}}. But holders seldom get all of it. I found 41 companies whose drug a partner sells. Four were bought within three years. Seven sold the claim, all or part, and went on. So after a win my company sells the claim, and its shares trade at {{K('fm'):p}} of the cash, as after a loss. That beats running alone at $48M a year, so the cost after a win hardly matters.

### Novo Nordisk: heart amyloid

**The drug is coramitug.** It should clear a protein that stiffens the heart. All drugs on sale only slow new deposits.

**How I set {{K('p_cor'):p}}.** I average three records. All heart drugs win 55% of final trials. The mid-stage trial won one goal of two, a blood marker, and missed the walk test: that gives 40%. Drugs that clear heart deposits are 0 for 3 in a sister disease, which I read as 20%. Four of five trials in this very disease won, but with drugs that work another way. The fifth tested a drug on top of modern care, as Novo does, and missed.

**The money.** Novo pays only when sales pass steps. I guess the steps at $500M, $1B, $2B, $3B and $5B. AstraZeneca's rival comes about 18 months earlier. I give the second drug a peak of {{R('z_pk26_cor0','Base','FY26'):m}}, {{R('z_pk26_cor1','Base','FY26'):m}} or {{R('z_pk26_cor2','Base','FY26'):m}}. That pays {{R('z_cor_i0','Base','FY26'):m}}, {{R('z_cor_i1','Base','FY26'):m}} or {{R('z_cor_i2','Base','FY26'):m}} in all. If the steps start at half my levels, my value is {{R('z_t_n_lo','Base','FY26'):px2}}. If at double, {{R('z_t_n_hi','Base','FY26'):px2}}.

**A market price to check against.** In July 2026 Royalty Pharma agreed to pay $250M, plus up to $175M more, for 3% to 4% of the rival drug's sales. It says it earns "teens" on drugs in trials. It does not say if that is after the odds of failure, so I use 10% to 15%, middle {{K('fund'):p1}}. At a peak of $4B the price then means odds of {{R('z_rp_od','Base','FY26'):p}} to {{R('z_rp_odb','Base','FY26'):p}}, and {{R('z_rp_lo','Base','FY26'):p}} even at 10%. Mine for the second drug are {{R('z_C','Base','FY26'):p}}, so that buyer is more hopeful. At {{K('fund'):p1}} a buyer would pay about {{R('z_fund_nv','Base','FY26'):m}} today for the Novo claim and {{R('z_fund_ro','Base','FY26'):m}} for the Roche claim, at my odds.

### Bristol Myers: tau

**The drug is moponetug, for Alzheimer's.** The result of a mid-stage trial is due in the first half of 2027. Drugs of this kind are 0 for 7 on the scores that patients feel. Bristol's main goal is a brain scan. I give {{K('p_tau'):p}} for approval, half the usual rate. The result pays nothing by itself. If Bristol goes on, my start range becomes {{R('z_atau_winl','Base','FY26'):px2}} to {{R('z_atau_wint','Base','FY26'):px2}}. If it stops, {{R('z_atau_losel','Base','FY26'):px2}} to {{R('z_atau_loset','Base','FY26'):px2}}.

### Own drugs

One chance in five that a new partner pays $100M by the end of 2029. The sum is the middle of five such deals.

## What the board does with the cash

**What it costs to wait.** Cash costs are about $44M in 2027, $48M in 2028 and $50M in 2029. The last quarter ran at $12.6M before pay in shares. After interest, {{R('z_spent','Base','FY26'):m}} is gone by the results: {{R('z_spentps','Base','FY26'):px2}} a share. The company says its cash lasts beyond 2030. I agree, and that is the problem.

![Cash if the company goes on](charts/cashleft.png){4.2}

**What it has done.** For holders: it cut staff within weeks of the failure, won a vote to free about $480M for payouts, and bought back $26.6M of shares. Against: it used 27% of the buyback, which ends next week. It plans a new trial in 2028. It calls $237.5M of its cash "permanently reinvested" in the US and names no plan to return it.

**What such boards do.** Of 34 US drug companies priced below cash in June 2022, 15 did not work out. Four of the 15 stopped with 40% or more of the cash left: {{R('z_r_box','Base','FY26'):p}}. I use a fifth before the results and a fifth of the rest after a double failure, {{R('z_r_mine','Base','FY26'):p}} in all.

**What holders get.** When a board stopped, they got {{K('pay'):p}} of the last cash, and a paper right to most of what the drugs still bring: I use {{K('cvr'):p}}. When a company went on after a failed final trial, its shares were worth {{K('fm'):p}} of net cash three to six months later, on average over twelve companies with $100M or more. Moving the US cash costs about {{K('mv'):p1}}, from the US tax treaty with Ireland. If the cost were 30%, my value would be {{R('z_t_mv30','Base','FY26'):px2}}.

| If the board surely | Value today |
|---|---|
| Sold the whole company by the middle of 2028 (not in my mix) | {{R('z_t_es','Base','FY26'):px2}} |
| Paid out the cash then and left holders a right to the claims | {{R('z_t_e1','Base','FY26'):px2}} |
| Stopped own research now, at $18M a year | {{R('z_t_lean','Base','FY26'):px2}} |
| **My mix** | **{{V('val','W'):px2}}** |
| Never stopped | {{R('z_t_e0','Base','FY26'):px2}} |

**Stopping pays more than going on**, because the yearly cost ends. I found no list that says how often a board sells a company with live claims, so a sale has no weight in my value. I found no activist.

## Growth, margins and cash

**Growth.** No product, no meaningful growth figure. Revenue was {{ttm:m}} over the last year, and $50M of it was one payment from Novo. In the bull case income is {{R('z_bull_inc2031','Base','FY26'):m}} in 2031 and {{R('z_bull_inc2036','Base','FY26'):m}} in 2036.

**Tax.** Prothena has $1.4B of old Irish losses that never expire. I let income use three quarters of them. After that it pays 12.5%.

**Shares.** There are 10.9M options at an average of $20.98 and 0.9M share units. New awards add 3% a year. The company never needs to sell shares in my paths.

## Valuation and scenarios

I value a tree with 48 ends. The three cases split by what the trials show. Every input is the same in all three. The discount rate is {{K('wacc'):p}}, as for other companies on the list with no product. Trial risk sits in the odds and nowhere else. Cash is discounted at 11% too, though it earns 3.3%. At 5% for cash and costs my value would be {{R('z_t_wc','Base','FY26'):px2}}.

**The sum that ties the big day to today**, without the big idea. In September 2029: {{K('p_pra'):p}} x {{R('z_awinm','Base','FY26'):px2}} after a win plus {{1-K('p_pra'):p}} x {{R('z_alosem','Base','FY26'):px2}} after a loss is {{R('z_ti_day','Base','FY26'):px2}}. Taken back 2.8 years at 11% that is {{R('z_ti_back','Base','FY26'):px2}}. It holds for the four futures in five in which the company is still on its own. In the fifth the board stops first, and that is worth {{R('z_ti_early','Base','FY26'):px2}} today. Together: {{R('z_ti_tot','Base','FY26'):px2}}.

![Value a share today at eight ends](charts/ends.png){5.2}

**Sum of the parts, one share.**

| Part | $ a share | $M |
|---|---|---|
| Cash today | {{R('z_pt_cash','Base','FY26'):px2}} | {{R('z_pm_cash','Base','FY26'):n}} |
| Running the company to the end of 2030 | {{R('z_pt_run','Base','FY26'):px2}} | {{R('z_pm_run','Base','FY26'):n}} |
| Closing costs, and shares below cash after a failure | {{R('z_pt_close','Base','FY26'):px2}} | {{R('z_pm_close','Base','FY26'):n}} |
| Moving US cash | {{R('z_pt_move','Base','FY26'):px2}} | {{R('z_pm_move','Base','FY26'):n}} |
| Share units and new staff awards | {{R('z_pt_rsu','Base','FY26')+R('z_pt_staff','Base','FY26'):px2}} | {{R('z_pm_rsu','Base','FY26')+R('z_pm_staff','Base','FY26'):n}} |
| Waiting | {{R('z_pt_wait','Base','FY26'):px2}} | {{R('z_pm_wait','Base','FY26'):n}} |
| **What is left of the cash** | **{{R('z_pt_box','Base','FY26'):px2}}** | |
| Own drugs | {{R('z_pt_own','Base','FY26'):px2}} | {{R('z_pm_own','Base','FY26'):n}} |
| Bristol, tau | {{R('z_pt_bm','Base','FY26'):px2}} | {{R('z_pm_bm','Base','FY26'):n}} |
| Novo, heart | {{R('z_pt_nv','Base','FY26'):px2}} | {{R('z_pm_nv','Base','FY26'):n}} |
| Roche, Parkinson's | {{R('z_pt_ro','Base','FY26'):px2}} | {{R('z_pm_ro','Base','FY26'):n}} |
| Costs after a win, and the buyer's part | {{R('z_pt_after','Base','FY26'):px2}} | {{R('z_pm_after','Base','FY26'):n}} |
| Chance of being bought after a win | {{R('z_pt_sale','Base','FY26'):px2}} | {{R('z_pm_sale','Base','FY26'):n}} |
| **Value** | **{{V('val','W'):px2}}** | **{{R('z_wm','Base','FY26'):n}}** |

Each line shows what changes when I switch that thing on, in this order.

**What flips the signal.** One change at a time. The last two columns leave out the big idea and look at price alone.

| Change | Weighted | Top of start range | By price alone |
|---|---|---|---|
| Parkinson's trial certain to win | {{R('z_t_p100','Base','FY26'):px2}} | {{R('z_t_p100_t','Base','FY26'):px2}} | Start buying |
| Every approved drug sells like the largest | {{R('z_t_bigall','Base','FY26'):px2}} | {{R('z_t_bigall_t','Base','FY26'):px2}} | Start buying |
| Parkinson's drug sells what Roche shows, if approved | {{R('z_t_rog','Base','FY26'):px2}} | {{R('z_t_rog_t','Base','FY26'):px2}} | Start buying |
| Heart trial certain to win | {{R('z_t_c100','Base','FY26'):px2}} | {{R('z_t_c100_t','Base','FY26'):px2}} | Watch |
| Company surely sold by mid-2028 | {{R('z_t_es','Base','FY26'):px2}} | {{R('z_t_es_t','Base','FY26'):px2}} | Watch |
| Own research stops now | {{R('z_t_lean','Base','FY26'):px2}} | {{R('z_t_lean_t','Base','FY26'):px2}} | Watch |
| Parkinson's trial 40% | {{R('z_t_p40','Base','FY26'):px2}} | {{R('z_t_p40_t','Base','FY26'):px2}} | Watch |
| Discount rate 9% | {{R('z_t_w9','Base','FY26'):px2}} | {{R('z_t_w9_t','Base','FY26'):px2}} | Watch |
| After a win the company is bought half the time | {{R('z_t_qw50','Base','FY26'):px2}} | {{R('z_t_qw50_t','Base','FY26'):px2}} | Too dear |
| **As modelled** | **{{V('val','W'):px2}}** | **{{R('z_ni_hi','Base','FY26'):px2}}** | **Too dear** |
| Roche's royalty cut by a fifth | {{R('z_t_rcut','Base','FY26'):px2}} | {{R('z_t_rcut_t','Base','FY26'):px2}} | Too dear |
| Discount rate 13% | {{R('z_t_w13','Base','FY26'):px2}} | {{R('z_t_w13_t','Base','FY26'):px2}} | Too dear |
| Parkinson's trial 20% | {{R('z_t_p20','Base','FY26'):px2}} | {{R('z_t_p20_t','Base','FY26'):px2}} | Too dear |
| Roche's royalty ends in 2036 | {{R('z_t_l36','Base','FY26'):px2}} | {{R('z_t_l36_t','Base','FY26'):px2}} | Too dear |
| Four bad things: 20%, heart 20%, board never stops, costs a fifth higher | {{R('z_t_bad','Base','FY26'):px2}} | {{R('z_t_bad_t','Base','FY26'):px2}} | Too dear |
| Parkinson's trial certain to fail | {{R('z_t_p0','Base','FY26'):px2}} | {{R('z_t_p0_t','Base','FY26'):px2}} | Too dear |

I also drew eight inputs apart, each low, middle or high. In eight mixes of ten the value lies between {{R('z_s_lo10','Base','FY26'):px2}} and {{R('z_s_hi90','Base','FY26'):px2}}. It passes the price in {{R('z_s_above','Base','FY26'):p1}} of them.

## Catalysts and entry

| When | What | My start range that day, big idea left out |
|---|---|---|
| 31 December 2026 | Buyback ends. A new plan, or silence | |
| First half of 2027 | Tau result from Bristol | {{R('z_atau_winl','Base','FY26'):px2}} to {{R('z_atau_wint','Base','FY26'):px2}}, or {{R('z_atau_losel','Base','FY26'):px2}} to {{R('z_atau_loset','Base','FY26'):px2}} |
| **First half of 2028** | **Amlenetug, a rival drug like Roche's, in a faster disease** | **{{R('z_aaml_winl','Base','FY26'):px2}} to {{R('z_aaml_wint','Base','FY26'):px2}}, or {{R('z_aaml_losel','Base','FY26'):px2}} to {{R('z_aaml_loset','Base','FY26'):px2}}** |
| 2028 | AstraZeneca's rival to the heart drug | {{R('z_acli_winl','Base','FY26'):px2}} to {{R('z_acli_wint','Base','FY26'):px2}}, or {{R('z_acli_losel','Base','FY26'):px2}} to {{R('z_acli_loset','Base','FY26'):px2}} |
| **About September 2029** | **Final Parkinson's trial. The heart trial reports about the same time** | **{{R('z_awinl','Base','FY26'):px2}} to {{R('z_awint','Base','FY26'):px2}}, or {{R('z_alosel','Base','FY26'):px2}} to {{R('z_aloset','Base','FY26'):px2}}** |

The registry gives 30 June 2029 for the main Parkinson's data. I add three months. The rival's result is the first event that could bring my range up to today's price. The trial in 2029 decides.

**What to do.** Nothing at this price. Look again if the shares fall to {{ZV('start',2):px2}}, if the board puts the company up for sale, or after the rival's result in 2028.

## Main risks

**If I am wrong, this is how.** It is October 2029. The Parkinson's trial won with a clear gap. The shares trade at $20, above my range for that day, because buyers see a large launch at once. I gave too much weight to old failures and too little to the fact that Roche saw everything and went on.

**If a buyer today is wrong.** It is early 2030. Both trials missed. The company has about {{R('z_cl','Base','FY26'):m}} left and a new Alzheimer's drug in its first trial. The shares trade at {{R('z_late','Base','FY26'):px2}}. This is the largest single future I count, at {{R('z_spendodds','Base','FY26'):p}}.

**What would change my mind.**

- A sale of the company, or a plan to pay out the cash.
- A sale of part of the Roche royalty for $250M or more.
- Proof in 2028 that a drug of this kind slows a brain disease.

**If you own it, sell** if Roche stops the trial or cuts it short for lack of effect, if yearly cash costs pass $60M with no new partner, if the company buys another drug with its cash, or if the shares pass $12 before the Parkinson's result with no deal behind it.

## What I could not verify

- The sales levels that trigger Novo's payments, the royalty steps, and when Roche's royalty ends or steps down. All are secret. My numbers are guesses that fit the published words and totals.
- Whether Royalty Pharma's "teens" are after the odds of failure.
- The tax cost of moving the US cash, and how far the Irish losses can shelter royalties.
- Most journal papers were read as abstracts, and long filings through a page-reading tool.

**Sources.** Prothena filings and releases, Roche and Novo investor slides, the US trial registry, journal papers, the BIO success-rate report, the Royalty Pharma release of July 2026, and FMP. Links are in the workbook.
