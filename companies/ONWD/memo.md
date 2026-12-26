# ONWARD Medical (ONWD): real help for paralyzed people, but the sales do not cover the costs

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZV('start',0):px2}} to {{ZV('start',2):px2}}** and buy more at **{{ZV('more',0):px2}} to {{ZV('more',2):px2}}**, counting my {{FR('me'):p}} odds of the big idea below. The price is {{price/ZV('start',2):n1}} times the top of the start range. Confidence: medium on the verdict, low on the exact value. Prices as of {{date:d}}.

**A win for the implant trial is not enough. It also takes a buyer.** In my base case the implant sells too little to pay for its own launch. So holders need a larger company to step in. If trial success and approval were certain, my weighted value would be {{R('z_t_win','Base','FY26'):px}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Value if the implant wins | {{R('z_win_be','Base','FY26'):px}} | {{R('z_win','Base','FY26'):px}} | {{R('z_win_bu','Base','FY26'):px}} | {{R('z_win_w','Base','FY26'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**What changed on 26 December 2026.** My value fell from €0.77 to {{V('val','W'):px2}}, and the start-buying range from €0.65-0.94 to {{ZV('start',0):px2}}-{{ZV('start',2):px2}}. The word stays Avoid. Two rules, the same for every company, did this. The larger one takes away €0.03: the sale multiple now comes from what past companies with the same growth and margins sold for. In the bull case that is {{K('x_m','Bull'):n1}} times 2031 sales, where I had a mix of 5 and 9. Bear and base stay a sale or a closing, so multiples do not move them. The other rule takes away €0.01: the 2027 share sale now gets a price on an even path from today's price to the 2031 price of each case. With my old multiples the value is {{R('z_t_ownp','Base','FY26'):px}} and the word is Avoid too. {{HALF}}

**How exact is this?** Not very. I tested 35 single changes. Only one takes the weighted value above the price: a buyer who is certain to come at approval and pays what Edwards paid for Endotronix, a heart sensor maker. That gives {{R('z_t_endo','Base','FY26'):px}}. At the other end, a certain failure gives {{R('z_t_lose','Base','FY26'):px}}.

{{BUYZONE}}

**How to act on it.** Do nothing now. The trial result in December 2027 is the date that matters. If the trial wins, my start-buying range on that day would be about {{R('z_awl','Base','FY26'):px}} to {{R('z_awt','Base','FY26'):px}}, still below today's price. Someone who wants to bet on that day should read "Why the market may be right" first.

## The case in five points

1. **ARC-EX has stopped growing for now.** Units went 70, 89 and 88 in the first three quarters of 2026. The company's "+120%" compares with a year earlier.
2. **Medicare has signaled a price near zero.** Its proposal for a rival of the same type is about $543 over 13 months. ONWARD's home list price is $29,000. One unit costs about €{{R('z_mccost','Base','FY26'):n}} to make.
3. **ARC-IM, the implant, is most of the value.** I give it a {{R('z_p','Base','FY26'):p}} chance of reaching the market in my base case. Sales could start in early 2029 at best.
4. **The sales do not cover the costs.** If the implant wins in my base case, 2031 sales are {{R('z_sl2031','Base','FY26'):m}} and the company still uses {{-R('z_eb2031','Base','FY26'):m}} that year before interest.
5. **So the base case cannot go on alone.** After a win it would need {{R('z_rw28','Base','FY26'):m}} of new money by 2036, or {{R('z_rw28','Base','FY26')/mktcap:n1}} times today's market value. Nobody would pay that for what it earns. It needs a buyer, and I give a good one a {{K('q_to'):p}} chance.

![Value per share by scenario against today's price](charts/value.png){2.8}

## Where I differ from the market, and why the market may be right

**The market's view.** Five brokers follow the shares and all are positive. Their average target is €7.86, from €5.40 to €10.10.

On sales with grants we agree for 2026: they have €9.4M and I have {{R('rev','Base','FY26'):m}}. For 2027 they have €21.8M. I have {{R('rev','Bear','FY27'):m}}, {{R('rev','Base','FY27'):m}} and {{R('rev','Bull','FY27'):m}} in bear, base and bull. For 2026 they have a loss of €0.84 a share and I have {{-R('eps','Base','FY26'):px2}}. For 2027 our losses in euros are about the same. Units have been flat for two quarters, trials at the US veterans' health system (VA) went from 60 to 90 days, and Medicare will not help next year.

**Why the market may be right.**

- **The shares could jump on a trial win, whatever the business is worth.** This is the best argument against me. If a win took the shares back to January's high of {{R('z_jh','Base','FY26'):px}}, and a failure left my failure value, that bet would be worth {{R('z_jhv','Base','FY26'):px}} today. That is more than the price. But it is a bet on what the crowd pays that day. In my base case the shares are worth {{R('z_go28','Base','FY26'):px}} a year later if no buyer comes.
- **What that bet needs.** At my {{R('z_dy_p','Base','FY26'):p}} odds that the trial meets its goals, the shares must reach {{R('z_dy_x','Base','FY26'):px}} that day. The company would be worth about {{R('z_dy_v','Base','FY26'):m}}, or {{R('z_dy_m','Base','FY26'):n1}} times today. At a 76% chance, the share of such trials that get completed, it needs {{R('z_di_x','Base','FY26'):px}}.
- **A buyer could pay up.** A buyer who is certain to come at approval must pay {{R('z_bneed','Base','FY26'):m}} to make today's price fair at my odds, or {{R('z_bneed61','Base','FY26'):m}} at the industry's odds of approval. Edwards paid more for Endotronix: €747M. **So this Avoid is a view that such a buyer is unlikely.**
- **Two holders know the company well.** Ottobock, a German maker of artificial limbs, holds 9.67% and is its main partner. I found no option to buy the rest. EQT put in €25M at €3.00 in April 2026 and joined the board.

**My value is below net cash.** Cash less the new loan is about {{R('z_ncps','Base','FY26'):px}} a share. The company does not plan to hand it back. It spends about €12M a quarter, so most of it is gone before the trial result.

## If the future arrives: electric pulses give paralyzed people back their blood pressure, hands and steps

Suppose the implant works for blood pressure, then for walking and bladder control, and links to a brain implant. By 2038 ONWARD sells {{FR('rev'):m}} a year, what Inspire Medical sold in its eleventh year, at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2038 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs, on top of my three cases | {{FR('odds'):p}} |

**I give it {{FR('me'):p}}.** The implant is approved in {{R('z_p_w','Base','FY26'):p}} of my weighted outcomes. One of eight comparable launches got this big. I halve that, because this story needs more approvals too. The brain link has no approval path or price yet, so it adds nothing of its own. The company put the yearly market for the blood pressure use at €545M in 2021, so this outcome needs several uses. The big idea lifts my weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}.

## The business

ONWARD is a Dutch company with 137 people. It treats spinal cord injury with electric pulses.

### ARC-EX: on sale, small

ARC-EX is a box with skin pads on the neck. It helps hand strength and feeling in people with partial neck-level injury. The US cleared it in December 2024.

**The proof is thin.** In the main trial 72% of people responded. But there was no control group. On a second way of counting, 63% had already responded to rehab alone, and 83% after ARC-EX. The FDA wrote that the design makes it "difficult to differentiate the effects of ongoing rehabilitation".

**Two rivals can now copy it.** ANEUVO and SpineX won US clearance in March and April 2026 on lab tests alone, pointing to ARC-EX.

**Who would still pay if $543 becomes final.** The company does not publish this split, so it is my estimate for the base case.

- **The VA and clinics** buy {{R('va_u','Base','FY27')+R('z_mu_cl27','Base','FY26'):n}} of my {{R('u_all','Base','FY27'):n}} units in 2027. Clinics use their own money and bill existing rehab codes. For the VA I cut the price by {{K('sp_va'):p}}.
- **Private insurers and patients** buy {{R('z_mu_pr27','Base','FY26'):n}} units. I cut this by {{K('sp_pr'):p}}, because many private plans start from the Medicare rate.
- **Medicare** buys none in 2027. By 2031 I count {{R('z_mu_mc31','Base','FY26'):n}} units, from my {{K('mc_p'):p}} odds of a better price.
- **The final Medicare decision is not out.** I looked again and did not find it. I expect it in January or February 2027.
- **Final decisions rarely move.** FSYX, an eye pump, went from $9,419 to $14,202 after its maker showed paid invoices. That is the route for ONWARD, and I use that price if Medicare changes its mind.
- **What it is worth.** If $543 stands for good, my weighted value is {{R('z_t_mc0','Base','FY26'):px}}. If Medicare pays a workable price for certain, it is {{R('z_t_mc1','Base','FY26'):px}}. My value counts a mix of both.
- **Repeat income.** None is disclosed, so I count none. At €1,000 a year for each unit in use, the value is {{R('z_t_rep','Base','FY26'):px}}.

Lifeward is the warning. Its walking device has had a Medicare price of about $91,000 since April 2024 (press report), and total sales still fell to $22M in 2025.

### ARC-IM: the implant that decides the case

ARC-IM is implanted by the spine and steadies blood pressure. In one survey, 78% of people with neck-level injury had been told they have the problem and 28% were treated. No approved implant exists for it.

**The trial is properly blinded.** It compares treatment with sham in 60 people. On 3 December, 34 had joined. **Spring 2027 is not a verdict.** That check only decides whether the trial stops at 60 or grows to 112. The main results are due in December 2027.

**What it must show.** The trial has two effectiveness goals and a safety check. At three months, more people must report a clear drop in low-pressure symptoms, by at least 6 points on a questionnaire. And their blood pressure must rise by at least 10 points with the device on, compared with off. The symptom goal is the hard one.

**How I set the odds.** The industry rate from a pivotal device trial to US approval is 60.9%. That study treats every completed trial as a success, so it runs high. A second check: 17 of 54 key trials behind new types of device missed a main goal, and those devices still reached the market. I go below the industry rate in two of three cases. The evidence so far is 14 people with no control group. And in 2026 a drug raised blood pressure in a similar illness and still missed its symptom goal.

| ARC-IM | Bear | Base | Bull |
|---|---|---|---|
| Trial meets its goals | {{K('p1','Bear'):p}} | {{K('p1'):p}} | {{K('p1','Bull'):p}} |
| Approval after that | {{K('p2','Bear'):p}} | {{K('p2'):p}} | {{K('p2','Bull'):p}} |
| Reaches the market | {{R('z_p_be','Base','FY26'):p}} | {{R('z_p','Base','FY26'):p}} | {{R('z_p_bu','Base','FY26'):p}} |
| First sales | 2030 | Mid-2029 | Early 2029 |
| Average price in the US | €{{K('im_px','Bear')*1000:n}} | €{{K('im_px')*1000:n}} | €{{K('im_px','Bull')*1000:n}} |
| US implants in 2031 | {{R('im_us','Bear','FY31'):n}} | {{R('im_us','Base','FY31'):n}} | {{R('im_us','Bull','FY31'):n}} |
| US implants in 2036 | {{R('im_us','Bear','FY36'):n}} | {{R('im_us','Base','FY36'):n}} | {{R('im_us','Bull','FY36'):n}} |
| US implants by 2036, share of the Americans treated today | {{R('z_pen_be','Base','FY26'):p}} | {{R('z_pen','Base','FY26'):p}} | {{R('z_pen_bu','Base','FY26'):p}} |

At the industry rate in every case, the weighted value is {{R('z_t_br','Base','FY26'):px}}. About {{R('z_pool','Base','FY26'):n}} Americans are treated for this problem today, so my bull case needs more than one in four of them to choose spine surgery.

**The price needs help from Medicare.** In 2026 Medicare pays a hospital $31,526 for this step, and $25,552 of that is meant for the device. That is about €23,900. CVRx, which sells a heart failure implant, won an extra payment of up to $35,000 for its device, then a $45,000 payment class. I give ONWARD a {{K('q_pay','Bear'):p}}, {{K('q_pay'):p}} and {{K('q_pay','Bull'):p}} chance of the same. With no extra payment at all, the weighted value is {{R('z_t_nopay','Base','FY26'):px}}.


### How comparable launches went

| Launch | Year 5 sales | Latest year | Ever in profit? |
|---|---|---|---|
| Inspire (sleep apnea) | $82M | $912M, year 11 | Yes, from year 10 |
| Nevro (pain) | $362M | $409M, year 9 | One small year. Sold for about $250M |
| Axonics (bladder) | Bought, above $366M | $366M, year 4 | No. Bought for $3.7B |
| CVRx (heart failure) | $51M | $57M, year 6 | No |
| NeuroPace (epilepsy) | $29M | $100M, year 12 | No |
| BrainsWay (depression) | $16M | $41M, year 11 | Just, in year 11 |
| Ekso (spinal injury) | $11M | $13M, year 9 | No |
| Lifeward (spinal injury) | $5M | $22M, year 11 | No |

**Two of eight** passed $300M by year 4. Both sold into markets that larger companies had already built. **Of the other six, one** passed $100M by year 10: Inspire. **The two that sell to people with spinal injury never passed $26M.**

In its fifth year, my ARC-IM sells ${{R('z_im33_be','Base','FY26'):n}}M in bear, ${{R('z_im33','Base','FY26'):n}}M in base and ${{R('z_im33_bu','Base','FY26'):n}}M in bull. The middle launch sold about ${{R('z_med5','Base','FY26'):n}}M. So my base is below the middle, because the pool of patients is small. My bull matches Inspire.

**Are my costs fair?** CVRx spent $76M to sell $39M, and NeuroPace $43M to sell $41M. My base spends ${{R('z_c33','Base','FY26'):n}}M on ${{R('z_s33','Base','FY26'):n}}M in 2033. If the implant launch team cost 50% more, the weighted value would be {{R('z_t_im15','Base','FY26'):px}}.

![ARC-IM if approved, against earlier device launches](charts/launches.png){3.3}

## Would a buyer come?

| Bought around US approval | Price for 100%, with later payments | What the buyer had before |
|---|---|---|
| Endotronix, by Edwards, 2024 | $799M | A paid option |
| CardioMEMS, by St. Jude, 2014 | $425M | 19% and an option |
| Spinal Modulation, by St. Jude, 2015 | $405M, of which $214M up front | 19% and an option |
| ImThera, by LivaNova, 2018 | $217M, of which $91M up front | 14% |

- **Most find no buyer that early.** I found 14 makers of implants with a US approval or a deal near one. Four were bought by two years after approval. The other ten had to go on alone.
- **What happened to those ten.** Axonics sold for $3.7B and Nevro for $250M, after passing $360M of sales. Nuvectra went bankrupt. EnteroMedics had stopped marketing its device by 2018. CVRx and NeuroPace are still alone and still lose money.
- **What I use.** The chance of a buyer at approval is {{K('q_to','Bear'):p}}, {{K('q_to'):p}} and {{K('q_to','Bull'):p}}. The buyer pays {{K('bp','Bear'):m}}, {{K('bp'):m}} and {{K('bp','Bull'):m}} for the business: the lowest up-front price, the middle and the highest of the four deals.
- **If no such buyer comes.** The bull case goes on alone. Bear and base cannot. They have an even chance of a cheap sale, at what Bioness fetched in 2021 (up to €86M). Otherwise the company closes.

## Growth, margins and cash

| Base case, if it carries on in both futures | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| ARC-EX sales | {{HA('Revenue: ARC-EX product sales','2025-12-31'):m}} | {{R('rev_ex','Base','FY26'):m}} | {{R('rev_ex','Base','FY27'):m}} | {{R('rev_ex','Base','FY28'):m}} | {{R('rev_ex','Base','FY31'):m}} | {{R('rev_ex','Base','FY36'):m}} |
| ARC-IM sales | n/a | €0M | €0M | €0M | {{R('rev_im','Base','FY31'):m}} | {{R('rev_im','Base','FY36'):m}} |
| Operating income | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

No real year will look like this. It mixes a future with the implant and one without. In my value the base company is sold or closed by mid-2029, not run for ten years.

**The growth test.** ARC-EX grows {{R('z_gex','Base','FY26'):p}} a year to 2031 in base and {{R('z_gex_bu','Base','FY26'):p}} in bull. The bull case passes the 15% floor for this list easily, because it starts from almost nothing. What counts is the size:

| If the implant wins | Bear | Base | Bull |
|---|---|---|---|
| Product sales 2031 | {{R('z_sl2031_be','Base','FY26'):m}} | {{R('z_sl2031','Base','FY26'):m}} | {{R('z_sl2031_bu','Base','FY26'):m}} |
| Cash operating result 2031 | {{R('z_eb2031_be','Base','FY26'):m}} | {{R('z_eb2031','Base','FY26'):m}} | {{R('z_eb2031_bu','Base','FY26'):m}} |
| Product sales 2036 | {{R('z_sl2036_be','Base','FY26'):m}} | {{R('z_sl2036','Base','FY26'):m}} | {{R('z_sl2036_bu','Base','FY26'):m}} |
| Cash operating result 2036 | {{R('z_eb2036_be','Base','FY26'):m}} | {{R('z_eb2036','Base','FY26'):m}} | {{R('z_eb2036_bu','Base','FY26'):m}} |

**Cash.** ONWARD held €73.4M on 30 September, of which €20M is a new loan. That leaves about €53M. The third quarter used €8.1M as reported, or about €12M without the gain from changing lenders. Without new shares, my base cash is {{R('z_run27','Base','FY26'):m}} at the end of 2027 and runs out in mid-2028. The company says the first quarter of 2028.

### What new shares cost you

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Shares at end 2027 (today {{shares:n}}M) | {{R('z_n27_be','Base','FY26'):n}}M | {{R('z_n27','Base','FY26'):n}}M | {{R('z_n27_bu','Base','FY26'):n}}M | {{R('z_n27_w','Base','FY26'):n}}M |
| New money needed from 2028 to go on alone | {{R('z_rw28_be','Base','FY26'):m}} | {{R('z_rw28','Base','FY26'):m}} | {{R('z_rw28_bu','Base','FY26'):m}} | |
| Can it raise that at its own value? | No | No | Yes, {{R('z_n36_bu','Base','FY26'):n}}M shares by 2036 | |
| Value with no new shares | {{R('z_nd_be','Base','FY26'):px}} | {{R('z_nd','Base','FY26'):px}} | {{R('z_nd_bu','Base','FY26'):px}} | {{R('z_nd_w','Base','FY26'):px}} |
| Value as modeled | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |

The "no new shares" line pretends that new money arrives as a gift. Even so, it is under the price. New shares cost holders {{R('z_ds_w','Base','FY26'):p}} of the weighted value.

- **The next sale.** I assume a sale in 2027, before the trial result, at a share price of {{price*K('px27','Bear'):px}} in bear, {{price*K('px27','Base'):px}} in base and {{price*K('px27','Bull'):px}} in bull. That is one step of five from today's price to my 2031 price for the case. Buyers then pay {{K('disc','Bear'):p}}, {{K('disc','Base'):p}} and {{K('disc','Bull'):p}} less, fees included, as in ONWARD's own past sales. At €1.00 a share after costs in every case my weighted value is {{R('z_t_p1','Base','FY26'):px}}, and at €3.00 it is {{R('z_t_p3','Base','FY26'):px}}. In every case it needs more shares than the roughly 24.6M still authorized, so holders would have to vote.
- **The loan.** BlackRock's Kreos fund can turn half of the €20M, plus its interest, into shares. **I could not find the conversion price or any warrants.** I use €3.90, which is 30% above the April sale. The fund set the same premium for Scancell in September 2026. At €2.00 my weighted value is {{R('z_t_cp2','Base','FY26'):px2}} instead of {{V('val','W'):px2}}, with about {{R('z_cvhi','Base','FY26'):n1}}M new shares. It matters little, because the shares are above that price only if a buyer comes. The lender may convert on the day of a win, and I count that half once.

## Valuation and scenarios

Each case splits into two futures from 2028, one where the implant wins and one where it fails.

- **One share price path in each case.** New shares are sold on that path. After the trial result it is what the case is worth, and a buyer pays at least that.
- **If the implant wins,** a buyer may come at approval. If not, the board takes the best route left: going on alone, a cheap sale, or closing.
- **If it fails,** nobody would buy new shares in a company worth more closed. So it closes, three times in four at once and otherwise a year later. Closing costs {{K('wu_c'):m}}, and the lender is paid first.

| | What happens | If it wins | If it fails |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | $543 stands and rivals cut prices. ARC-EX peaks in 2026. A win leads to a cheap sale or closure | {{R('z_win_be','Base','FY26'):px}} | {{R('z_lose_be','Base','FY26'):px}} |
| Base ({{V('prob','Base'):p}}) | ARC-EX levels off near {{R('z_ex2031','Base','FY26'):m}} a year, mostly from the VA and clinics. The implant sells less than the middle of earlier launches, so all depends on a buyer | {{R('z_win','Base','FY26'):px}} | {{R('z_lose','Base','FY26'):px}} |
| Bull ({{V('prob','Bull'):p}}) | All VA centers order, insurers write policies, and the implant matches Inspire's first five years. Half the time a buyer pays the top price at approval | {{R('z_win_bu','Base','FY26'):px}} | {{R('z_lose_bu','Base','FY26'):px}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: units are already flat, both rivals are cleared, and both earlier companies that sold to people with spinal injury stayed tiny. Bull at {{V('prob','Bull'):p}}: one in six launches into a new market did as well.

The discount rate is {{K('wacc'):p}}. If the bull company goes on alone, I value it in 2031. Half the time a buyer pays {{K('x_b','Bull'):n1}} times sales. Otherwise I average the same multiple with what the business earns later. The multiple is what past companies with this growth and gross margin sold for, times 0.79, because six device makers sell far below that today. At 9 times sales, as for Axonics and Nalu, the weighted value would be {{R('z_t_b9','Base','FY26'):px}}.

**Two views of 2036.** In base the business would be worth {{R('z_tva','Base','FY26'):m}} by what it earns after 2036, but {{R('z_tvb','Base','FY26'):m}} at {{K('ms_s'):n1}} times sales. It still loses money that year, so the two differ. Neither covers the money needed to get there.

**Why the range uses multiples.** Most of the value is a sale price in 2028, so the discount rate barely moves it: {{R('z_t_r14','Base','FY26'):px}} at 14% and {{R('z_t_r10','Base','FY26'):px}} at 10%. That would make the range look far too exact. I move the deal prices and multiples instead.

**What moves the weighted value of {{V('val','W'):px}}.** Each line is one change to the whole model.

| Change | Weighted | Bull |
|---|---|---|
| The implant wins for certain | {{R('z_t_win','Base','FY26'):px}} | {{R('z_t_win_bu','Base','FY26'):px}} |
| The implant fails for certain | {{R('z_t_lose','Base','FY26'):px}} | {{R('z_t_lose_bu','Base','FY26'):px}} |
| A buyer always comes at approval, at each case's price | {{R('z_t_buy','Base','FY26'):px}} | {{R('z_t_buy_bu','Base','FY26'):px}} |
| No buyer at approval, ever | {{R('z_t_nob','Base','FY26'):px}} | {{R('z_t_nob_bu','Base','FY26'):px}} |
| A buyer always comes and pays €400M | {{R('z_t_b400','Base','FY26'):px}} | {{R('z_t_b400_bu','Base','FY26'):px}} |
| Twice the implants | {{R('z_t_imx','Base','FY26'):px}} | {{R('z_t_imx_bu','Base','FY26'):px}} |
| Twice the ARC-EX units from 2027 | {{R('z_t_ex2','Base','FY26'):px}} | {{R('z_t_ex2_bu','Base','FY26'):px}} |
| 2027 share sale at €1.00 after costs | {{R('z_t_p1','Base','FY26'):px}} | {{R('z_t_p1_bu','Base','FY26'):px}} |

A certain win, twice the implants and 50% higher deal prices, all at once, give {{R('z_t_all','Base','FY26'):px}}.

## Catalysts and entry

| When | What | What it could change |
|---|---|---|
| January or February 2027 (est.) | Final Medicare code and price | {{R('z_t_mc0','Base','FY26'):px}} if $543 stands for good, {{R('z_t_mc1','Base','FY26'):px}} if it is workable |
| About March 2027 | Fourth quarter units | My base needs about 101 units and €2.4M of product sales. The third quarter had 88 |
| Spring 2027 | Trial size check | 60 or 112 people. Not a result |
| December 2027 | Main implant results | {{R('z_t_win','Base','FY26'):px}} or {{R('z_t_lose','Base','FY26'):px}} once approval is also known |
| Any time | A device maker takes an option to buy the company | The chance of a buyer. It is {{R('z_t_buy','Base','FY26'):px}} if one is certain |

The shares are down 55% in a year and 58% from the January high. They rose 56% in the last month, with a 35% jump on 4 December. I found no news to explain it. Only about €0.6M of shares trade a day, so a large order moves the price.

## Main risks

**If I am wrong, this is how.** It is January 2028 and the shares are at €5. The trial met both its goals, the drop in symptoms was large, and a bigger device maker is said to be interested. A sale above €600M looks possible. I thought that unlikely.

**If a buyer today is wrong.** It is late 2027. Medicare kept $543, units never passed 100 a quarter, and the company sold a flood of new shares at under €1. Then the implant raised blood pressure but patients did not feel better.

**What would change my mind.**

- An option for Ottobock or another device maker to buy the company.
- Units above 120 a quarter for two quarters, with sales per unit steady above €22,000.
- A final Medicare price above about $14,000, or real repeat income in the accounts.
- After a trial win, paid implants that run well above my base of {{R('im_us','Base','FY30')+R('im_eu','Base','FY30'):n}} in 2030.

**If you own it, sell** if the company sells shares at an issue price below €1.20, before costs, if units fall for two quarters in a row, or if the trial grows to 112 people without new funding in place.

## What I could not verify

- The final Medicare decision, the loan's conversion price and any warrants.
- Boston Scientific's price for Relievant, about $850M in the press. I do not use it.
- Who buys the units. Repeat income, loan covenants, and the milestones for the other €30M.

**Sources.** Company reports filed with the Dutch regulator (AFM), company calls, FDA, the US trial registry, Medicare files and US company filings. Links are in data/research.md.
