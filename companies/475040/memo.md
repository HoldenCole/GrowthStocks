# StradVision (475040): fast growth, paid for by its largest owner

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds of the big idea. The price is {{price/ZV('start',2)-1:p}} above the top of that range, and my limit for Watch is 25%. Below about {{ZV('start',2)*1.25:px}} it would be a Watch. Confidence: medium to high that the price is too high on what is proven, low on the exact value. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Worth of a share in 5 years* | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

*If the board sells or stops, this is the money paid out, carried forward at 7% a year.

**Read the returns with care.** The last column is the return on the average, which one big winner lifts. The average of the three 5-year returns is {{V('irr5avg','W'):p}} a year. {{HALF}}

**The bull rests on contracts nobody has signed.** With no new contracts it is worth about ₩1,480, not {{V('val','Bull'):px}}. It needs five a year from 2029. The record is 4, 3, and 3 so far in 2026 plus two India jobs. The bull case is two thirds of the weighted value.

**What changed on 26 December 2026.** Base and bull used to sell for 12 times profit in 2031. They now sell for what past companies with the same growth and margins sold for: {{K('exit_s5'):n1}} and {{K('exit_s5','Bull'):n1}} times sales, up from 1.5 and 3.0. The weighted value went from ₩947 to {{V('val','W'):px}}, and the top of my start range from ₩1,345 to {{ZV('start',2):px}}. New shares now have better odds and a better price in the base case. It stays an Avoid, also at the prices of my own six peers.

The market values the company at {{mktcap:m}} with options, about US$123M. Money is in Korean won (₩) unless marked.

{{BUYZONE}}

"Too dear" means Avoid.

**What would flip this signal.** Each line is one change with all else equal, rerun through the whole model. Fair value counts my odds of the big idea. The full list is in the WhatIf tab.

| Change | Fair value, ₩ | Top of range, ₩ | Signal |
|---|---|---|---|
| Bull odds of 44% (I use 20%) | 2,526 | 3,095 | Start buying |
| Royalty per car 20% higher, base and bull | 2,323 | 2,861 | Watch |
| A quarter with royalties above ₩3B by the end of 2027 (odds 15/50/35) | 2,226 | 2,740 | Watch |
| The prospectus comes true, in place of my bull case | 2,229 | 2,664 | Watch |
| Bull odds of 31.5% | 2,038 | 2,483 | Watch |
| 20% chance that Aptiv bids 30% above today's price | 1,989 | 2,320 | Avoid |
| Sale prices of my own six named peers | 1,767 | 2,183 | Avoid |
| Bear and base always stop at the end of 2026 | 1,711 | 1,937 | Avoid |
| **My numbers** | **1,590** | **1,920** | **Avoid** |
| New shares fetch only the base case's worth | 1,447 | 1,706 | Avoid |
| Royalty per car 20% lower | 1,088 | 1,272 | Avoid |
| Aptiv drops the self-driving project or its new camera (odds 75/20/5) | 890 | 994 | Avoid |
| Every car earns ₩6,900, as at Cerence | 730 | 826 | Avoid |

## The case in five points

1. **Growth of 145% is mostly one contract.** Nine-month sales rose from ₩7.7B to ₩19.0B. A self-driving ("E2E") contract with Aptiv, the largest shareholder, made up ₩8.6B, or 45%. Without it and Aptiv's India jobs, sales grew 9%.
2. **The part that repeats is not growing.** Royalties per car were ₩2.3B in 2024 and ₩2.4B in 2025. Sales that hold all royalties fell 10% in nine months and 43% in the third quarter.
3. **The plan needs ten times more money per car.** It was about ₩1,365 in 2024. The prospectus needs ₩13,251 by 2028, and 60% of 2028 royalties come from contracts not yet won.
4. **Cash lasts about four quarters** at the third quarter's pace. My base case needs ₩52B of new shares by 2030. Four times in 10 the board sells or stops instead.
5. **Costs are high for the size.** Sales of about {{R('be_rev','Base','FY27'):m}} would be needed to stop losing money in 2027, against {{R('rev','Base','FY27'):m}} in my base case.

![Value per share by scenario against today's price](charts/value.png){3.0}

## Where I differ, and why the market may be right

There is no broker forecast to compare with. KB, which ran the listing, wrote one report without a target. So I compare with the company's prospectus of June 2026.

| ₩ billion | 2026 | 2027 | 2028 | 2029 |
|---|---|---|---|---|
| Sales, prospectus | 30.9 | 49.8 | 109.6 | 147.9 |
| Sales, my base case | {{R('rev','Base','FY26')/1000:n1}} | {{R('rev','Base','FY27')/1000:n1}} | {{R('rev','Base','FY28')/1000:n1}} | {{R('rev','Base','FY29')/1000:n1}} |
| Sales, my bull case | {{R('rev','Bull','FY26')/1000:n1}} | {{R('rev','Bull','FY27')/1000:n1}} | {{R('rev','Bull','FY28')/1000:n1}} | {{R('rev','Bull','FY29')/1000:n1}} |
| Operating result, prospectus | -37.2 | -15.4 | 45.1 | 82.5 |
| Operating result, my base case | {{R('ebit','Base','FY26')/1000:n1}} | {{R('ebit','Base','FY27')/1000:n1}} | {{R('ebit','Base','FY28')/1000:n1}} | {{R('ebit','Base','FY29')/1000:n1}} |

None of my cases has management delivering on time. Even the bull case reaches only {{R('rev','Bull','FY28')/109577:p}} of planned 2028 sales. These facts lead me there.

- **The record so far.** Nine months brought 61% of the 2026 sales forecast. The prospectus left the E2E contract out of that forecast. Without it the figure is 34%.
- **Older promises.** In 2019 the company expected nearly 7 million cars by 2021. It passed 5 million in June 2026.
- **Other listings of this kind.** The Korean regulator studied 105 KOSDAQ firms priced on forecasts in 2022 to 2024. Six met every first-year forecast and 83 met none. First-year sales fell short by 28.5% to 44% on average, depending on the listing year.

**Why the market may be right.**

- **Aptiv has tied itself in.** It put in about ₩183B, is locked until June 2029 and chose this software for its next camera.
- **Production may have begun.** Aptiv said in September that the new camera is being built for a Chinese maker's European model. That could bring the first Aptiv royalty.
- **The chief executive has been buying:** 117,406 shares from July to September, at ₩3,045 to ₩4,538.
- **Royalties cost little to earn.** If the cars come, profit follows fast. That is the bull case, worth {{V('val','Bull'):px}}.

**What the price assumes.** At a 30% operating margin, sales must grow about {{REV(3)['g']:p}} a year for ten years, to {{REV(3)['rev']:m}}, about twelve times today's. My base case grows 11% a year and my bull case 19%.

## If the future arrives: the camera software in 20 million cars a year

Suppose carmakers stop buying closed boxes of chip and software. They pick any chip and put one independent software on it. StradVision becomes that software, in 20 million cars a year. That is about half of what Mobileye ships today. At ₩19,500 a car plus development work, sales reach {{FR('rev'):m}} at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**It fits the owner's aim, but the odds are long.** I give {{FR('me'):p}}. That lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it would be {{FR('v10'):px}}. The odds are low because the evidence points the other way. In China the market went to firms that sell the chip and the software together. Outside Aptiv, StradVision won 2 of 27 bids in two years.

**What would raise my odds:** royalties above ₩3B in one quarter, a large contract with a carmaker or parts maker that is not Aptiv, and a self-driving product that passes the 80 km test in the E2E contract.

## The business

StradVision writes software that finds cars, people and lanes in a car's camera pictures. It runs on many makers' chips. It is paid in two ways.

| ₩ billion | 2024 | 2025 | 9 months 2025 | 9 months 2026 |
|---|---|---|---|---|
| Development work, one-off | 6.0 | 8.4 | 3.1 | 14.8 |
| Royalties per car, repeating | 2.3 | 2.4 | n/a | n/a |
| Licences and other, one-off | 3.2 | 7.2 | n/a | n/a |
| Royalties and licences together | 5.5 | 9.7 | 4.6 | 4.2 |
| **Sales** | **11.5** | **18.1** | **7.7** | **19.0** |

**The E2E contract, as the filings show it.** The amount is US$16.0M (₩23.7B). The firm amount is zero. Payment comes in six steps, each with a test, such as at most one driver takeover per 30 km and later per 80 km. The filing gives 21 July 2026 as the signing date. The half-year report had already booked ₩4.8B by 30 June, 75% of second-quarter sales. The company told the press on 29 June that a contract was signed. By 30 September ₩8.6B was booked and none of it was paid.

**Sales are ahead of cash.** Work booked but not billed rose from ₩2.2B to ₩7.3B in nine months. The third-quarter operating loss halved, to {{-HQ('Operating income','2026-09-30'):m}}, but operating cash use hardly moved: ₩12.8B against ₩12.9B a year earlier.

**Aptiv is 69% of sales, a 36% holder and a rival's owner.** It also holds about 18% of MAXIEYE, which it calls its key vision software partner in China.

- **If it walks,** what is left covers about 15% of fixed cost and rent in 2027 and 39% in 2031. That is my bear case. The company cuts, then sells the software and the team. A share is worth {{V('val','Bear'):px}}.
- **If it buys the rest,** a bid 30% above today's price is ₩4,017 a share, or about ₩141B for the shares it does not own. A 20% chance of that adds about ₩400 to my value and does not change the signal. I found no sign of a bid, so it is not in the bear and base cases. The bull gives it 5%.

**Rivals.** Mobileye sold 9.5 million systems last quarter at US$49.1 each, 5% less than a year ago. Horizon sells chip and software together and grew 33%. Qualcomm sells camera software with its own chip, and Nvidia leads high-end chips in China. Tesla, BYD, Xpeng and NIO build in-house. I found no independent test that ranks StradVision against them.

**China.** The share of sales is not disclosed. Overseas sales were 94% of the nine months, and most of that is Aptiv. In the prospectus China is 1% of target cars in 2026 and 30% in 2028, almost none of it signed. After odds it is about ₩4.7B of 2028 royalties.

**US rules.** On 24 November the US regulator proposed to delay automatic braking on all new cars from 2029 to 2031. The prospectus counts on 2029. Contracts in North America that are not yet won are about ₩5.4B of its 2028 royalties. I count none of them by name.

## Growth, margins and cash

**Royalties, cars times price.** The Royalties tab lists every signed contract.

| | 2024 | 2027 | 2028 | 2029 | 2031 |
|---|---|---|---|---|---|
| Royalties, prospectus, ₩B | 2.3 | 26.7 | 92.3 | 130.4 | n/a |
| of which signed | 2.3 | 15.1 | 36.9 | 51.2 | n/a |
| **Royalties, my base case, ₩B** | 2.3 | {{R('roy','Base','FY27')/1000:n1}} | {{R('roy','Base','FY28')/1000:n1}} | {{R('roy','Base','FY29')/1000:n1}} | {{R('roy','Base','FY31')/1000:n1}} |
| of which signed | 2.3 | {{R('roy_sg','Base','FY27')/1000:n1}} | {{R('roy_sg','Base','FY28')/1000:n1}} | {{R('roy_sg','Base','FY29')/1000:n1}} | {{R('roy_sg','Base','FY31')/1000:n1}} |
| Cars, prospectus, millions | 1.7 | 2.9 | 7.0 | 9.9 | n/a |
| Cars, my base case, millions | 1.7 | {{R('cars','Base','FY27')/1000:n1}} | {{R('cars','Base','FY28')/1000:n1}} | {{R('cars','Base','FY29')/1000:n1}} | {{R('cars','Base','FY31')/1000:n1}} |
| Won per car, prospectus | 1,365 | 9,331 | 13,251 | 13,188 | n/a |
| Won per car, my base case | 1,365 | {{R('per_car','Base','FY27'):n}} | {{R('per_car','Base','FY28'):n}} | {{R('per_car','Base','FY29'):n}} | {{R('per_car','Base','FY31'):n}} |
| Royalties, my bull case, ₩B | 2.3 | {{R('roy','Bull','FY27')/1000:n1}} | {{R('roy','Bull','FY28')/1000:n1}} | {{R('roy','Bull','FY29')/1000:n1}} | {{R('roy','Bull','FY31')/1000:n1}} |

- **Signed cars come one year late, at 75% of plan.** The delay has happened. The plan had 479,000 Aptiv cars in 2026. Aptiv had paid no royalty by the end of 2025, and its new camera started only in September. The company's own stress case takes a fifth off for cancelled cars. I take a quarter.
- **That is a deep cut.** All base royalties are {{R('roy','Base','FY28')/92320:p}} of plan in 2028 and {{R('roy','Base','FY29')/130424:p}} in 2029. The company's stress case has 66% and 80%. Signed Aptiv cars are 44% and 59% of plan. Few new contracts explain the rest.

| Real prices per car | Won | What it buys |
|---|---|---|
| StradVision, 2024 | 1,365 | Older, simple software |
| Cerence, year to March 2026, US$5.09 | 6,900 | Voice software, not safety |
| Prospectus 2028, customers other than Aptiv | 6,950 | A forecast |
| Seeing Machines, year to June 2026, US$7.56 | 10,300 | Camera software that watches the driver |
| Aptiv supply deal, 2024, no minimum | 10,769 | This software |
| Prospectus 2028, signed Aptiv cars | 11,638 | A forecast |
| Mobileye, third quarter 2026, US$49.1 | 66,700 | Chip and software |

- **I use ₩10,500 for signed Aptiv cars and ₩9,000 for new contracts.** Seeing Machines is the closest match: safety software, paid by the car. Its figure is my division, without a one-off US$10M payment. At Cerence's price the bull case is worth less than closing today.
- **New contracts: the record is 3.3 to 4 a year.** It won 4 in 2024 and 3 in 2025. In 2026 it is 3, or 5 with two India jobs. The base takes 3.5. The bull takes 5 from 2029, so it repeats the best year every year. The prospectus counts 5 to 6. I stay at the low end because StradVision won 5 of 7 bids with Aptiv but 2 of 27 with others.

| New contracts a year | 0 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| Base case, ₩ a share | 407 | 617 | 692 | 848 | 1,174 |
| Bull case, ₩ a share | 1,475 | 3,073 | 3,740 | 4,410 | 5,762 |
| Fair value, ₩ a share | 870 | 1,270 | 1,431 | 1,628 | 2,029 |

**The cost base is mostly fixed.** The last twelve months cost ₩58B in cash before rent, of which about ₩54B does not move with sales. Rent is new: ₩24.3B of leases were signed in 2026, and ₩10.0B falls due within a year. The prospectus cost forecast appears to leave this out. The company does not say why. From 2028 half of the staff cost follows the number of jobs. The base case has 4.2 new jobs a year against about seven today, so it falls by about a fifth against today's pay.

| ₩ billion | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|
| Sales, base case | {{R('rev','Base','FY27')/1000:n1}} | {{R('rev','Base','FY28')/1000:n1}} | {{R('rev','Base','FY29')/1000:n1}} | {{R('rev','Base','FY30')/1000:n1}} | {{R('rev','Base','FY31')/1000:n1}} |
| Fixed cost and rent | {{(R('fixc','Base','FY27')+R('rent','Base','FY27'))/1000:n1}} | {{(R('fixc','Base','FY28')+R('rent','Base','FY28'))/1000:n1}} | {{(R('fixc','Base','FY29')+R('rent','Base','FY29'))/1000:n1}} | {{(R('fixc','Base','FY30')+R('rent','Base','FY30'))/1000:n1}} | {{(R('fixc','Base','FY31')+R('rent','Base','FY31'))/1000:n1}} |
| Sales needed to stop losing money | {{R('be_rev','Base','FY27')/1000:n1}} | {{R('be_rev','Base','FY28')/1000:n1}} | {{R('be_rev','Base','FY29')/1000:n1}} | {{R('be_rev','Base','FY30')/1000:n1}} | {{R('be_rev','Base','FY31')/1000:n1}} |
| Cash flow after equipment | {{R('fcf','Base','FY27')/1000:n1}} | {{R('fcf','Base','FY28')/1000:n1}} | {{R('fcf','Base','FY29')/1000:n1}} | {{R('fcf','Base','FY30')/1000:n1}} | {{R('fcf','Base','FY31')/1000:n1}} |
| Cash at year end, new shares included | {{R('cash','Base','FY27')/1000:n1}} | {{R('cash','Base','FY28')/1000:n1}} | {{R('cash','Base','FY29')/1000:n1}} | {{R('cash','Base','FY30')/1000:n1}} | {{R('cash','Base','FY31')/1000:n1}} |

![Sales by type, base case](charts/revenue.png){4.1}

At today's cost, with ₩17B of development work, it takes about 4.8 million cars at ₩10,769 to break even. It fitted 1.7 million in 2024, at ₩1,365. My base case gets there in 2030, with fewer staff.

**Money runs short first.** Cash was {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} on 30 September. A ₩5.3B bond fell due in November. The third quarter used ₩15.5B.

- **Base case: new money comes 6 times in 10.** Carrying on needs ₩52B more by 2030. I sell the shares on a price path from today's to the case's own 2031 price, less 20%: about {{R('px','Base','FY27'):px}} in 2027. The running business is worth only about {{(V('dcf','Base')+V('pvexit','Base'))/2:px}} a share, so the buyers would overpay. At that lower price the base would be worth ₩361, not {{V('val','Base'):px}}. The sale would come in the second quarter of 2027.
- **Why 6 in 10.** Of 171 firms [listed this way since 2021](https://www.the-stock.kr/news/articleView.html?idxno=31837), 27 sold shares to the public or to holders later. [Five of 300](https://view.asiae.co.kr/article/2026090409151204545) were ever removed, and [18 were on watch](https://news.nate.com/view/20260309n04039) in March. So money failed 16% to 46% of the time. I take the middle, 31%, after the 15% for an early stop.
- **A new rule adds pressure.** Since July 2026 KOSDAQ removes a share that stays under ₩1,000 for 30 trading days and does not recover within 90. My base case stays above that.
- **Korean terms.** Vuno, another loss-making KOSDAQ firm, announced a rights issue in August at a provisional 25% discount. The final price was due in November, and I did not find it. I use 20%. Convertible prices reset down to a floor of 70%.
- **Bear case:** no buyer. Mobile Appliance, a KOSDAQ driver-assistance firm, had to withdraw a convertible and a share sale in October because buyers did not pay.
- **Bull case:** ₩20B of shares at about {{R('px','Bull','FY27'):px}} and a ₩20B convertible in 2027, which turns into shares at about {{R('px','Bull','FY27')/0.8:px}}.

## Valuation and scenarios

| | Bear | Base | Bull |
|---|---|---|---|
| What happens | Aptiv stops. No new money. Sold or closed | Cars a year late, 75% of plan. Sold or closed 4 times in 10 | Cars months late, planned price. More contracts |
| Sales 2031, if it carries on | {{R('rev','Bear','FY31'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Bull','FY31'):m}} |
| Cars 2031, millions | {{R('cars','Bear','FY31')/1000:n1}} | {{R('cars','Base','FY31')/1000:n1}} | {{R('cars','Bull','FY31')/1000:n1}} |
| EBITDA 2031, after rent | {{R('ebitda_adj','Bear','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |
| Value of the business in 2031 | None | {{K('exit_s5'):n1}}x sales | {{K('exit_s5','Bull'):n1}}x sales |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} |

**What the board can do.** Each case puts odds on three routes.

| Won a share today | Bear | Base | Bull |
|---|---|---|---|
| Sell or stop at the end of 2026 | 634 (25%) | 732 (15%) | Aptiv buys the rest: 3,838 (5%) |
| Sell or stop at the end of 2027 | 224 (75%) | 294 (25%) | not used |
| Carry on with new shares | not used | 856 (60%) | 4,587 (95%) |

**What a sale or closing at the end of 2026 is worth.** Selling takes about six months and uses cash. After that and the discount, a base-case share gets ₩330 with nothing for the software, ₩800 if it fetches ₩27B and ₩1,270 at ₩54B. By my odds that is ₩732.

- **Stopping now is worth a little less than carrying on.** I give it 15%, because Aptiv and the chief executive hold 46% and want the product. If the board did stop in bear and base, fair value would be ₩1,711, still far below the price.
- **The sale prices come from six similar firms.** Emotion3D, camera software for cars, fetched US$20M (₩27B) in 2025. Embark went for less than its net assets. LeddarTech, Ghost Autonomy and Brodmann17 closed with no reported price. AiMotive was sold twice, at prices nobody published. The odds of ₩0, ₩27B and ₩54B are 40/35/25 in the base case and 50/30/20 in the bear.

**Why these odds.** Bull {{V('prob','Bull'):p}}. The starting rate is 21%: in the regulator's study, 22 of 105 firms met at least one first-year forecast. I add 6 points because the bull needs only {{R('rev','Bull','FY28')/109577:p}} of planned 2028 sales and Aptiv is locked in. I take off 7 because this is a third-year test. At two firms with later figures the gap grew: from 53% to 78%, and from 81% to 88%. The study has no third-year figures, so both moves are judgment. Bear {{V('prob','Bear'):p}}: one customer decides, little of its money is firm, and cash is short. The discount rate is {{V('s:wacc','Base'):p}}, as for other small loss-making firms in this project.

**The growth test** (15% a year for five years in the bull case) **passes.** Bull sales grow {{(R('rev','Bull','FY31')/R('rev','Bull','FY26'))**.2-1:p}} a year from 2026 to 2031. With only today's signed contracts and development work they grow 15%.

**The 2031 sale price.** It is the middle of what past companies sold for with this growth, gross margin and operating margin (PastPrices tab). On paper the gross margin is 94%, because no cost of sales is printed. The last printed ones were 12% and 26%, staff counted. With job staff counted, mine is 61% in the base and 56% in the bull. Operating margins are 2% and 17% after stock pay.

**Peers.** Six firms sell sensing chips or software for driver assistance. On enterprise value to sales: Horizon 10.1x, Arbe 8.7x, Hesai 3.5x, Ambarella 2.8x, Mobileye 1.3x and Innoviz 0.2x. Their middle price is 0.91 of what the same formula gives them, which takes 3% off my multiples. As a test I put in their own prices, 3.2 times sales for the base and 7.6 for the bull. The top of the start range is then ₩2,183: still Avoid. StradVision trades at {{ev/ttm:x}} trailing sales, leases left out.

## Trading: how much can you own?

The median day over 60 days traded ₩430M (about US$0.3M). At a tenth of that, you could sell about ₩860M in a month of 20 trading days, or about US$0.6M. A daily move can reach 30% either way.

The shares closed the first day at ₩7,200 against a listing price of ₩12,000. They have risen 64% from November's low of ₩1,887. I found no news that explains it.

## Catalysts and entry

- **About 30 December 2026:** 1.3M listing shares become free to sell, and the lock on new share sales ends.
- **By late March 2027:** 2026 results. The company must explain a gap of more than 10% to its forecast.
- **2027:** the next E2E steps, and the need for new money.

I would wait. A share sale on fair terms could offer a better entry than today. What would change my mind: a quarter with royalties above ₩3B, paid E2E steps four and five, or a large contract outside Aptiv.

## Main risks to owning it

**Three years on, it went wrong.** Aptiv's camera sold fewer cars than planned, and Aptiv used MAXIEYE in China. The E2E project stopped after step two. Nobody bought new shares. By the end of 2027 cash was down to about {{R('cash','Bear','FY27'):m}}, and the software went to the only buyer who asked, or to nobody. Holders got about a tenth of today's price.

**Accounting risk.** 78% of nine-month sales are booked by the share of work done, which needs judgment. The regulator opened a review of the 2025 accounts in April 2026. I could not find the result. The LSS funds hold 5.6% and are free to sell.

**If you own it, sell on** any of these: Aptiv stops the E2E contract, cash falls below ₩25B on 30 June 2027 with no new money, or point-in-time sales stay under ₩4B for the whole of 2027. My base case has {{R('rev_pit','Base','FY27'):m}} of such sales and about ₩31B of cash, so none of the three fires in it.

## What I could not verify

- Price per car by contract. The company calls it a trade secret. The averages are my sums.
- Cars fitted in 2025 and 2026, royalties alone in 2026, and the China share of sales.
- Whether the bond due on 29 November was repaid (I assume it was), the result of the regulator's review, and what the new leases are for.
- Full balance sheets for the first three quarters of 2025.
- What the software and the team would sell for, and the odds that the board stops. Both are judgment. Ghost Autonomy's patents went to a buyer at no published price. If nobody ever buys, the weighted value falls to about ₩1,190.

_(Sources: company filings on DART, including the June 2026 prospectus; Aptiv, Mobileye, Cerence, Seeing Machines, indie and Embark documents; StockAnalysis for prices and multiples; Korean press. Links are in data/research.md and in the model. 2026 quarters are reviewed, not audited.)_
