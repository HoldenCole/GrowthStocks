# Insulet (PODD): a strong, maturing device maker, just before its first real rivals

> **Verdict: WATCH at {{price:px2}}. Do not buy before the February guide.** I would start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. My weighted value is {{V('val','W'):px}}, {{abs(V('val','W')/price-1):p}} below the price. The price is only {{price/ZV('start',2)-1:p}} above the top of my range. Confidence: medium. Prices as of {{date:d}}.

**How firm is the word?** A stricter test also says Watch, with a lower top of $130. I ran 49 other tests, one change each. 33 say Watch, 11 Start buying, 1 Buy more and 4 Avoid. The odds rest on 18 companies, and only five of them stand for the bull. Leave out any one of the five and the word stays Watch. But Dexcom weighs most: without it the value is {{R('z_w_less_dx_w','Base','FY26'):px}}.

**My first run gave $137 and Start buying.** An independent review then found that my bull case had a profit margin that none of those five companies had reached after five years. Fixing that took $18 off the value and changed the word. This is a maturing device maker with one frontier project. It narrowly misses the growth this list asks for.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A fair range for the weighted value is $100 to $135. In the base case the cash flow model gives {{V('dcf','Base'):px}} and the 2031 sale price gives {{V('pvexit','Base'):px}}. The last column is the return on the average price. The average of the three yearly returns is only {{V('irr5avg','W'):p}}, because the bear case loses so much.

**The price needs the bull more often than I expect it.** It is fair if the bull case has a chance of {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}}. I give it {{V('prob','Bull'):p}}.

{{BUYZONE}}

## The case in five points

1. **The product is good and people reorder it.** The Omnipod is an insulin pump without a tube. More than 600,000 people wear one and about 90% stay each year. Sales grew {{HA('Total revenue','2025-12-31')/HA('Total revenue','2024-12-31')-1:p}} in 2025, and the operating margin has reached 18% over the last four quarters.
2. **US growth was already fading before any rival arrived.** US sales grew 28%, 20% and then 15% in the last three quarters. New US users were flat in the third. MiniMed's new US pumps rose more than 30% in about the same months ([call of 24 November](https://stockanalysis.com/stocks/mmed/transcripts/742186-q2-2027/), a third-party transcript). It calls that a clear gain in share.
3. **Three rivals launch tubeless pumps in the first half of 2027.** Two last longer than Omnipod's three days. One holds half as much insulin again. Pharmacy managers can now play four makers against each other.
4. **Type 2 is the main way to grow, and it leaks.** I estimate that more than a quarter of these users leave each year, against a tenth in type 1. The company does not publish the figure.
5. **The price asks for about {{REV(2)['g']:p}} growth a year for ten years at a 20% margin.** My base case has {{(R('rev','Base','FY36')/R('rev','Base','FY26'))**(1/10)-1:p}}. So the shares are not cheap on base. The bull is worth {{V('val','Bull')/price:x}} the price, and that is not enough at my odds.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market

| US$ millions | 2027 sales | 2028 sales | 2030 sales | 2027 / 2028 / 2030 operating profit |
|---|---|---|---|---|
| My base case | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} | {{R('rev','Base','FY30'):n}} | {{R('ebit','Base','FY27'):n}} / {{R('ebit','Base','FY28'):n}} / {{R('ebit','Base','FY30'):n}} |
| My three cases, weighted | {{V('prob','Bear')*R('rev','Bear','FY27')+V('prob','Base')*R('rev','Base','FY27')+V('prob','Bull')*R('rev','Bull','FY27'):n}} | {{V('prob','Bear')*R('rev','Bear','FY28')+V('prob','Base')*R('rev','Base','FY28')+V('prob','Bull')*R('rev','Bull','FY28'):n}} | {{V('prob','Bear')*R('rev','Bear','FY30')+V('prob','Base')*R('rev','Base','FY30')+V('prob','Bull')*R('rev','Bull','FY30'):n}} | {{V('prob','Bear')*R('ebit','Bear','FY27')+V('prob','Base')*R('ebit','Base','FY27')+V('prob','Bull')*R('ebit','Bull','FY27'):n}} / {{V('prob','Bear')*R('ebit','Bear','FY28')+V('prob','Base')*R('ebit','Base','FY28')+V('prob','Bull')*R('ebit','Bull','FY28'):n}} / {{V('prob','Bear')*R('ebit','Bear','FY30')+V('prob','Base')*R('ebit','Base','FY30')+V('prob','Bull')*R('ebit','Bull','FY30'):n}} |
| Brokers, average | 3,693 | 4,114 | 4,883 | 776 / 846 / 1,145 |

**On 2027 sales I agree with the brokers in base: 11.6% growth against their 11.7%.** The mix differs. I have US sales up {{R('rev_us','Base','FY27')/R('rev_us','Base','FY26')-1:p}}, below the 9% to 14% the company speaks of. Its low end assumes a steady price, and I take 4% off. I have sales abroad up {{R('rev_intl','Base','FY27')/R('rev_intl','Base','FY26')-1:p}}.

**The real gap is price after 2027, and it falls nearly whole to profit.** Brokers' figures imply a margin of about 23% in 2030. I hold it at {{R('ebit','Base','FY30')/R('rev','Base','FY30'):p}}. Their profit figures leave out some one-time costs and mine do not, which explains a small part.

**Why the market may be right.** A base case close to the brokers', with price down only 1% a year, lifts the weighted value to {{R('z_w_beat_w','Base','FY26'):px}}. The average broker target is $167, and the range runs from $110 to $200.

## Is this a frontier company that could be much bigger?

**Mostly no. It is a maturing device maker with one frontier project:** a pump that needs no input at all, even at meals. MiniMed, Tandem and Beta Bionics are working on the same thing.

**The growth test fails, narrowly.** This list asks for sales growth of 15% a year for five years in the bull case. Mine has {{R('z_g5_bull','Base','FY26'):p1}}. Base has {{R('z_g5_base','Base','FY26'):p1}} and bear {{R('z_g5_bear','Base','FY26'):p1}}. I did not bend the bull to pass.

**I tested a big idea and left it out.** In it, the no-input pump becomes normal care by 2036, also for people on one shot a day and for type 2 abroad. Users reach about 3 million and sales {{R('z_idea_rev','Base','FY26'):m}}. A share would be worth {{R('z_idea_pv','Base','FY26'):px}} today. That is only {{R('z_idea_x','Base','FY26'):x}} my bull case, because the bull already holds most of it. I set the bar at 1.5 times before the first run. I also looked at the pod as a carrier for other drugs. The company names no product, and that business has shrunk from $58M to about $20M, so it counts for nothing.

## The business: who pays, and how much

Insulet reports US sales and sales abroad. The split between type 1 and type 2 is mine. It ties to every user figure the company gives.

| Users, thousands | End 2025 | End 2026 | End 2031 bear / base / bull | Leave each year |
|---|---|---|---|---|
| US type 1 | 332 | {{R('t1_u','Base','FY26'):n}} | {{R('t1_u','Bear','FY31'):n}} / {{R('t1_u','Base','FY31'):n}} / {{R('t1_u','Bull','FY31'):n}} | about 10%, company |
| US type 2 | 55 | {{R('t2_u','Base','FY26'):n}} | {{R('t2_u','Bear','FY31'):n}} / {{R('t2_u','Base','FY31'):n}} / {{R('t2_u','Bull','FY31'):n}} | 27.5%, my estimate |
| Abroad | 220 | {{R('in_u','Base','FY26'):n}} | {{R('in_u','Bear','FY31'):n}} / {{R('in_u','Base','FY31'):n}} / {{R('in_u','Bull','FY31'):n}} | about 10% |

**How many people are left?** For type 2 the answer depends on who counts. The company says 2.5 million Americans take several shots a day and under 5% use an automated pump. Seagrove, a research firm, says 1.9 million and "less than 15%" on any pump. I use 2.2 million and 8%. My base case has Omnipod on {{R('t2_u','Base','FY31')/2200:p}} of them in 2031 and my bull case on {{R('t2_u','Bull','FY31')/2200:p}}.

**The type 2 loss rate cannot be read from the accounts.** Every rate from 20% to 40% fits the reported numbers.

| Type 2 users who leave each year, all cases | Weighted value | Start buying |
|---|---|---|
| 20% | {{R('z_w_t2_20_w','Base','FY26'):px}} | {{R('z_w_t2_20_lo','Base','FY26'):px}} to {{R('z_w_t2_20_hi','Base','FY26'):px}} |
| Mine: 27.5% in base, easing to 25% | {{V('val','W'):px}} | {{ZN('start')}} |
| 40% | {{R('z_w_t2_40_w','Base','FY26'):px}} | {{R('z_w_t2_40_lo','Base','FY26'):px}} to {{R('z_w_t2_40_hi','Base','FY26'):px}}: Watch |

**Why did US sales grow 14.7% while users grew "high teens"?** Sales per user fell about 3%. I tested four causes. Only higher rebates could come close to explaining it alone.

| Cause | Size needed to explain it all | Most I can support | If true, from here |
|---|---|---|---|
| More type 2 users, who pay less | They would pay 39% less | 10% less | Slips about half a point a year |
| Higher rebates | 2.1 points more of gross US sales | 2 points | Stays, and grows with each contract |
| Users on a break still counted | 12,000 users | 6,500 | Price is fine, user growth slows later |
| Less stock at wholesalers | $16M | $5M | Comes back in a quarter or two |

I do not assume the gap closes. That is half of the 4% I take off US price in 2027.

**Rebates owed rose 50% in a year, while US sales rose 14.7%.** They went from $184M to $275M. Three things explain the $91M:

- **More sales:** $27M.
- **A higher rebate rate, which stays:** $11M to $24M. That is 1 to 2 points more of gross sales. More than that would have cut sales per user by more than the 3% we saw.
- **Slower payment, which comes and goes:** $40M to $53M. Rebates owed ran at about 100 days until March and at 130 days in September. Bills owed to Insulet more than doubled too.

So over half may be timing. The lasting part is already in the price I start from. In base, rebates then take about 1.5 points more of gross sales each year, much as in 2025 and 2026. If the whole jump were rate, 2027 would look like my bear case, with price down 7%. The 10-Q does not explain it. Ask the company.

## Three rivals, and what happened to other leaders

| | Omnipod 5 | Beta Bionics Mint | Tandem Mobi, no tube | MiniMed Fit |
|---|---|---|---|---|
| US launch | On sale | Q1 2027 | H1 2027 | Spring 2027 |
| Wear | 3 days | 3 days | Up to 7 days | Up to 7 days |
| Insulin | 200 units | 200 | 200 | 300 |
| Paid a month per US user, after rebates | About $445 | About $420, plan | $350 to $400 | Not given |
| First-year supply | 100M pods a year | Over 20,000 people | Building up | About 20,000 people |

Insulet earns at least 6% more than two rivals. In base that gap closes by 2031 if they hold their prices. Supply is small in 2027. Price pressure comes sooner than lost users, because contracts are signed once a year. **Rebates rose 45% in 2025, to 25% of gross US sales, before any of these pumps were on sale.**

I listed eleven leaders in devices, drugs and tests that met a first real rival. Five shrank, two slowed and four kept growing fast. The four winners (clear braces, glucose sensors, two heart devices) sold into markets where most people had nothing yet. Insulin pumps look like that group. The devices with a price record lost about 4% a year on average. Hepatitis C drugs lost 31% in the first year.

| US price per user | 2027 | By 2031 | Rebates that means |
|---|---|---|---|
| Bear | -7% | {{R('t1_p','Bear','FY31')/460-1:p}} | 41% of gross sales |
| Base | -4% | {{R('t1_p','Base','FY31')/460-1:p}} | 35% |
| Bull | -2.5% | {{R('t1_p','Bull','FY31')/460-1:p}} | 29% |

**The pump that needs no meal input.** MiniMed plans to launch first, in the second half of 2027, for both types. Insulet plans 2028, for type 2 only. In base I let new type 2 users stand still in 2027 and grow again from 2028. If the type 2 system surely fails, the weighted value is {{R('z_w_t2lose_w','Base','FY26'):px}}. If it surely wins, {{R('z_w_t2win_w','Base','FY26'):px}}.

**Drugs and cells.** I give 30% to GLP-1 drugs taking away a quarter of new type 2 users by 2036. Management says they only delay insulin by about a year, and I found no independent test. I give 15% to cell therapy taking 15% of new type 1 users. Both are in base as lost users. Without them the weighted value rises by less than $1.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| All users, thousands | over 600 | {{R('all_u','Base','FY26'):n}} | {{R('all_u','Base','FY27'):n}} | {{R('all_u','Base','FY28'):n}} | {{R('all_u','Base','FY31'):n}} | {{R('all_u','Base','FY36'):n}} |
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

Free cash flow is after spending on software. It dips in 2026 because of new production lines and more unpaid wholesaler bills.

**Margins stand still.** Management wants about one point more a year. Scale does lower the cost per user. In my base case, lower prices take the gain away again.

**The balance sheet is safe.** Net debt is $378M. No convertible notes are left. The board added $1B to the buyback, to the end of 2028. My base case spends about {{R('buyback','Base','FY26')+R('buyback','Base','FY27')+R('buyback','Base','FY28'):m}} by then. It also repays the bank loan in 2031 and the notes in 2033 from cash. Stock pay is a cost in every year. Old options and share units are in the share count once.

## Valuation and scenarios

Cash flow and a 2031 sale price carry 43% each. The last 14% is a sale of the whole company at a 30% premium. Five of the 18 companies in my count were bought within about five years. I take half that, because Insulet is larger and the natural buyers would face competition questions. The discount rate is {{K('wacc'):p}}.

| | What happens | Users 2031 | Revenue 2031 | Operating margin 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Rivals split the market. Rebates climb. New type 1 users drop 40%. MiniMed owns the no-input pump. A warning letter delays new products | {{R('all_u','Bear','FY31'):n}},000 | {{R('rev','Bear','FY31'):m}} | {{R('ebit','Bear','FY31')/R('rev','Bear','FY31'):p}} |
| Base ({{V('prob','Base'):p}}) | Growth fades. Price slips 3% a year. The type 2 system launches late in 2028 | {{R('all_u','Base','FY31'):n}},000 | {{R('rev','Base','FY31'):m}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} |
| Bull ({{V('prob','Bull'):p}}) | More sellers bring more people to pumps. Omnipod 6 holds share. The no-input pump works at family doctors | {{R('all_u','Bull','FY31'):n}},000 | {{R('rev','Bull','FY31'):m}} | {{R('ebit','Bull','FY31')/R('rev','Bull','FY31'):p}} |

**Why these odds.** I wrote the rule before I saw any value. I took every US-listed device maker that reached at least $500M of sales after three years of growth above 15%, 18 in all, and looked five years on. Half grew less than 5.5% a year, 22% landed between, and 28% grew 12% or more. Failures are in.

**The bull margin comes from the same companies.** I had 26% in 2031. Of the 18, not one ended with that margin and growth of 12% or more. So I now use one rule for all five fast growers: how their margin changed over the period, without one-time items. Abiomed lost 2 points, Align gained 2, Dexcom gained 22, Mindray lost 4 and Penumbra gained 2. The average is +4. Added to Insulet's 18%, that gives {{R('ebit','Bull','FY31')/R('rev','Bull','FY31'):p}} in 2031 and, with the little we know of later years, {{R('ebit','Bull','FY36')/R('rev','Bull','FY36'):p}} in 2036.

**The count is small.** Every row counts by the same method. A bull company left out also leaves the margin rule.

| Bear / base / bull | Weighted value | Start buying | Signal |
|---|---|---|---|
| **My rule: 50 / 22 / 28** | {{V('val','W'):px}} | {{ZN('start')}} | **Watch** |
| Without Abiomed: 53 / 24 / 24 | {{R('z_w_less_ab_w','Base','FY26'):px}} | {{R('z_w_less_ab_lo','Base','FY26'):px}} to {{R('z_w_less_ab_hi','Base','FY26'):px}} | Watch |
| Without Align: 53 / 24 / 24 | {{R('z_w_less_al_w','Base','FY26'):px}} | {{R('z_w_less_al_lo','Base','FY26'):px}} to {{R('z_w_less_al_hi','Base','FY26'):px}} | Watch |
| Without Dexcom: 53 / 24 / 24 | {{R('z_w_less_dx_w','Base','FY26'):px}} | {{R('z_w_less_dx_lo','Base','FY26'):px}} to {{R('z_w_less_dx_hi','Base','FY26'):px}} | Watch |
| Without Mindray: 53 / 24 / 24 | {{R('z_w_less_mi_w','Base','FY26'):px}} | {{R('z_w_less_mi_lo','Base','FY26'):px}} to {{R('z_w_less_mi_hi','Base','FY26'):px}} | Watch |
| Without Penumbra: 53 / 24 / 24 | {{R('z_w_less_pe_w','Base','FY26'):px}} | {{R('z_w_less_pe_lo','Base','FY26'):px}} to {{R('z_w_less_pe_hi','Base','FY26'):px}} | Watch |
| Any one bear company out: 47 / 24 / 29 | {{R('z_w_lessbear_w','Base','FY26'):px}} | {{R('z_w_lessbear_lo','Base','FY26'):px}} to {{R('z_w_lessbear_hi','Base','FY26'):px}} | Watch, by cents |
| Slow next year: 53 / 35 / 12 | {{R('z_w_next_w','Base','FY26'):px}} | {{R('z_w_next_lo','Base','FY26'):px}} to {{R('z_w_next_hi','Base','FY26'):px}} | Avoid |
| Slow next year, no mergers: 33 / 50 / 17 | {{R('z_w_both_w','Base','FY26'):px}} | {{R('z_w_both_lo','Base','FY26'):px}} to {{R('z_w_both_hi','Base','FY26'):px}} | Watch |
| No mergers: 31 / 31 / 38 | {{R('z_w_org_w','Base','FY26'):px}} | {{R('z_w_org_lo','Base','FY26'):px}} to {{R('z_w_org_hi','Base','FY26'):px}} | Start buying |
| Eleven leaders, by my lines: 55 / 9 / 36 | {{R('z_w_lead_w','Base','FY26'):px}} | {{R('z_w_lead_lo','Base','FY26'):px}} to {{R('z_w_lead_hi','Base','FY26'):px}} | Start buying |

**Exit multiples.** The rule is halfway between what each case's own later cash flows are worth and what device makers with that growth fetch today, loss makers included. Base comes out at {{K('exit_eb5','Base'):x}} EBITDA before stock pay, or {{K('exit_eb5','Base')*R('ebitda_adj','Base','FY31')/R('ebitda','Base','FY31'):x}} after it. The middle peer in that growth band trades at 12.8x and Insulet at {{C('EV / EBITDA'):x}}, both after stock pay. Hologic was just sold for 13.6x. Base is sold in 2031 at {{V('p5','Base')*R('sh','Base','FY31')/R('ni','Base','FY31'):x}} that year's earnings. The bear gets {{K('exit_eb5','Bear')*R('ebitda_adj','Bear','FY31')/R('ebitda','Bear','FY31'):x}} after stock pay. That is below the 11.8x of the middle shrinking peer, and above embecta and Dentsply. At peer multiples in full, the weighted value is {{R('z_w_peer_w','Base','FY26'):px}}.

| What would flip the signal: one change at a time | Weighted value | Signal |
|---|---|---|
| As it stands | {{V('val','W'):px}} | Watch |
| A good / weak February guide | {{R('z_w_gd_hi_w','Base','FY26'):px}} / {{R('z_w_gd_lo_w','Base','FY26'):px}} | Buy more / Avoid |
| Type 2 system surely wins / fails | {{R('z_w_t2win_w','Base','FY26'):px}} / {{R('z_w_t2lose_w','Base','FY26'):px}} | Start buying / Watch |
| US price holds at the 2027 level | {{R('z_w_px_up_w','Base','FY26'):px}} | Start buying |
| US price 10% lower by 2031 in every case | {{R('z_w_px_dn_w','Base','FY26'):px}} | Watch |
| New US type 1 users 20% higher from 2027 | {{R('z_w_st_up_w','Base','FY26'):px}} | Start buying |
| Base margin 2 points higher | {{R('z_w_bm_up_w','Base','FY26'):px}} | Watch |
| Exit multiples 25% higher / lower | {{R('z_w_m_hi_w','Base','FY26'):px}} / {{R('z_w_m_lo_w','Base','FY26'):px}} | Start buying / Avoid |
| Cash flow alone, no sale price and no buyer | {{R('z_w_dcfo_w','Base','FY26'):px}} | Avoid |
| FDA stops US sales for three months | {{R('z_w_stop_w','Base','FY26'):px}} | Watch |
| No buyer / no premium in the bull case | {{R('z_w_nosale_w','Base','FY26'):px}} / {{R('z_w_noprem_w','Base','FY26'):px}} | Watch |
| Discount rate 9% / 11% | {{R('z_w_r9_w','Base','FY26'):px}} / {{R('z_w_r11_w','Base','FY26'):px}} | Watch |

## Catalysts and entry

**February 2027: the first guide for 2027.** Good means a middle of 11.6% growth or more, about $3.69B. That is where brokers and my base case sit.

**The chance is even.** I found a broker figure for ten of Insulet's last eleven first guides. Five were at or above it (2017, 2021, 2023, 2025, 2026) and five below (2016, 2019, 2020, 2022, 2024). The closest call was 2025.

**The values come from the count.** Of my 18 companies, eight grew 11.6% or more in their next year: none became bear, four base, four bull. Of the ten that grew less, nine became bear and one bull. I add one to each, because nothing is impossible.

| After the guide | Chance | Bear / base / bull | Weighted value | Start buying |
|---|---|---|---|---|
| 11.6% or more | 50% | 9 / 45 / 45 | {{R('z_w_gd_hi_w','Base','FY26'):px}} | {{R('z_w_gd_hi_lo','Base','FY26'):px}} to {{R('z_w_gd_hi_hi','Base','FY26'):px}} |
| Less | 50% | 77 / 8 / 15 | {{R('z_w_gd_lo_w','Base','FY26'):px}} | {{R('z_w_gd_lo_lo','Base','FY26'):px}} to {{R('z_w_gd_lo_hi','Base','FY26'):px}} |
| **Average** | | | **{{(R('z_w_gd_hi_w','Base','FY26')+R('z_w_gd_lo_w','Base','FY26'))/2:px}}** | Price today: {{price:px}} |

**Nobody should buy before it.** The average of the two outcomes is {{1-(R('z_w_gd_hi_w','Base','FY26')+R('z_w_gd_lo_w','Base','FY26'))/2/price:p}} below today's price. Waiting costs little: after a good guide I could still start buying up to {{R('z_w_gd_hi_hi','Base','FY26'):px}}. The real swing should be smaller than the table. A guide is not a year of sales, and Insulet's sales beat the brokers' earlier figure in all nine finished years, after good and weak guides alike.

**Then come two trials.** Main data are due to be complete on 22 February for Omnipod 6 and on 5 March for the type 2 system. Results may follow later. Rivals launch from the first quarter on. The new long-range plan is due with the guide. The old one, 20% growth a year to 2028, is under review.

**Chart.** The price is {{abs(T['price']/T['sma200']-1):p}} below its 200-day average and {{abs(T['dd_high']):p}} below its January high. **How I would act:** hold off until the February guide. Before it, only a price well under $128, the average of the two outcomes, would pay for the risk.

## Main risks to owning it

- **Price.** Each 1% on US net price is about $23M a year, nearly all profit. It moves my weighted value by about $2.
- **Quality.** Two pod corrections in 2026 got the FDA's most serious class. They covered 8.2 million pods and 53 serious events. Insulet reported no deaths tied to them. They cost about $50M.
- **Death reports.** The FDA received 122 reports in 2026, up to 9 December, that name Insulet and a death, against 30 in 2025. By the date of the event the rise is smaller: 53 in 2025 and 90 in 2026. So 31 of the 122 describe deaths of earlier years. Reports peaked at 30 in July and fell to 4 in November, though late ones may still come. They are unverified, can repeat, and do not show cause. The company says it found no safety problem. I draw no conclusion and keep watching.
- **A sales stop.** One of about five pump makers had its imports to the US banned in some 25 years. So I use 1% a year. Two serious corrections in one year argue for more, and 3% would take $2 to $3 off. A three-month stop that loses 12% of US users takes the weighted value down to {{R('z_w_stop_w','Base','FY26'):px}}.
- **Law.** The $59.4M award against EOFlow was reversed in May 2026, so I count nothing. A shareholder suit began in July 2026. I cannot size it.
- **People.** The chief executive came in April 2025. The company has had three finance chiefs in about 15 months.

**It is three years on and the stock has halved again. What happened?** MiniMed's pump held more insulin, lasted a week and needed no meal input. Insurers asked for more, and US price per user fell {{1-R('t1_p','Bear','FY29')/460:p}} by 2029. A third correction brought a warning letter, and the type 2 system came late. Sales in 2029 were {{R('rev','Bear','FY29'):m}}, close to 2026. The margin fell to {{R('ebit','Bear','FY29')/R('rev','Bear','FY29'):p}}. The company still earned {{R('fcf','Bear','FY29'):m}} of cash that year, so it was never in danger. It was just worth less.

**What would change my mind (up).** New US users growing with rivals on sale. Pharmacy contracts signed near today's rebates. A disclosed type 2 loss rate near 20%. Or a price below {{ZV('start',2):px}}.

**What I would sell on, if I owned it.** New US users down more than 15% on the year for two quarters in a row. Sales per US user down more than 8% on the year for two quarters in a row. An FDA warning letter or sales stop. A 2027 US guide with a middle below 5%. An operating margin below 16% for all of 2027.

## What I could not verify

- **The type 2 loss rate, and users by type.** The company gives neither. My split fits its floors, but others would too.
- **New users per quarter, and users on a break.** The company calls its count "estimated active users". Management has said the measure allows for a break from the pump. It does not say how many are on one.
- **The 2027 pharmacy contracts.** One of three was signed by 4 November. I found no later news.
- **The rebate rate by quarter, and why rebates owed jumped.** I assume the 2025 rate to split the rise.
- **The broker figure for 2018, and one-time items at Mindray.** Not found. The odds for threats and a sales stop are my judgment.
- **Vertex's cell therapy.** Its last report gives no status.
- **Call transcripts and rival figures** come from third parties. FDA inspection reports for the US plant were not found.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx, in data/spot_check.md and in data/research.md. This is research, not personal financial advice.)_
