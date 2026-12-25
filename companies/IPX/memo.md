# IperionX (IPX): a working plant, few buyers yet, and a price above my best case

> **Verdict: AVOID at {{price:px2}}. It is too dear.** I would start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. The price would have to fall {{1-ZV('start',2)/price:p}} to reach the top of that range. Even my bull case is worth only {{V('val','Bull'):px}} today. In that case the plant is seven times larger by mid 2028 and sells 1,400 tonnes four years later. No single dated event would lift the range to the price. Confidence: high on the word, low on the exact value. Prices as of {{date:d}}.

Every per share figure here is per Nasdaq share, called an ADS. One ADS is 10 ordinary shares. Years are June years: FY27 ends on 30 June 2027. The legal company is Australian, but it is run from Virginia and plans to move its legal home to the US early in 2027. Holders would get one new share for each ADS, so nothing changes per share.

**What changed since the first draft.** My first draft gave $0.35, $0.78 and $9.36, or $1.68 weighted, and a start range of $1.81 to $2.51. An independent reader found that too low. I checked the points and settled every input before one rerun. Now it is {{V('val','W'):px2}}. Titan at what buyers pay for such projects adds $0.35. A share sale in 2027 near today's price adds $0.25. Three things pull the other way: failing companies seldom stop early (0.38), my bull odds were rounded up (0.17), and most Army money is not income (0.13). A better sized big idea lifts the range, not the weighted value. The word was Avoid every time. With the reader's own inputs for sales, odds, Titan and the share sale my model gives $2.63, and still Avoid.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per ADS today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in June 2031 | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return to June 2031 | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return to June 2036 | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The bear case stops, one time in four at the end of 2027 and otherwise in June 2029. Its later prices are what holders got back. The last column is the return on the average price. The average of the three five-year returns is {{V('irr5avg','W'):p}} a year.

{{BUYZONE}}

**What would flip the signal.** Each line is one change, rerun through the whole model.

| Change | Weighted value | Top of range | Signal |
|---|---|---|---|
| Every company aim met, certain | $84.59 | $104.32 | Start buying |
| Broker sales come true, certain | $36.10 | $46.59 | Start buying |
| Titan sold at full study value, certain | $18.19 | $17.35 | Start buying |
| Bull certain, buyers pay half more | $13.94 | $18.86 | Start buying |
| Titan sold at 60% of it, certain | $10.96 | $11.53 | Watch |
| Bull case certain | $9.79 | $12.78 | Start buying, just |
| Twice the tonnes, same plants | $5.98 | $7.69 | Avoid |
| Kinder odds: 30%, 40%, 30% | $3.66 | $5.19 | Avoid |
| Titan at 22%, best of my list | $3.00 | $4.02 | Avoid |
| Odds with printers: 52%, 31%, 17% | $2.40 | $3.54 | Avoid |
| Every stop comes at the end of 2027 | $2.29 | $3.30 | Avoid |
| **My numbers** | {{V('val','W'):px2}} | {{ZV('start',2):px2}} | **Avoid** |
| No share sale in 2027 | $1.66 | $2.65 | Avoid |
| Titan worth nothing | $1.37 | $2.37 | Avoid |
| Odds without printers: 55%, 40%, 5% | $1.36 | $2.23 | Avoid |
| All prices a fifth lower | $1.28 | $2.15 | Avoid |

**What this says.** Changing one number a little is not enough. The bull case would need odds of 73% for a Watch and 95% for a buy. Or buyers in 2031 would have to pay 4 times my multiples, which means 20 times sales. Four things lift it: every aim met, the broker path, the bull case for certain, or a mine sold near the study's value.

## The case in five points

1. **The process works.** The plant made 8.7 tonnes of finished titanium powder in the September quarter, up from 1.4. A new furnace passed its test. The US government has committed about $73M to plants, machines and tests.
2. **Buyers are the limit, not powder.** Customers paid $569,484 in FY25, $63,480 in FY26 and $46,000 in the September quarter. The company has 19 tonnes of powder in stock. It runs far below its rated size because orders do not need more.
3. **Prices have come down.** The company showed $250 a kg for powder in 2022, $200 in 2023, and $60 to $120 now. Its own cost forecast is $55 a kg at 200 tonnes and $29 at 1,400 tonnes, and both need a full plant.
4. **Holders pay for the wait.** The company used $63.3M in four quarters and had $63.0M at the end of September. My base case sells {{R('v_rai','Base','FY27'):m}} of new shares by FY36. At the prices that case supports, the share count more than doubles by 2031.
5. **Titan does not rescue the price.** The mine study shows $813M. About 40% of its rare earth value is one metal at 95 times its past price. And buyers have paid only 8% of study value, on average, for projects like it. I use that record.

![My value against what the price needs](charts/needs.png){4.7}

## What the price needs

Growth from sales of $63,480 says nothing, so I ask for odds instead.

| If this came true, for certain | Worth today per ADS | Chance the price needs |
|---|---|---|
| My bull case: 1,050 tonnes in FY31 | {{V('val','Bull'):px}} | Above 100% |
| Broker sales: $84M in FY28, $543M in FY31 | $36.10 | 30% |
| Every company aim: 1,400 tonnes in 2028, 10,000 later, Titan at the study's value | $84.59 | 13% |

The broker path is the honest argument against me. If you think there is one chance in three that sales reach $84M in FY28 and $543M in FY31, the price is fair. I found no material maker that grew like that. The FY31 figure comes from one broker, inside a range of $161M to $909M. The FY28 figure is the average of about three, from $14M to $150M. **Why they differ from me:** they seem to fill the 1,400 tonne plant as soon as it opens. The company has less than $1M of orders today. Their price targets were cut three times since August, but the sales forecasts were not, so I think they are old.

**A kinder outside view.** Four small makers of metal powder and parts (6K Additive, Amaero, Titomic and Tekna) are worth about $169M each on average today. They sell $6M to $30M a year. IperionX is worth $447M with almost no sales. If my base case were simply worth that $169M, with no new shares, it would be $4.58 per ADS. My weighted value would be $3.16, still a quarter of the price.

## Where I differ from the market

| $M | My base | My bull | Brokers | Company |
|---|---|---|---|---|
| Sales FY27 | {{R('rev','Base','FY27'):n1}} | {{R('rev','Bull','FY27'):n1}} | 5.8 or 23.1 | None given |
| Sales FY28 | {{R('rev','Base','FY28'):n1}} | {{R('rev','Bull','FY28'):n1}} | 84 to 90 (14 to 150) | None given |
| Sales FY29 | {{R('rev','Base','FY29'):n}} | {{R('rev','Bull','FY29'):n}} | 125 | None given |
| Sales FY31 | {{R('rev','Base','FY31'):n}} | {{R('rev','Bull','FY31'):n}} | 543 (range 161 to 909) | Over 10,000 tonnes of parts by 2030 |
| Free cash flow FY27 | {{R('fcf','Base','FY27'):n}} | {{R('fcf','Bull','FY27'):n}} | -71 | None given |

At my prices the brokers' FY28 sales need about 400 tonnes in twelve months. Last quarter customers paid for less than one tonne. Broker targets average $31, from $26 to $34.

**Why the market may be right to pay more.**

- The US wants its own titanium. In 2025 it imported 44,000 tonnes of raw titanium metal, called sponge, and 73% came from Japan.
- The military has already paid for tests of bolts, track pins and pump parts. One war can change demand fast. Ceradyne's sales went from $30M in 1999 to $216M in 2004.
- Directors bought about A$7.2M of shares from March to July 2026, far above today's price. I found no sale on the market.
- Short positions on the Australian line fell from 12.9% in October to 6.1% on 18 December.

## If the future arrives: titanium parts by the ten thousand tonnes

Titanium is strong, light and does not rust. It costs too much for trucks. IperionX wants to press parts from scrap-based powder, cheaply enough to replace steel and aluminum. Its goal is more than 10,000 tonnes of parts a year by 2030.

Suppose it gets there in December 2036, about six years late, at $150 a kg. That is {{FR('rev'):m}} of sales. A big maker of plate got $52 a kg in 2011, about $96 in 2036 money, and a pressed part saves cutting. At a {{FR('mg'):p}} margin, with $200M of debt and 70M ADS to pay for the plants, each ADS would be worth {{FR('px'):px}} then, or {{FR('pv'):px2}} today. The price needs {{FR('odds'):p}} odds of it.

**I give it {{FR('me'):p}}.** None of the 29 similar companies I counted made a metal cheap enough to change what everyday things are made of. One more try makes one in thirty. **The signal is Avoid with it and without it.** With it my range is {{ZN('start')}}. Without it the range is $1.66 to $2.41.

My first draft had 60,000 tonnes in 2040, worth $13.95 today. The reader got $25 with a 22% margin. The $84.59 above is every aim met on time.

**What would earn better odds:** a finished part sold in volume below $60 a kg, a truck or car maker buying more than 500 tonnes a year, and an audited powder cost below $30 a kg.

## The metal plant

IperionX takes titanium scrap, removes the oxygen with magnesium and hydrogen, and gets powder at about 800 degrees instead of the melting used today. It presses the powder into parts or rolls it into plate. The plant is in Halifax County, Virginia.

![Tonnes made so far and my forecast](charts/tonnes.png){4.9}

| | So far | FY27 | FY28 | FY29 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Finished powder made, tonnes | 1.4 in Jun quarter; 8.7 in Sep quarter | {{R('made','Base','FY27'):n}} | {{R('made','Base','FY28'):n}} | {{R('made','Base','FY29'):n}} | {{R('made','Base','FY31'):n}} | {{R('made','Base','FY36'):n}} |
| Sold, base, tonnes | Under 1 | {{R('t_sold','Base','FY27'):n}} | {{R('t_sold','Base','FY28'):n}} | {{R('t_sold','Base','FY29'):n}} | {{R('t_sold','Base','FY31'):n}} | {{R('t_sold','Base','FY36'):n}} |
| Rated size, base, tonnes | About 200 due Dec 26 | {{R('cap','Base','FY27'):n}} | {{R('cap','Base','FY28'):n}} | {{R('cap','Base','FY29'):n}} | {{R('cap','Base','FY31'):n}} | {{R('cap','Base','FY36'):n}} |
| Average price, $ a kg | | {{R('avgp','Base','FY27'):n}} | {{R('avgp','Base','FY28'):n}} | {{R('avgp','Base','FY29'):n}} | {{R('avgp','Base','FY31'):n}} | {{R('avgp','Base','FY36'):n}} |
| Powder cost per kg sold, $ | Not given | {{R('unit_c','Base','FY27'):n}} | {{R('unit_c','Base','FY28'):n}} | {{R('unit_c','Base','FY29'):n}} | {{R('unit_c','Base','FY31'):n}} | {{R('unit_c','Base','FY36'):n}} |
| Sales, base, $M | 0.03 | {{R('rev','Base','FY27'):n1}} | {{R('rev','Base','FY28'):n1}} | {{R('rev','Base','FY29'):n}} | {{R('rev','Base','FY31'):n}} | {{R('rev','Base','FY36'):n}} |
| Sales, bull, $M | | {{R('rev','Bull','FY27'):n1}} | {{R('rev','Bull','FY28'):n1}} | {{R('rev','Bull','FY29'):n}} | {{R('rev','Bull','FY31'):n}} | {{R('rev','Bull','FY36'):n}} |

**Cost is a question of volume.** From the company's two cost points I get a fixed cost of about $7M a year at 200 tonnes, plus $19 a kg. So a plant that sells little has a very high cost per kg. I add 30% to those figures in the base case at first, falling to 10%, because they are forecasts for a full plant and no actual cost has been published.

**What it competes with.**

| $ a kg | |
|---|---|
| IperionX powder: cost at 200 tonnes, full / at 1,400 tonnes, full | 55 / 29 (company forecast) |
| IperionX prices shown in November: powder / plate and bar / parts | 60 to 120 / 50 to 80 / 200 and up |
| Titanium sponge, US / China | About 12 / 7 |
| Titanium scrap, US imports | 7.70 |
| Timet plate and bar, 2011 | 52 |

A plate made at $55 a kg cannot beat Timet's old price. Parts can earn money, because pressing wastes less metal than cutting. A titanium bolt still costs far more than a steel one, so it needs a buyer who pays for less weight. The company's own tests show its bolts yield at 563 to 615 foot-pounds, against 480 to 502 for strong steel.

**New supply is coming.** 6K Additive is building from 200 to 1,000 tonnes and Amaero has 480. Both already sell more than $10M a year.

## From army tests to bulk orders

| What was counted | Result |
|---|---|
| US military small-business research contracts, 1995 to 2018: 16,959 | 58% led to some sales, 6% to $10M or more, 0.7% to $100M or more |
| Five Army programs with lighter designs (National Academies) | None reached production |
| 18 weapon systems that began with prototype deals (GAO) | 10 planned normal production contracts |
| CPS Technologies, Navy armor | First order 2021, then $8.8M and $1.4M |
| Ceradyne, ceramic armor | Eight loss years, 1987 to 1994. Sales up seven times from 1999 to 2004, when a war needed plates |

Orders in hand at IperionX are small: about $0.1M for pump parts, $0.3M for 700 track pins, and bolts for the Army's light truck. Ford signed a deal in 2024 worth up to $11M. No sales have been reported. The $99M contract with the Army is a ceiling. About $12.8M of it is funded.

**Refunds are not sales.** The US pays back part of the building cost after the company has spent it. $33.7M is still open. I use {{R('gr_used','Base','FY27')+R('gr_used','Base','FY28')+R('gr_used','Base','FY29')+R('gr_used','Base','FY30'):m}} in the base case, where less is built, and {{R('gr_used','Bull','FY27')+R('gr_used','Bull','FY28')+R('gr_used','Bull','FY29'):m}} in the bull case. The company's own share of that program rose from $23.6M to $49.2M.

**Army money is mostly machines.** All $18.5M of the Army's last base order buys furnaces and fastener machines. The US owns such equipment, and the accounts show no income from it. Only the $6.9M of options pays for work, and work has costs. I count {{R('army','Base','FY27')+R('army','Base','FY28')+R('army','Base','FY29')+R('army','Base','FY30')+R('army','Base','FY31'):m}} as income in base over five years.

## Titan: large on paper, and buyers pay a small part

Titan is a mineral sand project in Tennessee. It holds titanium minerals, zircon and rare earths. The June 2026 study gives a value of $813M after tax. I rebuilt it from its tonnes, costs and prices and got $828M, so I read it correctly.

- **Prices.** The study uses $779 a kg for yttrium. The average of 2021 to 2025 was $8.20. China limits exports, so prices outside China are extreme now. With yttrium at its past average and all else as in the study, the mine is worth $436M. At past prices for everything it is worth $21M on budget, and minus $101M with the average overrun. The study says the mine still pays at the lower prices of its ore reserve test.
- **What buyers pay.** I took eight mineral projects, losers and unsold ones included.

| Project | What happened | Paid, share of study value |
|---|---|---|
| Donald, Australia | Partner pays for 49%, 2024 | 22% |
| Toliara, Madagascar | Bought, 2024 | 13% (9% to 18%) |
| Thunderbird, Australia | Partner pays for 50%, 2021 | 13% |
| Goschen and Kasiya | No buyer; what the market pays now | 7% and 6% |
| Coburn, Australia | Built, failed, sold by receivers | 2% |
| Fingerboards and Elk Creek | Refused or unsold; no value found | 0% and 0% |
| **Average** | | **8%** |

- **In my value** a buyer pays {{K('ti_pct','Bear'):p}}, {{K('ti_pct','Base'):p}} and {{K('ti_pct','Bull'):p}} of the $436M. That is {{R('v_ti','Bear','FY27'):m}}, {{R('v_ti','Base','FY27'):m}} and {{R('v_ti','Bull','FY27'):m}}, or {{R('v_tips','Base','FY27'):px2}} per ADS in base. Base is a little above the average because the site is in the US. The two processing plants have no permit, and there is no buyer, lender or partner.

**The other side:** if China keeps its limits for ten years, yttrium stays dear and my figure is too low. At my shares of the full $813M my value would be $2.40, still Avoid.

## Money, plans and the record

**Cash.** The balance was {{HA('Cash, restricted cash and marketable securities','2026-06-30'):m}} in June. A share sale in July brought $46.1M at $21.98 per ADS, 78% above today's price. The goals for 2030 need about $950M by my count: $540M of plant, $180M of losses and $228M for the first stage of Titan. The company has permission for $150M of tax-free bonds and has sold none. An $11M loan approved in April 2025 is still unused.

| New shares, by case | Bear | Base | Bull |
|---|---|---|---|
| Money raised by June 2031 | {{R('raise_s','Bear','FY27')+R('raise_x','Bear','FY28')+R('raise_x','Bear','FY29'):m}} by 2029, then stops | {{R('raise_s','Base','FY27')+R('raise_x','Base','FY27')+R('raise_x','Base','FY28')+R('raise_x','Base','FY29')+R('raise_x','Base','FY30')+R('raise_x','Base','FY31'):m}} | {{R('raise_s','Bull','FY27')+R('raise_x','Bull','FY27')+R('raise_x','Bull','FY28')+R('raise_x','Bull','FY29')+R('raise_x','Bull','FY30')+R('raise_x','Bull','FY31'):m}} |
| Price of new shares in FY28, after fees | {{R('px','Bear','FY28'):px2}} | {{R('px','Base','FY28'):px2}} | {{R('px','Bull','FY28'):px2}} |
| ADS in June 2031, millions (now 37) | Stopped | {{R('sh','Base','FY31'):n}} | {{R('sh','Bull','FY31'):n}} |

**The 2027 sale.** The company sold shares eight times in five years, about 9.4% of the shares each time, and once with $35M in hand. So every case has a sale of 3.4M ADS in the first half of 2027. It brings {{R('px','Base','FY27'):px2}} each after an 8% price cut and 8% of fees. I give it 70% odds, so {{R('raise_s','Base','FY27'):m}} counts. Later sales follow each case, because by then the market will know more.

**The record.** Of ten dated goals, five were missed or cut. A sixth, positive EBITDA by the end of 2026, will be. One cash goal was just missed, two goals were met and one is open. The first 125 tonne plant came two years late. The goal of 1,125 tonnes and $100M of profit by the end of 2025 was missed. So was 2,000 tonnes in 2026. The two it met were a study and a furnace test. It has met no goal that needs customers.

**If orders do not come.** The board can shrink to the Army work or stop. Shrinking does not pay: the smallest plant I can defend still loses money at $4M to $9M of sales. When do boards stop? Of eleven failed companies in my list only two, Liquidmetal and Markforged, acted while they still had money. The rest went on until it was gone, or still do. So I give one chance in four to a stop at the end of 2027, and three in four to June 2029. Five similar processes were sold for $0 to $35M, with a middle of $19M. With {{K('proc_px','Bear'):m}} for the process and {{R('v_ti','Bear','FY27'):m}} for Titan, an early stop is worth {{R('v_early','Bear','FY27'):px2}} today and a late one {{R('v_late','Bear','FY27'):px2}}. Together that is {{V('val','Bear'):px2}}.

**In the base case the board could do better by stopping.** On cash flows alone, carrying on is worth {{R('v_run','Base','FY27'):px2}} per ADS and stopping {{R('v_sale','Base','FY27'):px2}}. My base value of {{V('val','Base'):px2}} is higher only because half of it is the price buyers would pay in 2031. The company reaches {{R('rev','Base','FY36'):m}} of sales and a small profit, but the people who pay for the wait own most of it.

## How I set the odds

I wrote the rule before I counted. A company counts if it had a new way to make a metal, powder or metal part, its own line, sales below $10M and outside money, by 2021. A win is $50M of sales within ten years, with owners in profit.

| Group | Companies | Failed | Lasted, small | Won |
|---|---|---|---|---|
| Makers of metal, powder and parts | 22 | 55% | 41% | 5% |
| With makers of metal printers | 29 | 52% | 31% | 17% |
| Titanium only | 16 | 50% | 50% | 0% |
| A win at $25M of sales instead | 29 | 52% | 21% | 28% |
| A win at $100M of sales instead | 29 | 52% | 41% | 7% |
| **My odds** | | **{{V('prob','Bear'):p}}** | **{{V('prob','Base'):p}}** | **{{V('prob','Bull'):p}}** |

Halfway between the first two rows is 53%, 36% and 11%. Two of the failures, Boston Metal and Coogee, still exist without bulk sales, so I move three points from bear to base. My bull case asks for three times the sales that count as a win, so {{V('prob','Bull'):p}} is not harsh. The $60M of US building money makes IperionX safer than most of these companies. It is already in my cash figures.

**Exit prices.** I value base at {{K('exit_s5','Base'):x}} FY31 sales and bull at {{K('exit_s5','Bull'):x}}. 6K Additive, which loses money as my base does then, trades at 4.5. Tekna trades at 6.1 and large makers at 2.3 to 10.6. I leave out Amaero at 17.9 and Titomic at 28.1: their sales are small and their prices rest on hope, which I count in the bull case. Buyers paid 2.8 for Timet, 1.9 for RTI and 5.4 for AP&C. Metalysis and MesoCoat left owners with nothing.

## Claims about the company

A short seller, who gains when the price falls, published a report in November 2025. It said the shares could lose 70% to 95%. It claimed too few customers, goals cut, no Ford production and furnace costs above import records. I read a summary, not the report. The company answered that nobody had contacted it or visited the plant, and that US awards support its value. It did not answer each point. Since then the date for 1,400 tonnes has moved from mid 2027 to some time in 2027, and no Ford sales have been reported. I checked neither side's other claims.

The half-year accounts show a legal claim settled for $5.8M, mostly paid with 1,273,179 ordinary shares. The accounts name neither the claimant nor the reason. The annual report calls it a non-cash cost. In March the company corrected a lease figure from $21.4M to $3.8M. These are filed facts, and I draw no conclusion from them.

## What to watch

| When | What | Good sign | Bad sign |
|---|---|---|---|
| January 2027 | December quarter report | Customers pay more than $1M in a quarter | More powder in stock |
| 27 January 2027 | Vote on the move to the US | Approved; opens the way to US funds and indexes | A delay |
| First half 2027 | Navy pump tests, 700 track pins | A repeat order above $5M | Another small test |
| By the end of 2027 | First bulk Army order. My odds: 8%, a judgment | $20M a year or more. My range becomes $5.48 to $8.12 | None. It becomes $1.86 to $2.48 |
| First half 2027 | Next share sale | Above $12 | Below $6, or none |
| During 2027 | Titan partner or loan | A partner who pays more than $100M for half | None |

**What would change my mind.** Two quarters in a row with more than $3M from customers, or a signed order above $20M a year. I would then raise the bull odds and rerun. For anyone who holds the shares: if customers have paid less than $2M in total between July 2026 and December 2027, the bear case is here. My base case has {{R('rev','Base','FY27')+R('rev','Base','FY28')*0.35:m}} in that time, my bear about $1.1M.

## What I could not verify

- The actual cost per kg. Nobody publishes it.
- The price paid for Coburn and the first Toliara study value come from press reports.
- The prices behind the brokers' sales forecasts.
- How much powder customers have taken. From the money paid, less than one tonne.
- The sale price of Metalysis comes from the press. I could not check those of ExOne and Concept Laser.
- Whether tax losses survive the move to the US. I assume so.

**Main judgment calls.** The tonnes sold in each case, the {{V('prob','Bull'):p}} for the bull case, the 70% for a share sale in 2027, and the share of study value for Titan. Twice the tonnes from the same plants lifts my value to $5.98.
