# Pacific Metals (Tokyo: 5541): two good mines paying for a bad smelter

> **Verdict: WATCH at {{price:px}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that Hachinohe becomes the place where seabed metal is made. Confidence: medium on what the assets are worth, low on when the losses stop. The company calls itself PAMCO. Prices as of {{date:d}}. Figures are yen, and years end in March: FY28 is the year to March 2028. No analyst publishes a forecast.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years, with dividends | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years, with dividends | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The last column is the return on the average price. The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year. Returns fall short of my {{K('wacc'):p}} discount rate because cash piles up at the company after the plant shuts.

**How exact is this?** Not very. If nickel stays at today's price in every case, the weighted value is {{R('tw_ni_spot','Base','FY27'):px}}. If the board shuts the smelter in FY28, it is {{R('tw_shut28','Base','FY27'):px}}.

**The rule matters here.** The project's top price for a start asks for 7% a year from the share price alone. PAMCO pays about 5% a year in dividends, and the rule leaves them out. Counting them would lift the top to about {{R('f_topd','Base','FY27'):r}}, and today's price would be inside the range. I keep the rule, so the verdict is Watch. The returns in the next table also leave dividends out.

{{BUYZONE}}

## The case in five points

1. **It is four things, not one.** In the base case the cash is worth {{R('v_cash','Base','FY27'):px}} a share, the two mine stakes {{R('v_mines','Base','FY27'):px}} and other stakes {{R('v_oth','Base','FY27'):px}}. The fourth is a smelter that takes money away.
2. **The smelter's problem is fixed cost.** Ore and power use up nearly everything a tonne of nickel sells for. About ¥5.4B a year of plant and head office cost comes on top. A higher nickel price also lifts the ore price, so it does not rescue the plant.
3. **The price already expects years of losses.** It allows for {{R('m_cash','Base','FY27')+R('m_mines','Base','FY27')+R('m_oth','Base','FY27')-mktcap:m}} of them. That is about {{(R('m_cash','Base','FY27')+R('m_mines','Base','FY27')+R('m_oth','Base','FY27')-mktcap)/R('f_burn3','Base','FY27'):n1}} years at the base case pace. I expect a little more than that.
4. **The date the plant shuts is worth more than the nodules.** Shutting in FY28 instead of FY30 and FY31 adds {{R('tw_shut28','Base','FY27')-R('tw_now','Base','FY27'):px}} a share. Certain nodule work, on the terms discussed so far, adds {{R('tw_nod1','Base','FY27')-R('tw_now','Base','FY27'):px}}.
5. **It is an old smelter with a ticket, not a frontier company.** The ticket is real, but so far it is a processing fee with a thin margin.

![Base case value per share, part by part](charts/parts.png){5.6}

## Where I differ from the market, and why the market may be right

**Is it a cheap balance sheet, or is the market right to expect the cash to be burnt?** Mostly the market is right. Net assets are ¥62.4B and the market value is {{mktcap:m}}. The gap looks like a bargain. But in the base case I take off {{-(R('v_burn','Base','FY27')+R('v_close','Base','FY27')+R('v_lean','Base','FY27')+R('v_wc','Base','FY27')):px}} a share for losses, closing and a smaller head office, after stock is turned into cash. The price takes off {{(R('m_cash','Base','FY27')+R('m_mines','Base','FY27')+R('m_oth','Base','FY27')-mktcap)/shares:px}}.

**Where I differ on the near term.** The company expects a full-year operating loss of ¥6.0B. I expect {{-R('ebit','Base','FY27'):m}}, because it assumed nickel at US$16,601 for the second half and the price is US$14,880. It expects ordinary profit of ¥1.8B. I expect {{R('pbt','Base','FY27'):m}} before tax. The mines' operator has already published July to September, and PAMCO's share of that one quarter was about ¥2.9B.

**What could make management stop the losses?**

- **Votes.** Support for the president fell from 87% in 2023 to 57% in 2026. One more fall like the last one would lose the job.
- **Fewer activists, though.** City Index Eleventh sold its 10% to the company in June 2025. Nippon Steel sold its 10% in April 2025. No large holder is pushing in public.
- **Their own words.** In May 2026 management said it may even consider withdrawing from ferronickel. In November it said break-even had become harder to reach. It gave no test and no date.
- **Money.** In the base case cash falls to {{R('cash','Base','FY30'):m}} by March 2030, with no new shares sold.

**Why I may be too harsh.** PAMCO beat its first forecast of ordinary profit in five of the last six years. **Why I may be too kind.** I have the board shut the plant in FY31 in the base case. It has not said it will. Two more years of waiting cost {{R('tw_now','Base','FY27')-R('tw_shut2','Base','FY27'):px}} a share.

## If the future arrives: seabed metal is made in Hachinohe

Suppose the first line works and the rules hold. TMC, the Japanese state and one more group send nodules. By 2035 all three furnaces run on them, at 3.9M wet tonnes a year. Sales reach {{FR('rev'):m}} at a {{FR('mg'):p}} operating margin.

| If it happens | |
|---|---|
| Share price in March 2037, with dividends on the way | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**I give it {{FR('me'):p}}.** One line working has about {{.35*R('f_pe','Bear','FY27')+.45*R('f_pe','Base','FY27')+.2*R('f_pe','Bull','FY27'):p}} odds in my three cases. Filling all three, with more than one customer, I put at one in six after that. It lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% odds it would be {{FR('v10'):px}}.

**This is the big idea, counted once.** One line sits inside the three cases, times its odds, and adds {{V('prob','Base')*R('v_nod','Base','FY27')+V('prob','Bull')*R('v_nod','Bull','FY27'):px}} a share. Three lines sit here and nowhere else.

**Growth test for the list: passes in the bull case only.** The test is 15% a year for five years. Bull sales grow {{(R('rev','Bull','FY31')/9414)**.2-1:p}} a year from FY26 to FY31. That needs more nickel tonnes, a higher nickel price and nearly even odds of nodules. In the base case sales shrink, because the plant shuts. Weighted by odds, FY31 sales are {{V('prob','Bear')*R('rev','Bear','FY31')+V('prob','Base')*R('rev','Base','FY31')+V('prob','Bull')*R('rev','Bull','FY31'):m}}, below FY26. Fee income would also be mostly cost passed through, so sales would grow far faster than profit.

**What would raise my odds by 2029:** a US permit that allows processing in Japan, a signed contract in which others pay for the furnace, and a campaign at full scale. The test furnace was 4,000 kVA. The real one is 80,000.

## The business

**The mines.** PAMCO owns 36.0% of Rio Tuba and 33.5% of Taganito in the Philippines. Nickel Asia controls both. They sell high-grade ore for export and low-grade ore to nearby plants. Over 2024 and 2025 they paid out about 98% of their profit. The dividends are PAMCO's real income.

**The smelter.** Hachinohe sold {{3962:n}} tonnes of nickel in FY26, down from 27,060 in FY22. Indonesian plants make the same product more cheaply. Nippon Steel buys about three quarters of PAMCO's sales. In my model {{R('x_con','Base','FY28'):n2}} million yen is left per tonne in FY28 before fixed cost.

**The matte plan.** From late 2027 PAMCO wants to make nickel matte, partly from recycled feed. Its plan put the saving at about 10% of cost. The start has already slipped by half a year, and the company now declines to give the size. No parallel ferronickel is planned.

**The nodules.** TMC wants to collect metal-rich lumps from the Pacific floor and pay PAMCO to process them. TMC's chief executive quotes about US$170 a wet tonne. TMC's own study implies about US$130, and Indonesia about US$80. PAMCO's margin is not agreed. TMC calls Japan the route until a plant in Texas is ready.

![The mines pay and the smelter spends](charts/history.png){5.2}

## Growth, margins and cash

| Base case, ¥B | FY26 actual | FY27 | FY28 | FY30 | FY32 | FY36 |
|---|---|---|---|---|---|---|
| Sales | {{HA('Total revenue','2026-03-31'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY30'):m}} | {{R('rev','Base','FY32'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating profit | {{HA('Operating income','2026-03-31'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY30'):m}} | {{R('ebit','Base','FY32'):m}} | {{R('ebit','Base','FY36'):m}} |
| Net profit | {{HA('Net income','2026-03-31'):m}} | {{R('ni','Base','FY27'):m}} | {{R('ni','Base','FY28'):m}} | {{R('ni','Base','FY30'):m}} | {{R('ni','Base','FY32'):m}} | {{R('ni','Base','FY36'):m}} |
| Cash and securities | {{HA('Cash, restricted cash and marketable securities','2026-03-31'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY30'):m}} | {{R('cash','Base','FY32'):m}} | {{R('cash','Base','FY36'):m}} |

**Past pace beside forecast.** Nickel tonnes fell about 38% a year from FY22 to FY26. I hold them flat in the bear case and let them rise to 4,500 in the base case when matte starts. The bull case reaches 6,500, which matches the metal sales in the company's own plan. That plan is the only reason for the step up, and the last one missed its operating profit by about ¥32B over three years.

**A mix of outcomes.** From FY31 the table blends a shut plant with a one-in-ten chance of nodule work. No real year will look like it. The FY31 loss of {{-R('ebit','Base','FY31'):m}} is the closing year.

**No case sells new shares.** The lowest cash balance is {{R('cash','Bear','FY35'):m}}, in the bear case, after it sells its other stakes to pay for closing.

![Sales by line in the base case. The smelter shuts in FY31](charts/revenue.png){5.6}

![Mine dividends against the operating result, by case](charts/engines.png){5.6}

## Valuation and scenarios

| Yen per share | Bear | Base | Bull |
|---|---|---|---|
| Cash, after the December dividend | {{R('v_cash','Bear','FY27'):px}} | {{R('v_cash','Base','FY27'):px}} | {{R('v_cash','Bull','FY27'):px}} |
| Mine stakes | {{R('v_mines','Bear','FY27'):px}} | {{R('v_mines','Base','FY27'):px}} | {{R('v_mines','Bull','FY27'):px}} |
| Other stakes | {{R('v_oth','Bear','FY27'):px}} | {{R('v_oth','Base','FY27'):px}} | {{R('v_oth','Bull','FY27'):px}} |
| Smelter and head office until closing | {{R('v_burn','Bear','FY27'):px}} | {{R('v_burn','Base','FY27'):px}} | {{R('v_burn','Bull','FY27'):px}} |
| Closing cost, less land | {{R('v_close','Bear','FY27'):px}} | {{R('v_close','Base','FY27'):px}} | none |
| Head office afterwards | {{R('v_lean','Bear','FY27'):px}} | {{R('v_lean','Base','FY27'):px}} | none |
| Stock and bills turned into cash | {{R('v_wc','Bear','FY27'):px}} | {{R('v_wc','Base','FY27'):px}} | {{R('v_wc','Bull','FY27'):px}} |
| Nodules, one line, times odds | none | ¥{{R('v_nod','Base','FY27'):n}} | {{R('v_nod','Bull','FY27'):px}} |
| **Value** | **{{V('val','Bear'):px}}** | **{{V('val','Base'):px}}** | **{{V('val','Bull'):px}}** |

**What the mine stakes are worth.** At Nickel Asia's price of 6.6 times profit they would be ¥42B. At its price to book they would be ¥12.5B. I trust neither. Nickel Asia controls the cash, and 2025 had an unusually high ore price. Book says little about mines that pay out nearly all profit. I trust the dividends: tonnes times price, less costs, royalties and tax, until the ore runs out. That gives {{R('f_pvm','Base','FY27'):m}}. I then take off {{K('disc'):p}}, because a minority holder cannot set the dividend or sell easily. Studies of such discounts average 13% to 45%. The result is {{R('m_mines','Base','FY27'):m}}, or 4.7 times 2025 profit. The mine model comes within 5% of reported profit for 2024 to September 2026 taken together.

**One nickel path drives everything in each case.** It moves both the mines and the smelter.

| | Bear, {{V('prob','Bear'):p}} | Base, {{V('prob','Base'):p}} | Bull, {{V('prob','Bull'):p}} |
|---|---|---|---|
| Nickel in FY28 and FY30, US$ | {{R('lme','Bear','FY28'):n}}, {{R('lme','Bear','FY30'):n}} | {{R('lme','Base','FY28'):n}}, {{R('lme','Base','FY30'):n}} | {{R('lme','Bull','FY28'):n}}, {{R('lme','Bull','FY30'):n}} |
| Where it comes from | Below spot; surplus grows | Spot, moving toward the World Bank forecast | World Bank, then TMC's study |
| Matte saving a tonne | ¥0.10M | ¥0.35M | ¥0.70M |
| Smelter | Shuts in FY30, cash short | Shuts in FY31 after a review | Breaks even in FY30, stays |
| Closing cost | ¥12B | ¥8B | none |
| Nodule odds, first ore | {{K('pn','Bear'):p}}, refused | {{K('pn','Base'):p}}, FY32 | {{K('pn','Bull'):p}}, FY31 |

- **Bear.** Nickel is already near this path. It loses most of your money without a disaster: the plant simply stays open too long.
- **Base.** The board acts late, but it acts.
- **Bull.** This is the case where management delivers on its current dates. It needs nickel up by a third. Its weight also stands for half-wins, such as nickel up without matte. The strict test above splits those apart.

**Closing cost is not disclosed.** I built a range from published cases. Japan Display expects about ¥6M a person in leaving pay, which gives ¥2.3B here. The ore contract provision is ¥1.3B. Clearing the site at the cost per hectare of the Mozal aluminium smelter adds up to ¥8.3B. The range is ¥3.6B to ¥13B.

**Nodules, if they were certain.** On my terms one line lifts the base case to {{R('f_nodps','Base','FY27'):px}} and the bull case to {{R('f_nodps','Bull','FY27'):px}}. In the bear case PAMCO pays for the whole furnace, the work is worth less than closing, and the board refuses. The refit cost is not disclosed. I use ¥10B to ¥14B, from what the company's plan leaves after upkeep, with none to half of it paid by others.

**Cross-checks.** The year-five price, brought back to today with the dividends, comes within about 5% of the weighted value. The ReverseDCF tab finds no sensible growth rate, because this price rests on cash and stakes and not on sales.

| One change at a time | Bear | Base | Bull | Weighted | Start up to | Signal |
|---|---|---|---|---|---|---|
| Model as it stands | {{R('t_now','Bear','FY27'):px}} | {{R('t_now','Base','FY27'):px}} | {{R('t_now','Bull','FY27'):px}} | {{R('tw_now','Base','FY27'):px}} | {{R('ts_now','Base','FY27'):px}} | Watch |
| **Nodule work certain, on my terms** | {{R('t_nod1','Bear','FY27'):px}} | {{R('t_nod1','Base','FY27'):px}} | {{R('t_nod1','Bull','FY27'):px}} | {{R('tw_nod1','Base','FY27'):px}} | {{R('ts_nod1','Base','FY27'):px}} | Watch |
| **Nodule work certain, and PAMCO earns half on top of cost** | {{R('t_nod1m','Bear','FY27'):px}} | {{R('t_nod1m','Base','FY27'):px}} | {{R('t_nod1m','Bull','FY27'):px}} | {{R('tw_nod1m','Base','FY27'):px}} | {{R('ts_nod1m','Base','FY27'):px}} | Buy more |
| No nodule work | {{R('t_nod0','Bear','FY27'):px}} | {{R('t_nod0','Base','FY27'):px}} | {{R('t_nod0','Bull','FY27'):px}} | {{R('tw_nod0','Base','FY27'):px}} | {{R('ts_nod0','Base','FY27'):px}} | Avoid |
| Smelter shuts in FY28 | {{R('t_shut28','Bear','FY27'):px}} | {{R('t_shut28','Base','FY27'):px}} | {{R('t_shut28','Bull','FY27'):px}} | {{R('tw_shut28','Base','FY27'):px}} | {{R('ts_shut28','Base','FY27'):px}} | Start buying |
| Smelter shuts two years later | {{R('t_shut2','Bear','FY27'):px}} | {{R('t_shut2','Base','FY27'):px}} | {{R('t_shut2','Bull','FY27'):px}} | {{R('tw_shut2','Base','FY27'):px}} | {{R('ts_shut2','Base','FY27'):px}} | Avoid |
| Nickel 10% higher from FY28 | {{R('t_ni_up','Bear','FY27'):px}} | {{R('t_ni_up','Base','FY27'):px}} | {{R('t_ni_up','Bull','FY27'):px}} | {{R('tw_ni_up','Base','FY27'):px}} | {{R('ts_ni_up','Base','FY27'):px}} | Start buying |
| Nickel 10% lower from FY28 | {{R('t_ni_dn','Bear','FY27'):px}} | {{R('t_ni_dn','Base','FY27'):px}} | {{R('t_ni_dn','Bull','FY27'):px}} | {{R('tw_ni_dn','Base','FY27'):px}} | {{R('ts_ni_dn','Base','FY27'):px}} | Avoid |
| Nickel stays at US$14,880 | {{R('t_ni_spot','Bear','FY27'):px}} | {{R('t_ni_spot','Base','FY27'):px}} | {{R('t_ni_spot','Bull','FY27'):px}} | {{R('tw_ni_spot','Base','FY27'):px}} | {{R('ts_ni_spot','Base','FY27'):px}} | Avoid |
| Ore keeps today's price against nickel | {{R('t_ore_now','Bear','FY27'):px}} | {{R('t_ore_now','Base','FY27'):px}} | {{R('t_ore_now','Bull','FY27'):px}} | {{R('tw_ore_now','Base','FY27'):px}} | {{R('ts_ore_now','Base','FY27'):px}} | Start buying |
| Ore back to its 2022 to 2024 link | {{R('t_ore_old','Bear','FY27'):px}} | {{R('t_ore_old','Base','FY27'):px}} | {{R('t_ore_old','Bull','FY27'):px}} | {{R('tw_ore_old','Base','FY27'):px}} | {{R('ts_ore_old','Base','FY27'):px}} | Avoid |
| No minority discount | {{R('t_disc0','Bear','FY27'):px}} | {{R('t_disc0','Base','FY27'):px}} | {{R('t_disc0','Bull','FY27'):px}} | {{R('tw_disc0','Base','FY27'):px}} | {{R('ts_disc0','Base','FY27'):px}} | Watch |
| Minority discount 45% | {{R('t_disc45','Bear','FY27'):px}} | {{R('t_disc45','Base','FY27'):px}} | {{R('t_disc45','Bull','FY27'):px}} | {{R('tw_disc45','Base','FY27'):px}} | {{R('ts_disc45','Base','FY27'):px}} | Avoid |
| Closing costs 50% more | {{R('t_clo+','Bear','FY27'):px}} | {{R('t_clo+','Base','FY27'):px}} | {{R('t_clo+','Bull','FY27'):px}} | {{R('tw_clo+','Base','FY27'):px}} | {{R('ts_clo+','Base','FY27'):px}} | Avoid |
| Cash and other stakes counted at 80% | {{R('t_cash80','Bear','FY27'):px}} | {{R('t_cash80','Base','FY27'):px}} | {{R('t_cash80','Bull','FY27'):px}} | {{R('tw_cash80','Base','FY27'):px}} | {{R('ts_cash80','Base','FY27'):px}} | Watch |
| Discount rate 8% | {{R('t_r8','Bear','FY27'):px}} | {{R('t_r8','Base','FY27'):px}} | {{R('t_r8','Bull','FY27'):px}} | {{R('tw_r8','Base','FY27'):px}} | {{R('ts_r8','Base','FY27'):px}} | Watch |
| Discount rate 12% | {{R('t_r12','Bear','FY27'):px}} | {{R('t_r12','Base','FY27'):px}} | {{R('t_r12','Bull','FY27'):px}} | {{R('tw_r12','Base','FY27'):px}} | {{R('ts_r12','Base','FY27'):px}} | Watch |
| Bull odds 10%, bear 45% | {{R('t_odds1','Bear','FY27'):px}} | {{R('t_odds1','Base','FY27'):px}} | {{R('t_odds1','Bull','FY27'):px}} | {{R('tw_odds1','Base','FY27'):px}} | {{R('ts_odds1','Base','FY27'):px}} | Avoid |
| Bull odds 30%, bear 25% | {{R('t_odds2','Bear','FY27'):px}} | {{R('t_odds2','Base','FY27'):px}} | {{R('t_odds2','Bull','FY27'):px}} | {{R('tw_odds2','Base','FY27'):px}} | {{R('ts_odds2','Base','FY27'):px}} | Start buying |

**What flips the signal.** Up to Start buying: nickel about 10% higher in every case, today's ore price holding, or a closing date in FY28. Down to Avoid: nickel 5% lower, ore back to its old link, two more years of waiting, closing costs half as high again, or no nodule work at all. Several of these are small moves. That is why the confidence is low.

The Frontier case adds {{FR('vme')-V('val','W'):px}} to the weighted value.

![Value per share by case, with both buying ranges](charts/value.png){5.2}

## Catalysts and entry

- **February 2027:** the next quarter should show the strong July to September at the mines.
- **May 2027:** full-year results and a review of the plan. Look for the size of the matte saving, or an exit date.
- **October 2027 to March 2028:** matte starts. This is the first real test of the smelter.
- **By the end of 2027:** TMC hopes for its US permit. PAMCO also needs a waiver to process in Japan.

**Chart.** The shares are in a downtrend, 42% below the March high, with a bounce since November. The start-buying range begins just under the November low of ¥1,957. A buy would follow a break of support, so check first what broke it.

![Price and averages](charts/technicals.png){4.2}

## Main risks to owning it

**It is three years on and the stock is down 70%. What happened?** Nickel stayed near US$14,000. Ore lost its premium and mine dividends fell by more than half. Matte started late and saved little. The board kept the plant open for the sake of nodules, and TMC's permit was tied up in court. Cash fell under ¥10B, the dividend was cut and closing cost more than anyone had said.

- **You do not control anything.** Nickel Asia sets the mine dividends. PAMCO's board decides how long to subsidise the smelter.
- **Philippine rules.** A new law adds royalties and a windfall tax. Taganito's mining right needs renewal in 2034. I give that {{K('ren','Base'):p}} odds in the base case.
- **Coral Bay closes.** Sumitomo Metal Mining decided on 21 December to stop the plant that buys Rio Tuba's low-grade ore, in April 2028. I end those sales then in every case.
- **The yen.** At 140 to the dollar the weighted value is {{R('tw_yen','Base','FY27'):px}}.

**What would change my mind for the better:** a dated exit from ferronickel, a buy-back paid from surplus cash, or a nodule contract that shares the metal price. If PAMCO earned half on top of its cost and the work were certain, the weighted value would be {{R('tw_nod1m','Base','FY27'):px}}.

**What I would sell on, once I owned it:** cash and securities below ¥11B in March 2029 with the plant still open and no exit date (the base case has {{R('cash','Base','FY29'):m}}), a refit that PAMCO pays for alone, or nickel under US$14,000 for a year.

## What I could not verify

- **The matte saving, the closing cost and the refit cost.** The company discloses none of them. All three are my estimates.
- **Ore use and freight at the smelter.** I set them so that the model matches the cash losses of the last 18 months within 5%. It misses FY25 by a wide margin, because fixed cost was higher then.
- **The sale terms of the mine stakes.** I found no agreement that says who may buy them.
- **The Coral Bay date.** April 2028 comes from one trade-press report of the company's decision. An earlier report gave a window of fiscal 2028 to 2030.
- **The nodule fee.** US$170 is a remark by TMC's chief executive, not a contract.
- **Other stakes.** Pacific Sowa and MiRESSO are unlisted. I cut their book value.
