# ST Pharm (237690): a full order book, and a price that is close to a tie

> **Verdict: WATCH at {{price:px}}, in a near tie with Start buying.** Start buying at **{{ZN('start')}}**, buy more at **{{ZN('more')}}**. The price is {{price/ZV('start',2)-1:p1}} above my start range. I call anything within about 5% a tie, on either side. My weighted value is {{V('val','W'):px}}. The stricter test also says Watch, with the price 11% too high. **Many single changes would lift the word to Start buying.** Two matter most. If buyers in 2031 paid what seven listed rivals fetch today, 5.9 times sales, the value would be ₩75,500. And if I used the odds of my own list of past firms, it would be ₩67,200 to ₩70,700. Confidence: medium on the next year, low on the exact value.

| Won a share | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price at the end of 2031 | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return to then | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

{{HALF}} The {{V('irr5','W'):p}} is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}.

**Terms.** Gene drugs here means short strands of RNA or DNA that switch a gene off. ₩100B is about US$75 million at the rate of 24 December 2026, 1,335 won a dollar. Years are calendar years. **ST Pharm names no customer.** Every drug name below is a match by disease and size, made by the press or by me.

{{BUYZONE}}

## The case in five points

1. **Orders are at a record.** The order book was [$325M in September](https://www.stpharm.co.kr/ko/ir/ir-materials/download/2002), up from $223M in December 2025. That is about a year of sales.
2. **Profit has followed.** Sales rose [35% in nine months](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001993), to ₩273B. Operating profit rose 59%, to ₩45.5B.
3. **The orders lean on few drugs.** Five buyers bring 69% of sales. About $122M was ordered this year for what looks like one drug, Tryngolza, that [sells about $50M a year](https://finviz.com/news/418933/ionis-reports-third-quarter-2026-financial-results-and-highlights-progress-on-key-programs). So I expect sales to dip in 2028.
4. **It has happened before.** In 2018 one customer drug faded. Sales halved in a year, from [₩203B](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20180330003200) to [₩98B](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20210315000845), and the company lost money on operations for three years.
5. **The price already pays for growth.** It is {{ev/ttm:n1}} times sales. To earn it at a 24% margin, sales must grow {{REV(3)['g']:p}} a year for ten years. My base grows about 7%.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the analysts

| ₩ billions | 2025 actual | 2026 | 2027 | 2028 |
|---|---|---|---|---|
| Sales, consensus | 331.7 | 413 | 499 | none |
| Sales, my base | | {{R('rev','Base','FY26')/1000:n}} | {{R('rev','Base','FY27')/1000:n}} | {{R('rev','Base','FY28')/1000:n}} |
| Operating profit, brokers | 54.9 | 70.4 | 79 to 102 | none |
| Operating profit, my base | | {{R('ebit','Base','FY26')/1000:n1}} | {{R('ebit','Base','FY27')/1000:n1}} | {{R('ebit','Base','FY28')/1000:n1}} |

Consensus sales are from [StockAnalysis](https://stockanalysis.com/quote/kosdaq/237690/forecast/), broker profits from [Dealsite](https://dealsite.co.kr/articles/171659). The company's own goal is [₩500B or more in 2028](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20250930900984).

**I am {{1-R('rev','Base','FY27')/499300:p}} below consensus on 2027 sales, and my base misses the company's 2028 goal.** There are two reasons.

- **The order book does not hold that much.** New-drug sales in a year have been 0.99 to 1.07 times the order book at its start. My base uses 0.96 for 2027, because the two largest orders, $112M together, end only in late November 2027. At the end of 2025, a third of the gene-drug orders due that quarter had slipped.
- **The won is stronger.** It averaged about 1,440 a dollar this year and is now 1,335. That alone takes 7% off sales in won.

My bull case, {{R('rev','Bull','FY27')/1000:n}} billion won in 2027, is close to consensus. In that case the company beats its 2028 goal.

## If the future arrives: gene-silencing shots for millions

**The idea is real, but nothing yet ties ST Pharm to the big version of it.** These drugs began with rare diseases. Leqvio, for cholesterol, is given twice a year. In November its trial in [16,000 people met its goal](https://www.pharmacytimes.com/view/twice-yearly-inclisiran-cuts-mace-in-orion-4-topline-results). If drugs like it reach millions of people, the world needs tonnes of ingredient, and few plants make it.

| If it happened by 2036 (a picture) | |
|---|---|
| Sales | ₩3,000B, {{FR('gr'):p}} a year for ten years. About 10% of a $20 billion market |
| Share price then, and times your money | {{FR('px'):px}}, {{FR('x'):x}} |
| Worth today | {{FR('pv'):px}} |
| Odds that today's price needs, on top of my cases | {{FR('odds'):p}} |
| Odds I count | None. My guess is 3%, and I leave it out |

**Why zero.** Before the first run I wrote down 3%. One firm in seven on my list with ten years of data grew more than seven times. I cut that to a fifth, because no plan, order or site points there. At 3% the start range would end at ₩81,800, which is today's price. So the exact size of a guess would set the word. A guess must not do that, so I leave it out.

**What it would take.** The present site ends at 7 tonnes a year on paper. This picture needs about 13 more, which would cost about as much as the whole company is worth today. Customers would have to pay for much of it. Even then sales would be about 7.5 times today's, not ten.

**What would raise my odds:** a heart drug's owner naming ST Pharm as a supplier, a second site with a customer's money in it, or the enzyme method working at a tonne a year.

## The business, driver by driver

| US$ millions a year, at today's price | About now | Bear 2031 | Base 2031 | Bull 2031 |
|---|---|---|---|---|
| Leqvio (Novartis) and a European order | 40 | {{R('lq','Bear','FY31'):n}} | {{R('lq','Base','FY31'):n}} | {{R('lq','Bull','FY31'):n}} |
| Tryngolza and Dawnzera (Ionis) | 70 | {{R('io','Bear','FY31'):n}} | {{R('io','Base','FY31'):n}} | {{R('io','Bull','FY31'):n}} |
| Rytelo (Geron) | 50 | {{R('ry','Bear','FY31'):n}} | {{R('ry','Base','FY31'):n}} | {{R('ry','Bull','FY31'):n}} |
| Spinraza and other older drugs | 20 | {{R('ol','Bear','FY31'):n}} | {{R('ol','Base','FY31'):n}} | {{R('ol','Bull','FY31'):n}} |
| Kidney drug (Roche), after odds of 77% | 0 | {{R('kd_e','Bear','FY31'):n}} | {{R('kd_e','Base','FY31'):n}} | {{R('kd_e','Bull','FY31'):n}} |
| Hepatitis B drug, after odds of 15% | 0 | {{R('hb_e','Bear','FY31'):n}} | {{R('hb_e','Base','FY31'):n}} | {{R('hb_e','Bull','FY31'):n}} |
| Heart drugs, after odds of 5% | 0 | {{R('he_e','Bear','FY31'):n}} | {{R('he_e','Base','FY31'):n}} | {{R('he_e','Bull','FY31'):n}} |
| Other new drugs, odds already in | 0 | {{R('nw','Bear','FY31'):n}} | {{R('nw','Base','FY31'):n}} | {{R('nw','Bull','FY31'):n}} |
| Material for trials | 53 | {{R('tr','Bear','FY31'):n}} | {{R('tr','Base','FY31'):n}} | {{R('tr','Bull','FY31'):n}} |
| Price for the same work (today = 1) | 1 | {{R('pi','Bear','FY31'):n2}} | {{R('pi','Base','FY31'):n2}} | {{R('pi','Bull','FY31'):n2}} |
| Small molecules | 40 | {{R('sm','Bear','FY31'):n}} | {{R('sm','Base','FY31'):n}} | {{R('sm','Bull','FY31'):n}} |
| **All sales, ₩ billions** | **402** | **{{R('rev','Bear','FY31')/1000:n}}** | **{{R('rev','Base','FY31')/1000:n}}** | **{{R('rev','Bull','FY31')/1000:n}}** |

"Now" by drug is my split of orders and sales. The lab unit and generics, about ₩73B today, are in the last row only.

**Trial odds count once.** They are the same in all three cases. The cases differ in how much of a working drug's ingredient ST Pharm gets, and at what price.

- **Leqvio.** Drug sales rose [63% in the third quarter](https://www.securities.io/novartis-raises-fy-core-operating-income-guidance-as-q3-sales-rise-4/), to $506M. But [Novartis makes its own ingredient](https://bioprocessintl.com/therapeutic-class/novartis-talks-leqvio-manufacturing-approach-at-tides-europe) in Switzerland and is adding a US site. ST Pharm's sales to Switzerland halved in nine months. In my base it gets less than half of the drug's growth rate.
- **Tryngolza.** Ionis cut its 2026 sales forecast from $100 million or more to about $50 million. It is building stock. My base halves the orders in 2028.
- **Rytelo.** Geron [stopped its second large trial](https://inews24.com/view/2024517) and holds $127M of stock. I count small refills only.
- **Kidney drug.** Its late trial [met its goal](https://www.biospace.com/press-releases/ionis-reports-third-quarter-2026-financial-results-and-highlights-progress-on-key-programs), and 91% of such filings pass. **Whether ST Pharm makes it is not confirmed.** The company lists a kidney drug in its last trial stage, and a European drug firm paid for its own lines there. I give that 85%, my judgment.
- **Its size.** Most analyst models held about $457 million of drug sales for 2030, before the trial result. I have this only from a search extract of a [press report](https://www.fiercebiotech.com/biotech/roches-igan-kidney-disease-drug-sefaxersen-snags-ph3-win) whose page I could not open. I use $700 million in 2031. ST Pharm gets about 2% of Leqvio's sales, and I use 3% here. The dose is about 0.9 grams a year against 0.6 for Leqvio, so there are few kilograms. **If another maker has the work, the value is ₩56,700: still Watch, but no longer a tie.** If the ingredient sells twice what I assume, it is ₩69,700 and Start buying.
- **Heart drugs.** Olpasiran and lepodisiran report in 2028 and 2029. I use 53% for a late trial, halve it because [pelacarsen failed](https://www.tctmd.com/news/full-lpahorizon-results-affirm-lack-pelacarsen-benefit-secondary-prevention) on the same target, and give one in five that ST Pharm is a supplier. That makes 5%.

**If all three trial bets were certain to pay,** and ST Pharm supplied them, the weighted value would be ₩99,800: ₩35,100 in the bear, ₩90,500 in the base and ₩167,700 in the bull.

**Plant.** The site can make [1.68 tonnes a year on paper](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001993), 78% in use. Paper is the word: two ways to work out real kilograms differ about tenfold. So I do not use a price per gram. I use sales per tonne on paper, about $150M. On that measure my base fills {{R('util','Base','FY29'):p}} of today's plant by 2029, with bigger batches. It then needs phase 2, which takes the site to as much as [7 tonnes](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20251224900515). The company promised a decision by the end of 2026. I found none by 26 December. **Without phase 2 the weighted value is ₩57,100.**

**Price and rivals.** I found no dated proof that prices fall. I still take off 12% by 2031 in the base and 20% in the bear, for three reasons.

- **Volume.** Drugs for millions of people need cheap ingredient, and their owners will push.
- **Own plants.** Alnylam is spending [$250M on an enzyme plant](https://news.alnylam.com/rnai/articles/alnylam-announces-major-expansion-us-pharmaceutical-manufacturing-facility), and Novartis builds too. Agilent opens a third line in spring 2027.
- **Enzyme methods.** They join short pieces and could use far less chemistry. Codexis and others test them, and ST Pharm says it has made [kilogram batches](https://www.stpharm.co.kr/ko/ir/ir-materials/download/2005). They could lower its costs or make its plant dated.

On the other side, Agilent says most of its 2027 space is sold. If prices hold, the value is ₩71,500.

**Is the market big enough?** Two forecasts for 2031 differ by four times: about $2.5 billion and $9.9 billion. My base needs 3% of the larger or 12% of the smaller. My bull needs 20% of the smaller, so it only works if the market grows fast.

**US rules cut both ways.** Since 29 September, patented drugs and their ingredients pay duty on entry: [15% from Korea, 100% from countries without a deal](https://www.khan.co.kr/en/article/202604031034067). Rare-disease drugs and generics are exempt. If ST Pharm bore the full 15% on a third of its gene-drug sales, the value would be ₩57,000. The law against Chinese makers helps, but bans [cannot start before 2028](https://www.hklaw.com/en/insights/publications/2026/11/the-double-helix-bind-wuxi-walks-off-pentagon-list). ST Pharm says it had about 20 enquiries and signed 4. WuXi still grows faster. If the law brought 30% more new work, the value would be ₩68,600.

## Cash, margins and shares

**2026 cash looks better than it was.** This table explains nine months.

| January to September 2026 | ₩ billions |
|---|---|
| Cash from operations, less plant | +90.2 |
| Of which other current liabilities rose, most likely customers paying early | +53.5 |
| Of which customers' bills were paid in, which turns around in the fourth quarter | +44.5 |
| **What is left without the two lines above** | **-7.8** |
| Stock built up in the same months, already taken off | -47.5 |
| What would be left had that stock not been built | +39.8 |

**So the true figure is slightly below zero.** The stock is real money spent, for orders that ship later.

I let the early payments run down to 10% of sales by 2028 in every case. That costs the base about ₩{{(88633-R('cl','Base','FY28'))/1000:n}}B. If they stayed, the value would be ₩65,300.

**Margins.** The last twelve months brought 18 won of operating profit per 100 won of sales. In my base this falls to {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} in 2028, because plant and staff cost stays while sales dip. It reaches {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} in 2031 and {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} in 2036. The best Swiss rivals earn 22% to 24% today. My bull reaches {{R('ebit','Bull','FY36')/R('rev','Bull','FY36'):p}}, which is above them. With 18% and 24% for good, the value is ₩61,600.

**Phase 2 and debt.** No cost is published. I use ₩120B over 2027 to 2029, from the 2021 plan and the 48% by which phase 1 ran over. At ₩200B the value is ₩61,400. Cash and funds are ₩132B, against ₩50B of loans, leases and bonds. Convertible bonds of ₩21.6B can turn into 0.27 million shares at ₩79,648. I count those shares, except in the bear, where the bond is paid back in cash.

No case needs new money. I count share sales anyway, because the count rose 1.11 times since the end of 2021. Base and bull repeat that to 2031, and the bear uses 1.20, as past weak cases did. The cash then sits idle, which is harsh. Without share sales in base and bull the value is ₩64,200.

**Currency.** Nearly all sales are in foreign money, and the company does not hedge. **A won 10% weaker for good gives ₩83,000 and Start buying. A won 10% stronger gives ₩42,500 and Avoid.** At this year's average rate it is ₩78,800. This moves the value more than most drugs do.

**Governance.** The parent and the group chairman hold 37%. The chairman is an officer without a board seat. Press reports say a [court convicted this person](https://news.bizwatch.co.kr/article/mobile/2024/11/20/0016) over company money and sales rebates, and that a pardon followed in August 2023. A group builder was paid [₩45.8B in 2024 and ₩19.8B in 2025](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260602000343) for plant work, and I found no outside price check. That is not proof of overpaying. I take ₩15B, ₩6B and ₩3B off the three cases for the odds of a costly deal. Three times as much would cost ₩600 a share.

| Base case, ₩ billions | 2025 actual | 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Sales | 331.7 | {{R('rev','Base','FY26')/1000:n}} | {{R('rev','Base','FY27')/1000:n}} | {{R('rev','Base','FY28')/1000:n}} | {{R('rev','Base','FY31')/1000:n}} | {{R('rev','Base','FY36')/1000:n}} |
| Operating profit | 54.9 | {{R('ebit','Base','FY26')/1000:n}} | {{R('ebit','Base','FY27')/1000:n}} | {{R('ebit','Base','FY28')/1000:n}} | {{R('ebit','Base','FY31')/1000:n}} | {{R('ebit','Base','FY36')/1000:n}} |
| Cash left after everything | -33 | {{R('fcf','Base','FY26')/1000:n}} | {{R('fcf','Base','FY27')/1000:n}} | {{R('fcf','Base','FY28')/1000:n}} | {{R('fcf','Base','FY31')/1000:n}} | {{R('fcf','Base','FY36')/1000:n}} |

![Revenue by line in the base case](charts/revenue.png)

## Valuation and odds

**Two methods, half each, at a discount rate of 10%.** One adds up the cash flows. The other sells the company at the end of 2031 at a multiple of sales. That multiple comes from the project's formula on past prices, raised 5% because six listed contract makers sell above it. It gives 2.23 times sales in the bear, 3.51 in the base and 4.81 in the bull. The base figure is about 21 times operating profit.

**The 2031 price carries much of the value.** Cash flows alone give {{V('dcf','W'):px}}, and then the word would be Avoid. The sale alone gives {{V('pvexit','W'):px}}. The gap has a simple cause. At a 10% discount rate, my base cash flows are worth about 2.2 times sales in 2031. Past buyers paid about 3.5 times for firms with such growth and margins. ST Pharm itself sells 14% **below** the formula today. If that gap lasted in full, the value would be ₩57,500.

**The odds started from a list.** I set a rule first, then counted firms that supplied drug makers or labs, had sales of about this size and grew this fast. After the review I took out two that do not fit. One lives on royalties and one bought its growth. I added ST Pharm itself, which fits the rule in 2015. Five years later:

| Growth a year after that | 10 firms | 16 firms, wider rule | My odds |
|---|---|---|---|
| Little or none | 3 (30%) | 4 (25%) | Bear 25% |
| In between | 3 (30%) | 5 (31%) | Base 45% |
| Fast | 4 (40%) | 7 (44%) | Bull 30% |

**What is evidence and what is belief.** The bear is at the low end of the count. The bull is below it, and that cut is my belief. ST Pharm's top three buyers bring 56% of its sales, and large buyers build their own plants. Both are facts. That they lower the odds this much is not proven. With the list's own odds the value would be ₩67,200 to ₩70,700 and the word Start buying. Setbacks of single drugs no longer count here. They sit in the sales lines.

**Is the bear bad enough, or too bad?** In it, sales fall by {{1-R('rev','Bear','FY28')/402123:p}} from today to 2028 and are back at today's level by 2031. The 2031 share price is {{V('p5','Bear')/price:p}} of today's. Past companies that earned money kept 64% to 68% on average in their worst quarter to third. Mine is a little harsher. The reason is a fact: $122M of orders for a drug that sells about $50M a year. At 66% the value would be ₩63,500, still Watch.

**The crash of 2018 now counts once.** It is one entry on the list, so it sets the odds. The other way is to let it set the depth, with odds of 20 / 47 / 33 from the list without it. Then the bear falls to 37% of today's price, the value is ₩63,900, and the word is Watch too.

![What growth today's price needs](charts/reverse.png)

**How the word moved.** My first run gave ₩68,500 and Start buying, with the big idea in the range. Repairs and taking out that idea brought ₩65,400 and Watch, 0.6% above the range. A reviewer then questioned four judgments. I reset them together, wrote them down first and ran once: {{V('val','W'):px}}, Watch. The smaller kidney drug took off about ₩11,000. New odds and a milder bear gave most of it back.

### What flips the word

| One change | Weighted value | Start buying | Word |
|---|---|---|---|
| As it stands | ₩63,000 | ₩55,100 to ₩79,000 | Watch |
| Big idea at 3% | ₩66,400 | ₩58,600 to ₩81,800 | On the line |
| Peers' plain middle, 5.9 times sales, in base and bull | ₩75,500 | ₩64,500 to ₩97,400 | Start buying |
| Odds of the main list, 30 / 30 / 40 | ₩67,200 | ₩58,700 to ₩84,200 | Start buying |
| Kidney drug: ingredient sales twice mine | ₩69,700 | ₩61,100 to ₩87,000 | Start buying |
| Kidney drug: the reviewer's size | ₩65,400 | ₩57,200 to ₩81,900 | Start buying |
| Kidney drug: another maker has it | ₩56,700 | ₩49,400 to ₩71,300 | Watch |
| All three trial drugs certain | ₩99,800 | ₩86,800 to ₩125,900 | Buy more |
| Base: Leqvio orders twice mine from 2028 | ₩77,200 | ₩67,700 to ₩96,100 | Start buying |
| Base: Novartis makes nearly all of it | ₩53,000 | ₩46,100 to ₩67,000 | Watch |
| Base: Ionis orders stay at their 2028 low | ₩57,700 | ₩50,300 to ₩72,500 | Watch |
| Base: more new drugs, as in the bull | ₩67,200 | ₩58,800 to ₩84,000 | Start buying |
| Base: prices do not fall | ₩71,500 | ₩62,700 to ₩89,000 | Start buying |
| Moving cost 3 points lower | ₩69,600 | ₩61,000 to ₩86,700 | Start buying |
| Prepayments stay at 19% of sales | ₩65,300 | ₩57,300 to ₩81,200 | Watch |
| No share sales in base and bull | ₩64,200 | ₩55,600 to ₩81,400 | Watch |
| Won 10% weaker | ₩83,000 | ₩72,900 to ₩103,000 | Start buying |
| Won 10% stronger | ₩42,500 | ₩36,400 to ₩54,600 | Avoid |
| Discount rate 9% | ₩70,100 | ₩61,700 to ₩85,200 | Start buying |
| Cash flows only | ₩52,100 | ₩39,100 to ₩52,100 | Avoid |

The reviewer's kidney drug size would give Start buying by ₩100 a share. The line is that thin. **Which single facts would settle it?**

- **For Start buying:** a contract that shows kidney drug ingredient at twice my figure, Leqvio orders well above mine for 2028, or a won that stays near 1,440.
- **For Watch without a tie:** Roche naming another maker, Novartis taking Leqvio in-house, or Ionis not reordering by 2029.
- **For Avoid:** a won near 1,200 that stays there.
- **Not enough alone:** a named supplier role for the kidney drug: ₩64,300, still a tie.

## Catalysts and entry

- **Any day: the phase 2 decision,** promised by the end of 2026.
- **About 5 February 2027: fourth-quarter results.** I want two of three: sales of ₩128B or more, an order book of $290M or more, and phase 2 approved. My base sits right on the first two marks, so I give it 50%. After a good report the start range is about ₩59,000 to ₩84,700, so the word would change to Start buying. After a poor one it is ₩51,200 to ₩73,200: Watch, and no longer a tie.
- **First half of 2027: full Leqvio trial data.** Then the US filing for the kidney drug.
- **November 2027: the two largest orders end.** New orders must arrive before then.

**The stock jumps.** It went from ₩172,100 in April to ₩68,900 in November. **When I would sell:** an order book under $230M, or a gross margin under 32% for a full year. My base's lowest gross margin is {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}}, in 2028, and it needs an order book of about $260M at the end of 2027.

## Main risks to owning it

1. **One or two buyers pause.** This is the main risk. It cut sales in half in 2018.
2. **Customers build their own plants.** The largest drugs are the ones most worth making in-house.
3. **A stronger won,** with no hedge, or prices that fall faster than costs.
4. **Money goes to the group.** Building work, or the ₩29.55B of bonds the company bought back and could resell to people close to it.

## What I could not verify

- Which drugs ST Pharm makes, in what kilograms and at what price or profit.
- What the ₩53B rise in other current liabilities is. Early payment is likely.
- The cost of phase 2, whether the board has decided, and who bears the US duty.
- How large the kidney drug will be, and who makes it. The $457 million is a search extract, not a page I read.
- Whether the enzyme method works at a tonne a year, for ST Pharm or anyone else.
