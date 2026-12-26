# Planet Labs (PL): real demand, a hardware-heavy future, and a price ahead of both

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds of the big future described below. With my own peers instead of the shared formula the word is Avoid too. Confidence: medium that the stock is overpriced, low on the exact value. The company does not disclose what sovereign contracts earn, and all of the base case's cash flow value comes after year 10. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $3 to $6. In the base case my cash flow model gives {{V('dcf','Base'):px}} and the year-five exit method gives {{V('pvexit','Base'):px}}. Adding up the pieces at today's peer multiples gives {{(1.5*(HQ('Revenue: Data licences and analytics','2026-01-31')+HQ('Revenue: Data licences and analytics','2026-04-30')+HQ('Revenue: Data licences and analytics','2026-07-31')+HQ('Revenue: Data licences and analytics','2026-10-31'))+538)/367.1:px}} at the low end, {{(3.6*(HQ('Revenue: Data licences and analytics','2026-01-31')+HQ('Revenue: Data licences and analytics','2026-04-30')+HQ('Revenue: Data licences and analytics','2026-07-31')+HQ('Revenue: Data licences and analytics','2026-10-31'))+1069)/367.6:px}} in the middle and {{(5.6*(HQ('Revenue: Data licences and analytics','2026-01-31')+HQ('Revenue: Data licences and analytics','2026-04-30')+HQ('Revenue: Data licences and analytics','2026-07-31')+HQ('Revenue: Data licences and analytics','2026-10-31'))+1790)/379.2:px}} at the high end. None of these reaches {{price:px}}. The yearly return on the weighted price above is {{V('irr5','W'):p}}.

Counting every share, Planet is worth {{mktcap:m}} in the market. Take off net cash and buyers pay {{ev:m}}, or {{ev/ttm:x}} the last twelve months of revenue.

Planet's fiscal year ends on 31 January. FY27 means the year to January 2027.

{{BUYZONE}}

## The case in five points

1. **Demand is real.** Revenue grew 44% in the first nine months of FY27. The company beat the top of its revenue and profit guidance in each of the last seven quarters.
2. **The growth comes from governments buying their own eyes in the sky.** I estimate that sovereign contracts and satellite handovers supplied about three quarters of the revenue added in the third quarter. Plain data licences grew about 9%. The company does not publish this split, and the data figure could be anywhere from 4% to 13%.
3. **That growth is lumpy and heavy.** Contracted revenue (RPO) fell from $852M in January to $715M in October. Then one European defence contract worth EUR 450.8M arrived in November. Planet has to build satellites to serve it.
4. **The price needs a decade that few companies have had.** At a 20% final margin, revenue must grow about {{REV(2)['g']:p}} a year for ten years. Planet has lost money at the operating line in every year I have accounts for (FY20 to FY26).
5. **The balance sheet buys time, not value.** Cash is {{HQ('Cash, restricted cash and marketable securities','2026-10-31'):m}}, against $460M of convertible notes. About $269M of that cash was paid in advance by customers.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is $25.46, with a range of $13 to $50. Holders see a scarce Western supplier of daily images, a $4B pipeline, retention of 115% and a stock already {{abs(T['dd_high']):p}} below its May high.

**My view on revenue.** For the current year I match consensus. For FY28 I have {{R('rev','Base','FY28'):m}} against $571M. After that I fall behind: {{R('rev','Base','FY29'):m}} against $733M in FY29 and {{R('rev','Base','FY30'):m}} against $843M in FY30. Data adds about $32M a year and the November contract about $26M in FY29. The rest of what analysts expect must come from programmes nobody has signed yet.

**My view on profit.** I have EBITDA before stock compensation of {{R('ebitda_adj','Base','FY28'):m}} in FY28 and {{R('ebitda_adj','Base','FY30'):m}} in FY30. The data provider's averages are $72M and $179M, so we agree. Where I differ is what that profit is worth. After stock pay and depreciation I still show an operating loss of {{abs(R('ebit','Base','FY30')):m}} in FY30.

**Why the market may be right.**

- Europe is rearming, and few suppliers can offer satellites already in orbit. Planet has signed five programmes in 23 months, worth about $1.1B together.
- Next year is well covered. Twelve-month backlog plus the November contract supports my FY28 revenue with less new business than two of the last three years needed.
- Awards come in single jumps, and Planet is early in computing in orbit.

## If the future arrives: the operating system for watching the Earth

Suppose artificial intelligence turns a daily picture of the planet into answers anyone can ask for. Spending on Earth data in 2036 is double what today's forecasts imply, about $18.5B, and Planet has 20% of it. It also wins 15% of the $15B a year that Novaspace expects to be spent building Earth observation satellites. That is {{FR('rev'):m}} of revenue. I assume a {{FR('mg'):p}} margin, {{FR('mu'):n}} times operating profit and {{FR('sh'):n}}M shares.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet.** Today's price needs roughly a {{FR('odds'):p}} chance of this future. I would give it about {{FR('me'):p}}. A Credit Suisse study of large listed companies from 1950 to 2015 is my starting point. Among companies of Planet's size (under $325M of sales in 2015 dollars), 12% grew faster than 25% a year after inflation for ten years, and 8% grew faster than 30%. This case needs about 28%, and a margin Planet has never come near. My odds lift the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it is {{FR('v10'):px}}, and at 20% it is {{FR('v20'):px}}. Bought near {{ZV('start'):r}}, the same dream would pay {{(FR('px')/ZV('start')):n}} times your money.

**The science is real and early.** In September Planet launched the first test satellite for Google's Project Suncatcher, which aims to put computing in orbit. It ran a first basic test of Google's AI chips in space. A Pelican ran an outside company's AI model in orbit. The company discloses no revenue from any of this. I leave it out of the table because I found no published market size.

**What would raise my odds by 2029.** Google orders a paid fleet. Plain data growth passes 20% with AI products named as the reason. Planet signs more than $1B of programmes in one year and discloses a margin on them.

![Growth needed to justify today's price at different final margins](charts/reverse.png)

## The business

Planet says it runs the largest Earth observation fleet, with more than 700 satellites launched to date. It images the world every day. Newer Pelican satellites take sharper pictures of chosen places, at up to 30 centimetre detail.

| What it sells | Last 12 months (my estimate) | How it earns | Quality |
|---|---|---|---|
| Data licences and analytics | {{(HQ('Revenue: Data licences and analytics','2026-01-31')+HQ('Revenue: Data licences and analytics','2026-04-30')+HQ('Revenue: Data licences and analytics','2026-07-31')+HQ('Revenue: Data licences and analytics','2026-10-31')):m}} | Subscriptions, mostly annual or longer | High margin, growing about 9% |
| Sovereign capacity | {{(HQ('Revenue: Sovereign capacity programmes','2026-01-31')+HQ('Revenue: Sovereign capacity programmes','2026-04-30')+HQ('Revenue: Sovereign capacity programmes','2026-07-31')+HQ('Revenue: Sovereign capacity programmes','2026-10-31')):m}} | A government reserves satellites for five to seven years | Upfront cash. Management says these customers do not take ownership. For Japan it is not disclosed |
| Satellites sold | {{(HQ('Revenue: Satellite handovers','2026-01-31')+HQ('Revenue: Satellite handovers','2026-04-30')+HQ('Revenue: Satellite handovers','2026-07-31')+HQ('Revenue: Satellite handovers','2026-10-31')):m}} | Booked on the day a customer accepts a satellite | Lumpy, lowest margin. $14.1M landed in one quarter (Q2) |

The first two rows are my estimate. I treat revenue in Asia and Europe above its level before the big contracts as sovereign. The last row is what the company reports as earned at a point in time.

**Governments are the customer.** Defence, intelligence and civil agencies were 83% of third-quarter revenue. **Ukraine alone was $35.9M in FY26, or 12% of revenue.** That figure is in a footnote to the annual report.

**North America has slowed.** Revenue there grew 8% in the third quarter from a year earlier. Europe grew 47% and Asia 68%.

**US government orders look worse than they are.** The [public record](https://www.usaspending.gov/search) shows $60.0M committed in the government year 2025 and $21.8M in 2026. Most of that is timing: NASA placed two yearly orders inside 2025 and the next one in November 2026. Sales show no such fall. All US customers together brought $123.9M in FY26, up 13%. But NASA's main order is still a quarter smaller than two years ago, $14.5M against $20.0M.

**Advantages.** Planet has a daily image history that a new entrant cannot recreate. It can build up to 60 satellites a year in Berlin, close to its new customers. An existing fleet lets it start service before new satellites fly.

**Competition.** BlackSky is smaller. Its adjusted EBITDA margin was 30% last quarter, but its EBITDA was near zero over twelve months. It trades at half of Planet's sales multiple. ICEYE and Airbus are European, which matters when a European ministry picks a supplier. Vantor (formerly Maxar) leads in sharp images for US agencies.

**Management.** The two co-founders and a stable finance chief run the company. Class B shares carry 20 votes, so their holders control about 58% of votes. Insiders sold about $44M of stock in twelve months. I found no open-market purchases.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

- **Third-quarter revenue fell 8% from the second quarter.** The second quarter held $14.1M of one-off satellite handovers. Without handovers, revenue rose 4%.
- **Customers financed FY26.** Free cash flow was {{HA('Free cash flow (CFO less capex)','2026-01-31'):m}} that year because customers paid early. In nine months of FY27 it was about -$51M. Management hopes for a nine-figure year on its own measure, which needs about $135M in one quarter. I assume about two thirds of that arrives.
- **Growth needs satellites.** I have capital spending of {{R('capex','Base','FY28'):m}} in FY28 and about {{R('capex','Base','FY37')/R('rev','Base','FY37'):p}} of revenue ten years out.
- **Stock pay is a real cost.** It was 15% of third-quarter revenue. Adjusted EBITDA leaves it out.

| Base case, US$ | FY26 actual | FY27 | FY28 | FY29 | FY32 | FY37 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2026-01-31'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY32'):m}} | {{R('rev','Base','FY37'):m}} |
| Gross margin | {{HA('Gross profit','2026-01-31')/HA('Total revenue','2026-01-31'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('gp','Base','FY32')/R('rev','Base','FY32'):p}} | {{R('gp','Base','FY37')/R('rev','Base','FY37'):p}} |
| Operating margin | {{HA('Operating income','2026-01-31')/HA('Total revenue','2026-01-31'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('ebit','Base','FY32')/R('rev','Base','FY32'):p}} | {{R('ebit','Base','FY37')/R('rev','Base','FY37'):p}} |
| EBITDA before stock comp | {{HA('EBITDA before stock comp','2026-01-31'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY29'):m}} | {{R('ebitda_adj','Base','FY32'):m}} | {{R('ebitda_adj','Base','FY37'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2026-01-31'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY29'):m}} | {{R('fcf','Base','FY32'):m}} | {{R('fcf','Base','FY37'):m}} |

EBITDA here is after litigation costs. The company's own figure adds them back, which makes FY27 about {{10.3+3:m}} higher.

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five sale value. The sale multiple is what past companies with the same growth and margins sold for: {{K('exit_s5'):x}} sales in the base case and {{K('exit_s5','Bull'):x}} in the bull. That formula explains about a third of the spread, so it can be far off. Ten space and defense peers sell at 1.01 times what it gives them, so I adjust for the industry by almost nothing. The sale method gives about twice the cash flow method. In FY32 capital spending uses {{R('capex','Base','FY32')/R('ebitda_adj','Base','FY32'):p}} of EBITDA and stock pay another {{R('sbc','Base','FY32')/R('ebitda_adj','Base','FY32'):p}}, so nothing is left for owners that year. Read the two as a range: what the business earns, and what a buyer might pay.

The base operating margin reaches {{R('ebit','Base','FY37')/R('rev','Base','FY37'):p}} in FY37. I then let it climb in even steps to 16% by year 20. The first ten years of cash flow are worth {{(1-V('tvs','Base'))*V('ev','Base'):m}}, so all of the value depends on what comes after.

In the bear case the cash flow model says the shares are worth nothing, so I use the exit value and a takeover value. The bear sale multiple is {{K('exit_s5','Bear'):x}} sales. Planet itself traded at about 1.5 from April to October 2024. The discount rate is {{K('wacc'):p}}, six points over the 10-year Treasury.

| | What happens | Sovereign value signed a year | Revenue FY32 | EBITDA FY32 | $460M notes in October 2030 |
|---|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Ukraine funding ends in 2027. US agencies trim. Europe buys from ICEYE and Airbus. A quarter of the November contract is never delivered. Management cuts operating costs by a third by FY31 | {{R('aw','Bear','FY32'):m}} | {{R('rev','Bear','FY32'):m}} | {{R('ebitda_adj','Bear','FY32'):m}} | Repaid in cash |
| Base ({{V('prob','Base'):p}}) | Data grows about 11%, then slows. The November contract ramps as management says. About three new programmes a year, and 60% are renewed after six years | {{R('aw','Base','FY32'):m}} | {{R('rev','Base','FY32'):m}} | {{R('ebitda_adj','Base','FY32'):m}} | Repaid in cash |
| Bull ({{V('prob','Bull'):p}}) | Three to six programmes a year. The Owl daily one-metre fleet lifts data growth to 18%. Growth of about 20% lasts a decade, as management targets | {{R('aw','Bull','FY32'):m}} | {{R('rev','Bull','FY32'):m}} | {{R('ebitda_adj','Bull','FY32'):m}} | Become shares |

**Why these odds.** In the study above, 22% of companies this size grew less than 5% a year after inflation and 18% grew more than 20%. Bear at {{V('prob','Bear'):p}} is above that because Planet loses money and one country at war was 12% of sales. Bull at {{V('prob','Bull'):p}} needs management to deliver its 20% growth target on time for ten years. Base, at about 11% after inflation, is a little above the middle company's 9.8%. With 30% bull and 20% bear the weighted value is still under half the price.

**What it would take to reach today's price.** To earn 7% a year from {{price:px}}, the shares must be worth $17.75 in January 2032. That is a company worth $7.8B before its cash, or 8 times my base sales for that year. The formula gives 3.3 times. At 3.3 times, sales would have to reach $2.4B, which is growth of 40% a year. At the bull's 4.9 times they would have to reach $1.6B, or 30% a year. My base has {{R('rev','Base','FY32'):m}} and my bull {{R('rev','Bull','FY32'):m}}. In my own model the word turns to Start buying only if one of these holds alone: sale multiples three times higher, a bull case that is certain, or a 32% chance of the big future.

**What one change does.** Each line is a full rebuild run on 26 December 2026.

| Change | Base value | Weighted value | Top of start range |
|---|---|---|---|
| As modelled | $3.53 | $4.26 | $6.91 |
| Buyers keep all of today's premium for Planet (multiples 1.75 times higher) | $5.01 | $5.81 | $9.08 |
| Satellites cost 13% of contract value in the base case, not 22% | $4.16 | $4.57 | $7.24 |
| Satellites cost 30% | $2.98 | $3.98 | $6.63 |
| Data grows 5 points slower in the base case | $1.84 | $3.41 | $6.03 |
| Data grows 4 points faster | $5.42 | $5.20 | $7.95 |
| $550M of new awards in FY28, not $442M | $4.07 | $4.53 | $7.22 |
| All US sales 10% lower from FY28, in every case (the most that 10% off US government sales can cost) | $3.16 | $3.90 | $6.53 |

**What US government sales are worth.** Planet does not disclose them. They lie between about $41M a year (the average in the public record) and $124M (every US customer). So each 10% off them takes $0.12 to $0.36 from the weighted value of $4.26. If the whole $38M fall in the record were a real loss of sales, the weighted value would be $3.23 and the top of the range $5.80.

**What changed on 26 December 2026.** My weighted value went from $4.22 to {{V('val','W'):px}} and the top of the range from $6.88 to {{ZV('start',2):px}}. The word stays Avoid. A shared formula now sets every company's sale multiples: bear from 1.5 to {{K('exit_s5','Bear'):x}} sales, base from 2.8 to {{K('exit_s5'):x}}, bull from 5.5 to {{K('exit_s5','Bull'):x}}. The base also sells new shares now, which takes $0.09 off it. The price moved from $12.82 to {{price:px}}.

**What could go wrong with the money.** {{HALF}} My bear ends at {{V('p5','Bear')/price:p}} of today's price. The worst cases among past loss-makers of this size kept about half. Planet starts at {{ev/ttm:x}} sales, and companies that started above 20 times sales kept 8%.

**How the convertible works in the model.** The notes convert at $11.95, just under today's price. In each case the model looks at that case's own share price in October 2030. Above $11.95 the notes become shares, and a capped call Planet bought hands some back up to $18.04. Below it, Planet repays $460M in cash. In the bear case that takes cash down to {{R('cash','Bear','FY31'):m}}.

**Dilution.** The count of {{shares:n}}M shares includes both share classes, options, stock units and the convertible. The 22.9M merger earnout shares were issued in January and February 2026, so they are already in it. Planet may still sell up to $1.38B of new stock. At today's price that would add about {{1377.6/price:n}}M shares, or {{1377.6/price/367.1:p}}. The base sells 43.5M shares in FY29 to FY31 and the bull $250M of stock. The share count then grows about 1.3 times in five years. It grew 1.4 times in the last five.

![Free cash flow and net cash by scenario](charts/cash.png)

**Peers.** The median space and defence peer trades at {{C('EV / sales','peer'):x}} sales. Planet trades at {{C('EV / sales'):x}}. The closest peers are BlackSky at 5.7 and Spire at 3.7. At {{C('EV / sales','peer'):x}} Planet would be worth about {{(C('EV / sales','peer')*ttm+HQ('Cash, restricted cash and marketable securities','2026-10-31')-460)/367.1:px}} a share.

## Catalysts and entry

- **About March 2027:** fourth-quarter results and the first FY28 guidance. The test is backlog above $1B, positive free cash flow for the year, and FY28 revenue near $570M.
- **2027:** more than 60 satellites due to launch. The Owl test satellite is overdue; I found no report of a launch.
- **January 2028:** the Google hosting contract ends. It is a minimum of $33.4M in FY28 and resets either way.

**Chart.** The stock is {{abs(T['price']/T['sma200']-1):p}} below its 200-day average and has bounced from $9.71 in November to about its 50-day average. The chart gives no reason to hurry.

## Main risks to owning it

- **Contract timing.** One signature moved backlog by more than half.
- **Undisclosed margins.** Nobody outside can check what sovereign contracts earn.
- **Budgets and politics.** Ukraine, NASA and the US intelligence agencies all matter.
- **Being wrong on the upside.** Two large awards in one quarter could lift the stock sharply. It moves about {{T['atr_pct']:p}} on an average day.

**It is three years on and the stock is down 70%. What happened?** Ukraine's funder stopped paying in 2027 and US agencies trimmed again, so data revenue slipped to {{R('rev_data','Bear','FY30'):m}}. European ministries split the next awards between ICEYE and Airbus. The November contract started late. Revenue sat near {{R('rev','Bear','FY30'):m}} and the market went back to the sales multiple it paid in 2024. Planet had {{R('cash','Bear','FY30'):m}} of cash, but $460M of notes were due within a year and the share price was far too low for holders to convert.

**What would make me change my mind (up).** Two more programmes above $150M within a year, together with disclosed sovereign margins above 50%, and a price near $7 or lower. Or plain data growth back above 15% without Ukraine.

**What I would sell on, if I owned it.** Backlog under $1B at January 2027. Free cash flow for FY27 below zero. North American revenue falling from a year earlier. New share sales below $15.

## What I could not verify

- **The revenue split is my estimate.** If ordinary data revenue in Asia and Europe grew 0% or 19% instead of my 10%, third-quarter sovereign revenue would be $27M or $19M instead of $23M.
- **Costs and capital spending per contract are not disclosed.** I assume satellites cost 22% of contract value. Weak evidence.
- **Who owns the Japanese satellites.** A trade report calls the fleet the customer's own. Planet's releases do not say. If the customer does, later capital spending is lower.
- **The Swedish contract value** is only described as "low nine figures". I assume $120M.
- **I could not read the management discussion in the latest quarterly report.** Comments from calls come from third-party transcripts.
- **The November customer is unnamed,** and the company's two descriptions of the original deal do not match.
- **Euro contracts are converted at 1.0676.** The euro was near 1.10 when the November contract was signed, so its dollar value has already fallen about 3%.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
