# S.Biomedics (304360): new brain cells for Parkinson's, tried in twelve people

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p1}} odds of the big idea below. The price is {{price/ZV('start',2):n1}} times the top of the start range. Confidence: medium on the verdict, low on the exact value. Prices as of {{date:d}}.

**This is a one in ten bet, and the price asks for much better odds.** If the drug, TED-A9, reaches the market, my value is {{R('z_win_w','Base','FY26'):px}} a share. If it does not, {{R('z_lose_w','Base','FY26'):px}}. I put the chance at {{R('z_p_mkt_w','Base','FY26'):p1}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Chance TED-A9 reaches the market | {{R('z_p_mkt_be','Base','FY26'):p1}} | {{R('z_p_mkt','Base','FY26'):p1}} | {{R('z_p_mkt_bu','Base','FY26'):p1}} | {{R('z_p_mkt_w','Base','FY26'):p1}} |
| Value if it does | Never does | {{R('z_win','Base','FY26'):px}} | {{R('z_win_bu','Base','FY26'):px}} | {{R('z_win_w','Base','FY26'):px}} |
| Value if it does not | {{R('z_lose_be','Base','FY26'):px}} | {{R('z_lose','Base','FY26'):px}} | {{R('z_lose_bu','Base','FY26'):px}} | {{R('z_lose_w','Base','FY26'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

Each column ties: chance times the first value, plus the rest times the second, gives the value today. In the last column the wins are averaged by each case's own chance. So bear drops out of "if it does".

**How exact is this?** Not at all exact. I tested 39 changes. Three lift my value above the price, and all three assume approval is certain. The table "What would flip the signal" lists them. At the ₩20,350 quoted for 24 December the verdict is the same.

{{BUYZONE}}

**How to act on it.** Do nothing now. The date that matters is early 2029, when a rival, BlueRock, reports the first large controlled trial of this kind of cell. If BlueRock wins, my start range that day is about {{R('z_ab_low','Base','FY26'):r}} to {{R('z_ab_top','Base','FY26'):r}}. That ends {{1-R('z_ab_top','Base','FY26')/price:p}} below today's price, so the event does not earn a Watch. The call is close, and a few of my inputs decide it. See "The day after a BlueRock win". I put the odds of getting that far at {{R('z_p_ab_w','Base','FY26'):p}}. After a miss the range is {{R('z_am_low','Base','FY26'):r}} to {{R('z_am_top','Base','FY26'):r}}.

## The case in five points

1. **The proof is twelve patients and no control group.** At 24 months the high dose group gained 18.5 points on a movement score. An earlier cell product, Spheramine, gained 48% in an open trial. Then it did no better than fake surgery.
2. **The US trial has not started.** The company said it would file by the end of 2025, then mid-2026, then autumn. Now it says the first quarter of 2027. Two brokers put the cost at about ₩150B. That is {{150000/mktcap:p}} of today's market value.
3. **The market is small.** Japan forecasts 133 patients a year at the peak for the first such product. The company's listing plan works out at about 5,800.
4. **Finishing the trial alone does not pay in my base case.** The rest of the trial costs more than the company's part of the drug is worth. It needs a partner, and none has come. A buyer would pay almost nothing there either.
5. **The business that makes the sales mostly belongs to others.** Skin fillers are 99.9% of sales. Outsiders own 57.57% of the filler company. The shareholders' part is worth about {{R('z_stk','Base','FY26'):px}} a share.

![Worth today per share, by what happens](charts/futures.png){5.0}

## Where I differ from the market, and why the market may be right

**The market's view.** I found forecasts from two brokers. DS Investment & Securities says Buy, with a target of ₩65,000. For 2026 sales, one has ₩17.0B and the other ₩19.4B. I have {{R('rev','Base','FY26'):m}}. For the 2026 operating loss they have ₩8.0B and ₩17.2B. I have {{-R('ebit','Base','FY26'):m}}. Nine months alone lost ₩9.5B, so the first is out of date.

**The gap is patients, not odds.** DS gives TED-A9 a 12% chance in the US. I have {{R('z_p_all_w','Base','FY26'):p}} before money and {{R('z_p_mkt_w','Base','FY26'):p}} after it. But it has about 7,000 patients a year in 2043. My base has {{R('z_ptpk','Base','FY26'):n}} at the peak and my bull {{R('z_ptpk_bu','Base','FY26'):n}}. With their patients and prices in my model, the weighted value is {{R('z_t_ds','Base','FY26'):px}}. DS also divides by 12.2M shares. That is fewer than exist today, with no new ones for the trial.

**Why the market may be right.**

- **The rivals are priced the same way.** The market pays about US${{R('z_mus','Base','FY26'):n}}M for TED-A9 after cash and fillers. It pays about US${{R('z_asp','Base','FY26'):n}}M for Aspen Neuroscience, a US rival with 15 patients and a US speed label. Next to Aspen, S.Biomedics is not dear. My view is that both are.
- **A buyer could pay up.** Suppose the US trial starts, BlueRock wins, and a buyer then comes for certain. A price of about US${{R('z_nbpbu','Base','FY26'):n}}M makes today's shares fair. ViaCyte, a follower in diabetes cells, fetched US$320M. **So this Avoid rests on two views: BlueRock will probably miss, and a buyer will probably not come.** At my odds of a BlueRock win the buyer would have to pay US${{R('z_nbpu','Base','FY26')/1000:n1}}B.
- **The shares could jump on news.** They reached ₩42,600 in January. If a BlueRock win took them back there, and a miss left my value, that bet is worth {{R('z_d_j','Base','FY26'):px}} today. To earn 12% a year, the shares must reach {{R('z_d_x','Base','FY26'):px}} that day. The company would be worth about US${{R('z_d_u','Base','FY26')/1000:n1}}B.

**What my value rests on.** The listed company has {{R('z_ow_pc','Base','FY26'):m}} of cash. After paying back its convertible bonds it has {{R('z_ow_net','Base','FY26'):m}}, or {{R('z_ncp','Base','FY26'):px}} a share.

## If the future arrives: one operation that replaces the brain cells Parkinson's destroys

Suppose TED-A9 beats fake surgery and becomes the standard second step when pills stop working. About 5,800 people a year have it, at Japan's price of US$341,000. That is sales of {{FR('rev')/1000000:n1}} trillion won at a {{FR('mg'):p}} margin, fifteen years from now.

| If it happens | |
|---|---|
| Share price in 2041 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs, on top of my three cases | {{FR('odds'):p}} |

**I give it {{FR('me'):p1}}.** That is my {{R('z_p_mkt_w','Base','FY26'):p1}} chance of reaching the market, times one in nine. The only official forecast is for 133 patients a year in Japan. In the US about 5,100 people got a brain stimulator for Parkinson's in 2019. The big idea lifts my weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}.

## The business

### TED-A9: what is known

TED-A9 is a batch of young nerve cells that make dopamine, the chemical that Parkinson's patients lack. Surgeons place them in the brain once. They come from one line of embryonic stem cells, so one factory can supply everyone.

**What the trial showed.** Twelve patients at one hospital, six on each dose.

| At 24 months | Low dose | High dose |
|---|---|---|
| Movement score without other drugs, before and after (lower is better) | 61.0 to 46.0 | 57.7 to 39.2 |
| Dopamine scan of the treated area | -0.9% | +20.9% |
| Patients still in the average | 5 of 6, one had died | 6 |

- **The averages mix different groups.** One low-dose patient died before 24 months. The company says the drug was not the cause and gives no cause. So the first number counts six people and the last counts five.
- **The low dose is a warning.** Those patients gained 15 points while the scan did not move. That is what a placebo effect would look like.
- **The high dose is the good sign.** The scan rose and the gain grew with time. None of the fake surgery groups I found gained 18.5 points.
- **Like cells have done harm.** In a trial of similar cells led from Lund in Sweden, the high-dose group got worse by 9 points at 12 months.

![Past trials: treated patients against fake surgery](charts/evidence.png){4.8}

**How I set the odds.** Eight trials have put cells, genes or proteins into the brain for Parkinson's and compared them with fake surgery. One won, and that product is still not approved 15 years later. A brain procedure can win: focused ultrasound, which destroys a spot of tissue, beat a fake one in 94 patients and is approved. It is a different kind of treatment.

| Step, each used once | Bear | Base | Bull | What it rests on |
|---|---|---|---|---|
| The US trial starts | {{K('p_go','Bear'):p}} | {{K('p_go'):p}} | {{K('p_go','Bull'):p}} | No base rate found. The filing has slipped three times |
| BlueRock's trial wins | {{K('p_br','Bear'):p}} | {{K('p_br'):p}} | {{K('p_br','Bull'):p}} | Base is the middle of one in eight and 59% |
| TED-A9's trial then wins | {{K('p_ted','Bear'):p}} | {{K('p_ted'):p}} | {{K('p_ted','Bull'):p}} | 59% of nerve drugs win Phase 3 when money does not stop them |
| It is approved | {{K('p_ap','Bear'):p}} | {{K('p_ap'):p}} | {{K('p_ap','Bull'):p}} | 86.7% for nerve drugs |
| **Before money** | {{R('z_p_all_be','Base','FY26'):p1}} | {{R('z_p_all','Base','FY26'):p1}} | {{R('z_p_all_bu','Base','FY26'):p1}} | {{R('z_p_all_w','Base','FY26'):p1}} weighted. A typical nerve drug: {{R('z_typ','Base','FY26'):p1}} |
| Somebody pays to finish | {{R('z_p_pay_be','Base','FY26'):p}} | {{R('z_p_pay','Base','FY26'):p}} | {{R('z_p_pay_bu','Base','FY26'):p}} | From the model. A typical nerve drug: {{R('z_typm','Base','FY26'):p}} |
| **The odds my value uses** | {{R('z_p_mkt_be','Base','FY26'):p1}} | {{R('z_p_mkt','Base','FY26'):p1}} | {{R('z_p_mkt_bu','Base','FY26'):p1}} | {{R('z_p_mkt_w','Base','FY26'):p1}} weighted. Published for nerve drugs: 12.3% |

**Money is a step of its own.** The published 12.3% already counts drugs that were dropped for commercial reasons, about one failure in five in late trials. I take those out of the trial steps and put money back at the end. A typical nerve drug run through this chain gives 12.3% again. TED-A9 ends a little lower, because its owner is small and has no partner.

If both trials get only the one in eight odds of the past, my value is {{R('z_t_sham','Base','FY26'):px}}. With the odds of a typical nerve drug it is {{R('z_t_typ','Base','FY26'):px}}. At the gene therapy rate it is {{R('z_t_gene','Base','FY26'):px}}.

**Why BlueRock comes first.** It has 102 patients, two in three treated and the rest given fake surgery. It should finish its main count in October 2028. If it misses, I assume nobody pays to finish TED-A9, so its chance falls to zero. Almost all my value leans on this one trial. If BlueRock's chance is 25% in every case the value is {{R('z_t_br25','Base','FY26'):px}}. At 50% it is {{R('z_t_br50','Base','FY26'):px}}. If it is sure to miss, {{R('z_t_lose','Base','FY26'):px}}.

### The path to market

- **US.** Filing by the first quarter of 2027, says the company. The plan is 111 patients with a control group. It has not said if the control is fake surgery, and the trial was not on the US register on 24 December. What holds up the filing is proof that cells made in Paju, Korea, match the product finished in the US.
- **Cost.** The company has not published one. DS and the Korea IR Council both say about ₩150B over four years. I use {{R('z_tri_be','Base','FY26'):m}}, {{R('z_tri','Base','FY26'):m}} and {{R('z_tri_bu','Base','FY26'):m}}, including the filing for approval. My base works out at US${{R('z_tripp','Base','FY26'):n1}}M a patient.
- **Who pays.** Shareholders pay until BlueRock reports. Then a partner may. The listing plan had a licence deal in 2025. None came.
- **Korea's early approval.** I give a small early income a {{K('p_ear','Bear'):p}}, {{K('p_ear'):p}} and {{K('p_ear','Bull'):p}} chance. After the rule changed in 2016, three cell companies tried and failed. The regulator refused JointStem twice, although its Phase 3 met its goal. A court overturned that in July 2026 and the regulator appealed. New rules in 2026 let hospitals treat a few patients for a fee. The first was 15 patients at ₩76M each. Without any of this my value is {{R('z_t_noear','Base','FY26'):px}}.

| Dates I use | Bear | Base | Bull |
|---|---|---|---|
| US trial cleared to start | Early 2028 | Second half of 2027 | First half of 2027 |
| Trial result | During 2032 | During 2031 | During 2031 |
| Decision | During 2033 | End of 2032 | Mid-2032 |
| First full year on sale | From 2034 | From 2033 | From 2033 |

### Who would really have the surgery?

I start from Japan's forecast for Amchepry, the first product of this kind on sale: 133 patients a year at the peak, at about US$341,000 each. Scaled by people with Parkinson's, that is {{R('z_sc1','Base','FY26'):n}} a year in the US and {{R('z_sck1','Base','FY26'):n}} in Korea. That is my bear case. DS calls 2,000 a year in the US realistic early on, with 600 in Japan and 300 in Korea. That is my bull. Base is the middle, by ratio. For scale, about 5,100 Americans with Parkinson's got a brain stimulator in 2019.

| If TED-A9 is approved | Bear | Base | Bull |
|---|---|---|---|
| US patients at the peak, all makers | {{R('z_uspk_be','Base','FY26'):n}} | {{R('z_uspk','Base','FY26'):n}} | {{R('z_uspk_bu','Base','FY26'):n}} |
| As a share of US stimulator surgery in 2019 | {{R('z_ussh_be','Base','FY26'):p}} | {{R('z_ussh','Base','FY26'):p}} | {{R('z_ussh_bu','Base','FY26'):p}} |
| TED-A9's share, US and Europe | {{K('s_us','Bear'):p}} | {{K('s_us'):p}} | {{K('s_us','Bull'):p}} |
| TED-A9's share, Japan | {{K('s_jp','Bear'):p}} | {{K('s_jp'):p}} | {{K('s_jp','Bull'):p}} |
| TED-A9's share, Korea | {{K('s_kr','Bear'):p}} | {{K('s_kr'):p}} | {{K('s_kr','Bull'):p}} |
| Price in the US, in US dollars | $180,000 | $250,000 | $341,000 |
| TED-A9 patients in 2036: US | {{R('z_pus_be','Base','FY26'):n}} | {{R('z_pus','Base','FY26'):n}} | {{R('z_pus_bu','Base','FY26'):n}} |
| Europe | {{R('z_peu_be','Base','FY26'):n}} | {{R('z_peu','Base','FY26'):n}} | {{R('z_peu_bu','Base','FY26'):n}} |
| Japan | {{R('z_pjp_be','Base','FY26'):n}} | {{R('z_pjp','Base','FY26'):n}} | {{R('z_pjp_bu','Base','FY26'):n}} |
| Korea | {{R('z_pkr_be','Base','FY26'):n}} | {{R('z_pkr','Base','FY26'):n}} | {{R('z_pkr_bu','Base','FY26'):n}} |
| Patients at the peak, about 2046 | {{R('z_ptpk_be','Base','FY26'):n}} | {{R('z_ptpk','Base','FY26'):n}} | {{R('z_ptpk_bu','Base','FY26'):n}} |
| Sales at the peak, whoever sells | {{R('z_slpk_be','Base','FY26'):m}} | {{R('z_slpk','Base','FY26'):m}} | {{R('z_slpk_bu','Base','FY26'):m}} |

- **TED-A9 would arrive late.** BlueRock is about three years ahead. Aspen plans its Phase 3 for late 2027 and XellSmart is in Phase 2 in China. Sumitomo is on sale in Japan. In one study of drug launches, the third to arrive peaked 18 points of share below the second.
- **Nobody else gives a forecast for BlueRock.** Bayer publishes no patient or sales number, and I found no consensus.
- **My bull goes beyond the listing plan,** which had US$784M a year in 2035. By 2046 it has more Americans getting cell surgery than got stimulators in 2019.
- **Growth and selling costs follow real launches.** Eight implants and cell products grew {{R('z_gmed','Base','FY26'):p}} a year in the middle between about year five and year ten. My base does the same, and my bull matches the second best. Five sellers of such products spend {{R('z_ovmin','Base','FY26'):p}} to {{R('z_ovmax','Base','FY26'):p}} of sales on overhead. My bull has {{R('z_s36s_bu','Base','FY26'):p}} in 2036.
- **The price must beat a cheap rival.** A US hospital gets about US$42,000 from Medicare for a full brain stimulator operation with major complications. Japan's price is high because it is built on cost: 77% of it is the product.
- **CureSkin is the warning at home.** The company's only approved cell product found almost no buyers in 14 years. It stopped in 2024.

### Patents: one US filing is dead

**I checked the US register's record through Google Patents.** The US application on picking out the right cells with the TPBG marker was abandoned on 23 June 2025. The company did not answer an examiner's letter. I found no follow-on filing.

**What still protects TED-A9.** The same sorting patent is granted in Europe (July 2026), Japan, Korea, China, Australia and Canada. In the US, patent 11,655,450 covers a four-step recipe for making the cells until March 2041, and its fee is paid. A rival with another recipe is free to compete. A new biologic also gets 12 years of US protection from copies. None of this stops BlueRock or Aspen.

### The fillers: real sales, mostly not yours

The listed company owns {{0.4243:p1}} of AestePharm. Its reports count all of it.

| ₩B | 2024 | 2025 | Nine months 2026 |
|---|---|---|---|
| Sales as reported | {{R('z_ow_gs24','Base','FY26')/1000:n1}} | {{R('z_ow_gs25','Base','FY26')/1000:n1}} | {{R('z_ow_gs26','Base','FY26')/1000:n1}} |
| Of which belongs to outsiders | {{R('z_ow_os24','Base','FY26')/1000:n1}} | {{R('z_ow_os25','Base','FY26')/1000:n1}} | {{R('z_ow_os26','Base','FY26')/1000:n1}} |
| AestePharm's net profit | {{R('z_ow_an24','Base','FY26')/1000:n1}} | {{R('z_ow_an25','Base','FY26')/1000:n1}} | {{R('z_ow_an26','Base','FY26')/1000:n1}} |
| Of which is the shareholders' | {{R('z_ow_hn24','Base','FY26')/1000:n1}} | {{R('z_ow_hn25','Base','FY26')/1000:n1}} | {{R('z_ow_hn26','Base','FY26')/1000:n1}} |
| Won per syringe, my sum | {{R('z_fp24','Base','FY26'):n}} | {{R('z_fp25','Base','FY26'):n}} | {{R('z_fp26','Base','FY26'):n}} |

- **Cash.** The group shows ₩43.9B. AestePharm holds ₩5.5B of it, and {{R('z_ow_c','Base','FY26'):m}} of that belongs to outsiders. All the bank loans, ₩6.9B, are AestePharm's too.
- **Volume grows, price falls.** Syringes made rose 45% in 2025. The price per syringe fell 13%, then another 19%. So sales grew only 3% in nine months of 2026.
- **What it is worth.** I value it at {{K('pe','Bear'):n}}, {{K('pe'):n}} and {{K('pe','Bull'):n}} times 2027 profit. Five listed Korean peers with a profit trade at 7 to 104 times, with a middle of 17. Twice my value adds only {{R('z_t_pe2','Base','FY26')-V('val','W'):px}}.

## Growth, margins and cash

| Base case, all futures averaged | FY23 | FY24 | FY25 | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|---|---|
| Filler and cosmetics sales | {{HA('Total revenue','2023-12-31'):m}} | {{HA('Total revenue','2024-12-31'):m}} | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev_aes','Base','FY26'):m}} | {{R('rev_aes','Base','FY27'):m}} | {{R('rev_aes','Base','FY28'):m}} | {{R('rev_aes','Base','FY31'):m}} | {{R('rev_aes','Base','FY36'):m}} |
| TED-A9 income, after the odds | ₩0 | ₩0 | ₩0 | ₩0 | ₩0 | {{R('rev_ted','Base','FY28'):m}} | {{R('rev_ted','Base','FY31'):m}} | {{R('rev_ted','Base','FY36'):m}} |
| Operating result | {{HA('Operating income','2023-12-31'):m}} | {{HA('Operating income','2024-12-31'):m}} | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |

No real year will look like this. It mixes a future with the drug and several without. The profit in later years comes from futures where the company stopped the trial.

**The growth test: it passes only over ten years.** This list asks for 15% a year in the bull case. TED-A9 sells nothing today and cannot start in earnest before 2033, so ten years is the fair window.

| Sales growth a year | Bear | Base | Bull |
|---|---|---|---|
| All sales, 2026 to 2031 | {{R('z_gr_be','Base','FY26'):p}} | {{R('z_gr','Base','FY26'):p}} | {{R('z_gr_bu','Base','FY26'):p}} |
| All sales, 2026 to 2036, after the odds | {{R('z_g10_be','Base','FY26'):p}} | {{R('z_g10','Base','FY26'):p}} | {{R('z_g10_bu','Base','FY26'):p}} |
| TED-A9 alone if approved, first ten full years | {{R('z_gt10_be','Base','FY26'):p}} | {{R('z_gt10','Base','FY26'):p}} | {{R('z_gt10_bu','Base','FY26'):p}} |

In bear and base the first two lines are mostly fillers, a consumer product. The last line is the reason to look at the company. In bull TED-A9 goes from {{R('s_ted','Bull','FY33'):m}} in 2033 to {{R('s_ted','Bull','FY36'):m}} in 2036.

### Cash, the convertible and new shares

**The cash looks bigger than it is.** Holders of a ₩22.2B convertible bond can ask for their money back from 22 April 2028. That is before BlueRock reports. They would convert only above ₩28,266. After that date they can ask again every three months. The company may buy back up to 30% of the bond between April 2027 and April 2028. With no new shares, my base company has {{R('z_rw_Ar27','Base','FY26'):m}} at the end of 2027 if the trial runs, and runs out in 2028.

**The preferred shares can move both ways.** They turn into 0.90M common shares at the floor price of ₩19,790, where they are now. If the share price rises they can reset back up to ₩28,266, and then they make only 0.63M. The floor is not final. When the company sells shares below the market, a formula cuts both conversion prices. In base the convertible falls to {{R('z_cbn','Base','FY26'):px}} and the preferred to {{R('z_pfn','Base','FY26'):px}}. The model counts this.

| Shares, millions | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Today, with the preferred at the floor | {{R('z_n0_be','Base','FY26'):n1}} | {{R('z_n0','Base','FY26'):n1}} | {{R('z_n0_bu','Base','FY26'):n1}} | {{R('z_n0_w','Base','FY26'):n1}} |
| The preferred becomes | {{R('z_prf_be','Base','FY26'):n2}} | {{R('z_prf','Base','FY26'):n2}} | {{R('z_prf_bu','Base','FY26'):n2}} | {{R('z_prf_w','Base','FY26'):n2}} |
| The ₩22.2B convertible | Paid back in 2028 | Paid back in 2028 | Paid back in 2028 | |
| Share price before the 2027 sale | {{R('z_p27_be','Base','FY26'):px}} | {{R('z_p27','Base','FY26'):px}} | {{R('z_p27_bu','Base','FY26'):px}} | {{R('z_p27_w','Base','FY26'):px}} |
| What a share is worth in that case, that day | {{R('z_o27_be','Base','FY26'):px}} | {{R('z_o27','Base','FY26'):px}} | {{R('z_o27_bu','Base','FY26'):px}} | {{R('z_o27_w','Base','FY26'):px}} |
| Money raised in 2027 | {{R('z_r27_be','Base','FY26'):m}} | {{R('z_r27','Base','FY26'):m}} | {{R('z_r27_bu','Base','FY26'):m}} | {{R('z_r27_w','Base','FY26'):m}} |
| New shares sold in 2027 | {{R('z_new_be','Base','FY26'):n1}} | {{R('z_new','Base','FY26'):n1}} | {{R('z_new_bu','Base','FY26'):n1}} | {{R('z_new_w','Base','FY26'):n1}} |
| Shares at end 2027 | {{R('z_n27_be','Base','FY26'):n1}} | {{R('z_n27','Base','FY26'):n1}} | {{R('z_n27_bu','Base','FY26'):n1}} | {{R('z_n27_w','Base','FY26'):n1}} |
| More money to finish the trial alone | {{R('z_ralone_be','Base','FY26'):m}} | {{R('z_ralone','Base','FY26'):m}} | {{R('z_ralone_bu','Base','FY26'):m}} | |
| Value with no new shares | {{R('z_nd_be','Base','FY26'):px}} | {{R('z_nd','Base','FY26'):px}} | {{R('z_nd_bu','Base','FY26'):px}} | {{R('z_nd_w','Base','FY26'):px}} |
| Value as modelled | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |

If everything converted today there would be 14.27M shares. The "no new shares" line pretends the money arrives as a gift. New shares cost holders {{R('z_ds_w','Base','FY26'):p}} of the weighted value.

**The next sale follows the market, not my value. That helps my result.** The table shows both prices side by side. In base, buyers pay {{R('z_p27','Base','FY26'):px}} before the discount for a share I put at {{R('z_o27','Base','FY26'):px}}. I keep it for a sourced reason. Korean rules price a share sale off the market, at most 10% below it for a private sale and 30% for a public one. Professional buyers paid ₩28,266 in April 2026, with the 12-patient results at one year in hand. But base also has to sell {{R('z_r27','Base','FY26'):m}} of shares, twice the most this company ever raised at once.

If buyers paid only what each case is worth, bear and base could not start the trial. My value would then be {{R('z_t_own','Base','FY26'):px}}.

## Valuation and scenarios

Each case has three turns. Does the US trial start? Does BlueRock win? Who pays for the rest? After each turn the board takes the best route open to it.

| | What happens | No US trial | BlueRock misses | BlueRock wins |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | The share price halves and the trial starts late. Few people want the surgery. After a BlueRock win nobody pays and no buyer comes, so it still stops. Filler profit halves | ₩{{R('z_fn_be','Base','FY26'):n}} | {{R('z_fm_be','Base','FY26'):px}} | {{R('z_fw_be','Base','FY26'):px}} |
| Base ({{V('prob','Base'):p}}) | The trial starts by early 2028. After a BlueRock win a partner comes in {{K('q_pt'):p}} of cases and pays US$30M and an {{K('roy'):p}} royalty, or a buyer comes in {{K('q_b'):p}}. Otherwise the company stops | {{R('z_fn','Base','FY26'):px}} | {{R('z_fm','Base','FY26'):px}} | {{R('z_fw','Base','FY26'):px}} |
| Bull ({{V('prob','Bull'):p}}) | The shares hold today's price. After a BlueRock win the company sells shares at its own value, finishes the trial and sells the drug itself, unless a buyer comes first | {{R('z_fn_bu','Base','FY26'):px}} | {{R('z_fm_bu','Base','FY26'):px}} | {{R('z_fw_bu','Base','FY26'):px}} |

**Why the bear is worth so little.** If the US trial never starts, the convertible is paid back and the rest goes on cutting back. That uses up the filler stake too. A trial that starts and then stops is worth a little more, because the 2027 shares are sold at the market's price, above my value.

**Why these weights.** They stand for how many people have the surgery, at what price, and who pays. The trial risks sit in the odds inside each case, so I do not use them again here. Bear is heavier than bull because no money is in place.

**What a buyer pays.** The buyer works out what TED-A9 is worth in that case: patients, price, margin and odds, less the rest of the trial. In early 2029 that is nothing in bear, US${{R('z_wbu','Base','FY26'):n}}M in base and US${{R('z_wbu_bu','Base','FY26'):n}}M in bull. Buyer and holders then split the gain over going on alone. So the bull buyer pays about US${{R('z_bpu_bu','Base','FY26'):n}}M for the drug. In base a buyer adds almost nothing.

**What happens to a follower when the leader wins?** I found six.

| Follower | What followed |
|---|---|
| ViaCyte, diabetes cells | Bought for US$320M, a third of the leader's price |
| Sigilon, diabetes cells | Bought by its partner for US$35M, up to US$310M later |
| Juno, cancer cells | Bought by its partner for US$9 billion, in a far bigger market |
| Sernova, diabetes cells | No buyer found. Now warns it may run out of money |
| Prothena, Alzheimer's | Up 64% that day. No buyer found |
| Acumen, Alzheimer's | Up 61% that day. No buyer found |

Three of six were bought, two of them by a partner that already held shares. TED-A9 has no such partner. So I give a buyer {{K('q_b','Bear'):p}}, {{K('q_b'):p}} and {{K('q_b','Bull'):p}}. Among other makers of replacement cells, Athersys, StemCells Inc and ReNeuron went bankrupt or wound down. Novo Nordisk's Parkinson's cells went to a start-up for no stated price. EsoBiotec and Capstan did fetch US$425M and up to US$2.1 billion in 2025. They change immune cells inside the body, which is a different field.

The discount rate is {{K('wacc'):p}}. DS uses 17.7%. Trial risk sits in the odds, so I do not add it twice. The rate does not decide the signal: {{R('z_t_r14','Base','FY26'):px}} at 14% and {{R('z_t_r10','Base','FY26'):px}} at 10%.

![Value per share by scenario against today's price](charts/value.png){4.2}

### What would flip the signal

Each line is one change to the whole model. "In the range" means today's price would be a buy. "Watch" means it is within 25% above it. The range counts the big idea, and the weighted value does not.

| Change | Weighted value | Top of start range | Signal at {{price:px2}} |
|---|---|---|---|
| As modelled | {{R('z_t_base','Base','FY26'):px}} | {{R('z_u_base','Base','FY26'):px}} | Avoid |
| Approval certain | {{R('z_t_win','Base','FY26'):px}} | {{R('z_u_win','Base','FY26'):px}} | In the range |
| DS's patients and prices, approval certain | {{R('z_t_dswin','Base','FY26'):px}} | {{R('z_u_dswin','Base','FY26'):px}} | In the range |
| Approval certain, twice the patients, 50% higher deal prices | {{R('z_t_all','Base','FY26'):px}} | {{R('z_u_all','Base','FY26'):px}} | In the range |
| A buyer always comes after a BlueRock win and pays US$950M | {{R('z_t_semma','Base','FY26'):px}} | {{R('z_u_semma','Base','FY26'):px}} | Watch |
| The trial starts and BlueRock wins, for certain | {{R('z_t_br1','Base','FY26'):px}} | {{R('z_u_br1','Base','FY26'):px}} | Avoid |
| Twice the patients | {{R('z_t_pat2','Base','FY26'):px}} | {{R('z_u_pat2','Base','FY26'):px}} | Avoid |
| DS's patients and prices, my odds | {{R('z_t_ds','Base','FY26'):px}} | {{R('z_u_ds','Base','FY26'):px}} | Avoid |
| Growth and selling cost of my first draft | {{R('z_t_draft','Base','FY26'):px}} | {{R('z_u_draft','Base','FY26'):px}} | Avoid |
| Somebody pays the whole trial for free | {{R('z_t_cash0','Base','FY26'):px}} | {{R('z_u_cash0','Base','FY26'):px}} | Avoid |
| A buyer always comes, at what the drug is worth | {{R('z_t_qb1','Base','FY26'):px}} | {{R('z_u_qb1','Base','FY26'):px}} | Avoid |
| A partner always comes after a BlueRock win | {{R('z_t_pt1','Base','FY26'):px}} | {{R('z_u_pt1','Base','FY26'):px}} | Avoid |
| The trial costs 30% more | {{R('z_t_tr130','Base','FY26'):px}} | {{R('z_u_tr130','Base','FY26'):px}} | Avoid |
| No buyer ever comes | {{R('z_t_qb0','Base','FY26'):px}} | {{R('z_u_qb0','Base','FY26'):px}} | Avoid |
| BlueRock misses, for certain | {{R('z_t_lose','Base','FY26'):px}} | {{R('z_u_lose','Base','FY26'):px}} | Avoid |
| The US trial never starts | {{R('z_t_nogo','Base','FY26'):px}} | {{R('z_u_nogo','Base','FY26'):px}} | Avoid |

Patients alone would have to be {{R('z_o_pat','Base','FY26'):n1}} times mine, or {{R('z_o_patw','Base','FY26'):n1}} times if approval were certain. The partner terms matter only in base. In bear the royalty barely covers what is owed to others. In bull going on alone is worth more.

### The day after a BlueRock win

A Watch would need the top of that day's range to reach {{price:px2}}. It does not. But three fair changes would carry it there, and three more come within 4%. Treat this as a close call.

| Change | Top of my start range that day | Reaches the price? |
|---|---|---|
| As modelled | {{R('z_aw_base_t','Base','FY26'):px}} | No |
| No buyer at all | {{R('z_aw_qb0_t','Base','FY26'):px}} | No |
| Case weights of my first version, 40/42/18 | {{R('z_aw_w40_t','Base','FY26'):px}} | No |
| 2027 shares sold at each case's own worth | {{R('z_aw_own_t','Base','FY26'):px}} | No |
| Half the patients | {{R('z_aw_path_t','Base','FY26'):px}} | No |
| Every buyer pays US$320M, as for ViaCyte | {{R('z_aw_via_t','Base','FY26'):px}} | No |
| Bull sells its 2027 shares at 1.45 times today | {{R('z_aw_px145_t','Base','FY26'):px}} | No |
| A buyer pays all the drug is worth | {{R('z_aw_full_t','Base','FY26'):px}} | No |
| TED-A9's own trial odds 1.3 times mine | {{R('z_aw_ted13_t','Base','FY26'):px}} | Yes |
| Growth and selling cost of my first draft | {{R('z_aw_draft_t','Base','FY26'):px}} | Yes |
| Twice the patients | {{R('z_aw_pat2_t','Base','FY26'):px}} | Yes |

**My own earlier change matters here.** My first draft gave ₩4,721. I then cut growth after 2036, which took off ₩1,226, and raised selling costs, which took off ₩253. Smaller fixes added ₩21. That gave ₩3,263. With the first draft's growth and costs, the day's top would be {{R('z_aw_draft_t','Base','FY26'):px}}, above the price, and this would be a Watch. After the review I set both again on real launches. Growth went part of the way back up. Selling costs stayed.

## Catalysts and entry

| When | What | What it could change |
|---|---|---|
| 11 to 14 January 2027 | Partner meetings at the JPMorgan conference | With a partner certain after a BlueRock win: {{R('z_t_pt1','Base','FY26'):px}} |
| First quarter of 2027 | US trial filing | Once cleared, my start range is about {{R('z_ai_low','Base','FY26'):r}} to {{R('z_ai_top','Base','FY26'):r}} |
| 22 April 2027 | Preferred and convertible holders may sell. That is 13.5% of the common shares | No change to value. It may push the price down |
| 2027 | Share sale to pay for the trial | {{R('z_t_p1','Base','FY26'):px}} at today's price, {{R('z_t_phalf','Base','FY26'):px}} at half |
| 31 December 2027 | Special listing rules end | A price far below today's could bring the exchange's size tests into play |
| 22 April 2028 | Convertible holders can ask for ₩22.2B | Already in all three cases |
| October 2028 to early 2029 | BlueRock's trial | Start range of about {{R('z_ab_low','Base','FY26'):r}} to {{R('z_ab_top','Base','FY26'):r}}, or {{R('z_am_low','Base','FY26'):r}} to {{R('z_am_top','Base','FY26'):r}} |

The shares are down 38% in a year and 53% from the January high. They fell 16% on 15 June, the first day after the 24-month results. About ₩0.3B of shares trade a day, so even a small order moves the price.

## Main risks

**If I am wrong, this is how.** It is February 2029 and the shares are at ₩90,000. BlueRock beat fake surgery clearly. The American trial of TED-A9 is full. A drug maker that missed out on BlueRock pays a billion dollars for the next best cell line. I thought each step unlikely, and all of them together very unlikely.

**If a buyer today is wrong.** It is late 2027. The filing slipped again. The company sold almost eight million shares near ₩7,500 to pay for a trial and a bond. A year later BlueRock's patients did no better than those who had fake surgery.

**What would change my mind.**

- A fall in the price with the facts unchanged. At about {{R('z_ab_top','Base','FY26'):px}} the BlueRock date alone would make this a Watch. At about {{ZV('start',2):px}} I would start buying.
- Data on Japan's first patients that show far more demand than 133 a year. Twice my patients gives {{R('z_t_pat2','Base','FY26'):px}}, so it would take much more than that.
- A BlueRock win while the shares are still below {{R('z_ab_top','Base','FY26'):px}}.

A partner for the US trial would be good news, but not enough. Even if somebody paid for all of it and asked for nothing, my range would end at {{R('z_u_cash0','Base','FY26'):px}}.

**If you own it, sell** if there is no US filing by the end of June 2027, if the company sells shares at an issue price below ₩10,000 (base has {{R('z_g27','Base','FY26'):px}}, bear {{R('z_g27_be','Base','FY26'):px}}), or if BlueRock misses.

## What I could not verify

- The full cost of the US trial from the company itself. The ₩150B comes from two brokers.
- The trial's control group and main measure. The cause of the low-dose death. Results patient by patient.
- What one dose costs to make, and how many the plant can make in a year.
- Whether royalties owed to Yonsei University and Jeil come out of a partner's sales or out of the company's own licence income. I use both readings, in bear and in bull.
- The patient count for Europe. I set it as a share of the US.
- Whether other followers of a leader's win were bought. My list of six is what I could source.
- What the Korean law passed in April 2026 on cell treatment says in detail.
- How many filler syringes were sold. I use the number made.

**The first-look page had two errors.** Convertible holders can ask for cash from April 2028, not 2027. And the preferred price can reset up as well as down. It also left out that outsiders own most of the filler company.

**Sources.** Company filings, trial registers, Japan's health ministry, journals and two broker reports. Links are in data/research.md and the workbook.
