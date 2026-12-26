# FlexQube (FLEXQ): one big customer, one unsigned order

> **Verdict: WATCH at {{price:px2}}. Wait for the full order.** The price is above my start-buying range, **{{ZV('start',0):px2}} to {{ZV('start',2):px2}}**, and {{price/V('val','W')-1:p}} above my weighted value of {{V('val','W'):px2}}. Buy more at **{{ZV('more',0):px2}} to {{ZV('more',2):px2}}**. **Three separate values, all under the price:** mine {{V('val','W'):n2}}, the first outside reader's about 25.5, the second's 27.5. Both readers would wait for the order. **What decides it:** an order of about US$26 million that is not signed. I give it 71% by 30 June 2027, a cut-off I chose myself. Signed, the range that day is {{R('z_w_yesx_lo','Base','FY26'):n2}} to {{R('z_w_yesx_hi','Base','FY26'):n2}}. Not signed, it is {{R('z_w_nox_lo','Base','FY26'):n2}} to {{R('z_w_nox_hi','Base','FY26'):n2}}. **Waiting can cost money.** On the day of the March order the share rose only 4%. But from 26 February, when the company spoke of final talks, to that day it rose 30%. Anyone who buys before the order should stay at 0.5% of a portfolio or less. The stricter test gives {{R('z_w_snow_lo','Base','FY26'):n2}} to {{R('z_w_snow_hi','Base','FY26'):n2}}, Avoid. It mixes my own numbers again, so it is not independent support for anything here. The chance of losing half in five years is about {{HALFN}}. Confidence: low. Prices as of {{date:d}}.

> **Trading: thin.** On a middle day of the last month SEK 477,000 changes hands. At a tenth of that, SEK 100,000 takes about {{R('z_d100','Base','FY26'):n}} trading days to buy or to sell, and SEK 500,000 about {{R('z_d500','Base','FY26'):n}}. Over the last year it was {{R('z_d100y','Base','FY26'):n}} and {{R('z_d500y','Base','FY26'):n}}. The price rose 38% on 14 December, the first trading day after the order news, and it can fall as fast. Use limit orders only.

| SEK a share | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px2}} | {{V('val','Base'):px2}} | {{V('val','Bull'):px2}} | {{V('val','W'):px2}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**The return.** {{V('irr5','W'):p}} a year is on the average price. The average of the three yearly returns is {{V('irr5avg','W'):p}}, because the most likely case loses most of the money.

**This word changed after two outside reviews.** Before them I had Start buying, 28.46, and 24.98 to 35.42. The main reason: my base sold this customer about SEK 1,500 million over 2027 to 2031, with no source. The company's own words support much less. I set all new inputs first and ran them once, but I had read both reviews, so the choice is not blind (see review.md). An early rough sum gave 43.51. About 7 of that was a big idea that I leave out.

{{BUYZONE}}

## The case in five points

1. **One customer made the jump.** An unnamed US buyer, "one of the world's largest e-commerce and logistics companies", ordered about SEK 293 million from August 2025 to September 2026. Third-quarter sales were SEK 206 million, against 17 a year before ([report](https://storage.mfn.se/8a5e1204-7a3c-4f1e-9c72-ee140aba77ba/q3-2026-report-eng.pdf)). By my split, it was about {{R('z_lgltm','Base','FY26'):n}} of the last 352 million of sales.
2. **It came back.** On 12 December it ordered US$4 million of parts for a next phase of about US$30 million ([release](https://storage.mfn.se/e6b999ac-b353-49b0-be45-072ce512d9da/flexqube-receives-orders-worth-4-musd-ahead-of-next-project-phase-with-a-potential-value-of-approximately-30-musd.pdf)). The rest "could be confirmed" in the first quarter of 2027, "subject to the outcome of commercial negotiations".
3. **The rest has not grown.** All other customers bring about SEK {{R('z_otltm','Base','FY26'):n}} million a year, by my sum. The company sold 113 million in 2021 and 105 million in 2025. It lost money in each year from 2021 to 2025.
4. **At volume it earns money.** The third quarter made SEK 53 million before interest and tax. Without a customs refund and with the cost of early payment, it was about {{R('z_q3adj','Base','FY26'):n}}, or {{R('z_q3om','Base','FY26'):p}} of sales.
5. **The price asks for more than base.** On cash flows alone, SEK 31.70 needs sales to grow about {{REV(2)['g']:p}} a year for ten years at a 10% margin. My base grows about 3% a year from the last twelve months and earns under 5%.

![Value per share by scenario against today's price](charts/value.png)

## The next year

| Sales, SEK millions | 2026 | 2027 | 2028 |
|---|---|---|---|
| My bear | {{R('rev','Bear','FY26'):n}} | {{R('rev','Bear','FY27'):n}} | {{R('rev','Bear','FY28'):n}} |
| **My base** | {{R('rev','Base','FY26'):n}} | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} |
| My bull | {{R('rev','Bull','FY26'):n}} | {{R('rev','Bull','FY27'):n}} | {{R('rev','Bull','FY28'):n}} |

The company gives no forecast, and I found no broker who covers it. **Do not carry the third quarter forward.** Signed work was about SEK 163 million: 109 at the end of September by my sum, and 54 ordered since. That is only {{R('z_sgn_base','Base','FY26'):p}} of what my base sells by the end of 2027. I expect about {{R('rev','Base','Q4 FY26'):n}} in the fourth quarter.

## If the future arrives

**FlexQube is not a frontier company today.** It makes carts, and a robot that docks with them and drives their motors. Navigation, safety parts and batteries are bought in. The tugger trains come from another maker. The robot is patented and real, but one buyer takes nearly all of it. A second buyer at volume would change my answer.

**The big idea:** the robot becomes a standard way to move carts. With sales of SEK 6,000 million in 2036, a little more than the largest listed maker of such robots sells now, and a 15% margin, the share would be worth about {{FR('px'):n}} kronor, {{FR('x'):n}} times today's price. That is {{FR('pv'):n}} in today's money, {{R('z_idea_x','Base','FY26'):n1}} times my bull. **I give it 4%, by judgment.** In my count, 3 of 57 companies grew more than nine times in five years, and this asks for 17 times in ten. **It is not in the value or the ranges.** Counted, it would lift the value to {{R('z_w_idea4_w','Base','FY26'):n2}} and the word to Start buying ({{R('z_w_idea4_lo','Base','FY26'):n2}} to {{R('z_w_idea4_hi','Base','FY26'):n2}}). A guess of that size may not decide the word.

## The large customer, site by site

The first halves of two sites brought US$19.5 million, "approximately 50 percent" of the plan there (second-quarter report, page 7). The next phase, about US$30 million, is the second half at both and a first half at a third site. So **a full site is worth about US$20 million** if the new one starts at the same size. I count in halves: the first order for a site is its first half, about US$10 million, and the second order completes it.

| | Today | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|
| Halves delivered in the year: bear | | {{R('first','Bear','FY27'):n1}} + {{R('second','Bear','FY27'):n1}} | {{R('first','Bear','FY28'):n1}} + {{R('second','Bear','FY28'):n1}} | 0 | 0 |
| **Base (first + second halves)** | | {{R('first','Base','FY27'):n1}} + {{R('second','Base','FY27'):n1}} | {{R('first','Base','FY28'):n1}} + {{R('second','Base','FY28'):n1}} | {{R('first','Base','FY31'):n1}} + {{R('second','Base','FY31'):n1}} | {{R('first','Base','FY36'):n1}} + {{R('second','Base','FY36'):n1}} |
| Bull | | {{R('first','Bull','FY27'):n1}} + {{R('second','Bull','FY27'):n1}} | {{R('first','Bull','FY28'):n1}} + {{R('second','Bull','FY28'):n1}} | {{R('first','Bull','FY31'):n1}} + {{R('second','Bull','FY31'):n1}} | {{R('first','Bull','FY36'):n1}} + {{R('second','Bull','FY36'):n1}} |
| Halves in use: bear | 2 | {{R('halves','Bear','FY27'):n1}} | {{R('halves','Bear','FY28'):n1}} | 0 | 0 |
| **Base** | **2** | {{R('halves','Base','FY27'):n1}} | {{R('halves','Base','FY28'):n1}} | {{R('halves','Base','FY31'):n1}} | {{R('halves','Base','FY36'):n1}} |
| Bull | 2 | {{R('halves','Bull','FY27'):n1}} | {{R('halves','Bull','FY28'):n1}} | {{R('halves','Bull','FY31'):n1}} | {{R('halves','Bull','FY36'):n1}} |

- **The company's own size.** It says that if what is verified so far is rolled out further, sales to this customer "over the coming years could amount to several hundred million Swedish kronor", and more with "a broader rollout" ([second-quarter report](https://storage.mfn.se/446ab9f5-8198-402e-8f4a-b0fc23d76d4a/q2-2026-report-eng.pdf), page 8). I read that as 300 to 900 million. The next phase alone is 315. My base sells it {{R('z_eq5_base','Base','FY26'):n}} million of equipment over 2027 to 2031, of which {{R('z_hv5_base','Base','FY26'):n}} for sites. That is still at the top of my reading, and service of about {{R('z_lg5_base','Base','FY26')-R('z_eq5_base','Base','FY26'):n}} million comes on top.
- **After the next phase, base has half a new site a year.** That makes about {{R('z_site_base','Base','FY26'):n1}} sites started by the end of 2031, two of them today. The customer has "several" that suit. Bull is the broader rollout: {{R('z_site_bull','Base','FY26'):n1}} sites. With 25% less from this customer the value is {{R('z_w_less_w','Base','FY26'):n2}} and the word Avoid. With 25% more it is {{R('z_w_more_w','Base','FY26'):n2}} and Start buying.
- **Service.** The company says 2027 service from the 2026 projects "could exceed" any single quarter of 2025. The best was 36 million. I take a bit under two thirds of that hope for those projects, and get {{R('z_sv27_base','Base','FY26'):n}} with the new halves. Two July orders of US$1.1 million were first called "additional components", then spare parts and service. I count such parts as one-time sales.
- **Service decides a lot.** At the low reading (half my service, no more parts) the value is {{R('z_w_svclo_w','Base','FY26'):n2}} ({{R('z_w_svclo_lo','Base','FY26'):n2}} to {{R('z_w_svclo_hi','Base','FY26'):n2}}, Avoid). At the high one (over 36 million from the 2026 projects alone) it is {{R('z_w_svchi_w','Base','FY26'):n2}} ({{R('z_w_svchi_lo','Base','FY26'):n2}} to {{R('z_w_svchi_hi','Base','FY26'):n2}}, Start buying by a hair).
- **A year's delay** of the next phase costs little: {{R('z_w_slip_w','Base','FY26'):n2}}.

**What if the customer leaves?** The company has not named it, and I do not know who it is. Large online stores do build robots of their own. One of them says its cart mover works at 25 US sites, and a new one is on the way ([press](https://gcn.com/amazon-unveils-next-gen-proteus-warehouse/20810/)). I do not claim that this is the customer.

- **My bear holds the full loss.** In half of these worlds the full order is signed and is the last. In the other half only the December parts come. The model holds the average: 1.7 of the 3 halves in 2027, then nothing. The robots are gone by 2031. The share is worth {{V('p5','Bear'):px2}} then, {{V('p5','Bear')/price:p}} of today's price. The record for the worst 40% of such small companies is 31%. I go lower because one customer is two-thirds of sales.
- **Tested both ways.** With a bear at the record, the value is {{R('z_w_bearrec_w','Base','FY26'):n2}}. If the customer stays small instead of leaving, it is {{R('z_w_stay_w','Base','FY26'):n2}}. If only the December parts come, it is {{R('z_w_stop_w','Base','FY26'):n2}}. The word is Watch in all three.
- **Own robot in the base case.** If the next phase is the last one there too, the value is {{R('z_w_own_w','Base','FY26'):n2}} and the word Avoid.

## Everyone else

| Base, SEK millions | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|
| Carts | {{R('oc_car','Base','FY27'):n}} | {{R('oc_car','Base','FY28'):n}} | {{R('oc_car','Base','FY31'):n}} | {{R('oc_car','Base','FY36'):n}} |
| Robots and tugger trains | {{R('oc_rob','Base','FY27'):n}} | {{R('oc_rob','Base','FY28'):n}} | {{R('oc_rob','Base','FY31'):n}} | {{R('oc_rob','Base','FY36'):n}} |
| Service | {{R('oc_srv','Base','FY27'):n}} | {{R('oc_srv','Base','FY28'):n}} | {{R('oc_srv','Base','FY31'):n}} | {{R('oc_srv','Base','FY36'):n}} |

The company splits sales by product for one quarter only, so this split is mine. Buyers are makers of cooling for data centers, car makers and their suppliers. If they never grow in base, the value is {{R('z_w_oth0_w','Base','FY26'):n2}}. The bull has a second large robot buyer. Without one it is {{R('z_w_nosecond_w','Base','FY26'):n2}}.

## Costs, profit and the dollar

| Base, SEK millions | 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|
| Sales | {{R('rev','Base','FY26'):n}} | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} | {{R('rev','Base','FY31'):n}} | {{R('rev','Base','FY36'):n}} |
| Operating result | {{R('ebit','Base','FY26'):n}} | {{R('ebit','Base','FY27'):n}} | {{R('ebit','Base','FY28'):n}} | {{R('ebit','Base','FY31'):n}} | {{R('ebit','Base','FY36'):n}} |
| Free cash flow | {{R('fcf','Base','FY26'):n}} | {{R('fcf','Base','FY27'):n}} | {{R('fcf','Base','FY28'):n}} | {{R('fcf','Base','FY31'):n}} | {{R('fcf','Base','FY36'):n}} |
| Shares, millions | {{R('sh','Base','FY26'):n1}} | {{R('sh','Base','FY27'):n1}} | {{R('sh','Base','FY28'):n1}} | {{R('sh','Base','FY31'):n1}} | {{R('sh','Base','FY36'):n1}} |

- **Its "gross margin" counts materials only.** I add freight, installation and factory staff. That leaves about {{R('z_gm_base','Base','FY26'):p}} of sales, not the 48% it shows for the third quarter. Materials 3 points higher give {{R('z_w_gmlo_w','Base','FY26'):n2}} and Avoid. Three points lower give {{R('z_w_gmhi_w','Base','FY26'):n2}}.
- **The dollar.** Most sales are in dollars. I use today's {{K('usd'):n2}} kronor. The last four quarters averaged {{R('z_fxavg','Base','FY26'):n2}}, so today's rate adds about {{R('z_fxlift','Base','FY26'):p}} to dollar sales. **A dollar 10% weaker takes the value to {{R('z_w_fxd_w','Base','FY26'):n2}} and the word to Avoid.** So does a return to that average.
- **Tariffs.** Carts for America are put together in South Carolina. Trains and robot parts come from Europe. Another 10% duty on those, not passed on, gives {{R('z_w_tar_w','Base','FY26'):n2}} and Avoid. I found no text that says whether carts are on the US metal list.

## Cash, quarter by quarter

On 30 September FlexQube had SEK 47 million of cash. The overdraft of 30 million was full, after the bank cut the limit from 40 million in 2025 (annual report, note 20). Another 10 million was pledged to the bank. Customers owed it about 120 million and had paid 30 million ahead, down from 116 in June.

| SEK millions | Q4 26 | Q1 27 | Q2 27 | Q3 27 | Q4 27 | Q1 28 | Q2 28 | Q3 28 | Q4 28 |
|---|---|---|---|---|---|---|---|---|---|
| **Bear: cash** | {{R('cash','Bear','Q4 FY26'):n}} | {{R('cash','Bear','Q1 FY27'):n}} | {{R('cash','Bear','Q2 FY27'):n}} | {{R('cash','Bear','Q3 FY27'):n}} | {{R('cash','Bear','Q4 FY27'):n}} | {{R('cash','Bear','Q1 FY28'):n}} | {{R('cash','Bear','Q2 FY28'):n}} | {{R('cash','Bear','Q3 FY28'):n}} | {{R('cash','Bear','Q4 FY28'):n}} |
| Paid ahead | {{R('cl','Bear','Q4 FY26'):n}} | {{R('cl','Bear','Q1 FY27'):n}} | {{R('cl','Bear','Q2 FY27'):n}} | {{R('cl','Bear','Q3 FY27'):n}} | {{R('cl','Bear','Q4 FY27'):n}} | {{R('cl','Bear','Q1 FY28'):n}} | {{R('cl','Bear','Q2 FY28'):n}} | {{R('cl','Bear','Q3 FY28'):n}} | {{R('cl','Bear','Q4 FY28'):n}} |
| Bills owed to it | {{R('ar','Bear','Q4 FY26'):n}} | {{R('ar','Bear','Q1 FY27'):n}} | {{R('ar','Bear','Q2 FY27'):n}} | {{R('ar','Bear','Q3 FY27'):n}} | {{R('ar','Bear','Q4 FY27'):n}} | {{R('ar','Bear','Q1 FY28'):n}} | {{R('ar','Bear','Q2 FY28'):n}} | {{R('ar','Bear','Q3 FY28'):n}} | {{R('ar','Bear','Q4 FY28'):n}} |
| **Base: cash** | {{R('cash','Base','Q4 FY26'):n}} | {{R('cash','Base','Q1 FY27'):n}} | {{R('cash','Base','Q2 FY27'):n}} | {{R('cash','Base','Q3 FY27'):n}} | {{R('cash','Base','Q4 FY27'):n}} | {{R('cash','Base','Q1 FY28'):n}} | {{R('cash','Base','Q2 FY28'):n}} | {{R('cash','Base','Q3 FY28'):n}} | {{R('cash','Base','Q4 FY28'):n}} |
| Paid ahead | {{R('cl','Base','Q4 FY26'):n}} | {{R('cl','Base','Q1 FY27'):n}} | {{R('cl','Base','Q2 FY27'):n}} | {{R('cl','Base','Q3 FY27'):n}} | {{R('cl','Base','Q4 FY27'):n}} | {{R('cl','Base','Q1 FY28'):n}} | {{R('cl','Base','Q2 FY28'):n}} | {{R('cl','Base','Q3 FY28'):n}} | {{R('cl','Base','Q4 FY28'):n}} |
| Bills owed to it | {{R('ar','Base','Q4 FY26'):n}} | {{R('ar','Base','Q1 FY27'):n}} | {{R('ar','Base','Q2 FY27'):n}} | {{R('ar','Base','Q3 FY27'):n}} | {{R('ar','Base','Q4 FY27'):n}} | {{R('ar','Base','Q1 FY28'):n}} | {{R('ar','Base','Q2 FY28'):n}} | {{R('ar','Base','Q3 FY28'):n}} | {{R('ar','Base','Q4 FY28'):n}} |
| **Bull: cash** | {{R('cash','Bull','Q4 FY26'):n}} | {{R('cash','Bull','Q1 FY27'):n}} | {{R('cash','Bull','Q2 FY27'):n}} | {{R('cash','Bull','Q3 FY27'):n}} | {{R('cash','Bull','Q4 FY27'):n}} | {{R('cash','Bull','Q1 FY28'):n}} | {{R('cash','Bull','Q2 FY28'):n}} | {{R('cash','Bull','Q3 FY28'):n}} | {{R('cash','Bull','Q4 FY28'):n}} |
| Paid ahead | {{R('cl','Bull','Q4 FY26'):n}} | {{R('cl','Bull','Q1 FY27'):n}} | {{R('cl','Bull','Q2 FY27'):n}} | {{R('cl','Bull','Q3 FY27'):n}} | {{R('cl','Bull','Q4 FY27'):n}} | {{R('cl','Bull','Q1 FY28'):n}} | {{R('cl','Bull','Q2 FY28'):n}} | {{R('cl','Bull','Q3 FY28'):n}} | {{R('cl','Bull','Q4 FY28'):n}} |
| Bills owed to it | {{R('ar','Bull','Q4 FY26'):n}} | {{R('ar','Bull','Q1 FY27'):n}} | {{R('ar','Bull','Q2 FY27'):n}} | {{R('ar','Bull','Q3 FY27'):n}} | {{R('ar','Bull','Q4 FY27'):n}} | {{R('ar','Bull','Q1 FY28'):n}} | {{R('ar','Bull','Q2 FY28'):n}} | {{R('ar','Bull','Q3 FY28'):n}} | {{R('ar','Bull','Q4 FY28'):n}} |

- **The next report hinges on one thing: were the bills paid?** If a third of the large customer's third-quarter bills were still open at year end, cash would be {{R('z_clate_base','Base','FY26'):n}} in base, not {{R('z_c4_base','Base','FY26'):n}}, and {{R('z_clate_bear','Base','FY26'):n}} in bear.
- **Advances can be billed and not yet paid.** The June report says bills rose "primarily from customer advances invoiced but not recognized as revenue". So the 116 million was not all cash. How much was unpaid: MISSING.
- **Bills sold early.** FlexQube pays to get its money sooner. Interest was SEK 4.0 million in the quarter. I take about 3 million of that as this cost, 1.8% of the customer's equipment sales. If the customer pays three weeks later and the cost is 3%, the value is {{R('z_w_epd_w','Base','FY26'):n2}}.
- **The overdraft.** If the bank ended it, the bear would fall below SEK 20 million in 2029. Base and bull would not. I did not find its terms for today.
- **I expect a share sale sooner or later, in base too.** My plan forces none there. But one late bill, a smaller overdraft or a large project would, and this company has sold shares every two years or so. If it sells SEK 30 million in 2027 at 20% under each case's market price, the value is {{R('z_w_sale30_w','Base','FY26'):n2}}. At 50 million it is {{R('z_w_sale50_w','Base','FY26'):n2}}. It hardly moves, because in bear and base the new shares still sell above my value. **At a price near SEK 20 it hurts:** the second reader put 20% more shares at SEK 20, and that cost their value 2.4.

| New shares | Bear | Base | Bull |
|---|---|---|---|
| First forced by my plan, to keep SEK 20 million of cash | 2030 | none | none |
| Needed by 2031, SEK millions | {{R('z_need_bear','Base','FY26'):n}} | 0 | 0 |
| Sold in 2029 to 2031 to match the record, SEK millions | {{R('z_rec_bear','Base','FY26'):n}} | {{R('z_rec_base','Base','FY26'):n}} | {{R('z_rec_bull','Base','FY26'):n}} |
| Shares in 2031 against today | {{R('z_sh_bear','Base','FY26'):n1}} times | {{R('z_sh_base','Base','FY26'):n1}} times | {{R('z_sh_bull','Base','FY26'):n1}} times |

Needed shares sell at each case's own price path, with no discount, because the last sale to funds was 0.7% under the market. Shares went up {{R('z_own5','Base','FY26'):n1}} times in five years. Growing small companies keep selling shares, so I assume they do.

## Valuation, odds and multiples

Cash flows and a 2031 share price weigh half each, at {{K('wacc'):p}} a year. I count no buyer: I found no bid or talks, and one customer that can leave would be a buyer's worry too.

| | What happens | Sales 2031 | Operating result 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | 1.7 of the next 3 halves come in 2027, then the customer stops | {{R('rev','Bear','FY31'):n}} | {{R('ebit','Bear','FY31'):n}} |
| Base ({{V('prob','Base'):p}}) | The order is signed. Half a new site a year after that | {{R('rev','Base','FY31'):n}} | {{R('ebit','Base','FY31'):n}} |
| Bull ({{V('prob','Bull'):p}}) | 1.3 to 2.1 new sites a year, and a second large buyer | {{R('rev','Bull','FY31'):n}} | {{R('ebit','Bull','FY31'):n}} |

**Why these odds.** I took 57 US makers whose small sales jumped two to six times in a year. By my rule, five years later 49% belong in bear (shrunk by a fifth or more, or vanished), 28% in base (up to twice the size) and 23% in bull (more than twice). Of the 15 whose report named one main customer, 57% belong in bear. The middle of both is {{R('z_od_be','Base','FY26'):p}} / {{R('z_od_ba','Base','FY26'):p}} / {{R('z_od_bu','Base','FY26'):p}}. I moved 5 points from bear to base because the customer came back in December. Without that shift the value is {{R('z_w_oddc_w','Base','FY26'):n2}}. With half the bull odds it is {{R('z_w_half8_w','Base','FY26'):n2}} and the word Avoid. I had seen the count before I wrote the rule. I know of eight suppliers with one very large customer: four fell sharply, one never got its large orders, three grew, among them Plug Power and Kornit. That list was found by search and is not in my rule, so it does not move the odds. A second record agrees with the count: of 222 small US loss-makers, 54% lost over half in five years and 8% made more than four times.

| Company value over 2031 sales, bear / base / bull | Weighted value | Start buying | Word |
|---|---|---|---|
| **Used: formula with the industry's discount, {{R('z_x5_bear','Base','FY26'):n1}} / {{R('z_x5_base','Base','FY26'):n1}} / {{R('z_x5_bull','Base','FY26'):n1}}** | {{V('val','W'):n2}} | {{ZV('start',0):n2}} to {{ZV('start',2):n2}} | **Watch** |
| Formula without that discount | {{R('z_w_norat_w','Base','FY26'):n2}} | {{R('z_w_norat_lo','Base','FY26'):n2}} to {{R('z_w_norat_hi','Base','FY26'):n2}} | Watch |
| Second reader's 0.8 / 1.7 / 2.7 | {{R('z_w_second_w','Base','FY26'):n2}} | {{R('z_w_second_lo','Base','FY26'):n2}} to {{R('z_w_second_hi','Base','FY26'):n2}} | Watch |
| Middle of seven listed robot and warehouse makers, {{R('z_peerx','Base','FY26'):n1}}; bear half | {{R('z_w_peers_w','Base','FY26'):n2}} | {{R('z_w_peers_lo','Base','FY26'):n2}} to {{R('z_w_peers_hi','Base','FY26'):n2}} | Avoid |
| Base and bull at 16 times operating profit, the middle of the five peers with a real profit | {{R('z_w_profit_w','Base','FY26'):n2}} | {{R('z_w_profit_lo','Base','FY26'):n2}} to {{R('z_w_profit_hi','Base','FY26'):n2}} | Avoid |
| Geekplus, 1.55 (Chinese, price evidence only); bear half | {{R('z_w_geek_w','Base','FY26'):n2}} | {{R('z_w_geek_lo','Base','FY26'):n2}} to {{R('z_w_geek_hi','Base','FY26'):n2}} | Avoid |
| Bear at 0.8 of the formula, not half | {{R('z_w_bear8_w','Base','FY26'):n2}} | {{R('z_w_bear8_lo','Base','FY26'):n2}} to {{R('z_w_bear8_hi','Base','FY26'):n2}} | Watch |

FlexQube sells at {{R('z_evs','Base','FY26'):n1}} times sales. On 26 December 2026 the seven sold at: AutoStore 8.6, Symbotic 6.6, Daifuku 2.1, Kardex 2.0, Geekplus 1.6, KION 1.0, Jungheinrich 0.9. **My base multiple is close to the middle one, but it is {{R('z_x5_base','Base','FY26')*R('rev','Base','FY31')/R('ebit','Base','FY31'):n}} times base operating profit in 2031, because base earns so little.** That is the weakest link in my value. The formula gives credit for base growth of {{R('z_gr5_base','Base','FY26'):p}} and bull growth of {{R('z_gr5_bull','Base','FY26'):p}}.

**The two methods disagree.** In base, cash flows give {{V('dcf','Base'):n2}} and the 2031 price gives {{V('pvexit','Base'):n2}}. On cash flows alone the weighted value is {{R('z_w_dcf_w','Base','FY26'):n2}} and the word is Avoid.

| One change at a time, SEK | Weighted value | Start buying | Word |
|---|---|---|---|
| As it stands | {{V('val','W'):n2}} | {{ZV('start',0):n2}} to {{ZV('start',2):n2}} | **Watch** |
| Stricter test: customer, other robots and carts drawn apart | {{R('z_w_snow_w','Base','FY26'):n2}} | {{R('z_w_snow_lo','Base','FY26'):n2}} to {{R('z_w_snow_hi','Base','FY26'):n2}} | Avoid |
| Large customer takes 25% less from 2027 | {{R('z_w_less_w','Base','FY26'):n2}} | {{R('z_w_less_lo','Base','FY26'):n2}} to {{R('z_w_less_hi','Base','FY26'):n2}} | Avoid |
| Large customer takes 25% more | {{R('z_w_more_w','Base','FY26'):n2}} | {{R('z_w_more_lo','Base','FY26'):n2}} to {{R('z_w_more_hi','Base','FY26'):n2}} | Start buying |
| Dollar 10% weaker, {{K('usd')*.9:n2}} | {{R('z_w_fxd_w','Base','FY26'):n2}} | {{R('z_w_fxd_lo','Base','FY26'):n2}} to {{R('z_w_fxd_hi','Base','FY26'):n2}} | Avoid |
| Fixed costs 10% higher from 2028 | {{R('z_w_fix_w','Base','FY26'):n2}} | {{R('z_w_fix_lo','Base','FY26'):n2}} to {{R('z_w_fix_hi','Base','FY26'):n2}} | Avoid |
| No money paid ahead by the customer | {{R('z_w_prepay_w','Base','FY26'):n2}} | {{R('z_w_prepay_lo','Base','FY26'):n2}} to {{R('z_w_prepay_hi','Base','FY26'):n2}} | Watch |
| Discount rate 10% | {{R('z_w_r10_w','Base','FY26'):n2}} | {{R('z_w_r10_lo','Base','FY26'):n2}} to {{R('z_w_r10_hi','Base','FY26'):n2}} | Watch |
| Discount rate 14% | {{R('z_w_r14_w','Base','FY26'):n2}} | {{R('z_w_r14_lo','Base','FY26'):n2}} to {{R('z_w_r14_hi','Base','FY26'):n2}} | Avoid |
| More new shares, 1.6 and 1.4 times | {{R('z_w_sh_w','Base','FY26'):n2}} | {{R('z_w_sh_lo','Base','FY26'):n2}} to {{R('z_w_sh_hi','Base','FY26'):n2}} | Watch |

{{HALF}}

## Catalysts and entry

**The main event is the full order, about US$26 million.** The company said it "could be confirmed" in the first quarter of 2027. It gave no firm date, so the cut-off, 30 June 2027, is mine. I give it 71%; the readers say 70% and 73%. Four of six earlier promises about this customer came as said. I add a little, because the same pattern in February, a small order for parts with a large one in talks, led to signed orders within three to seven weeks.

| SEK of 30 June 2027 | Weighted value | Start buying | Word at 31.70 | Stricter test, today's money |
|---|---|---|---|---|
| Signed (71%) | {{R('z_w_yesx_w','Base','FY26'):n2}} | {{R('z_w_yesx_lo','Base','FY26'):n2}} to {{R('z_w_yesx_hi','Base','FY26'):n2}} | Start buying | {{R('z_w_s_yes_lo','Base','FY26'):n2}} to {{R('z_w_s_yes_hi','Base','FY26'):n2}} |
| None by then (29%) | {{R('z_w_nox_w','Base','FY26'):n2}} | {{R('z_w_nox_lo','Base','FY26'):n2}} to {{R('z_w_nox_hi','Base','FY26'):n2}} | Avoid | {{R('z_w_s_no_lo','Base','FY26'):n2}} to {{R('z_w_s_no_hi','Base','FY26'):n2}} |

After a signing the bear takes the whole phase before the customer stops, so its small delivery does not drag the range down. The readers have 30 to 42.5 and 28.8 to 45.5 after a signing.

**10 February 2027, 08:00: the fourth-quarter report.** This is the only firm date. Good means sales of SEK 70 million or more and cash above 47 million. I give it 52%.

| SEK of 10 February 2027 | Weighted value | Start buying | Word at 31.70 | Stricter test, today's money |
|---|---|---|---|---|
| Good | {{R('z_w_goodx_w','Base','FY26'):n2}} | {{R('z_w_goodx_lo','Base','FY26'):n2}} to {{R('z_w_goodx_hi','Base','FY26'):n2}} | Start buying | {{R('z_w_s_good_lo','Base','FY26'):n2}} to {{R('z_w_s_good_hi','Base','FY26'):n2}} |
| Weak | {{R('z_w_weakx_w','Base','FY26'):n2}} | {{R('z_w_weakx_lo','Base','FY26'):n2}} to {{R('z_w_weakx_hi','Base','FY26'):n2}} | Avoid | {{R('z_w_s_weak_lo','Base','FY26'):n2}} to {{R('z_w_s_weak_hi','Base','FY26'):n2}} |

**What waiting costs.** In 2026 the share closed at 15.50 on 26 February, 19.45 on 18 March and 20.20 on 19 March, the day of the order. If a signing again comes after a 30% rise, the price would be about SEK {{price*1.3:n}}, above my range for a signed order. Then the answer stays no.

**What I would do.** Wait. Buy a small first position after the order is signed, if the price is then inside {{R('z_w_yesx_lo','Base','FY26'):n2}} to {{R('z_w_yesx_hi','Base','FY26'):n2}}, or before it at {{ZV('start',2):px2}} or less, with at most 0.5% of a portfolio. Stay away if there is no order by summer 2027. The chart does not help: the share is {{T['price']/T['sma200']-1:p}} above its 200-day average after one jump, and {{-T['dd_high']:p}} below its August high.

## Main risks to owning it

- **The customer walks or squeezes the price.** I found no published minimum. In May the company spoke of an autumn pilot of US$5.5 million. It got 1.1.
- **It has happened before.** Sales rose 82% in 2022 and fell 44% in 2023. Shares sold at SEK 70 in 2021 were followed by a sale at 16.30 in 2023.
- **Thin cash and a full overdraft.** One late bill would hurt.
- **Insiders.** The head of the robot unit sold 196,491 shares at about SEK 20 to 26 in spring 2026, and left the board in November. The chair and chief executive bought at 12.26 in October 2025.

## What I could not check

- Who the customer is, how many of its sites suit the robot, and what the contract says.
- The split of sales between customers and products, the order book and the number of robots. These are my sums.
- Today's terms of the overdraft and of the early-payment deals.
- Whether US metal tariffs name carts.
- Quarterly reports are not audited. 3 of 127 sums in the old accounts do not tie, all from a different layout. Balance and cash tie in the model.
