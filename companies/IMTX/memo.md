# Immatics (IMTX): even a trial win leaves my range a few cents below this price

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds of the big idea below. The price is {{price/ZV('start',2)-1:p}} above the top of the start range. One dated event could change that: the SUPRAME trial result, first half of 2027. After a win the top of my range would be {{R('z_awt','Base','FY26'):px2}}, just short of the price. Confidence: low. Prices as of {{date:d}}.

**Why Avoid and not Watch?** The rule for this list says Watch if the price is within 25% of the top of the range, or if a dated event could lift the range to the price. SUPRAME is that event. After a win my start range on 1 July 2027 would be {{R('z_awl','Base','FY26'):px2}} to {{R('z_awt','Base','FY26'):px2}}. The price is {{price:px2}}. So it is an Avoid, by {{(price-R('z_awt','Base','FY26'))*100:n}} cents. **This sits on the line.** With 2% more patients it would be a Watch. After a failure the range is {{R('z_afl','Base','FY26'):px2}} to {{R('z_aft','Base','FY26'):px2}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| **Value per share today** | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Value if SUPRAME wins and the drug is approved | {{R('z_win_be','Base','FY26'):px}} | {{R('z_win','Base','FY26'):px}} | {{R('z_win_bu','Base','FY26'):px}} | {{R('z_win_w','Base','FY26'):px}} |
| Value if it fails | {{R('z_lose_be','Base','FY26'):px}} | {{R('z_lose','Base','FY26'):px}} | {{R('z_lose_bu','Base','FY26'):px}} | {{R('z_lose_w','Base','FY26'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

Win and failure in the last column weight each case by its own chance. With {{R('z_p_w','Base','FY26'):p}} odds of approval they add up to {{V('val','W'):px}}. The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year.

**How exact is this?** Not very. Most outcomes are far from the average: little is left after a failure, and a clear win with strong sales is worth twice today's price. The accounts are in euros and the shares in dollars. I turn every euro into ${{1.0695:n2}}, the European Central Bank rate of 24 December 2026. If the euro moves 10%, the value moves to {{R('z_t_fxu','Base','FY26'):px2}} or {{R('z_t_fxd','Base','FY26'):px2}}.

{{BUYZONE}}

**How to act on it.** Do nothing before the result. If approval were certain, my value today would be {{R('z_win_w','Base','FY26'):px}} a share, or {{R('z_gv','Base','FY26'):px}} with the big idea, and the top of my range {{R('z_ss','Base','FY26'):px2}}, above the price. But approval has no date yet, and a trial win is not an approval. After a win, compare the price that day with the range above, and look at how large the gain in time without growth is. After a failure, do not buy the fall: the money left will mostly go on closing.

## The case in five points

1. **The trial has a fair chance.** I give SUPRAME {{R('z_p1','Base','FY26'):p}} in my base case and {{R('z_p1_w','Base','FY26'):p}} on average. Approval follows in {{R('z_p_w','Base','FY26'):p}} of outcomes.
2. **The plan changed in August 2026.** After FDA feedback the early look was dropped and the trial grew from 360 to 450 people. The launch date disappeared. One week later the company sold shares at $8.69.
3. **Few people get such treatments.** Amtagvi, the only approved cell therapy for this cancer, treats 720 to 800 people a year at its latest pace. Only about four in ten Americans have the tissue type Immatics needs.
4. **In my base case, sales barely pay for the spending on the way.** Anzu-cel sells {{R('z_az2031','Base','FY26'):m}} in 2031 and {{R('z_az2036','Base','FY26'):m}} in 2036 if approved. Going on alone is worth {{R('z_alv','Base','FY26'):m}}, cash included. So holders need a buyer.
5. **Cash is large but shrinking.** $505M at the end of September is {{R('z_ncps','Base','FY26'):px}} a share. It is falling by about $65M a quarter.

## Where I differ from the market, and why the market may be right

**The market's view.** Nine brokers follow the shares and all say "Strong Buy". Their average target is $15.74, from $12 to $21. On income we agree for 2026 and 2027: they expect $32M and $21M, and I have {{R('rev','Base','FY26'):m}} and {{R('rev','Base','FY27'):m}}. After that we part:

| | 2028 | 2029 | 2030 |
|---|---|---|---|
| Brokers' average income (low to high) | $114M (15 to 245) | $230M (114 to 383) | $429M (213 to 715) |
| Mine, base, after the odds | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY30'):m}} |
| Mine, base, if approved: anzu-cel only | {{R('z_az2028','Base','FY26'):m}} | {{R('z_az2029','Base','FY26'):m}} | {{R('z_az2030','Base','FY26'):m}} |
| Mine, bull, if approved: anzu-cel only | {{R('z_az2028_bu','Base','FY26'):m}} | {{R('z_az2029_bu','Base','FY26'):m}} | {{R('z_az2030_bu','Base','FY26'):m}} |

Brokers seem to count on a launch in 2028 and a pace that beats Amtagvi, which reaches about $355M in its second full year with no tissue-type limit. These figures are probably in dollars: they are about 1.2 times the euro figures on another site. On losses, brokers have $1.94 and $1.85 a share for 2026 and 2027. I have {{-R('ni','Base','FY26')/144:px2}} and {{-R('ni','Base','FY27')/158.0:px2}}. For 2027 I expect lower trial costs once SUPRAME stops recruiting.

**Why the market may be right.**

- **The market pays more than I do for some companies like this.** This is the best argument against me. Three rivals today, without their cash:

| If the market pays what it pays for | Business | Share price after a win | That bet, worth today |
|---|---|---|---|
| Immunocore: same tissue type, sells over $400M | $1,040M | {{R('z_im_x','Base','FY26'):px}} | {{R('z_im_v','Base','FY26'):px}} |
| Replimune: approved in August, ready-made | $2,050M | {{R('z_rp_x','Base','FY26'):px}} | {{R('z_rp_v','Base','FY26'):px}} |
| Iovance: same cancer, sells near $490M a year | $2,560M | {{R('z_io_x','Base','FY26'):px}} | {{R('z_io_v','Base','FY26'):px}} |

- **What the bet needs.** At my {{R('z_dy_p','Base','FY26'):p}} odds of a win, the shares must reach {{R('z_dy_x','Base','FY26'):px}} on 1 July 2027 to earn 11% a year. That values the business at {{R('z_dy_v','Base','FY26'):m}}. So **a Buy here is a view that the crowd will pay a rich price that day.** Immatics will not even have filed by then. A buyer certain to come after a win must pay {{R('z_bneed','Base','FY26'):m}} to make today's price fair.

## If the future arrives: your own immune cells, taught to find cancer from the inside, become a standard treatment

PRAME, the marker Immatics hunts, sits in many solid tumours. Suppose cells and ready-made antibodies aimed at it work in gynaecological and lung cancer too. By 2038 Immatics sells {{FR('rev'):m}} a year, about what the two best cell therapies sold together in 2025, at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2038 | {{FR('px'):px}} |
| Return a year | {{FR('ret'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs, on top of my three cases | {{FR('odds'):p}} |

**I give it {{FR('me'):p}}.** Anzu-cel is approved in {{R('z_p_w','Base','FY26'):p}} of my outcomes. One in nine approved cell therapies, Carvykti, came near $2,000M a year. I halve that, because this needs a second drug or cancer too. The big idea lifts my weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}.

## The business

Immatics is run from Tübingen in Germany and Houston in Texas. It has 721 people and nothing on sale. **Anzu-cel**, its lead drug, is made from the patient's own immune cells. The company takes blood, teaches the cells to hunt PRAME and puts them back once. It works only in people with one tissue type, HLA-A*02:01: 41% of Americans and 48% of Europeans.

**The evidence is good and thin.** The headline 56% response rate mixes two cancers. In skin melanoma, which SUPRAME tests, tumours shrank in **7 of 14 people**. With so few people the true rate could be 23% to 77%. Amtagvi had 31%. The middle patient went six months without growth and lived 13.9 months, the same survival as Amtagvi in its five-year paper. These counts include only people who received cells. SUPRAME counts everyone from the day they are assigned.

### SUPRAME: what happened, in order

| When | What |
|---|---|
| January 2025 | Starts, with 360 people planned. Anzu-cel against the doctor's choice of drug, which in the US may be Amtagvi |
| June 2025 | Early look at about 200 people planned for the first quarter of 2026. Launch in the second half of 2027 |
| May 2026 | Early look and final result both "in 2026". Launch date unchanged |
| 18 August 2026 | After FDA feedback: one final analysis on fewer events, in the first half of 2027, and no early look. Cancers grow more slowly than planned. About 90 more people, 450 in all, to measure survival better. Launch only "after approval" |
| 25 August 2026 | Shares sold at $8.69 |

The company says recruiting ends by the end of 2026 and the trial keeps a 90% chance of finding the effect it planned for. It has not published the number of events or that effect. The US registry gives January 2028 for the main result. Slower growth can mean that the cells work, or that the other group does better than the two to three months expected. Nobody outside knows which.

### How I set the odds

I looked for every controlled Phase 3 trial of a personal cell therapy in cancer. **T-cell therapies won 5 of 7. All personal cell therapies won 7 of 16.** The failures include Kymriah in lymphoma, virus-directed cells in nose and throat cancer, and seven tumour vaccines made from a patient's cells. Anzu-cel is a T-cell therapy, but in a solid tumour, where most failures were. So I start halfway.

| Step | Points |
|---|---|
| Start: halfway between 71% and 44% | 58% |
| 7 of 14 responded, against 31% for Amtagvi. Six months without growth, against two to three expected in the other group | +5 |
| August 2026: no early look, slower events, no launch date. One announcement, counted once | -3 |
| Shares sold at $8.69 a week later: buyers knew the changes | 0 |
| The other group may get Amtagvi or modern drug pairs | -2 |
| **My base case** | **{{K('p1'):p}}** |

The steps are judgment. After a win I give approval {{K('p2'):p}}, near the industry's 92%. That makes {{R('z_p','Base','FY26'):p}} in base, {{R('z_p_be','Base','FY26'):p}} in bear and {{R('z_p_bu','Base','FY26'):p}} in bull. The industry rate for all cancer drugs at this stage is 43.9%, and 65.5% for drugs with a patient test. With those in every case my value is {{R('z_t_p44','Base','FY26'):px}} and {{R('z_t_p65','Base','FY26'):px}}.

### Who will really get it

The company counts about 10,000 possible patients a year for 2028, in the US and five European countries. For skin melanoma it counts 3,700 Americans and 3,600 Europeans. My check from deaths gives 3,364 Americans. I add 200 each for mucosal melanoma, which SUPRAME admits. But eligible is not treated.

| | Now | Bear 2036 | Base 2036 | Bull 2036 |
|---|---|---|---|---|
| Americans treated with any cell therapy for melanoma, all tissue types | 720 to 800 a year | {{R('z_all36_be','Base','FY26'):n}} | {{R('z_all36','Base','FY26'):n}} | {{R('z_all36_bu','Base','FY26'):n}} |
| Share of eligible Americans who get one | about 8% | {{R('pen_us','Bear','FY36'):p}} | {{R('pen_us','Base','FY36'):p}} | {{R('pen_us','Bull','FY36'):p}} |
| Left for Immatics after Kimmtrak and RP1 | | {{R('z_left_be','Base','FY26'):p}} | {{R('z_left','Base','FY26'):p}} | {{R('z_left_bu','Base','FY26'):p}} |
| Americans on anzu-cel, skin and mucosal | 0 | {{R('z_us36_be','Base','FY26'):n}} | {{R('z_us36','Base','FY26'):n}} | {{R('z_us36_bu','Base','FY26'):n}} |
| Europeans on anzu-cel, skin and mucosal | 0 | {{R('z_eu36_be','Base','FY26'):n}} | {{R('z_eu36','Base','FY26'):n}} | {{R('z_eu36_bu','Base','FY26'):n}} |

**Past pace.** By my sums Amtagvi treated about {{R('z_amt24','Base','FY26'):n}} people in 2024, {{R('z_amt25','Base','FY26'):n}} in 2025 and {{R('z_amt26','Base','FY26'):n}} in 2026. About {{R('z_amta26','Base','FY26'):n}} of the 2026 group could have had anzu-cel. My base has {{R('z_us31','Base','FY26'):n}} Americans on anzu-cel in 2031. That step up needs a clear trial win, which Amtagvi does not have, and no surgery.

**Eye melanoma is a bonus.** Tumours shrank in 10 of 15 people. SUPRAME leaves them out, so anzu-cel needs a wider label, resting on about 45 people and no comparison group. I count 600 Americans and 700 Europeans a year, one year later, at {{K('p_ey','Bear'):p}}, {{K('p_ey'):p}} and {{K('p_ey','Bull'):p}} odds. Without eye and mucosal melanoma my value is {{R('z_t_noeye','Base','FY26'):px}}, and the top after a win {{R('z_ua_o_ey','Base','FY26'):px2}}.

- **Rival: RP1** (Replimune) was approved on 6 August 2026 at $450,000. It is injected into the tumour and needs no tissue match. The FDA counts responses in 24% of people. It takes {{K('rp_c','Bear'):p}}, {{K('rp_c'):p}} and {{K('rp_c','Bull'):p}} of my patients in bear, base and bull.
- **Rival: Kimmtrak** (Immunocore) reports survival in 540 skin melanoma patients in the second quarter of 2027. It needs the same tissue type and no cell-making. I give it a {{K('teb_p'):p}} chance in base. A win takes {{K('teb_c'):p}} of my patients. If it surely wins, my value is {{R('z_t_teb1','Base','FY26'):px}}. If it surely fails, {{R('z_t_teb0','Base','FY26'):px}}.

### What cell therapies really sold

| US$ M, full year on sale | Year 1 | Year 2 | Year 3 | Year 5 | Year 8 |
|---|---|---|---|---|---|
| Yescarta | n/a | 456 | 563 | 1,160 | 1,495 |
| Kymriah | n/a | 278 | 474 | 536 | n/a |
| Tecartus | 176 | 299 | 370 | 344 | |
| Breyanzi | 182 | 364 | 747 | | |
| Abecma | 388 | 472 | 406 | | |
| Carvykti | 500 | 963 | 1,900 | | |
| Provenge (maker went bankrupt) | 214 | 325 | 284 | sold off | |
| **Amtagvi, same cancer** | 221 | about 355 | | | |
| **Tecelra, same type of drug** | 15 in six months | sold for $55M | | | |
| Anzu-cel if approved: bear | {{R('z_az2030_be','Base','FY26'):n}} | {{R('z_az2031_be','Base','FY26'):n}} | {{R('z_y3_be','Base','FY26'):n}} | {{R('z_y5_be','Base','FY26'):n}} | |
| Anzu-cel if approved: base | {{R('z_az2029','Base','FY26'):n}} | {{R('z_az2030','Base','FY26'):n}} | {{R('z_y3','Base','FY26'):n}} | {{R('z_y5','Base','FY26'):n}} | {{R('z_az2036','Base','FY26'):n}} |
| Anzu-cel if approved: bull | {{R('z_az2029_bu','Base','FY26'):n}} | {{R('z_az2030_bu','Base','FY26'):n}} | {{R('z_y3_bu','Base','FY26'):n}} | {{R('z_y5_bu','Base','FY26'):n}} | {{R('z_az2036_bu','Base','FY26'):n}} |

The first six treat blood cancers. My base is slower than most because the pool is small and must share one tissue type. My bull needs what only blood cancer products have done.

![Anzu-cel if approved, against real launches](charts/launches.png){2.0}

### Price and the cost of making it

**Price.** I use ${{R('px_us','Base','FY29')*1000:n}},000 per American in 2029, after discounts. Amtagvi lists at about $561,000 after a 9% rise, RP1 at $450,000 and Tecelra at $727,000. Medicare puts the average cost of such a hospital case at $410,125, so a high price costs hospitals money without a top-up payment. At $450,000 for good, my value is {{R('z_t_px450','Base','FY26'):px}}.

**Cost.** Each patient needs a personal batch. The company makes it in 7 to 8 days, tests for 7 more, and hit its target in 95% of early batches. It publishes no cost per dose. Amtagvi seems to cost near $200,000 a patient in all.

**Margins others reached.** Iovance kept about 5% of sales as gross margin in the second quarter of 2025, after $19M of failed batches and drop-outs. By the third quarter of 2026, its tenth on sale, it kept about 60%. Autolus reached 57% in about two years. My base goes from {{R('z_gm31','Base','FY26'):p}} in 2031, the third full year, to {{R('z_gm36','Base','FY26'):p}} in 2036. A 20% higher cost takes my value to {{R('z_t_vc','Base','FY26'):px}}.

### Partners and next products

- **Bristol Myers is gone.** Its last agreement ended in August 2026.
- **Moderna is the only partner left.** €22.0M of its old upfront money is still to be booked as income, but that cash is long spent. New cash is small: $5.0M in January and $1.2M in July 2026. Moderna also pays about €18.8M over four years for one early trial. Milestones "above $1.7 billion" are far away, so I count only small ones: about $10M a year in base.
- **IMA203CD8**, the second version of the cells, shrank tumours in 36 of 87 people, and in 11 of 20 with gynaecological cancers. Responses there lasted 8.4 months. I give it {{K('p_cd'):p}} in base. Early cancer drugs reach the market 5.3% of the time, and immune drugs 12.4%.
- **IMA402 and IMA401** are ready-made antibodies (called TCER). IMA402's response rate fell from 30% to 25% as more people joined. I give the pair {{K('p_tc'):p}}. With a partner paying for the large trials, Immatics keeps {{K('lic'):p}} of sales.

Without these drugs my value is {{R('z_t_new0','Base','FY26'):px}}. With twice the odds it is {{R('z_t_new2','Base','FY26'):px}}.

## Would a buyer come?

| Bought | Buyer, year | Price for the business | State |
|---|---|---|---|
| Kite | Gilead, 2017 | $11,900M | Blood cancer, trial won |
| Arcellx | Gilead, 2026 | $7,800M | Blood cancer, trial won |
| Dendreon (Provenge) | Valeant, 2015 | $415M | On sale, bankrupt |
| 2seventy (half of Abecma) | Bristol Myers, 2025 | $102M after its cash ($286M with it) | On sale, shrinking |
| **Tecelra and two more** | US WorldMeds, 2025 | **$55M** | On sale, solid tumour, same type of drug |

- **Early buyers.** Ten companies had a late-stage win. Two were bought at a high price around that time, both for blood cancer. I found no large purchase of a company that makes T-cells for solid tumours. Kelonia ($3,250M) and Orbital ($1,500M) make cells inside the body, so I leave them out.
- **Owners who ran short.** Of ten since 2014, four found a buyer for the business. Of the five with an approved product, four did. Gamida Cell went to its lender. Galapagos, Takeda, Cargo, Achilles and Medigene had no product and got $12M at most. I use {{K('q_wk'):p}} after a win, and $0M to $12M for what is left after a failure.
- **What a buyer pays follows the drug.** I work out what anzu-cel alone is worth to a drug maker that drops the early research and most of the overhead. An early buyer pays all of it, a buyer of a weak company half. Neither pays less than $55M (Tecelra) or more than $7,800M (Arcellx).

| At the end of 2027, after a win | Bear | Base | Bull |
|---|---|---|---|
| Worth to a buyer | below zero | {{R('z_dv','Base','FY26'):m}} | {{R('z_dv_bu','Base','FY26'):m}} |
| Chance of an early buyer, and price | {{K('q_to','Bear'):p}}, {{R('z_bp_be','Base','FY26'):m}} | {{K('q_to'):p}}, {{R('z_bp','Base','FY26'):m}} | {{K('q_to','Bull'):p}}, {{R('z_bp_bu','Base','FY26'):m}} |
| Price in a sale from weakness | {{R('z_wkp_be','Base','FY26'):m}} | {{R('z_wkp','Base','FY26'):m}} | does not need one |

The weak price in base is {{R('z_wps','Base','FY26'):x}} sales in the third full year. Real ones fetched 0.8x (2seventy), 1.4x (Provenge) and 1.4x (Tecelra). In bear the drug does not cover its own costs, so patients and price change nothing there. If no early buyer ever comes my value is {{R('z_t_nob','Base','FY26'):px}}. If one always comes, {{R('z_t_buy','Base','FY26'):px}}.

## Growth, margins and cash

| Base case, average of win and failure | 2025 actual | 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Partner income | {{HA('Total revenue','2025-12-31'):m}} | {{R('z_r26','Base','FY26'):m}} | {{R('rev_pt','Base','FY27'):m}} | {{R('rev_pt','Base','FY28'):m}} | {{R('rev_pt','Base','FY31'):m}} | {{R('rev_pt','Base','FY36'):m}} |
| Product sales | 0 | 0 | 0 | {{R('rev_az','Base','FY28')+R('rev_np','Base','FY28'):m}} | {{R('rev_az','Base','FY31')+R('rev_np','Base','FY31'):m}} | {{R('rev_az','Base','FY36')+R('rev_np','Base','FY36'):m}} |
| Operating result | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

**The growth test for this list: passed on paper, failed on product sales.** The list asks for 15% a year in the bull case over five years, on all income. (No real year will look like the table, which mixes a win and a failure.)

- **All income, 2026 to 2031, after the odds:** {{R('z_g5_be','Base','FY26'):p}} in bear, {{R('z_g5','Base','FY26'):p}} in base and {{R('z_g5_bu','Base','FY26'):p}} in bull. That passes but means little. It starts from {{R('z_r26','Base','FY26'):m}}, mostly old Moderna money.
- **Product sales alone:** zero until 2028, so there is no rate to 2031. From 2031 to 2036 they grow {{R('z_g3','Base','FY26'):p}} a year in base and {{R('z_g3_bu','Base','FY26'):p}} in bull. The bull misses 15%.

| If SUPRAME wins | Bear | Base | Bull |
|---|---|---|---|
| Anzu-cel sales 2031 | {{R('z_az2031_be','Base','FY26'):m}} | {{R('z_az2031','Base','FY26'):m}} | {{R('z_az2031_bu','Base','FY26'):m}} |
| Cash operating result 2031 | {{R('z_eb2031_be','Base','FY26'):m}} | {{R('z_eb2031','Base','FY26'):m}} | {{R('z_eb2031_bu','Base','FY26'):m}} |
| Anzu-cel sales 2036 | {{R('z_az2036_be','Base','FY26'):m}} | {{R('z_az2036','Base','FY26'):m}} | {{R('z_az2036_bu','Base','FY26'):m}} |
| Cash operating result 2036 | {{R('z_eb2036_be','Base','FY26'):m}} | {{R('z_eb2036','Base','FY26'):m}} | {{R('z_eb2036_bu','Base','FY26'):m}} |

**Are my costs fair?** Iovance spends about {{R('z_iovc','Base','FY26'):m}} a year on research, selling and overhead, for about {{R('z_iovs','Base','FY26'):m}} of sales. My base spends {{R('z_c33','Base','FY26'):m}} in 2033 on {{R('z_s33','Base','FY26'):m}}. If these costs were 20% higher from 2028, my value would be {{R('z_t_csth','Base','FY26'):px}}.

**Cash.** The company reported $536M (€472.3M) at 30 September, at a rate of $1.1355. At today's rate that is $505M. Exchange gains suggest that about half is in dollars, so this understates the cash. But I translate the Houston costs at the same low rate. At the full $536M my value is {{R('z_t_usd','Base','FY26'):px}}. The third quarter used €60.7M. After a win and without new shares, my base cash is {{R('z_run27','Base','FY26'):m}} at the end of 2027 and runs out in the second half of 2028. The company says the fourth quarter.

### What new shares cost you

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| New money needed 2027 to 2036 to go on alone after a win | {{R('z_rw_be','Base','FY26'):m}} | {{R('z_rw','Base','FY26'):m}} | {{R('z_rw_bu','Base','FY26'):m}} | |
| Shares in 2031 if it did (today {{shares:n}}M) | {{R('z_n31_be','Base','FY26'):n}}M | {{R('z_n31','Base','FY26'):n}}M | {{R('z_n31_bu','Base','FY26'):n}}M | |
| Value if selling shares cost nothing | {{R('z_nd_be','Base','FY26'):px}} | {{R('z_nd','Base','FY26'):px}} | {{R('z_nd_bu','Base','FY26'):px}} | {{R('z_nd_w','Base','FY26'):px}} |

- **History.** Shares went from 134M to 152M in nine months of 2026, sold at $10.02 and $8.69.
- **What counts today.** I count 152.3M shares, 4.3M pre-paid warrants with almost no strike price, and 1.4M share units. The €33.4M "warrant liability" in the accounts is those pre-paid warrants, so I do not count it again as debt.
- **Options.** 20.5M more, mostly at $9 to $10. They count after a win. New shares sell at what each case is worth, less a discount.

## Valuation and scenarios

Each case splits in two when the trial reads out. After a win a buyer may come. If not, the board takes the best route left: going on alone, a cheap sale, or closing. After a failure the company closes, at once or a year later. The early drugs do not earn enough to justify going on.

| | What happens | If it wins | If it fails |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Launch slips to mid-2029. Rivals take about a third of the patients. Hospitals resist the price. Sales stay near $110M | {{R('z_win_be','Base','FY26'):px}} | {{R('z_lose_be','Base','FY26'):px}} |
| Base ({{V('prob','Base'):p}}) | Launch in late 2028. Sales run below the middle of earlier cell therapies. Most depends on a buyer | {{R('z_win','Base','FY26'):px}} | {{R('z_lose','Base','FY26'):px}} |
| Bull ({{V('prob','Bull'):p}}) | Launch in mid-2028. More than a third of eligible Americans get a cell therapy, and most get this one | {{R('z_win_bu','Base','FY26'):px}} | {{R('z_lose_bu','Base','FY26'):px}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: Tecelra, the closest product in kind, was sold for $55M a year after approval, and Amtagvi had to cut its first sales forecast by about 40%. Bull at {{V('prob','Bull'):p}}: three of nine approved cell therapies passed $1,000M within five years, but all in blood cancer.

**How I value what is left in 2036.** The discount rate is {{K('wacc'):p}}. Half comes from what the business earns after 2036, growing at 1.5% to 2%, because the core patent ends in 2038. Half comes from {{K('ms_s'):x}} sales, the middle of five listed peers: Legend 1.9, Immunocore 2.4, Autolus 3.4, Iovance 6.8 and Krystal 19.7. Each sells one main cell therapy, gene therapy or drug aimed at the same tissue type.

**What moves the weighted value of {{V('val','W'):px}}.** One change at a time.

| Change | Weighted | Bull |
|---|---|---|
| Approval is certain (each case weighted by its own odds) | {{R('z_t_win','Base','FY26'):px}} | {{R('z_t_win_bu','Base','FY26'):px}} |
| Failure is certain | {{R('z_t_lose','Base','FY26'):px}} | {{R('z_t_lose_bu','Base','FY26'):px}} |
| Trial odds 10 points higher, or lower | {{R('z_t_phi','Base','FY26'):px}} or {{R('z_t_plo','Base','FY26'):px}} | {{R('z_t_phi_bu','Base','FY26'):px}} or {{R('z_t_plo_bu','Base','FY26'):px}} |
| Twice the patients, or half | {{R('z_t_pt2','Base','FY26'):px}} or {{R('z_t_pth','Base','FY26'):px}} | {{R('z_t_pt2_bu','Base','FY26'):px}} or {{R('z_t_pth_bu','Base','FY26'):px}} |
| A buyer always comes after a win and pays Immunocore's value, or Iovance's | {{R('z_t_imcr','Base','FY26'):px}} or {{R('z_t_iova','Base','FY26'):px}} | {{R('z_t_imcr_bu','Base','FY26'):px}} or {{R('z_t_iova_bu','Base','FY26'):px}} |
| Buyers pay a quarter more, or less, of what the drug is worth | {{R('z_t_bw1','Base','FY26'):px}} or {{R('z_t_bw0','Base','FY26'):px}} | {{R('z_t_bw1_bu','Base','FY26'):px}} or {{R('z_t_bw0_bu','Base','FY26'):px}} |
| Discount rate 9%, or 13% | {{R('z_t_r9','Base','FY26'):px}} or {{R('z_t_r13','Base','FY26'):px}} | {{R('z_t_r9_bu','Base','FY26'):px}} or {{R('z_t_r13_bu','Base','FY26'):px}} |

**What flips the signal.** Two ways to a Watch: a win that lifts the range to the price, or a price within 25% of today's range.

| | WATCH, because a win would do it | WATCH on price alone | START BUYING |
|---|---|---|---|
| Share price | {{R('z_awt','Base','FY26'):px2}} or less | {{ZV('start',2)*1.25:px2}} or less | {{ZV('start',2):px2}} or less |
| Odds of the bull case, now {{V('prob','Bull'):p}} | {{R('z_f_bull0','Base','FY26'):p1}} | {{R('z_f_bull1','Base','FY26'):p1}} | {{R('z_f_bull2','Base','FY26'):p1}} |
| Patients, against mine | {{R('z_f_pen0','Base','FY26')-1:pp}} | {{R('z_f_pen1','Base','FY26')-1:pp}} | {{R('z_f_pen2','Base','FY26')-1:pp}} |
| Net price, against mine | {{R('z_f_px0','Base','FY26')-1:pp}} | {{R('z_f_px1','Base','FY26')-1:pp}} | {{R('z_f_px2','Base','FY26')-1:pp}} |
| A buyer certain after a win pays | {{R('z_f_bp0','Base','FY26'):m}} | {{R('z_f_bp1','Base','FY26'):m}} | {{R('z_f_bp2','Base','FY26'):m}} |
| Overall chance of approval, now {{R('z_p_w','Base','FY26'):p}} | n/a | {{R('z_fp1','Base','FY26'):p}} | {{R('z_fp2','Base','FY26'):p}} |

**What the review changed.** I fixed every input and its reason in writing first, then ran once. No input changed after that run. Each line undoes one change alone:

| Undone | Weighted value | Top after a win |
|---|---|---|
| Buyer prices that follow the drug, back to typed ones | {{R('z_u_o_px','Base','FY26'):px}} | {{R('z_ua_o_px','Base','FY26'):px2}} |
| Chance of a weak sale, 60% back to 80% | {{R('z_u_o_qw','Base','FY26'):px}} | {{R('z_ua_o_qw','Base','FY26'):px2}} |
| Price of the leftovers after a failure | {{R('z_u_o_wa','Base','FY26'):px}} | {{R('z_ua_o_wa','Base','FY26'):px2}} |
| Trial odds, 58% back to 62% in base | {{R('z_u_o_p1','Base','FY26'):px}} | {{R('z_ua_o_p1','Base','FY26'):px2}} |
| Eye and mucosal melanoma, back out | {{R('z_u_o_ey','Base','FY26'):px}} | {{R('z_ua_o_ey','Base','FY26'):px2}} |
| My very first, higher costs | {{R('z_u_o_co','Base','FY26'):px}} | {{R('z_ua_o_co','Base','FY26'):px2}} |

Either of the first two, undone alone, would make this a Watch. A stricter test, with trial odds, price, rivals and buyers drawn apart from the rest, puts the top at {{R('z_awst','Base','FY26'):px2}}. The range uses market multiples, not the discount rate, because most of the value is one sale price. At 9% and 13% the middle after a win is {{R('z_r9w','Base','FY26'):px2}} and {{R('z_r13w','Base','FY26'):px2}}.

## Catalysts and entry

| When | What | What it could change |
|---|---|---|
| Second quarter 2027 | Kimmtrak survival result, same patients | {{R('z_t_teb0','Base','FY26'):px}} if it fails, {{R('z_t_teb1','Base','FY26'):px}} if it wins |
| **First half of 2027** | **SUPRAME result** | My start range: {{R('z_awl','Base','FY26'):px2}} to {{R('z_awt','Base','FY26'):px2}} after a win, {{R('z_afl','Base','FY26'):px2}} to {{R('z_aft','Base','FY26'):px2}} after a failure |
| Late 2027 (est.) | Filing with the FDA | First sales in 2028 at best |

## Main risks

**If a buyer today is wrong.** It is early 2028. SUPRAME missed: people on Amtagvi and modern drug pairs did better than expected. The company held {{R('z_cf_be','Base','FY26'):m}} at the end of 2027. After notice pay, leases and years of checks on treated patients, holders got about {{R('z_c1_be','Base','FY26'):px}} a share. Or it won, but by a small margin. Kimmtrak won too, no large buyer called, and the shares are worth {{R('z_w27_be','Base','FY26'):px}}.

**If I am wrong, this is how.** It is July 2027. SUPRAME cut the risk of growth or death by half, and the shares opened near {{R('z_rp_x','Base','FY26'):px}}, because the market paid what it pays for Replimune.

- **Safety.** Every patient in the melanoma group had an immune storm, severe in 18%. No deaths were linked to the treatment among 74 people. All cells come from one plant.
- **Governance.** The board can hold off a hostile bid for up to 250 days. US taxpayers may face extra rules: the company was a "passive foreign investment company" in 2025.

**What would change my mind.** A gain as large as in the earlier tumour-cell trial, a filing within three months of the result, or a buyer for any solid-tumour cell therapy company above {{R('z_f_bp2','Base','FY26'):m}}.

**If you own it, sell** if SUPRAME misses, if the result slips past the end of 2027, or if the company sells shares below $5 before the result. The first has a {{1-K('p1'):p}} chance in my base case. The other two are not in it.

## What I could not verify

- The number of events in SUPRAME and the effect it is built to find. The cost per patient, and the third quarter call.
- How much of the cash is in dollars. Whether my lists of 16 trials and ten owners are complete.

**Sources.** Links are in data/research.md, data/spot_check.md and the Deals, Odds and Sources tabs.
