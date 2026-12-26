# Smart Eye (SEYE): the cars have come, the money per car has not

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. The price is {{price/ZV('start',2)-1:p}} above the top of the first range. Confidence: high that the price is too high on what is proven, low on the exact value. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Worth of a share in 5 years* | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

*Money paid out in a sale is carried forward at 7% a year.

**Read the returns with care.** The last column is the return on the average, which the bull case lifts. The average of the three 5-year returns is {{V('irr5avg','W'):p}} a year. In {{V('prob','Bear')+V('prob','Base'):p}} of my odds a share is worth about half of the price, or far less. {{HALF}}

The market values the shares at {{mktcap:m}}, about US$159M. All money is in Swedish kronor (SEK).

{{BUYZONE}}

"Too dear" means Avoid.

**What changed on 26 December 2026.** My weighted value rose from 17.7 to {{V('val','W'):px}}, and the top of the range from 23.6 to {{ZV('start',2):px}}. The word stays Avoid. One shared formula now sets every company's sale multiples, from what past companies with the same growth and margins sold for. The base goes from 1.5 to {{K('exit_s5'):n2}} times sales and the bull from 3.3 to {{K('exit_s5','Bull'):n2}}. That includes a cut of 21%, because firms like this one sell at half of the formula today. Both cases now also sell new shares, which takes off 1.3. With my own peers' multiples, as before, the top would be 22.4, also Avoid.

**What would flip this signal.** Each line is one change, rerun through the whole model. More are in the WhatIf tab.

| Change | Weighted value, SEK | Top of range, SEK | Signal |
|---|---|---|---|
| Royalty of SEK 76 a car, not 43 | 54.6 | 68.2 | Start buying |
| Royalty of SEK 53 a car | 33.8 | 43.8 | Start buying |
| Bull odds of 36% (I use 18%) | 32.7 | 42.9 | Start buying |
| A fifth more cars, base and bull | 31.4 | 41.1 | Watch |
| Dollar and euro 10% dearer in kronor | 29.7 | 39.3 | Watch |
| Bull odds of 23% | 25.7 | 34.3 | Watch |
| Bull sales at the board's bars | 25.2 | 33.6 | Avoid |
| **My numbers** | **23.0** | **31.0** | **Avoid** |
| None of the savings comes, base | 20.5 | 28.2 | Avoid |
| Fee falls 11% a year, base | 16.5 | 23.3 | Avoid |
| Dollar and euro 10% cheaper | 16.4 | 22.8 | Avoid |
| A fifth fewer cars, base and bull | 14.8 | 21.2 | Avoid |
| Sold at 1.3 times sales in 2031, as peers today | 13.7 | 15.2 | Avoid |

If the bull case were certain, a share would be worth {{V('val','Bull'):px}}, {{V('UP','Bull'):p}} above the price. If the base case were certain, {{V('val','Base'):px}}. A lower price also flips it: Watch below about {{ZV('start',2)*1.25:px}}.

## The case in five points

1. **The first operating profit came from new accounting rules.** They stopped a yearly write-down of goodwill. With all development expensed and rent paid, the third quarter made about 2M before interest. That is 18M better than a year earlier, and the quarter also carried one-off costs of the change. The last twelve months lost 44M.
2. **Each car pays little.** I estimate a royalty of about SEK 44 in the third quarter. The order book implies 53 to 76. The closest rival's fee fell 37% in four years.
3. **New orders have dried up.** They fell from 2,880M in 2023 to 490M in 2025 and 550M in 2026. That is felt from 2029.
4. **Bonds of 360M fall due on 18 December 2028.** They come before the shares. In my base case they can be renewed at about 10%. In my bear case they cannot, and about SEK 2 a share is left.
5. **Only the bull case is above the price, at {{V('val','Bull'):px}}.** It needs {{R('shr_x','Bull','FY31'):p}} of cars with driver watching outside China by 2031, up from {{R('shr_x','Bull','FY26'):p}}. It also needs the profit margin of Gentex, the best of six peers.

![Value per share by scenario against today's price](charts/value.png){3.5}

## Where I differ from the market, and why it may be right

| SEK M | 2026 | 2027 | 2028 |
|---|---|---|---|
| Sales, one analyst, December 2026 | 552 | 857 | n/a |
| Sales, Redeye, February 2026 | 723 | 1,018 | 1,184 |
| Sales above which staff programmes pay | n/a | 800 | 925 |
| **Sales, my base case** | {{R('rev','Base','FY26'):n}} | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} |
| Sales, my bull case | {{R('rev','Bull','FY26'):n}} | {{R('rev','Bull','FY27'):n}} | {{R('rev','Bull','FY28'):n}} |

**On profit the gap is as large.** Redeye had an operating profit of 305M for 2027. On the company's new rules my base case gives about 55M. For 2026 the analyst has a loss of 30M. I get about +20M under the new rules and -70M under the old ones, so their basis is unclear. Targets run from SEK 88 to 108.

- **A jump of 300M in one year has no order behind it.** The largest order, 1,550M for 46 North American models, was to grow from 2027. The release of 8 December 2026 says 46 models of a North American maker start in early 2028. That this is the same order is my inference.
- **Dates have slipped before.** The company promised positive cash flow for the second half of 2024. It has not come yet. Forecast sales for 2026 fell from 723M in February to 552M in December.
- **The order book does not show it either.** The company has 7,600M still to come, out of 9,015M won. Most of the gap is currency, and I found no sign of lost orders. But the 7,600M is spread over many years. In November the company stopped giving the total.

**Why the market may be right.** Car software tripled in a year. Lenders added 60M in November, after the shares had fallen by a third. Rivals are weaker: Cipia sold its car business, and Tobii has put its own under strategic review. The board set the bar for staff shares at 800M of sales in 2027. My bull case takes the company's share of wins at its word and still ends below both bars. At the bars it would be worth 79.

**What the price assumes.** At a 20% operating margin, sales must grow {{REV(2)['g']:p}} a year for ten years. My base case has {{(R('rev','Base','FY36')/R('rev','Base','FY26'))**.1-1:p}} and my bull case {{(R('rev','Bull','FY36')/R('rev','Bull','FY26'))**.1-1:p}}.

**The big idea is left out on purpose.** The newest cabin-sensing order pays about SEK 5 a car (75M over 46 models). Earlier ones on about 16 models came to 545M, far more a car. The two models with alcohol detection are worth 50M in all. The US rule on impaired driving has no date. I found nothing signed for robots or glasses. No sourced figure makes any of these clearly larger than the bull case, so both ranges have no big idea in them.

## The business, by unit

| SEK M | 2025 | 9M 2025 | 9M 2026 | 2027, base | 2031, base |
|---|---|---|---|---|---|
| Car software: royalties, licences | 70 | 49 | 143 | {{R('rev_soft','Base','FY27'):n}} | {{R('rev_soft','Base','FY31'):n}} |
| Engineering for car makers | 90 | 65 | 89 | {{R('rev_srv','Base','FY27'):n}} | {{R('rev_srv','Base','FY31'):n}} |
| Fleet kits and research instruments | 78 | 50 | 54 | {{R('rev_sys','Base','FY27'):n}} | {{R('rev_sys','Base','FY31'):n}} |
| Behavioral Research | 165 | 118 | 115 | {{R('rev_beh','Base','FY27'):n}} | {{R('rev_beh','Base','FY31'):n}} |
| **Sales** | **404** | **281** | **402** | **{{R('rev','Base','FY27'):n}}** | **{{R('rev','Base','FY31'):n}}** |

Smart Eye writes software that watches the driver and warns if they are tired or distracted. Car makers pay for engineering first, then a royalty for each car built.

**Car software is cars times fee.** The history is a loose guide, because the company never publishes cars or fees.

| Base case | Q4 2026 | 2027 | 2028 | 2029 | 2031 |
|---|---|---|---|---|---|
| New cars in Europe with driver watching | {{R('take_eu','Base','FY26'):p}} | {{R('take_eu','Base','FY27'):p}} | {{R('take_eu','Base','FY28'):p}} | {{R('take_eu','Base','FY29'):p}} | {{R('take_eu','Base','FY31'):p}} |
| North America, no law | {{R('take_na','Base','FY26'):p}} | {{R('take_na','Base','FY27'):p}} | {{R('take_na','Base','FY28'):p}} | {{R('take_na','Base','FY29'):p}} | {{R('take_na','Base','FY31'):p}} |
| Japan and Korea, law in Japan from 2031 | {{R('take_jk','Base','FY26'):p}} | {{R('take_jk','Base','FY27'):p}} | {{R('take_jk','Base','FY28'):p}} | {{R('take_jk','Base','FY29'):p}} | {{R('take_jk','Base','FY31'):p}} |
| Smart Eye's share of those cars, China left out | {{R('shr_x','Base','FY26'):p}} | {{R('shr_x','Base','FY27'):p}} | {{R('shr_x','Base','FY28'):p}} | {{R('shr_x','Base','FY29'):p}} | {{R('shr_x','Base','FY31'):p}} |
| Smart Eye cars, million | {{R('cars','Base','FY26'):n1}} | {{R('cars','Base','FY27'):n1}} | {{R('cars','Base','FY28'):n1}} | {{R('cars','Base','FY29'):n1}} | {{R('cars','Base','FY31'):n1}} |
| Royalty per car, SEK | {{R('fee','Base','FY26'):n}} | {{R('fee','Base','FY27'):n}} | {{R('fee','Base','FY28'):n}} | {{R('fee','Base','FY29'):n}} | {{R('fee','Base','FY31'):n}} |
| Royalties, SEK M | {{R('roy','Base','FY26'):n}} | {{R('roy','Base','FY27'):n}} | {{R('roy','Base','FY28'):n}} | {{R('roy','Base','FY29'):n}} | {{R('roy','Base','FY31'):n}} |

- **Fee.** Seeing Machines, the closest rival, earned US$11.88 a car in early 2022 and US$7.49 (SEK 79) in early 2026. That is a fall of 11% a year. Smart Eye starts at a bit more than half that level, so I take 3% a year in the base, 9% in the bear, and a rise to SEK 50 in the bull.
- **Currency.** I use the European Central Bank's rates of 24 December 2026: 10.51 kronor to the dollar and 11.24 to the euro. The third quarter averaged 9.65 and 11.10. That adds about 4.5% to sales and 1.8% to costs. If both currencies move 10%, the base is worth 31 or 14.
- **What the buyer can get instead.** Mobileye said in March 2026 that a leading US maker will run driver watching on its camera chip from 2027. That saves a separate computer. In China local makers win, and I give Smart Eye 2% to 3% there.
- **Why royalties fell in the quarter the EU law came in.** The law did its work before July, I believe. European registrations fell 16% over the summer, so most of the dip is season. But the legal step is now behind us.

**One hidden split decides the base.** Car software was 50.1M in the third quarter. The company does not say how much came from cars. A line through seven quarters, set against Seeing Machines' cars, suggests that about 6M did not. The total stays at 50.1M in every row.

| Part not from cars | Fee, SEK | Base | Bull | Weighted | Bull growth a year |
|---|---|---|---|---|---|
| None | 50 | 25.2 | 78.6 | 26.4 | 19.5% |
| **6M (mine)** | **44** | **22.4** | **67.2** | **23.0** | **18.2%** |
| 12M | 38 | 19.6 | 56.1 | 19.7 | 16.8% |
| 24M | 26 | 14.1 | 33.7 | 13.0 | 14.0% |

So the base is worth roughly 14 to 25 on this alone. The fee also rests on my guess of 1.0M cars. With 1.5M cars it would be 29, with the same value.

**Orders decide 2029 and later.** Of 382 models won, 185 have started and 15 have ended. About 197 wait. They feed the starts of 2027 to 2029.

| Models, base case | 2025 | 2026 | 2027 | 2028 | 2029 | 2031 |
|---|---|---|---|---|---|---|
| Won in the year | 11 | 20 | 28 | 28 | 28 | 28 |
| Started | 50 | 68 | 42 | 55 | 50 | 36 |
| Waiting at year end | 245 | {{R('wait','Base','FY26'):n}} | {{R('wait','Base','FY27'):n}} | {{R('wait','Base','FY28'):n}} | {{R('wait','Base','FY29'):n}} | {{R('wait','Base','FY31'):n}} |
| Engineering fees, SEK M | 90 | {{R('rev_srv','Base','FY26'):n}} | {{R('rev_srv','Base','FY27'):n}} | {{R('rev_srv','Base','FY28'):n}} | {{R('rev_srv','Base','FY29'):n}} | {{R('rev_srv','Base','FY31'):n}} |

The company says it needs about 50 wins a year. With 28, starts and engineering fees fall from 2029, and from 2033 old models leave faster than new ones come. With 50 a year and no loss of share, the base case is worth 28 instead of 22. Engineering fees follow models won and started, as in 2025 and 2026.

**The other units.** iMotions sells research software. I put it at 130M in 2027, growing 5% a year, with 7% reported in the second quarter. Media testing (Affectiva) is about 30M and shrinks. Fleet kits passed 10,000 in 2025. Only the unit total is published, so the split is mine.

## Growth, margins and cash

**One yardstick for profit.** I expense all development when it is paid and count rent as a cost. I use this for margins and for sale multiples.

| SEK M | 2023 | 2024 | 2025 | Q3 2025 | Q3 2026 | 12 months to Sept 2026 |
|---|---|---|---|---|---|---|
| Operating result, old rules | -283 | -250 | -163 | -30 | about -17 | n/a |
| Operating result, new rules | n/a | n/a | -74 | -8 | 5 | 4 |
| EBITDA, new rules | n/a | n/a | 35 | 19 | 42 | 131 |
| Less rent | n/a | n/a | -41 | -10 | -12 | -45 |
| Less development paid for | -88 | -103 | -115 | -25 | -27 | -130 |
| **EBITDA, everything expensed** | **-213** | **-185** | **-121** | **-16** | **2** | **-44** |

The years 2023 and 2024 are under the old rules. The progress is real: 169M better than in 2023.

| SEK M, base case | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|
| EBITDA, everything expensed | {{R('ebitda_adj','Base','FY27'):n}} | {{R('ebitda_adj','Base','FY28'):n}} | {{R('ebitda_adj','Base','FY29'):n}} | {{R('ebitda_adj','Base','FY30'):n}} | {{R('ebitda_adj','Base','FY31'):n}} |
| Margin | {{R('ebitda_adj','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebitda_adj','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebitda_adj','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('ebitda_adj','Base','FY30')/R('rev','Base','FY30'):p}} | {{R('ebitda_adj','Base','FY31')/R('rev','Base','FY31'):p}} |
| Interest | {{R('int_exp','Base','FY27'):n}} | {{R('int_exp','Base','FY28'):n}} | {{R('int_exp','Base','FY29'):n}} | {{R('int_exp','Base','FY30'):n}} | {{R('int_exp','Base','FY31'):n}} |
| Free cash flow | {{R('fcf','Base','FY27'):n}} | {{R('fcf','Base','FY28'):n}} | {{R('fcf','Base','FY29'):n}} | {{R('fcf','Base','FY30'):n}} | {{R('fcf','Base','FY31'):n}} |
| Cash at year end, base | {{R('cash','Base','FY27'):n}} | {{R('cash','Base','FY28'):n}} | {{R('cash','Base','FY29'):n}} | {{R('cash','Base','FY30'):n}} | {{R('cash','Base','FY31'):n}} |
| Cash at year end, bear | {{R('cash','Bear','FY27'):n}} | sold | | | |

The base counts 35 of the 40M of promised savings. The company measures them against a third quarter without holiday effects, and so do I. The turn from -44M to {{R('ebitda_adj','Base','FY27'):n}}M in 2027 comes from those savings and from car software. After that, development stays flat and support grows with the models on the road.

**The line to check first.** Work done but not yet billed, with prepaid costs, rose from 92M to 138M in nine months. Part is normal, because car makers report late. If it outgrows sales again, cash will fall short.

**The bonds, in plain words.**

- **Terms.** 360M, three-month STIBOR plus 7 points, about 9.4% now. Interest costs 34M a year. The company can repay early at 103.5% until 18 December 2027, then at 101.75% falling to 100.35%.
- **The cash rule.** Each quarter cash must cover the lower of twelve months of interest and the interest left to the due date. That is 34M to the end of 2027. It falls to about 8M by September 2028.
- **When it bites.** In none of my cases before the due date. But in the bear the room above the rule is only 3M by September 2028, and 360M then falls due.
- **What happens if it breaks.** The company has 15 business days to cure it. Then the agent can demand payment, and must if holders of half the bonds ask. The price is 101% until 18 December 2027 and the call price after that. A vote of holders can waive the rule.
- **Base: a new bond of 300M at about 10.2%.** Under the old rules lenders look at, 2028 EBITDA would be about {{R('ebitda_adj','Base','FY28')+108:n}}M. The bonds are {{360/(R('ebitda_adj','Base','FY28')+108):n1}} times that, and {{360/R('ebitda_adj','Base','FY28'):n1}} times profit on my yardstick. Seeing Machines pays 10% on a secured loan. I put the chance of no lender within the base at one in ten. It would then sell about 11M shares near SEK 18, on top of the planned ones, and be worth 20.7.
- **New shares.** Smart Eye's own rescue issue in February 2023 came 45% below the last close. The base and bull sell shares from 2028 to 2031, so the count reaches 1.3 and 1.2 times today's. That is normal for past companies, and Smart Eye's own count rose about 1.8 times in five years. The price is 10% under each case's own worth, and the money stays as cash.

![Sales by case. The bear line after 2028 is under a new owner](charts/scenarios.png){2.8}

## Valuation and scenarios

| | Bear | Base | Bull |
|---|---|---|---|
| What happens | Orders move to Mobileye, fee falls 9% a year, costs are cut, no lender in 2028, forced sale | Waiting models start but sell 26,000 cars a year each, not 45,000. Savings come. Bonds renewed | The company's 38% of won models becomes 38% of cars. 46 US models start in early 2028, 50 wins a year, fee up to 50 |
| Sales 2031 | sold in 2028 on {{R('rev','Bear','FY28'):n}}M | {{R('rev','Base','FY31'):n}}M | {{R('rev','Bull','FY31'):n}}M |
| EBITDA margin 2031, everything expensed | none | {{R('ebitda_adj','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebitda_adj','Bull','FY31')/R('rev','Bull','FY31'):p}} |
| Business value | 0.7, 1.1 or 1.6 times sales | {{K('exit_s5'):n2}} times sales in 2031 | {{K('exit_s5','Bull'):n2}} times sales in 2031 |
| Cash flow method, SEK | not used | {{V('dcf','Base'):px}} | {{V('dcf','Bull'):px}} |
| 2031 sale method, SEK | not used | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Odds of a bid, at 25% over the case's worth | forced sale, certain | 15% | 10% |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} |

**The odds are my judgment, set beside a list.** I counted 13 car software and sensor firms from the end of 2022. Seven failed: holders kept less than a quarter, as at Luminar, Cepton, Cipia and Innoviz. Of the four paid by the car, one failed. So the bear gets {{V('prob','Bear'):p}}, between 25% and 54%. For the bull a firm had to raise sales by half in four years and have a year of positive cash. Five at least doubled sales and Cerence made cash, but nobody did both. The list's own answer for the bull is 0%. I give {{V('prob','Bull'):p}}, because two of the 13 came near and Smart Eye has grown sales 2.5 times since 2022. With the list's own odds the weighted value is 11.6.

**The two methods now disagree.** In the base the sale method gives more than twice the cash flow method. The base stops growing after 2031, and old models run out after 2033. A buyer who sees that would pay less than past buyers did. I would trust the lower figure more.

**Buyers.** Affectiva went for 14.7 times sales and iMotions for 4.2 times, both in 2021, both bought by Smart Eye with its own dear shares. Since then emotion3D, cabin software, fetched US$20M. LeddarTech found no buyer. In a sale today bondholders can ask for 101% first. At 1.3 times sales, the middle of eight listed peers, a sale would leave about SEK 10 a share. At Seeing Machines' 3.1 times it would leave SEK 34. 

**Why buyers' prices and mine differ.** My weighted value equals about 2.3 times sales. Seeing Machines trades at 3.1. Car software at 3 times 2027 sales and the other units at 0.5 to 2.5 add up to SEK 24 a share.

**The 2031 multiple.** The formula reads growth, gross margin and operating margin (ExitMultiple tab). For the margin I expense all development and leave out write-downs of my own past development, or it would count twice. That gives 10% in the base and 19% in the bull. With those write-downs the base multiple would be about 11% lower. The base price equals {{K('exit_s5')*R('rev','Base','FY31')/R('ebitda_adj','Base','FY31'):n}} times EBITDA before staff shares, against 6.6 to 16.7 at Visteon, Gentex, Cerence and Tobii. So it is generous. The peers' EBITDA margins run from 7% to 23%, with a middle of 16%. My base ends at 16% and my bull at 23%, Gentex's level. The discount rate is {{K('wacc'):p}} in all cases. The bonds alone pay 9.4%.

**The growth test passes, but only on the bull's own terms.** The test is 15% a year for five years in the bull case. Bull sales grow {{(R('rev','Bull','FY31')/R('rev','Bull','FY26'))**.2-1:p1}} a year. The range is wide. It is 12% if the share of cars reaches 31%, not 38%, and 24M of the third quarter was not from cars. It is 19.5% if all of that quarter came from cars. About one point is the dearer dollar and euro. In kronor the bull adds about {{(R('rev','Bull','FY31')-R('rev','Bull','FY26'))/5:n}}M a year. The company added 49M to 83M a year from 2023 to 2025, and about 150M in 2026, the year of the law.

## Catalysts and entry

- **24 February 2027:** fourth-quarter report, by the company's own calendar (the third-quarter report said 18 February). I expect sales near {{R('rev','Base','FY26')-402.1:n}}M, car software near {{R('rev_soft_d','Base','FY26'):n}}M and cash near {{R('cash','Base','FY26'):n}}M. A lasting level of 60M would bring my range up to the price. One quarter alone could not show that.
- **2027:** Mobileye's US programme starts. The savings show in full from the second quarter.
- **18 December 2027:** the call price of the bonds falls. A new loan then would weaken the bear case.
- **Early 2028:** the 46 North American models start, or slip again.

Only about SEK 6M of shares trade on an average day, so a large position takes weeks to sell. I would wait. The top of my range is {{ZV('start',2)/price:p}} of today's price.

## Main risks to owning it, and how a buyer loses

**Three years on, it went wrong.** The US order started late and small. The fee fell as chip makers gave the function away. Cash ran down through 2028. No lender came, and a parts maker bought the company for about one year of sales. The bonds were paid. Holders got about SEK 3.

**The base case is thin.** With fixed costs 10% higher it is worth 15. With a fifth fewer cars it is worth 13.

**People.** The finance chief's exit was announced one day before the November bond sale, with no reason given. A new one starts by 1 March 2027. No insider has bought since the shares fell in August.

**If you own it, sell on** any of these: car software below 45M in any quarter of 2027, cash below 80M at any quarter end in 2027, or the 46-model start moved beyond 2028. None fires in my base case, where the lowest figures are about 60M and 110M.

## What I could not verify

- Cars shipped, fee per car, the part of car software not tied to cars, the currency split of sales and costs, and the sales of iMotions, media testing and fleet kits. None is published. My splits are estimates.
- First and second quarter 2026 under the new rules. The company gives only nine months and the third quarter.
- Why the finance chief left, what Harman paid for Cipia, and whether the two 46-model orders are the same.
- Minimum payments in the orders. The company says volume promises are rare.

_(Sources: Smart Eye reports, bond terms, prospectus and releases; Seeing Machines, Mobileye and Tobii documents; S&P Global Mobility for car output; StockAnalysis for prices and multiples. Links are in data/research.md and in the model. 2026 quarters are not audited.)_
