# Primoco UAV (PRIUA): a record year, and nothing signed after it

> **Verdict: WATCH at {{price:px2}}, close to Avoid.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that it becomes Europe's standard patrol aircraft. The price is {{price/ZV('start',2)-1:p}} above the top of that range, and my limit for Watch is 25%. Above {{ZV('start',2)*1.25:px}} it is an Avoid. **On the stricter test it is an Avoid already.** With my own named peers in place of the shared formula for sale prices it is a Watch too. The word moved from Avoid on 26 December 2026, when I took things out of the bear case that no source backs. Confidence: medium that the price is too high without a large order, low on the word and on the exact value, because most of it rests on aircraft nobody has ordered yet. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**Read the returns with care.** The 5-year figure in the last column is the return on the average price, which one big winner lifts. The average of the three returns is {{V('irr5avg','W'):p}} a year.

**How exact is this?** Not very. The weighted value runs from about 185 if no large order comes by the end of 2027 to about 600 if one does. For the base case, the cash flow model gives {{V('dcf','Base'):px}} and the year-five sale price gives {{V('pvexit','Base'):px}}.

The company is worth {{mktcap:m}} on the market (about US$115M). It has {{shares:n2}}M shares, one class, no options and no share pay. No new shares have been sold since 2021. All money is in Czech crowns (CZK) unless marked.

{{BUYZONE}}

On the stricter test the price is 29% above the top of the range, which is an Avoid.

**What would flip this signal.** Each line is one change with all else equal; the full list is in the WhatIf tab.

| Change | Top of range | Signal |
|---|---|---|
| Deal A signed | 782 | Start buying |
| Buyers in 2031 pay 22.7x EBITDA, the middle of 13 European peers | 724 | Start buying |
| Aid orders return to 14 a year | 583 | Start buying |
| Large deals signed at the best rate on record (31% of the claim) | 578 | Start buying |
| Discount rate 10% | 530 | Watch |
| No plant without a large order | 485 | Watch |
| Bear as mild as the record (18 aircraft in 2031) | 484 | Watch |
| **My numbers** | **456** | **Watch** |
| My own peers' multiples (10x EBITDA) | 456 | Watch |
| Bear stays at 7 aircraft a year | 448 | Watch |
| Buyers count only half of the cash | 443 | Avoid |
| The bear case as it was before this review | 439 | Avoid |
| Materials at 51% of sales, the latest batch | 430 | Avoid |
| Non-aid orders stay at 10 a year | 407 | Avoid |
| Aid ends and nothing replaces it | 361 | Avoid |
| No large deal in any case | 339 | Avoid |

## The case in five points

1. **2026 will probably be a record.** Primoco delivered 14 aircraft in nine months and has 18 more due in the fourth quarter. That makes about {{R('rev','Base','FY26'):m}} of sales and {{R('ebitda_adj','Base','FY26'):m}} of EBITDA (profit before interest, tax and depreciation).
2. **Nothing is signed for 2027.** Only two aircraft were sold in nine months, against a target of 50 for the year. I found no order announced since September.
3. **So 2026 is a peak, not a run rate.** With no large deal I have 15 deliveries in 2027, sales of {{R('rev','Base','FY27'):m}} and EBITDA of {{R('ebitda_adj','Base','FY27'):m}}. After customer advances, the stock costs {{(mktcap-HQ('Cash less customer advances','2026-09-30'))/R('ebitda_adj','Base','FY26'):x}} EBITDA on 2026 and {{(mktcap-HQ('Cash less customer advances','2026-09-30'))/R('ebitda_adj','Base','FY27'):x}} on 2027.
4. **Two large talks decide the value.** Each is worth over EUR 100M, up to 200 aircraft together. In June management expected several large contracts "during the current year". I found none announced by 24 December. It now calls 2027 and 2028 the window.
5. **The founder decides alone, and wants a plant.** They hold 50.5%. Work on a CZK 600M building is due to start in January 2027, with or without a large order. I give an even chance that all of it is built without one.

![Value per share by scenario against today's price](charts/value.png){3.8}

## Where I differ from the market, and why the market may be right

**The market's view.** The stock has halved since January. I found one broker with a current target, Wood, and Primoco pays it. Wood says hold, with a target of 1,099 set when the price was 1,000. It expects 50 deliveries in 2027 and 80 in 2029.

| CZK M | My base case | Wood | Company guidance |
|---|---|---|---|
| Sales 2026 | {{R('rev','Base','FY26'):n}} | 920 | 900 to 1,000 |
| EBITDA 2026 | {{R('ebitda_adj','Base','FY26'):n}} | 369 | 225 to 300 |
| Sales 2027 | {{R('rev','Base','FY27'):n}} | 1,242 | None |
| EBITDA 2027 | {{R('ebitda_adj','Base','FY27'):n}} | 499 | None |
| Net profit 2027 | {{R('ni','Base','FY27'):n}} | 360 | None |
| Sales 2031 | {{R('rev','Base','FY31'):n}} | 2,326 | None |

**On 2026 I am a little above guidance for profit.** Nine months brought EBITDA of 144M. Guidance leaves only 81M to 156M for the last quarter, on about 515M of sales. The third quarter earned 31% of sales, with materials at 51%. I assume materials rise to {{R('m_air','Base','FY26'):p}} and still land above the range. Management may know of a cost I do not.

**On 2027 I am far below Wood.** Wood itself wrote on 1 September that no 2027 delivery was under contract. Delivery takes from three months to a year after signing.

**Why the market may be right.**

- **The price already gives little credit.** It is half of Wood's target. At Wood's delivery numbers the stock would be very cheap.
- **Orders come in bursts.** Of the 42 aircraft sold in 2025, 26 were signed late in the year. The same could happen again this winter.
- **The chief executive bought** 5,967 shares at about CZK 642 in September, and they know how the talks are going.

**What the price assumes.** At a 20% operating margin, sales must grow about {{REV(2)['g']:p}} a year for ten years, to {{REV(2)['rev']:m}}. That is about 80 aircraft a year, against a record of 33. My base case grows about 5% a year and my bull case about 17%.

## If the future arrives: Europe's standard patrol aircraft

Suppose every European border force, coast guard and army swaps patrol helicopters for uncrewed aircraft, and wants a certified one built in Europe. Primoco fills its new plant: 300 aircraft a year, the capacity management has announced. Sales reach {{FR('rev'):m}}, about a sixth of what AeroVironment sells today, at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**The dream fits, but the odds are long.** I give {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it would be {{FR('v10'):px}}. My odds are low because it needs nine times the most Primoco has ever delivered in a year, against rivals with far more money. Tekever alone raised US$580M in September.

**What would raise my odds:** a signed contract for 50 or more aircraft, a second European state buying 20 or more for its own borders, and 60 deliveries in one year.

## The business

**What it sells.** The One 150 is a 150 kg uncrewed aircraft with a petrol engine. It carries cameras, radar or radio sensors and lands on a runway of 500 to 800 metres. It holds a NATO airworthiness certificate and a European civil licence. The price includes ground stations, sensors and training.

| | 2023 | 2024 | 2025 | 9 months 2026 |
|---|---|---|---|---|
| Aircraft sold | {{HA('Aircraft sold (contracts signed)','2023-12-31'):n}} | {{HA('Aircraft sold (contracts signed)','2024-12-31'):n}} | {{HA('Aircraft sold (contracts signed)','2025-12-31'):n}} | 2 |
| Aircraft delivered | {{HA('Aircraft delivered','2023-12-31'):n}} | {{HA('Aircraft delivered','2024-12-31'):n}} | {{HA('Aircraft delivered','2025-12-31'):n}} | 14 |
| Sales | {{HA('Total revenue','2023-12-31'):m}} | {{HA('Total revenue','2024-12-31'):m}} | {{HA('Total revenue','2025-12-31'):m}} | {{HQ('Total revenue','2026-03-31')+HQ('Total revenue','2026-06-30')+HQ('Total revenue','2026-09-30'):m}} |
| EBITDA | {{HA('EBITDA before stock comp','2023-12-31'):m}} | {{HA('EBITDA before stock comp','2024-12-31'):m}} | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{HQ('EBITDA before stock comp','2026-03-31')+HQ('EBITDA before stock comp','2026-06-30')+HQ('EBITDA before stock comp','2026-09-30'):m}} |

**Sales arrive in lumps.** The last four quarters brought {{HQ('Total revenue','2025-12-31'):m}}, {{HQ('Total revenue','2026-03-31'):m}}, {{HQ('Total revenue','2026-06-30'):m}} and {{HQ('Total revenue','2026-09-30'):m}}. The "+69%" for nine months is one delivery of 12 aircraft in August.

**Who bought them.** This decides the base case. No yearly split between Ukraine aid and other buyers is published. Aid was 39 to 45 aircraft over 2022 to 2024 together, so I spread the rest evenly.

| Aircraft delivered | 2022 | 2023 | 2024 | 2025 | 2026 plan | Average |
|---|---|---|---|---|---|---|
| All | 12 | 33 | 24 | 16 | 32 | 23 |
| Not aid, low: aid at 45, then only buyers with a named use | 8 | 8 | 8 | 4 | 8 | 7 |
| Not aid, high: aid at 39, then every buyer | 10 | 10 | 10 | 16 | 32 | 16 |

The middle is about 11 a year. My base starts at {{R('u_oth','Base','FY27'):n}} in 2027, because nothing is signed, and adds about one a year, to {{R('u_oth','Base','FY31'):n}} in 2031 and {{R('u_oth','Base','FY36'):n}} in 2036. Two things carry that. New users have come since the NATO certificate of March 2025: Spain's Guardia Civil, airport checks and Greece's fire service. And from about 2033 the aircraft sold since 2022 need replacing. If orders stay at 10 a year, the base case is worth about 155.

| Aircraft delivered, base case | 2026 | 2027 | 2028 | 2029 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Signed backlog, with 14 already delivered | 32 | 0 | 0 | 0 | 0 | 0 |
| Aid for Ukraine and similar | 0 | {{R('u_aid','Base','FY27'):n}} | {{R('u_aid','Base','FY28'):n}} | {{R('u_aid','Base','FY29'):n}} | {{R('u_aid','Base','FY31'):n}} | {{R('u_aid','Base','FY36'):n}} |
| Border, coast, airport, other | 0 | {{R('u_oth','Base','FY27'):n}} | {{R('u_oth','Base','FY28'):n}} | {{R('u_oth','Base','FY29'):n}} | {{R('u_oth','Base','FY31'):n}} | {{R('u_oth','Base','FY36'):n}} |
| Large deals, at their odds, and repeats | 0 | {{R('u_big','Base','FY27'):n}} | {{R('u_big','Base','FY28'):n}} | {{R('u_big','Base','FY29'):n}} | {{R('u_big','Base','FY31'):n}} | {{R('u_big','Base','FY36'):n}} |

**The odds of the large deals.** Since 2021 management has claimed talks for about 611 aircraft and signed 125, or 20%. Counting only the first year after each claim gives 12%. Leaving out the list that is still open gives 31%. This is a weak guide: a share of aircraft is not the chance of one contract. I use the middle. Deal A gets 29% across all cases and deal B 12%, which counts 41 of the 200 aircraft.

**What happens to demand if the war ends, and if it does not.** Between 39 and 45 of the 69 aircraft delivered in 2022 to 2024 were aid for Ukraine, paid for by Germany, Luxembourg and others.

- **If it ends,** that buyer goes away. If nothing replaces it, the base case falls to about 150 a share and the weighted value to about 250.
- **If it goes on,** aid does not simply resume. Ukraine says its interceptor drones shot down over 33,000 Russian drones in March 2026, a count that includes patrol drones. The One 150 flies slowly and no higher than 3,300 metres. I found no new aid batch in 2026. A return to 14 a year would lift the weighted value to about 445 and make the stock a start-buying price.

Either way the aid had already faded. The base case still counts on {{R('u_aid','Base','FY28'):n}} such aircraft in 2028, half the old pace, and losing them would cost a quarter of the weighted value.

**Competition.** It is cheap for its size: EUR 0.75M to 2.0M, against about US$2.3M for AeroVironment's JUMP 20. But it needs a runway, the JUMP 20 and Schiebel's S-100 do not, and some buyers may prefer many small drones. Its own army is not a customer.

**Governance.** The founder's 50.5% is now enough to pass almost anything at a shareholder meeting. The change passed in January 2026 with 75.38% against the 75% needed. The co-founder says the proxies were collected improperly and has sued. The head of the supervisory board left on 25 February 2026, under four weeks after the vote. Company managers took the chair and the empty seat, so all three members now work for the company. The founder's fee doubled in June. I do not cut the value for this in the model. It is the main reason to doubt that the cash ever reaches you.

## Growth, margins and cash

| Base case | 2025 actual | 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Sales | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| EBITDA | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

- **Profit is a count of deliveries.** Materials take {{R('m_air','Base','FY27'):p}} of the price of an ordinary aircraft in my base case. All batches since January 2025 average 46%, leaving out two odd quarters, and the latest cost 51%. A higher price or a simpler sensor package would lower it. Fixed costs were about 117M in the last year on my split and are rising. I use {{R('opex','Base','FY27'):m}} for 2027. It takes about 10 aircraft to cover that.
- **Free cash flow over the last year was about 20M,** against profit of 162M. Cash went into stock and the training centre.

![Revenue by product group in the base case](charts/revenue.png){3.9}

**How I treat net cash.** Primoco reports {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} of cash and no bank debt. But {{HQ('Contract liabilities (customer advances)','2026-09-30'):m}} of it is money customers paid for aircraft they have not received. That leaves {{HQ('Cash less customer advances','2026-09-30'):m}}, about 10 crowns a share, not 41. I do not subtract the advances today, because the model delivers those aircraft in the fourth quarter and books no new cash for the part already paid. Year-end cash should be near {{R('cash','Base','FY26'):m}}, with almost no advances behind it. That needs all 18 deliveries and about 195M of free cash in one quarter. In 2031 I take advances off the sale value too: {{R('cl','Base','FY31'):m}} in the base case and {{R('cl','Bull','FY31'):m}} in the bull.

**The plant.** Management wants to start in January 2027. The building costs about 600M. Machines are extra; the figure in August was 100M. Present capacity is 50 to 70 aircraft a year.

| | What I assume | Cost | Paid by |
|---|---|---|---|
| Bear | Works start on time with no order, then stop. The money is lost | {{R('capex_plant_d','Bear','FY26')+R('capex_plant_d','Bear','FY27'):m}} | Cash |
| Base | An even chance that all of it is built with no large deal. The most I ever need is 27 aircraft a year | {{R('capex_plant_d','Base','FY26')+R('capex_plant_d','Base','FY27')+R('capex_plant_d','Base','FY28'):m}}, about half of 750M | {{R('draw_plant','Base','FY28'):m}} loan at even odds, the rest from cash |
| Bull | Built after the first large deal is signed, open in 2029 | {{R('capex_plant_d','Bull','FY26')+R('capex_plant_d','Bull','FY27')+R('capex_plant_d','Bull','FY28')+R('capex_plant_d','Bull','FY29'):m}} | {{R('draw_plant','Bull','FY28'):m}} loan, the rest from cash |

**Why even odds?** For building: the June letter calls the plant "an absolute strategic priority", the permit is granted, seven bids are in, and one person controls the vote. Against: the builder was due in August and none is named, a plant near Tashkent was announced and then suspended, and cash does not cover the bill. If it is certain, with a 300M loan and 15M a year of running cost, the base case is worth about 185. If it is not built, about 310. In both the base and bull cases, cash after advances and loans falls to about 30M in 2028. A cost overrun then would mean selling shares.

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five sale price. The bear case also counts a break-up value. The discount rate is {{K('wacc'):p}}: one product, a tiny company, and quarters with no sales at all.

| | What happens | Sales 2031 | EBITDA 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | No large deal. Aid ends. Deliveries fall to 7 in 2027 and climb to about 10 a year by 2031. The plant is started and dropped. Costs are cut only in 2028 | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | The backlog ships on time. Sales halve in 2027. Other buyers add about one aircraft a year. The large deals count at a 20% and a 5% chance, the plant at 50% | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | A deal for 100 aircraft is signed in mid-2027 and delivered by 2031. A second counts at half. Ordinary orders return to record levels | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: two orders in nine months and none known for 2027. Against that, at least 22 aircraft were signed in each year from 2022 to 2025. Bull at {{V('prob','Bull'):p}}: it needs a contract larger than twice the best year of orders ever, delivered in full. At the low and high ends of the order record, the weighted value is about 250 and 435.

**The growth test.** To belong on this list, sales must be able to grow 15% a year for five years in the bull case. From 2026 they grow {{(R('rev','Bull','FY31')/R('rev','Bull','FY26'))**0.2-1:p}} a year. That is a pass, but only with both deals in the count. With the first deal alone it is just under 15%.

**What sets the sale multiples.** I use what past US companies with the same growth, gross margin and operating margin sold for, by one shared formula (1,864 past prices). It counts the year after the sale twice, and base sales fall 10% then as the large deals run out. Primoco reports only materials as cost of sales, so I add factory staff and depreciation. Base gross margin is then 37%, not 51%. The formula gives {{K('exit_eb5','Base')*R('ebitda_adj','Base','FY31')/R('rev','Base','FY31'):n1}} times sales in base, {{K('exit_eb5','Bull')*R('ebitda_adj','Bull','FY31')/R('rev','Bull','FY31'):n1}} in bull and, at 0.8 of its figure, {{K('exit_s5','Bear'):n1}} in bear.

**My own peers say the same.** Five European defence makers have few freely traded shares, as here. Their middle is 13.5 times EBITDA. Less 15% for size and 15% for one product, that is about 10, or 2.5 times sales in base and 3.3 in bull. On these the word is Watch as well. At the middle of 13 European makers, 22.7 times, the weighted value would be about 520.

**What changed on 26 December 2026.** My weighted value went from 316 to {{V('val','W'):n}}, the top of the range from 437 to {{ZV('start',2):n}}, and the word from Avoid to Watch. The sale multiples are now 1.8, 2.4 and 3.4 times sales, against 0.5, 2.5 and 3.3. That includes a step of 0.99, because 13 European defence makers sell today at 0.97 times the formula. The bear now also sells new shares, up to 1.2 times today's count, at no more than that case is worth. Then I reviewed the bear, line by line. That added 16 to the weighted value and moved the word.

**{{HALF}}** My bear ends at {{V('p5','Bear')/price:p}} of today's price. The worst 35% of past earners at this price level kept 64% to 72%. **Mine stays darker because of the war.** Aid for Ukraine was 57% to 65% of past deliveries, and I found no batch dated 2026. So the bear takes the record's sales, 1.4 times the start, and removes 61% of them. That leaves 9.6 aircraft in 2031. Without that cut the bear would keep 97% of the price. Three smaller facts stay: nothing is signed for 2027, the plant start, and the costly latest batch. A flat price, a stock write-down and a late December batch had no source, so they are gone.

**What else moves the answer.** Five more or fewer ordinary aircraft a year move the base case by about 100. If buyers in 2031 count only half of the cash, because it is never paid out, the weighted value falls to about 320 and the word to Avoid.

## Trading: how much can you own?

About 0.7M to 1.25M crowns trade a day, or US$30,000 to 55,000. If you are a fifth of trading and want to be out within a month, the most you can hold is about CZK 2.8M to 5M, or **US$120,000 to 220,000**. A US$1M position would take four to eight months to sell.

**What a buyer above US$100,000 should pay.** My ranges follow the same rule as every company here and take nothing off for the trouble of getting out. For a larger position I would take off 15%. The top of the range is then about {{ZV('start',2)*.85:px}}, and about 370 on the stricter test. At today's price that is a clear Avoid.

## Catalysts and entry

- **January 2027:** news on the 18 deliveries, and whether plant works start with no order.
- **About 27 April 2027:** the annual report. Look for orders, and for the reason behind a new 15M provision.
- **2027 to 2028:** the window for the two large deals. A signed contract would lift my weighted value to about 600. Silence to the end of 2027 would cut it to about 185.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its January high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It touched 500 on 18 December. That is still above my range.

## Main risks to owning it

- **No orders, and a plant without customers.** The plant would use up the cash and may need new shares.
- **Export licences.** A refusal can mean paying advances back. Eight aircraft sold since 2022 never appear as delivered or in the backlog.
- **Weak reporting.** A cash flow labelled as six months covered twelve. A press release claimed EBITDA growth of 246% when it was 92%.

**It is three years on and the stock is down about 55%. What happened?** Neither large deal was signed. Donors stopped buying patrol drones. Deliveries fell from 32 in 2026 to {{R('u_all','Bear','FY28'):n}} in 2028 and sales from {{R('rev','Bear','FY26'):m}} to {{R('rev','Bear','FY28'):m}}. Management broke ground in January 2027 anyway and lost {{R('capex_plant_d','Bear','FY27'):m}} before stopping. The company lost {{abs(R('ni','Bear','FY28')):m}} in 2028, including {{R('oneoff','Bear','FY28'):m}} for staff cuts.

**What would make me change my mind (up).** A signed contract for 50 or more aircraft with the advance in the accounts. Or 20 ordinary orders by June 2027. Or a price in my range with the backlog delivered.

**What I would sell on, if I owned it.** Fewer than 5 aircraft signed between October 2026 and June 2027. Full plant works with no large order. New shares sold below today's price.

## What I could not verify

- **Who the buyers are, and whether the October to December aircraft were delivered.** The company names neither the two large prospects nor the buyers of the 24, 16 and 26 aircraft orders. The Ukraine share comes from German and Luxembourg papers.
- **What was billed in the fourth quarter of 2025.** Two aircraft brought {{HQ('Total revenue','2025-12-31'):m}} and half the year's EBITDA. That quarter and the next supply 130M of the last year's 215M of EBITDA.
- **What the plant's machines cost,** who builds it, or whether any money is committed.
- **Quarterly figures.** They are not audited, and two running totals fall. Capital spending for nine months of 2026 is lower than for six. Lease payments for all of 2025 (5.0M) are lower than for nine months (14.9M).

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
