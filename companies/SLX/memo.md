# Silex Systems (ASX: SLX): a real licence, no plant, and a price that needs better odds than I can give

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that lasers become the way the West enriches uranium. Confidence: medium that the stock is too dear, low on the exact value, because the plant's cost, output and price all rest on company estimates made before a feasibility study. Prices as of {{date:d}}. All figures are Australian dollars unless marked US$. The plant is valued in US dollars and converted at A$1 = US${{K('fx'):n2}}, the central bank rate of 24 December 2026. What the chief executive said comes from machine-made transcripts, not from filings.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The last column is the return on the average price. The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year. "When to buy" below shows a slightly better return at today's price, because it uses the same forecast plus my odds of the big idea.

**How exact is this?** Not very. The weighted value runs from {{R('tw_u60','Base','FY26'):px}} if uranium falls to US$60 to {{R('tw_r9','Base','FY26'):px}} at a 9% discount rate. The bear sums to {{R('f_pre','Bear','FY26'):px}} a share before I limit it at zero, because shareholders cannot lose more than they own. The base is an average of very different ends, not a forecast:

| Base case, how it can end | Chance | Value per share |
|---|---|---|
| The plant is funded and works | {{K('pt','Base')*K('pf','Base')*K('pw','Base'):p}} | {{R('t_works','Base','FY26'):px}} |
| It is funded and does not work | {{K('pt','Base')*K('pf','Base')*(1-K('pw','Base')):p}} | nothing |
| The test works, nobody funds a plant, Silex sells its stake | {{K('pt','Base')*(1-K('pf','Base')):p}} | {{R('t_nofund','Base','FY26'):px}} |
| The test fails | {{1-K('pt','Base'):p}} | {{R('t_fail','Base','FY26'):px}} |

{{BUYZONE}}

## The case in five points

1. **The licence is real and came early.** The US regulator licensed the Paducah plant in Kentucky on 30 November 2026, for 40 years. Silex owns 51% of the plant company, Global Laser Enrichment (GLE). Cameco owns 49% and has agreed to buy all output.
2. **There is no plant, no funding and no decision.** The chief executive aims to decide in late 2027 or early 2028 (machine transcript). The licence bans building until the money is available or committed. I give {{.35*R('f_pfund','Bear','FY26')+.45*R('f_pfund','Base','FY26')+.2*R('f_pfund','Bull','FY26'):p}} odds that the first plant is funded, and {{.35*R('f_pwork','Bear','FY26')+.45*R('f_pwork','Base','FY26')+.2*R('f_pwork','Bull','FY26'):p}} that it is funded and works.
3. **The price needs better odds than I can give.** Take management's figures and remove every risk. At {{K('wacc'):p}} the first plant is worth {{R('t_mg1','Bull','FY26'):px}} a share and the whole licensed site {{R('t_mg3','Bull','FY26'):px}}. Today's price needs {{(price-R('t_fail','Bull','FY26'))/(R('t_mg3','Bull','FY26')-R('t_fail','Bull','FY26')):p}} odds of the whole site, or {{(price-R('t_fail','Bull','FY26'))/(R('t_mg1','Bull','FY26')-R('t_fail','Bull','FY26')):p}} odds of the first plant alone. I give them {{.45*R('f_pwork','Base','FY26')*K('pe2','Base')*K('pe3','Base')+.2*R('f_pwork','Bull','FY26')*K('pe2','Bull')*K('pe3','Bull'):p}} and {{.35*R('f_pwork','Bear','FY26')+.45*R('f_pwork','Base','FY26')+.2*R('f_pwork','Bull','FY26'):p}}.
4. **Cash runs out before the plant pays.** Silex held {{HQ('Cash, restricted cash and marketable securities','2026-06-30'):m}} in June and uses about A$50M a year. Its 51% of the plant's equity comes on top. In my bull case it must sell {{R('f_raise','Bull','FY26'):m}} of new shares.
5. **The royalty is the safer asset.** Silex gets at least 7% of GLE's enrichment sales and pays nothing for it. In my base case the royalty on the first plant is worth {{R('v_r1','Base','FY26'):px}} a share. The 51% stake in the same plant is worth {{R('v_p1','Base','FY26'):px}} after the equity paid in.

![My value against management's plan with every risk removed, A$ per share. The dotted line is the average broker target](charts/plan.png)

## Where I differ from the market, and why the market may be right

**The market's view.** Four brokers rate it a strong buy, with targets from A$6.20 to A$12.80 and an average of A$9.25. They see the only new US enrichment licence, a buyer for all output and a coming shortage. J.P. Morgan and Canaccord ran Silex's share sale in August 2025. Their uranium prices differ. The long-term figure is US$110 a pound at Canaccord, US$100 at UBS and US$120 at Shaw, according to press reports from February. Shaw has the highest target and uses US$175 for 2027. The November spot price was US$90.

**My view.** I differ on risk, not on size. With no risk at any step, the whole site on management's figures is worth {{R('t_mg3r12','Bull','FY26'):px}} at a 12% rate, {{R('t_mg3','Bull','FY26'):px}} at 11% and {{R('t_mg3r10','Bull','FY26'):px}} at 10%. The average target of A$9.25 sits inside that span. So brokers appear to pay for the whole site with little allowance for failure. That is my inference: I have not seen their models. No laser enrichment plant has ever run commercially, so I do not pay for certainty.

**On the near term I am close to consensus.** Only one analyst publishes figures for FY2027. They have a net loss of A$41.7M. I have {{-R('ni','Base','FY27'):m}}. I book nearly all payments to GLE as losses, and I expect less interest as cash is spent. They have revenue of A$1.0M. I have {{R('rev','Base','FY27'):m}}, because GLE has paid Silex A$4M to A$7M a year for its work and I assume it goes on. For FY2028 Shaw expects a loss of 13.2 cents a share. I have {{-R('eps','Base','FY28')*100:n1}} cents.

**Why the market may be right.**

- **A lower discount rate.** I use {{K('wacc'):p}}. At 9% the weighted value is {{R('tw_r9','Base','FY26'):px}} and the price needs {{(price-R('t_failr9','Bull','FY26'))/(R('t_mg3r9','Bull','FY26')-R('t_failr9','Bull','FY26')):p}} odds of the whole site. I do not think 9% fits an unfunded plant with one site and one customer.
- **Federal money.** The energy department's loan programme is open, covers the front end of the fuel cycle and lends up to 80% of cost. A signed loan would settle the largest doubt in my odds. A smaller award is already signed: US$28.4M for development work, from June 2026 to June 2029, which GLE must match ([federal record](https://www.usaspending.gov/award/ASST_NON_DENE0009559_089)). It does not pay for the plant. Management gave its A$50M-a-year cash use after the signing, so I take the award as already in that figure. If it is not, Silex's half is worth about A$0.05 a share.
- **Strategic value.** The site, the licence and the process may be worth more to a government or a large nuclear company than cash flows show. Cameco paid US$123.8M for 24% in 2008. Its zero book value dates from a 2014 write-off and is not a view of today. It paid about A$53M into GLE in FY26 and agreed to buy all output. Against that, it says it has "no plans" to use its option to own more.
- **A public listing.** The chief executive says an IPO has been discussed as one way to raise the plant money, but "it is early days". The chair said it would take "something extraordinary" before the full-size test is passed (machine transcripts).

For today's price to be fair on my three cases, the bull would need odds of about {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}. I give it {{V('prob','Bull'):p}}.

## If the future arrives: lasers enrich the West's uranium

Suppose the laser proves cheaper than the centrifuge. Paducah is filled and then doubled. By 2040 GLE sells 12M units of enrichment work (SWU) a year, close to all that US utilities bought in 2025, plus 5M pounds of uranium. Silex keeps its 51% and the royalty. Its share of sales is {{FR('rev'):m}}, at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2040 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | From almost no revenue to {{FR('rev'):m}} in {{FR('yr'):n}} years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**I give it {{FR('me'):p}}.** That is {{.35*R('f_pwork','Bear','FY26')+.45*R('f_pwork','Base','FY26')+.2*R('f_pwork','Bull','FY26'):p}} that one plant works, times one in three that the laser beats centrifuges on cost, times one in two that Silex still owns 51% and can pay its share, times two in three that buyers take the volume. It lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% odds it would be {{FR('v10'):px}}.

**The cost lead is a claim, not yet a number.** The chief executive says the first enrichment building would cost about the same as the first plant. That is about US$650 per yearly SWU. Orano's centrifuge plan in Tennessee works out at about US$680.

**Why it is worth more than the plan above.** It has twice the enrichment and the same unit costs. It also uses a market multiple instead of a cash flow that ends with the feed.

**What would raise my odds by 2029:** published output and power figures from the full-size test, a feasibility study with a capital cost under US$500 per yearly SWU, a signed federal loan, and Cameco letting its option lapse while still paying its half.

## The business

**What Silex is.** About 38 people in Sydney who own a way to separate atoms with lasers. Three things could earn money. Only one matters.

| Line | What it is | Weighted value per share |
|---|---|---|
| 51% of GLE | First plant turns US government waste uranium into natural-grade uranium. Later buildings would make reactor fuel | {{.35*(R('v_p1','Bear','FY26')+R('v_p2','Bear','FY26'))+.45*(R('v_p1','Base','FY26')+R('v_p2','Base','FY26'))+.2*(R('v_p1','Bull','FY26')+R('v_p2','Bull','FY26')):px}}, before the {{-(.35*R('v_pre','Bear','FY26')+.45*R('v_pre','Base','FY26')+.2*R('v_pre','Bull','FY26')):px}} it pays in first |
| Royalty | 7% to 12% of GLE's enrichment sales, with no end date | {{.35*(R('v_r1','Bear','FY26')+R('v_r2','Bear','FY26'))+.45*(R('v_r1','Base','FY26')+R('v_r2','Base','FY26'))+.2*(R('v_r1','Bull','FY26')+R('v_r2','Bull','FY26')):px}} |
| Quantum silicon | Very pure silicon for quantum chips. First run in December 2026, up to 20 kg a year | {{.35*R('v_qsi','Bear','FY26')+.45*R('v_qsi','Base','FY26')+.2*R('v_qsi','Bull','FY26'):px}} |
| Medical isotopes | Lab stage, no revenue | {{.45*R('v_iso','Base','FY26')+.2*R('v_iso','Bull','FY26'):px}}, an allowance and not a calculation |

**GLE is not in Silex's sales.** Both owners must agree on decisions, so the accounts show one line: Silex's 51% of GLE's loss. My statements do the same. The stake sits on the balance sheet at A$17M.

**How the first plant would earn money.** It feeds in waste uranium that still holds some fuel and brings it up to natural grade.

| First plant at full rate | Bear | Base | Bull | Company, from talks and slides |
|---|---|---|---|---|
| Building cost, US$, 2026 money | {{K('cap1','Bear'):n}}M | {{K('cap1','Base'):n}}M | {{K('cap1','Bull'):n}}M | about 1,300M |
| First output | FY2036 | FY2033 | FY2031 | before end 2030 |
| Output, million pounds a year | {{K('lbs')*K('cf','Bear'):n1}} | {{K('lbs')*K('cf','Base'):n1}} | {{K('lbs')*K('cf','Bull'):n1}} | up to 5 |
| Price received, US$ a pound, 2030 money | {{R('f_arp','Bear','FY26'):n}} | {{R('f_arp','Base','FY26'):n}} | {{R('f_arp','Bull','FY26'):n}} | 95 in 2026 money, or 103 |
| Running cost, US$ a pound, 2026 money | {{K('cost_lb','Bear'):n}} | {{K('cost_lb','Base'):n}} | {{K('cost_lb','Bull'):n}} | under 30 with building, so about 21 |
| Yearly return on all capital, if it works | a loss | {{R('f_irrp','Base','FY26'):p}} | {{R('f_irrp','Bull','FY26'):p}} | not given |
| Yearly return on owners' equity, if it works | a loss | {{R('f_irr1','Base','FY26'):p}} | {{R('f_irr1','Bull','FY26'):p}} | not given |

- **Building cost.** The US$1.3B is a spoken figure from the chief executive, read from a machine transcript that mixes up US and Australian dollars. The US$1.76B in the press is not an overrun. It adds works for later buildings. In a RAND study of 44 first-of-a-kind plants, preliminary estimates averaged 78% of the final cost. That turns 1.3 into about 1.65, my base.
- **Price.** Cameco pays its own average contract price, less selling costs. It does not pay the market price. Its table shows US$76 in 2030 if spot is US$80, and US$88 if spot is US$100. Older contracts are left out for GLE, so I close 60% of the gap between the table and spot.
- **Running cost.** The company says under US$30 "all-in". In November 2024 and October 2026 the chief executive said that includes building the plant, the feed and the royalty. In September 2026 they called it "all in sustaining", which normally leaves building out. I follow the latest and most detailed version. Building is about US$9 a pound over 30 years, so US$21 is left to run the plant. That is my bull. Base and bear add the same overrun as for building. If the US$30 leaves building out, the weighted value falls to {{R('tw_aisc','Base','FY26'):px}}.
- **Conversion.** The figure already nets off the value of conversion, the step that turns uranium into gas. The chief executive puts that at a third of the cost, or US$10. At today's price it would be about US$21. I add nothing for the gap.
- **Building in stages.** The company plans one lead line first and parallel lines later. I put 65% of the cost before first output. No split is published.
- **Feed.** The regulator's report describes the waste as about 0.25% uranium-235. The chief executive says 0.30% to 0.35% on average. At 0.25%, and with only 70% of the waste usable, it lasts {{R('f_life','Bear','FY26'):n}} years, not 30.

**The waste, and the right to it.** In 2016 the deal covered about 300,000 tonnes. It is now "over 200,000". The US audit office calls the energy department's authority to sell this waste "doubtful". The nuclear regulator replied that no court case is pending. General Matter, next door, holds a lease that gives it at least 7,600 of the site's cylinders. I found no proof that the claims overlap.

**History.** USEC, GE and Hitachi all left. A larger GLE plant was licensed in 2012 and never built. In 2016 Silex spoke of Paducah in the early 2020s. Of the four big US enrichment plants licensed since 2006 before this one, one was built at full size.

**Management and insiders.** Michael Goldsworthy has run Silex since 1992. Between December 2025 and February 2026 they and two other directors sold about A$15M of shares, at A$6.63 to A$7.48. I found no purchases on the market. Short sellers held 11.7% of the shares on 18 December, the highest of 18 dates checked.

## Growth, margins and cash

![Uranium output of the first plant if it is built, million pounds a year](charts/output.png)

| Base case, A$, after chances | FY26 actual | FY27 | FY28 | FY30 | FY33 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2026-06-30'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY30'):m}} | {{R('rev','Base','FY33'):m}} | {{R('rev','Base','FY36'):m}} |
| Net result | {{HA('Net income','2026-06-30'):m}} | {{R('ni','Base','FY27'):m}} | {{R('ni','Base','FY28'):m}} | {{R('ni','Base','FY30'):m}} | {{R('ni','Base','FY33'):m}} | {{R('ni','Base','FY36'):m}} |
| Free cash flow after payments to GLE | {{HA('Free cash flow after payments to GLE','2026-06-30'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY30'):m}} | {{R('fcf','Base','FY33'):m}} | {{R('fcf','Base','FY36'):m}} |
| Cash, year end | {{HQ('Cash, restricted cash and marketable securities','2026-06-30'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY30'):m}} | {{R('cash','Base','FY33'):m}} | {{R('cash','Base','FY36'):m}} |

These are averages across success and failure. No real year will look like them. The FY33 loss is the write-off if a funded plant does not work, times its chance.

- **Growth so far is an accident of timing.** FY26 contract revenue rose 89% to A$13.7M. A$7.6M of it was a one-time payment from GLE. Without that it fell 16%.
- **Data sites flatter the cash flow.** They show A$8M of free cash flow because payments to GLE sit under investing. True cash use was about A$47M.
- **The funding hole is large.** If Silex paid its half in my base case, it would have to find {{R('f_raise','Base','FY26'):m}} by FY2034, mostly at under A$1 a share. The whole company is worth {{mktcap:m}} today. A normal share sale of that size would not work.
- **So a sale of part of GLE is more likely.** Cameco, a government or a new partner would step in for part of the 51%. At a fair price that leaves my value the same. My model makes Silex pay its half only when the stake is worth more than a sale. In the bear case it is not, so Silex sells and keeps the royalty. In the base case it is, but only just: {{R('v_p1','Base','FY26')+R('v_p2','Base','FY26')+R('v_disc','Base','FY26'):px}} a share, after the cost of selling new shares at a discount.
- **Project debt.** I assume {{K('dshare','Bear'):p}}, {{K('dshare','Base'):p}} and {{K('dshare','Bull'):p}} of building cost comes from lenders. The chief executive hopes for "maybe 70%". The federal guidance of May 2026 allows up to 80%.

![Free cash flow and net cash by scenario](charts/cash.png)

## Valuation and scenarios

Each project's cash flows are multiplied by the chance of getting that far, then discounted at {{K('wacc'):p}}. This is risk-adjusted net present value. A normal cash flow model stops before the plant pays, and a sales multiple means nothing here.

![Weighted value per share, part by part. The last step reflects that shareholders cannot lose more than they own](charts/parts.png)

| Step | Bear | Base | Bull |
|---|---|---|---|
| Full-size test succeeds | {{K('pt','Bear'):p}} | {{K('pt','Base'):p}} | {{K('pt','Bull'):p}} |
| Then a plant is funded | {{K('pf','Bear'):p}} | {{K('pf','Base'):p}} | {{K('pf','Bull'):p}} |
| Then it works | {{K('pw','Bear'):p}} | {{K('pw','Base'):p}} | {{K('pw','Bull'):p}} |
| **Funded and works** | {{R('f_pwork','Bear','FY26'):p1}} | {{R('f_pwork','Base','FY26'):p}} | {{R('f_pwork','Bull','FY26'):p}} |
| Then 2M SWU of enrichment follows | {{K('pe2','Bear'):p}}, and it fails the return test | {{K('pe2','Base'):p}} | {{K('pe2','Bull'):p}} |
| Then the next 4M SWU | {{K('pe3','Bear'):p}} | {{K('pe3','Base'):p}} | {{K('pe3','Bull'):p}} |

- **Bear ({{V('prob','Bear'):p}}).** The test slips to 2029 and may fail. Uranium drifts to US$75. The cost estimate grows to US$2.1B and lenders stay away. Silex spends most of its cash first, sells its stake for little and ends as a small isotope company.
- **Base ({{V('prob','Base'):p}}).** The test probably works. The study says US$1.65B. Half the time the money is found, in mid-2029. Uranium keeps today's price after inflation.
- **Bull ({{V('prob','Bull'):p}}).** All goes as management says: decision in early 2028, output before the end of 2030, US$1.3B. Uranium rises to US${{K('u_spot','Bull'):n}} in 2030 money. This is the case that assumes management delivers on time.

**Why these odds.** Bear: thirty years of backers without a plant, a US$900M federal award refused in January 2026, and technical dates that slipped by one to two years each time. Bull: it needs the test, the money and the start date together. The licence is the only early result so far.

**What the price needs.** The answer moves with the discount rate, so I show four. The conclusion does not move: the price needs far better odds than mine.

| Odds the price needs, on management's plan | 9% | 10% | 11% (mine) | 12% | My odds |
|---|---|---|---|---|---|
| The whole site, 5M pounds and 6M SWU | {{(price-R('t_failr9','Bull','FY26'))/(R('t_mg3r9','Bull','FY26')-R('t_failr9','Bull','FY26')):p}} | {{(price-R('t_failr10','Bull','FY26'))/(R('t_mg3r10','Bull','FY26')-R('t_failr10','Bull','FY26')):p}} | {{(price-R('t_fail','Bull','FY26'))/(R('t_mg3','Bull','FY26')-R('t_fail','Bull','FY26')):p}} | {{(price-R('t_failr12','Bull','FY26'))/(R('t_mg3r12','Bull','FY26')-R('t_failr12','Bull','FY26')):p}} | {{.45*R('f_pwork','Base','FY26')*K('pe2','Base')*K('pe3','Base')+.2*R('f_pwork','Bull','FY26')*K('pe2','Bull')*K('pe3','Bull'):p}} |
| The first plant alone | {{(price-R('t_failr9','Bull','FY26'))/(R('t_mg1r9','Bull','FY26')-R('t_failr9','Bull','FY26')):p}} | {{(price-R('t_failr10','Bull','FY26'))/(R('t_mg1r10','Bull','FY26')-R('t_failr10','Bull','FY26')):p}} | {{(price-R('t_fail','Bull','FY26'))/(R('t_mg1','Bull','FY26')-R('t_fail','Bull','FY26')):p}} | {{(price-R('t_failr12','Bull','FY26'))/(R('t_mg1r12','Bull','FY26')-R('t_failr12','Bull','FY26')):p}} | {{.35*R('f_pwork','Bear','FY26')+.45*R('f_pwork','Base','FY26')+.2*R('f_pwork','Bull','FY26'):p}} |

**Cross-checks.** The same plant value seen from FY31 and discounted back gives {{V('pvexit','W'):px}} weighted. The standard ten-year cash flow model gives {{V('dcf','W'):px}}, because it stops in FY36 and misses the plant. I give it no weight. The usual reverse test, at {{REV(2)['g']:p}} sales growth a year for ten years, starts from fees GLE pays Silex, so it says little.

**What moves the weighted value of {{V('val','W'):px}}.** Each line reruns the whole model with one change.

| Change | Weighted | Bull case |
|---|---|---|
| Uranium 20% lower, or 20% higher | {{R('tw_dn20','Base','FY26'):px}} / {{R('tw_up20','Base','FY26'):px}} | {{R('t_dn20','Bull','FY26'):px}} / {{R('t_up20','Bull','FY26'):px}} |
| Discount rate 9%, 10% or 12% | {{R('tw_r9','Base','FY26'):px}} / {{R('tw_r10','Base','FY26'):px}} / {{R('tw_r12','Base','FY26'):px}} | {{R('t_r9','Bull','FY26'):px}} / {{R('t_r10','Bull','FY26'):px}} / {{R('t_r12','Bull','FY26'):px}} |
| Cameco pays only its table, or full spot | {{R('tw_leg0','Base','FY26'):px}} / {{R('tw_mkt','Base','FY26'):px}} | {{R('t_leg0','Bull','FY26'):px}} / {{R('t_mkt','Bull','FY26'):px}} |
| Running cost US$21 in every case, or US$30 leaves out building | {{R('tw_c21','Base','FY26'):px}} / {{R('tw_aisc','Base','FY26'):px}} | {{R('t_c21','Bull','FY26'):px}} / {{R('t_aisc','Bull','FY26'):px}} |
| Building cost US$1.3B, 1.76B or 2.3B | {{R('tw_k13','Base','FY26'):px}} / {{R('tw_k18','Base','FY26'):px}} / {{R('tw_k23','Base','FY26'):px}} | {{R('t_k13','Bull','FY26'):px}} / {{R('t_k18','Bull','FY26'):px}} / {{R('t_k23','Bull','FY26'):px}} |
| A federal loan: 80% of cost at 6% | {{R('tw_loan','Base','FY26'):px}} | {{R('t_loan','Bull','FY26'):px}} |
| Stake sells at the 2021 or the 2008 price if no plant is funded | {{R('tw_slow','Base','FY26'):px}} / {{R('tw_s263','Base','FY26'):px}} | {{R('t_slow','Bull','FY26'):px}} / {{R('t_s263','Bull','FY26'):px}} |
| First plant certain to be funded and work | {{R('tw_works','Base','FY26'):px}} | {{R('t_works','Bull','FY26'):px}} |
| Everything two years later | {{R('tw_late','Base','FY26'):px}} | {{R('t_late','Bull','FY26'):px}} |
| No enrichment buildings | {{R('tw_noswu','Base','FY26'):px}} | {{R('t_noswu','Bull','FY26'):px}} |
| A$1 = US$0.60, or US$0.72 | {{R('tw_fx60','Base','FY26'):px}} / {{R('tw_fx72','Base','FY26'):px}} | {{R('t_fx60','Bull','FY26'):px}} / {{R('t_fx72','Bull','FY26'):px}} |

**Is it fair to value it below its cash of {{R('v_cash','Base','FY26'):px}} a share in the base case?** I assume management does what it says and spends about A$50M a year until it can decide. If Silex dropped Paducah now, the base would be worth {{R('t_nogo','Base','FY26'):px}}, less than going on. The bear would be worth {{R('t_nogo','Bear','FY26'):px}}, which adds about {{.35*(R('t_nogo','Bear','FY26')-V('val','Bear')):px}} to the weighted value. Nobody can know before the test which case they are in.

**What changed after an independent review.** The first version gave A$0.83. I corrected two errors: the bull case skipped a year of payments to GLE, and I had missed the loan notice. I cut the rate from 12% to 11%, because building risk was counted twice. I also changed the running cost, the pace of building, GLE's costs and the price of the stake. I set every input before looking at the new total. The verdict did not change. The review file lists each point.

## Catalysts and entry

- **February 2027 (estimate):** half-year accounts, with cash use and GLE's 2027 budget.
- **About May 2027:** licence decision for Orano's rival plant.
- **End of 2027:** result of the full-size equipment test. This matters most for the technology.
- **Late 2027 to mid-2028:** feasibility study and investment decision. This is the first hard number for cost and funding.
- **April 2028:** Cameco's option ends.

**Chart.** The price is {{abs(T['dd_high']):p}} below its January high and {{abs(T['price']/T['sma200']-1):p}} below a falling 200-day average. It has bounced {{T['ret']['1m']:p}} in a month from a low near A$2.38. My buying range is well below that low, so the chart gives no entry signal that matters.

## Main risks to owning it

- **The test fails or slips.** Pilot results are not published and the outside reviewer is not named.
- **Nobody funds it.** Cameco lists "substantial government support" among its conditions. Washington has said no once.
- **Dilution.** Shares grew 36% in four years, before any plant spending. The last two placements were at A$4.05 and A$3.90.
- **One party on three sides.** Cameco is partner, only customer and holder of an option on 26 points of GLE at a fair price set by arbitration if needed.
- **Russia.** The US import ban ends in 2040. The licence runs to 2066. A peace deal could bring supply back sooner.
- **Rivals.** Urenco is licensed and adding capacity. Orano, Centrus and General Matter each have US$900M awards.

**It is three years on and the stock is down 90%. What happened?** The full-size test ran into 2029 and output fell short. The study put the plant at US$2.1B. Uranium was US$75. The federal loan did not come and Cameco stopped paying its half. Silex had paid GLE about {{K('fx')*0+R('capex','Bear','FY27')+R('capex','Bear','FY28')+R('capex','Bear','FY29'):m}} by June 2029 and had {{R('cash','Bear','FY29'):m}} left. The money figures come from my bear case. The events are my illustration.

**What would make me change my mind (up).** A signed federal loan for most of the plant. A feasibility study near US$1.3B with a cost below US$30 a pound shown to include building. Published test results. Or Cameco or another strategic buyer paying a price for part of GLE that values Silex's 51% above A$1B. A price near {{ZV('start',2):r}} would also do it.

**What I would sell on, if I owned it.** A test date moved past mid-2028. A share sale before the feasibility study. A cost estimate above US$1.8B for the first plant. Cameco cutting its payments.

## What I could not verify

- **The plant's cost, running cost and timing.** They come from machine-made transcripts of talks in November 2024, September 2026 and October 2026, which I read through a summarising tool. The AGM slide confirms "all-in cost currently <US$30/lb" as a Silex estimate. No study exists.
- **My own fill-ins.** 65% of building cost before first output, US$35M a year of GLE costs while it builds, and US$100M for the stake if no plant is funded (base), between the prices of 2008 and 2021.
- **Two contracts.** The price GLE pays for the waste is secret. So are the floor, ceiling and end date of the Cameco deal.
- **The royalty base.** The Annual Report says enrichment sales. Older notices say all revenue. I charge it on the enrichment work done, at the enrichment price.
- **The federal loan.** A 2020 notice set aside US$2B for such plants and named "laser isotope separation". Its last application date was 16 March 2022. The May 2026 guidance keeps the programme open but names no such sum. I found no sign that GLE has applied.
- **Tax.** US tax of {{K('ustax'):p}}, a {{K('leak'):p}} withholding on payments to Silex and the split of tax losses are my assumptions. Writing the plant off over five years and not fifteen gives {{R('tw_tax5','Base','FY26'):px}}.
- **Enrichment running costs.** Not disclosed. My figures leave base margins well above Urenco's 38%, so the enrichment value is generous.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
