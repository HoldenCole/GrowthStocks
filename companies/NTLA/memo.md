# Intellia Therapeutics (NTLA): a good first drug and a long shot, at twice my price

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p1}} odds of the big idea below. **There is about a {{R('z_lt10','Base','FY26'):p}} chance the shares are worth less than $1, and about a {{R('z_gtp0','Base','FY26'):p}} chance they are worth more than today's price.** Confidence: medium that the price is too high, low on the exact value. Prices as of {{date:d}}.

An earlier draft of this memo said START BUYING. An outside review found errors, and I changed the model. "What I changed" in the valuation section gives the details.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year. The table shows the return on the average price, which the bull case lifts.

**The odds above are real outcomes, not averages.** I split each case into what can actually happen: FDA says yes or no, each trial wins or loses, and prices land low, middle or high. The most likely result is that shareholders end with almost nothing, because the company's costs outrun one modest drug. The middle outcome is {{R('z_med0','Base','FY26'):px}}. The chance of more than doubling your money is about {{R('z_gt20','Base','FY26'):p}}.

The value comes from a drug-by-drug model. Each drug's cash flows are multiplied by its chance of getting that far. This is called risk-adjusted net present value, or rNPV.

{{BUYZONE}}

**How to act on it.** Do not buy at today's price. The FDA decision on 10 March 2027 is close, but approval alone is not enough. I already give it {{R('z_w_lz','Base','FY26'):p}} odds. Approval lifts the top of my start range from {{ZV('start',2):px2}} to {{R('z_ev0','Base','FY26'):px2}}. Approval and a net price of $2.4M, my high, lifts it to {{R('z_ev3','Base','FY26'):px2}}, still just below today's price. So this is a closer call than the gap suggests: approval with a net price above ${{R('z_need1','Base','FY26'):n2}}M would make it Start buying. The company is asking payers about prices that high. A final rejection takes my value to {{R('z_r_crl','Base','FY26'):px2}}. A share sale after approval is likely and could be a better entry.

**What would change the signal.** Watch means the price is within 25% of the top of the start range.

| One change at a time | WATCH from | START BUYING from |
|---|---|---|
| Share price | {{R('z_zpx1','Base','FY26'):px2}} or less | {{R('z_zpx0','Base','FY26'):px2}} or less |
| Odds of the bull case, now {{V('prob','Bull'):p}} | {{R('z_f_bull0','Base','FY26'):p1}} | {{R('z_f_bull1','Base','FY26'):p1}} |
| Lonvo-z net price, now ${{K('lz_price'):n2}}M on average | ${{K('lz_price')*R('z_f_lzpx0','Base','FY26'):n2}}M | ${{K('lz_price')*R('z_f_lzpx1','Base','FY26'):n2}}M |
| The same, once FDA has approved | ${{R('z_need0','Base','FY26'):n2}}M | ${{R('z_need1','Base','FY26'):n2}}M |
| Lonvo-z patients from 2028 | {{R('z_f_lzup0','Base','FY26')-1:p}} more | {{R('z_f_lzup1','Base','FY26')-1:p}} more |
| Nex-z odds of winning its heart trial, now {{K('cm_p2'):p}} | {{K('cm_p2')*R('z_f_nxod0','Base','FY26'):p}} | not on its own |

## The case in five points

1. **Lonvo-z works.** One infusion cut swelling attacks in hereditary angioedema (HAE) by 87% against placebo. The FDA date is 10 March 2027, with priority review and no advisory meeting planned. I give {{R('z_w_lz','Base','FY26'):p}} odds of approval.
2. **It can be used once per patient, in a market with good drugs.** About 7,500 American adults are treated for HAE. I expect about {{R('z_pt_lz','Base','FY26'):n}} to take lonvo-z in its best year and peak US sales of {{R('z_pk_lz','Base','FY26'):m}} in 2026 dollars.
3. **The heart drug, nex-z, is the larger prize and the longer shot.** A drug with the same target failed its heart trial this year. I give nex-z a {{R('z_b_cm','Base','FY26'):p}} chance of reaching heart patients in my base case.
4. **The company costs more than the drugs earn unless one goes very well.** In the base case the drugs, platform and tax savings are worth {{R('z_x_gross0','Base','FY26'):m}}. Research, overhead and stock pay cost {{R('z_x_ovh','Base','FY26'):m}}.
5. **More shares are likely.** Without new money, base case cash falls to {{R('z_run27','Base','FY26'):m}} at the end of 2027 and runs out in 2028.

![Value per share by scenario against today's price](charts/value.png){2.6}

## Where I differ from the market, and why the market may be right

**The market's view.** The median analyst target is $15 on one site and $13 on another. The range is $8 to $49. The market pays {{R('z_x_need','Base','FY26'):m}} for the business after cash. Bank of America cut its target to $14 in December.

**On sales, I am below consensus in every year, and far below from 2029.**

| Revenue | FY27 | FY28 | FY29 | FY30 |
|---|---|---|---|---|
| Consensus | $82M | $210M | $595M | $1.3B |
| Mine, base | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY30'):m}} |
| Mine, bull | {{R('rev','Bull','FY27'):m}} | {{R('rev','Bull','FY28'):m}} | {{R('rev','Bull','FY29'):m}} | {{R('rev','Bull','FY30'):m}} |

The FY30 mean rests on five analysts, from $462M to $3.9B. It counts success in full. Mine is multiplied by the odds. Even my bull is below it. For lonvo-z alone, Evercore said sales could "top out at" $500M, before the Phase 3 result. My base peaks there and my bull is well above it.

**On profit, we agree in dollars at first.** I have a loss of {{-R('eps','Base','FY27'):px}} a share in 2027 against $2.96, and {{-R('eps','Base','FY28'):px}} in 2028 against $2.21. I spread my losses over more shares, because I assume stock sales.

**Why the market may be right.**

- **A buyer could pay more than today's price.** A company that already sells HAE drugs would drop most of the overhead. To such a buyer the weighted value is about {{R('z_g5w','Base','FY26'):px}}. A buyer who removes only half of the costs gets to about {{R('z_u50','Base','FY26'):px}}. Lilly paid about $0.94B in cash for Verve, an earlier-stage gene editor, in 2025. This is the best argument against me. I found no sign of a bid.
- **Good news may come together.** If lonvo-z's price, nex-z's price and the heart trial odds all move with fast uptake, the weighted value is {{R('z_lf3','Base','FY26'):px}}. I explain below why I do not assume that.

**Three things I leave out, tested together.** Selling $368.5M of new shares at today's price, stopping losses at zero in every single outcome, and a chance that a buyer takes the company (15% in base and 10% in bear, my judgment). Counting all three would move the weighted value from {{R('z_u00','Base','FY26'):px}} to {{R('z_u40','Base','FY26'):px}}. The signal would not change. I leave them out because the CRISPR Therapeutics (CRSP) model does. Beam's bear case counts a sale of one drug. The same test here gives nothing, because the loan and leases take the money first.

**The base case is worth less than net cash.** Cash less the loan is {{R('z_g1','Base','FY26'):px}} a share. My base is {{V('val','Base'):px}}. I assume the company runs on alone and pays for research I give little credit for.

## If the future arrives: one infusion replaces a lifetime of shots, in two diseases

Suppose nex-z becomes the main treatment for this heart disease and lonvo-z sells more than in my bull case. By 2038 Intellia sells {{FR('rev'):m}} a year at a {{FR('mg'):p}} margin. Nex-z makes up about $9B of that. In 2026 dollars that is about 60% of the roughly $12B a year that all drugs for the disease sell now.

| If it happens | |
|---|---|
| Share price in 2038 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs, on top of my three cases | {{FR('odds'):p1}} |

**I give it {{FR('me'):p1}}.** Nex-z reaches the heart market in {{R('z_s_cm','Base','FY26'):p}} of my weighted outcomes. I give it a 10% chance of then taking most of the market, because it arrives fourth and after generics. Lonvo-z must also do well, at 50%. I cut the result by about a quarter, because my bull case already counts a nex-z win. The big idea lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 5% it would be {{FR('v5'):px}}. At my price it needs about 9,000 US patients a year. That is more than the 5,000 to 8,000 new cases, so it must also win over people already on other drugs.

## The business

Intellia makes drugs that edit genes inside the liver. Nothing is on sale. Revenue today is Regeneron paying a quarter of the nex-z trial cost.

| Drug | Stage | Chance of approval, weighted | Industry rate | Chance it stays on sale, weighted | Base peak sales, 2026 dollars | Base value per share |
|---|---|---|---|---|---|---|
| Lonvo-z (HAE) | FDA review | {{R('z_w_lz','Base','FY26'):p}} | 94% | {{R('z_s_lz','Base','FY26'):p}} | {{R('z_pk_lz','Base','FY26'):m}} | {{R('v_lz','Base','FY26')/shares:px}} |
| Nex-z, heart (ATTR-CM) | Phase 3 | {{R('z_w_cm','Base','FY26'):p}} | 46% | {{R('z_s_cm','Base','FY26'):p}} | {{R('z_pk_cm','Base','FY26'):m}} | {{R('v_cm','Base','FY26')/shares:px}} |
| Nex-z, nerves (ATTRv-PN) | Phase 3, full | {{R('z_w_pn','Base','FY26'):p}} | 57% | {{R('z_s_pn','Base','FY26'):p}} | {{R('z_pk_pn','Base','FY26'):m}} | {{R('v_pn','Base','FY26')/shares:px}} |

The two chance columns differ because my bear case stops both nex-z trials when they are not worth finishing. Nex-z sales are worldwide and before Regeneron's quarter.

### Lonvo-z

**The price is not set.** Yearly preventive drugs cost more than $700,000 a year at list. The company tests two to five times that with payers. Its finance chief expects "a lot of resistance" at the top. I weigh net prices of $1.4M, $1.9M and $2.4M, an average of ${{K('lz_price'):n2}}M, in every case. At $1.9M the drug pays back in about three years against today's $641,000 of yearly care. Management says early patients will need case-by-case approval from insurers for the first three months.

**The speed of switching is the key unknown.** About 20% of patients on yearly drugs change drug each year. I assume lonvo-z wins about a quarter of them at its peak. Company-paid surveys say 44% of patients would pick it first. I treat that as my bull case. Few patients who only treat attacks will want a permanent edit.

**Hemgenix is the warning.** It is a one-time liver treatment for haemophilia B, also with good rivals. It passed 100 patients worldwide 3.7 years after approval. I estimate that is about {{R('z_hem','Base','FY26'):p}} of eligible Americans.

My base matches that pace only to 2030, with {{R('z_pen30','Base','FY26'):p}} of patients treated. After that it runs faster and reaches {{R('lz_pen','Base','FY36'):p}} by 2036. The bull reaches {{R('lz_pen','Bull','FY36'):p}} and the bear {{R('lz_pen','Bear','FY36'):p}}. If my base stayed at the Hemgenix pace, about 140 patients a year, it would be worth {{R('z_tb_hem','Base','FY26'):px}} and the weighted value {{R('z_t_hem','Base','FY26'):px}}. Lonvo-z should be easier to sell: a four-hour infusion with no virus. But BioMarin withdrew its own one-time drug, Roctavian, in February 2026, and two six-monthly HAE shots report in 2027.

![Lonvo-z patients treated in each case](charts/lonvo.png){4.6}

### Nex-z

**The failed trial matters.** Eplontersen lowers the same protein, by 77%. Its heart trial missed. Patients already on a stabiliser pill, such as tafamidis, did no better (rate ratio 1.14). Those not on one did (0.71). About 80% of nex-z trial patients take a stabiliser. The company says it planned for that.

**How I set the odds.** I pooled that trial with the winning vutrisiran trial. Reading them by stabiliser use gives nex-z a {{R('z_o_lo','Base','FY26'):p}} chance of winning. Ignoring stabilisers gives {{R('z_o_hi','Base','FY26'):p}}. I use {{K('cm_p2'):p}} in every case. The industry rate is 55%. Two trials are thin evidence.

**A one-time drug needs new patients every year.** IQVIA counts 5,000 to 8,000 new US cases a year. My bull treats {{R('z_pt_cm_bull','Base','FY26'):n}} a year, or {{R('z_newtop','Base','FY26'):p}} of the top figure. My base treats {{R('z_pt_cm','Base','FY26'):n}}.

**Liver safety.** A patient died in November 2025 after a severe liver injury and other illness. The FDA held the trials for up to four months. The worst liver rises were in people with one gene type, HLA-C*05:01, which 10% to 12% carry. The trial now tests for it and lets carriers decide. I assume carriers will not take the drug once it is on sale. The company says the marker is specific to nex-z.

**Timing.** Management gives no date. The registry says December 2027, but the trial runs until enough events happen, and about half of the patients may still be needed. In November the chief executive said enrolment is "ahead of our schedule" but gave no numbers. My base launch year is {{K('cm_launch'):s}}. Generic tafamidis may arrive in June 2031.

**Regeneron** pays about 25% of nex-z costs and takes 25% of profit. It has no share of lonvo-z.

**People.** The chief medical officer joined in October 2026, five months before the FDA date.

## Growth, margins and cash

| Base case | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating income | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Cash at year end | {{HA('Cash, restricted cash and marketable securities','2025-12-31'):m}} | {{R('cash','Base','FY26'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY31'):m}} | {{R('cash','Base','FY36'):m}} |

These are expected values. A drug with a 20% chance adds a fifth of its sales. No real year will look like this.

- **Cash.** Intellia held $614.8M on 30 September and used $85.4M in the quarter. It says this lasts "at least into 2028" without lonvo-z sales or more loans. My model agrees.
- **Launch cost is already here.** Overhead rose from $30.5M to $46.1M a quarter in a year. I put the 2027 launch team at {{R('lz_fix','Base','FY27'):m}} before sales start in the third quarter.
- **The loan.** OrbiMed lent $75M at about 11%, due September 2031. Another $75M comes with approval. The loan is secured on everything, patents included.
- **Share sales.** The base case sells {{R('raise_s','Base','FY27')+R('raise_s','Base','FY28')+R('raise_x','Base','FY28')+R('raise_x','Base','FY29')+R('raise_x','Base','FY30')+R('raise_x','Base','FY31'):m}} of stock through 2031. Diluted shares go from {{shares:n}}M to {{R('sh','Base','FY31'):n}}M. That needs more than the 240M now authorised, so holders would have to vote.

![Free cash flow and net cash by scenario](charts/cash.png){4.0}

## Valuation and scenarios

![Base case value per share, part by part](charts/parts.png){4.3}

The discount rate is {{K('wacc'):p1}}, the same as for CRSP. At 9% the weighted value is {{R('z_d9','Base','FY26'):px}}. At 13% it is {{R('z_d13','Base','FY26'):px}}. That spread sets the buying range, so the range is much narrower than my real doubt.

| | What happens | US patients 2030 | Nex-z heart: chance of sales | Free cash flow 2028 | Chance under $1 | Chance above today's price |
|---|---|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Doctors wait for longer data. Lonvo-z sells little and cannot carry the company. Both nex-z trials stop. The cash is gone in 2028 | {{R('lz_pts','Bear','FY30'):n}} | none | {{R('fcf','Bear','FY28'):m}} | {{R('z_lt11','Base','FY26'):p}} | {{R('z_gtp1','Base','FY26'):p}} |
| Base ({{V('prob','Base'):p}}) | On-time approval. Uptake like Hemgenix to 2030, then faster. Nex-z finishes its trial with modest odds | {{R('lz_pts','Base','FY30'):n}} | {{R('z_b_cm','Base','FY26'):p}} | {{R('fcf','Base','FY28'):m}} | {{R('z_lt12','Base','FY26'):p}} | {{R('z_gtp2','Base','FY26'):p}} |
| Bull ({{V('prob','Bull'):p}}) | Fast uptake: lonvo-z peaks near {{R('z_pk_lz_bull','Base','FY26'):m}}. Both drugs stay clean on safety | {{R('lz_pts','Bull','FY30'):n}} | {{K('cm_p1','Bull')*K('cm_p2')*K('cm_p3','Bull'):p}} | {{R('fcf','Bull','FY28'):m}} | {{R('z_lt13','Base','FY26'):p}} | {{R('z_gtp3','Base','FY26'):p}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: slow launches are normal for one-time drugs whose patients already have good options, and nex-z has had a death. Bull at {{V('prob','Bull'):p}}: it needs fast uptake and clean safety. It does not need the heart trial to win. If nex-z does win, the bull is worth {{R('z_win3','Base','FY26'):px}} on average.

**Which good things go together?** This choice matters most. Uptake, the label and safety are linked, because doctors who trust a drug use it. The price is not: a high price makes payers resist. Nor is the biology of heart disease linked to HAE sales. So lonvo-z's price, nex-z's price and the heart trial odds have the same spread in every case.

| How linked are those three inputs? | Bear | Base | Bull | Weighted | Top of start range |
|---|---|---|---|---|---|
| Fully, as in my first version | {{R('z_lf0','Base','FY26'):px}} | {{R('z_lf1','Base','FY26'):px}} | {{R('z_lf2','Base','FY26'):px}} | {{R('z_lf3','Base','FY26'):px}} | {{R('z_lfz','Base','FY26'):px}} |
| Half | {{R('z_lh0','Base','FY26'):px}} | {{R('z_lh1','Base','FY26'):px}} | {{R('z_lh2','Base','FY26'):px}} | {{R('z_lh3','Base','FY26'):px}} | {{R('z_lhz','Base','FY26'):px}} |
| Not at all, what I use | {{R('z_ln0','Base','FY26'):px}} | {{R('z_ln1','Base','FY26'):px}} | {{R('z_ln2','Base','FY26'):px}} | {{R('z_ln3','Base','FY26'):px}} | {{R('z_lnz','Base','FY26'):px}} |

Today's price is above the range in all three rows. Above about {{R('z_f_link0','Base','FY26'):p}} linked, the signal would be Watch.

**The bear is close to zero, and I checked it.** Closing the company at the end of 2028 leaves {{R('z_wind','Base','FY26'):px}} for shareholders after the loan, leases and closing costs. Selling lonvo-z to a rival at that point leaves {{R('z_wsale','Base','FY26'):px}}.

**What moves the weighted value of {{V('val','W'):px}}.** Each line reruns the whole model with one change.

| Change | Weighted value |
|---|---|
| Lonvo-z: 50% more patients in every case | {{R('z_t_win_up','Base','FY26'):px}} |
| Lonvo-z: half as many patients in every case | {{R('z_t_win_dn','Base','FY26'):px}} |
| Lonvo-z: net price $2.4M for certain | {{R('z_t_p_hi','Base','FY26'):px}} |
| Lonvo-z: net price $1.4M for certain | {{R('z_t_p_lo','Base','FY26'):px}} |
| Lonvo-z: share of switchers falls 7% a year after 2031 | {{R('z_t_slide','Base','FY26'):px}} |
| Nex-z wins in the heart (case odds moved to fit) | {{R('z_r_nx1','Base','FY26'):px}} |
| Nex-z fails in the heart (case odds moved to fit) | {{R('z_r_nx0','Base','FY26'):px}} |
| Nex-z: heart trial at the 55% industry rate in every case | {{R('z_t_nxb','Base','FY26'):px}} |
| No second patent licence, or one at 6% of sales | {{R('z_t_lic0','Base','FY26'):px}} or {{R('z_t_lic6','Base','FY26'):px}} |
| Research, overhead and stock pay 25% lower from 2028 | {{R('z_t_cut','Base','FY26'):px}} |

**Patents.** Intellia's core rights come from the University of California side, through Caribou, for a low to mid single-digit royalty. I use {{K('roy1'):p}}. In March 2026 the US patent board again ruled for the Broad Institute. I found no Broad licence. I charge a second royalty of {{K('roy2'):p}} in every case. That is my guess: even odds of a 6% royalty. It is worth {{R('z_broad','Base','FY26'):m}} today in my base. Vertex's deal with Editas, at even odds, would be about {{R('z_edit','Base','FY26'):m}}. Vertex paid $50M upfront, up to $50M more, and $10M to $40M a year to 2034.

**Against the CRSP and Beam models.** The discount rate, success-rate source and price growth match both. So does the way payables follow costs. Company costs are charged in full. Past losses offset {{K('nol_lim'):p}} of profit, the US limit, as for Beam. CRSP uses 100% under Swiss law, but those losses expire. Research fades faster here, because Intellia has two late-stage drugs and no large early pipeline.

**What I changed after the outside review.** The first version gave $8.93 weighted, a start range of $8.32 to $11.62, and START BUYING.

- **Raised value.** I had cut the patient count for children, but it was already adults only. Tax losses now offset 80% of profit, not 60%.
- **Lowered value.** The bull now pays for a second patent licence and treats fewer nex-z patients. The big idea no longer counts bull outcomes twice. Payables now shrink with costs.
- **Lowered it most.** High prices and good trial odds no longer arrive together in one case.

With all fixes but the last, the weighted value would be {{R('z_lf3','Base','FY26'):px}}. I fixed the drug inputs before I saw the result. Two steps came after a first look: weighing each price and odds level on its own, which raised the value by {{V('val','W')-R('z_wa','Base','FY26'):px}}, and resizing the big idea. Neither changes the signal.

## Catalysts and entry

- **10 March 2027:** FDA decision on lonvo-z. The price should follow within weeks. The company raised money after its last good news, so expect a share sale.
- **Since 5 November:** I found no share sale, no FDA problem and no bid in the SEC filing list or company news. A shelf filing on 20 November renewed the right to sell $368.5M of stock.
- **Third quarter 2027:** first real lonvo-z sales. I have {{R('rev_lz','Base','FY27'):m}} for the year.
- **23 April 2027 and second half 2027:** three rival HAE drugs report results or reach FDA.

**Chart.** The trend is down. The stock is {{abs(T['dd_high']):p}} below its July high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It gives no reason to hurry.

## Main risks to owning it

- **Uptake.** A drug taken once, in place of drugs that work, may sell far more slowly than doctors say in surveys.
- **Another liver event.** Both drugs use a similar delivery particle. One more death could end nex-z and frighten HAE patients.
- **Dilution and debt.** $368.5M of stock can be sold at any time, and a secured lender ranks ahead of you.

**It is three years on and the stock is down 90%. What happened?** The FDA approved lonvo-z on time. Insurers approved patients one by one and slowly. Only {{R('lz_pts','Bear','FY28'):n}} people were treated in 2028. Two rivals launched six-monthly shots. Both nex-z trials stopped after another liver case. Intellia sold {{R('raise_s','Bear','FY27')+R('raise_s','Bear','FY28')+R('raise_x','Bear','FY28')+R('raise_x','Bear','FY29'):m}} of new shares through 2029 at falling prices, and the loan still ranked first. The numbers come from my bear case. The events are my illustration.

**What would make me buy.** A price inside the start range. Or FDA approval with real net prices near ${{R('z_need1','Base','FY26'):n1}}M and no new liver signal. Or proof of much faster uptake: more than 30 patients treated by the end of 2027, against {{R('lz_pts','Base','FY27'):n}} in my base.

**If you already own it, what I would sell on.** A rejection. A serious liver event in any lonvo-z patient. Fewer than 10 patients treated by the end of 2027. Or a large share sale below $7 before the end of 2027. My base case sells shares at about {{price*.9:px}} in 2027 and lower after that, so a cheap sale in 2028 or later is already in my numbers.

## What I could not verify

- **The lonvo-z price, discounts and cost to make.** None is public.
- **How many heart trial patients are left, how many events are needed, and whether there is an early look.**
- **A Broad licence and the exact Caribou rate.** I found neither. The {{K('roy2'):p}} second royalty is a guess.
- **Whether price, uptake and trial odds move together.** I found no data either way.
- **Any share sales since 18 November.** Small sales would show only in the February filing.
- **Nex-z price and peak sales.** These are my own estimates. Call comments come from third-party transcripts.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
