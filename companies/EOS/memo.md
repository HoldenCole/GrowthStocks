# Electro Optic Systems (ASX: EOS): real orders, thin proof of profit, and one contract that can sink it

> **Verdict: WATCH at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that lasers become standard kit. Confidence: medium that the stock is too dear, low on the exact value, because half the order book is one contract with no disclosed margin. The word is the same with my own named peers instead of the project's formula. Two dates could change this: the 2026 result in late February and the Kuwait export licences, due about 9 April 2027. Prices as of {{date:d}}. All figures are Australian dollars; {{price:px2}} is about US${{price*.6519:n2}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('val','Bear')/price-1:pp}} | {{V('val','Base')/price-1:pp}} | {{V('val','Bull')/price-1:pp}} | {{V('val','W')/price-1:pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

This is EOS the Australian weapons maker, not Eos Energy. It is worth about {{mktcap:m}} (US${{mktcap*.6519/1000:n2}}B) once every share is counted. Many data sites show less because they miss 23 million shares issued this week for the MARSS deal. I also count 14 million that may follow.

**What changed on 26 December 2026.** The year-five sale multiple, the bear multiple and the share count. The project now uses one formula, fitted on 1,864 past prices, that reads growth and margins, and a ratio for the industry. Base goes from 2.1 to {{ZV('sBase',1):x}} sales, bull from 3.1 to {{ZV('sBull',1):x}} and bear from 0.7 to {{ZV('sBear',1):x}}. I also count more shares in 2031, because past companies issued more than I assumed. Weighted value went from A$4.24 to {{V('val','W'):px}}, and the start-buying range from A$4.60 to A$6.30 up to {{ZN('start')}}. The word stays Watch.

**How exact is this?** Not very. The weighted value could fairly be $3.90 to $5.50. On the stricter test below, the stock is a Watch too, but only just. The weighted return above is the return on the weighted price. The plain average of the three yearly returns is about {{.3*V('irr5','Bear')+.48*V('irr5','Base')+.22*V('irr5','Bull'):p}}.

{{BUYZONE}}

## The case in five points

1. **The orders are real and large.** The unconditional order book went from $136M in December 2024 to $1.42B on 1 December 2026. I expect 2026 revenue of {{R('rev','Base','FY26'):m}}, near the top of the company's $360-400M range.
2. **Half the book is one contract.** Kuwait is worth £370M, about {{K('kw_val'):m}} at today's rate. It came into force only after a £74M customer advance was dropped. Export licences are due about 9 April 2027. Kuwait can end the contract, take the work back at EOS's expense, and claim damages that are partly uncapped.
3. **Kuwait is mostly a risk, not a prize.** At the margin I assume, taking it and its delivery team out of the base case costs only about $0.15 a share. If it fails, the shares could be worth less than a dollar.
4. **Overhead has stepped up, and the new sales carry thin margins.** Cash paid for staff, administration, research and marketing went from $33.6M in the March quarter to $45.1M in June and $57.7M in September. MARSS joined in late May. In 2027 the larger drag is mix: margin after materials falls from {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} to {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} as bought-in equipment grows. I expect a small loss. Analysts expect a profit of about $0.17 a share.
5. **The price already pays for a good part of a good outcome.** It sits {{(price-V('val','Base'))/(V('val','Bull')-V('val','Base')):p}} of the way from my base value to my bull value. At a 12.5% operating margin, sales must grow about {{(REV(2)['rev']/R('rev','Base','FY26'))**.1-1:p}} a year for ten years from my 2026 figure ({{REV(2)['g']:p}} from the last twelve months, which held no MARSS sales).

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** Four or five brokers cover the stock and all rate it a buy, with an average target of $15.15. They see record orders and a world short of counter-drone weapons. Two of the three named brokers helped sell shares in the May raising.

**My view on sales.** I am not far away. I have {{R('rev','Base','FY27'):m}} for 2027, near the middle of the company's $500-700M range. Consensus is $651M. The gap is Kuwait: I have {{R('kw_pct','Base','FY27'):p}} of it earned in 2027.

**My view on profit.** Here I am far away. Consensus of $0.17 a share implies about $42M of net profit in 2027. My net result is {{R('ni','Base','FY27'):m}}. My EBITDA on the company's own definition is {{R('ebitda','Base','FY27')+R('c_one','Base','FY27')+6.5:m}}; I estimate consensus profit needs $90-100M. Two things explain it:

- **Overhead.** I use {{R('opex','Base','FY27'):m}} for 2027. That is the September quarter rate after taking out about $5M a quarter as one-off, plus pay rises, half a year of ATS and a Kuwait delivery team.
- **Mix.** EOS earns more than half of each sales dollar after materials on its own weapon stations. Kuwait and much of MARSS is bought-in radars, cameras, jammers and interceptors. I assume it keeps {{1-R('kw_c','Base','FY27'):p}} there.

**Why the market may be right.**

- **The strongest case against me is the multiple.** Listed peers trade at a median of {{C('EV / EBITDA','peer'):n}} times EBITDA. If that still holds in 2031 and my base case merely happens, the shares would be about {{(C('EV / EBITDA','peer')*R('ebitda','Base','FY31')+R('cash','Base','FY31')+K('other_claims'))/R('sh','Base','FY31'):px}} then. That is a return of about 10% a year, so today's price would be fair. I use about 18 times on the same basis. Big defence firms fetch 12 to 19 times today.
- **My overhead may be too high.** If it is 10% lower from 2027 in every case, the base value rises to about $4.75 and the weighted value to about $5.00. The February result will show it. I expect about {{R('ebitda','Base','H2 FY26')+3.25+R('c_one','Base','H2 FY26'):m}} of underlying EBITDA for the second half. Above $20M, I am wrong on overhead. The top of the start-buying range would then be about $7.10, still under today's price.
- **Orders keep coming.** December alone brought $57M of upgrade kits and $73M of extra Dutch laser work. The company met its revenue guidance in 2023 and 2025, though it set the numbers late in each year.

![Growth needed to justify today's price at different final margins](charts/reverse.png)

## If the future arrives: lasers become standard kit

Suppose every air base, port and brigade needs a laser against drones, as they once needed radar. EOS becomes one of three or four suppliers in the world, with 10% of a US$31B market in 2036, and sells its guns and MARSS software around each laser. That is {{FR('rev'):m}} of revenue at an {{FR('mg'):p}} operating margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet, and I give it about {{FR('me'):p}}.** That lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% the value is {{FR('v10'):px}}. EOS did sell the first 100kW laser for export. But a rival is ahead on orders. AeroVironment won [US$465M from the US Army](https://www.defensenews.com/industry/2026/09/03/us-army-launches-laser-production-with-465m-contract-award/) in September and [US$405M from the Middle East](https://asdnews.com/news/defense/2026/11/11/av-awarded-landmark-405m-international-order-locust-x3-laser-defense-systems) in November, the region EOS was counting on. The market size is unsettled. One firm puts directed-energy weapons against drones at [US$25-30B in 2035](https://www.marketsandmarketsblog.com/?p=74290) and, in another report, laser weapons of all kinds at [US$4.5B](https://www.marketsandmarkets.com/Market-Reports/high-energy-laser-weapons-market-148933520.html).

**What would raise my odds to 10% or more by 2029:** a paid laser order from a second country, a firm Dutch follow-on above €100M, the UAE venture's first funded order, and the Dutch system passing its acceptance firings.

## The business

| Business | Order book, 1 Dec 2026 | Who pays | Quality |
|---|---|---|---|
| Remote weapon stations (gun mounts, including the Slinger counter-drone gun) | $471M, plus $57M since | UAE, Australian Army, US and European vehicle makers | Proven: more than 2,500 in the field. Keeps 53-58% of sales after materials |
| High-energy lasers | $88M, plus $73M since | Dutch defence ministry | First export contract of its kind. One customer so far |
| MARSS command systems | $840M, of which Kuwait about $700M | Gulf governments | Bought in May 2026. Own software plus bought-in equipment |
| Space | $21M | Australian and New Zealand agencies | Small and loss-making |

**Customers are concentrated.** The Middle East was 55% of the order book in June, before Kuwait. The UAE group Generation 5 is a customer ($175M and $57M orders), a shareholder ($30M of the last placement) and the planned laser partner.

**Orders that did not happen.** EOS announced a US$80M Korean laser contract in December 2025. The buyer never met the conditions and has stopped talking. The contract is under review. The regulator, ASIC, has been investigating how it was announced since June. Two Ukrainian contracts worth about $180M are also "unlikely to proceed". I count none of this.

**Advantages.** The weapon stations are accurate and light, and they are in service. The Dutch customer has just enlarged its laser order by about 60%. MARSS software already guards sites in the Gulf.

**Competition.** Kongsberg sells far more weapon stations and has scale that EOS lacks. AeroVironment leads in laser orders, though with a 30kW system for smaller drones. Rheinmetall, Leonardo, Thales, Saab and many start-ups sell counter-drone systems. One paid report puts that market at US$9B in 2026 and US$30B in 2031. My base case gives EOS {{R('cd_sh','Base','FY31'):p1}} of it in 2031, down from {{R('cd_sh','Base','FY28'):p1}} at the Kuwait peak.

**Management.** Dr Andreas Schwer has run EOS since August 2022, and Clive Cuthell has run finance since September 2022. Schwer sold 1.5 million shares at $9.28 in March 2026, giving family reasons, and kept 1.4 million. I found no director purchase after June. In 2025 the company agreed to a $4M penalty for disclosure breaches in 2022, before most of this team's time.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

- **2026 looks safe on revenue.** The order book suggests the company had already earned about the top of its second-half range by 1 December.
- **2029 and 2030 are flat on purpose.** Kuwait deliveries end and other work has to fill a gap of about $250M.
- **One profitable half since 2021.** Underlying EBITDA was $21.6M in the first half of 2026 and negative in every year from 2022 to 2025. In 2021 it was $22.8M on $212M of sales, about 11%.
- **I give credit for scale.** From 2027 to 2031, 35 cents of each new sales dollar reaches EBITDA in my base case. That matches the last year, once a one-off $12M penalty reversal is taken out.
- **Cash is tight around Kuwait.** Free cash was $204M on 23 October. I expect {{R('cash','Base','FY26'):m}} at the end of 2026, which counts the $75M deposit release and the ATS payment, or about {{R('cash','Base','FY26')-75+21.3:m}} without either. On 9 October the company said Kuwait would need significant funding until mid-2027. It has not updated that since the £74M advance was dropped. If Kuwait ties up $100M more at the end of 2027, EOS would have to sell about $36M of shares that year.
- **The $70M loan** from Soul Patts, at 14.75% interest, falls due in February 2028.
- **A large share sale in 2028 is in my base case** ({{R('eq_raise','Base','FY28'):m}}, at about {{R('px','Base','FY28'):px}} a share). EOS needs only about $20M of it. The rest matches the record: past companies had 1.3 times as many shares after five years. I count the money as cash. Sold at what the case is worth, these shares would turn the stricter test from Watch to too dear.
- **The share count is up 27% in a year.** It reaches 34% with the ATS deal and the last MARSS payment.

| Base case, A$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Margin after materials | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

FY26 includes a $34M non-cash loss on the MARSS earn-out. My EBITDA is after rent, one-off costs and currency moves, so it is lower than the company's figure. Capitalised development is charged here as capital spending.

**The covenant.** EOS's bond guarantor, Export Finance Australia, last disclosed two tests in November 2025: tangible net worth above $220M, and at least $35M of free cash in certain group companies. The definition is not public. Equity less goodwill was $235M in December and $244M in June, which fits the company's statement that it complied. On that measure my base case has about {{R('equity','Base','FY26')-R('goodwill','Base','FY26')-220:m}} of headroom at the end of 2026. The bear case would fall below $220M in the first half of 2028 if EOS could not sell shares. Cash runs out first. New terms of 11 December are not published.

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five exit value. The discount rate is {{K('wacc'):p}}, one point above my usual start, because EOS lost money for four years and its own lender charges 14.75%. The Kuwait risk sits in the bear case, not in this rate.

**The two methods do not agree, and you should know why.** In the base case, cash flow gives {{V('dcf','Base'):px}} and the exit value gives {{V('pvexit','Base'):px}}. The exit value assumes buyers in 2031 pay {{ZV('sBase',1):x}} sales, or about 18 times EBITDA after stock pay. In the bear case the cash flow model says the shares are worth nothing. I blend in a small exit value and a break-up value of 0.8 times sales.

**What buyers pay in 2031.** The formula takes growth, gross margin and operating margin. EOS counts only materials in its cost of sales, so I first add the factory's staff and half the depreciation: 56% of all other costs. That share comes from EOS's own accounts and from Hensoldt's staff list. It cuts the base gross margin from 50% to 27%. Elbit, Leonardo DRS, Hensoldt and Saab report 22% to 25%. I also take the development cost that EOS puts on its balance sheet off the operating margin, less what it writes off that year. On materials only the multiple would be 3.7 and the word Start buying, so it matters. With Saab's share, 75%, it would be 2.4 and the top $6.16.

**No cut for making weapons.** I put 17 weapon makers through the formula. They sell at 0.99 times what it says, in the middle. They are cheap because they grow slowly on thin margins, and the formula already sees that. So the industry ratio changes almost nothing. The evidence for it is thin. My own peers give 2.1 and 3.1 times sales. With those the top is $6.14, also a Watch.

**Why these odds.** I put Kuwait failing at about 20%, and a cash squeeze or order drought without it at 10%. The licences cover other firms' parts, and since 1 December a miss would breach a live contract. MARSS has never delivered a job this size. In its favour, the UK government announced the contract itself. The bull case has management delivering Kuwait on time and winning at least two more large contracts.

| | What happens | Orders outside Kuwait 2027 | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Kuwait licences come late or not at all. In 2028 the customer takes the work back, calls the $73M bond and claims damages. EOS cuts almost a third of its overhead and sells {{R('raise_x','Bear','FY28')+R('raise_x','Bear','FY27'):m}} of shares at low prices | {{R('rw_book','Bear','FY27')+R('hl_book','Bear','FY27')+R('ma_book','Bear','FY27'):m}} | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Kuwait runs about a year behind the company's timetable at a thin margin. Weapon stations grow steadily. Lasers settle at about two systems a year | {{R('rw_book','Base','FY27')+R('hl_book','Base','FY27')+R('ma_book','Base','FY27'):m}} | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Kuwait on time, neighbours buy the same system, a share of the $700M German vehicle programme, lasers in serial production | {{R('rw_book','Bull','FY27')+R('hl_book','Bull','FY27')+R('ma_book','Bull','FY27'):m}} | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why wait, and not buy now?** The weighted value is {{1-V('val','W')/price:p}} below the price. The five-year return is about {{V('irr5','W'):p}} a year. That is thin pay for a bear case with a {{V('prob','Bear'):p}} chance that loses about {{1-V('val','Bear')/price:p}}. {{HALF}} But the gap is within reach: a fall of about {{-ZV('gap',0):p}} takes the stock to the top of my start-buying range.

**If the licences arrive,** I would move the odds to about 12% bear, 58% base and 30% bull. Fair value becomes about {{FR('me')*FR('pv')+(1-FR('me'))*(.12*V('val','Bear')+.58*V('val','Base')+.30*V('val','Bull')):px}}, counting my odds of the big idea, so the whole start-buying range moves up by about {{(FR('me')*FR('pv')+(1-FR('me'))*(.12*V('val','Bear')+.58*V('val','Base')+.30*V('val','Bull')))/ZV('start')-1:p}}. The top would be about $7.91, so today's price would be inside the range. The licences are the event to watch.

**What moves the answer,** one change at a time:

| Change | Base value | Weighted value | Top of range |
|---|---|---|---|
| No change | {{V('val','Base'):px}} | {{V('val','W'):px}} | {{ZV('start',2):px}} |
| Weapon and laser orders 20% higher every year, all cases | $5.10 | $5.45 | $7.70 |
| Gross margin counted on materials only | $5.10 | $5.50 | $7.90 |
| Overhead 10% lower from 2027, all cases | $4.75 | $5.00 | $7.10 |
| Discount rate 10% | $4.55 | $4.85 | $6.95 |
| Bull case margins 3 points higher | {{V('val','Base'):px}} | $4.80 | $6.85 |
| No Kuwait and no Kuwait team, base case only | $4.00 | $4.40 | $6.45 |
| New shares bring in no cash | $3.85 | $4.25 | $6.30 |
| My own peer multiples in 2031 | $3.80 | $4.20 | $6.15 |
| Buyers in 2031 pay a quarter less | $3.65 | $3.90 | $5.65 |
| Lower overhead, 10% rate, and odds of 20 / 50 / 30 together | $5.15 | $6.50 | $8.85 |

I hold the bull case to an 18% EBITDA margin before stock pay. That is about 17% after it, just under L3Harris and above Leonardo DRS and Elbit.

![Free cash flow and net cash by scenario](charts/cash.png)

**Sum of the parts.** Mid-range sales multiples on each business, plus net cash, give about {{(2.2*R('rev_def','Base','FY27')+1.5*R('rev_marss','Base','FY27')+.5*(K('kw_val')*.24-10)+.8*83.25+1.5*R('rev_space','Base','FY27')+V('eq0','Base')-V('ev','Base'))/shares:px}} a share. The high end is about $6.70, still below the price. The middle figure is just below my start-buying range. I do not lean on it: EOS last earned a normal margin in 2021.

**Peers.** The median EV to sales multiple of listed defence peers is {{C('EV / sales','peer'):x}}. EOS trades at {{C('EV / sales'):x}} trailing sales and {{ev/R('rev','Base','FY27'):x}} my 2027 sales.

## Catalysts and entry

- **About 7 January 2027:** lenders are due to say whether they consent to the ATS purchase.
- **Late January 2027:** December quarter report. Leaving out the $75M deposit release, free cash above $190M is good and below $150M is bad.
- **Late February 2027:** full-year result. Second-half underlying EBITDA above $20M says my overhead is too high. Below $5M supports me.
- **About 9 April 2027:** Kuwait export licences due. With February, this is the date that matters most.
- **February 2028:** the Soul Patts loan falls due.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its October high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It moves about 7-8% on an average day. Nearly 14% of the shares are sold short, so good news can cause a violent rally. Size small.

## Main risks to owning it

- **Kuwait.** Late licences, a called bond, uncapped damages, a five-year warranty.
- **Dilution.** EOS sold $230M of shares in 2026 and issued 23 million more for MARSS. In the bear case the share count rises by another half by 2028.
- **The regulator.** ASIC could bring a second disclosure case. I include small costs only in the bear case.
- **Gulf dependence.** One region, a few buyers, and export approvals that governments can stop.
- **Selling pressure.** I found no lock-up on the MARSS sellers' 23 million shares.

**It is three years on and the stock is down 70%. What happened?** Export licences for two of the bought-in parts arrived in late 2027. Kuwait had lost patience, took back the work and called the bond. Even after a first share sale, cash was down to about {{R('cash','Bear','FY27'):m}} just before the Soul Patts loan came due. EOS sold more shares at around {{R('px','Bear','FY28'):px}} to repay it. Other Gulf buyers waited. Revenue in 2029 was {{R('rev','Bear','FY29'):m}}, not a billion.

**What would change my mind (up).** Licences granted, the first Kuwait milestone paid, and a second-half underlying EBITDA above $20M. Or a price in my start-buying range.

**What I would sell on, if I owned it.** No licences by the end of April 2027. Free cash below $100M before the Soul Patts loan is refinanced. A share sale well below the market price before Kuwait pays. A second regulator case.

## What I could not verify

- **Kuwait's margin, milestones and damage limits** are not disclosed. My {{1-R('kw_c','Base','FY27'):p}} margin is a guess. MARSS's sellers earn up to about $145M in shares on this order, close to the $164M I have it earning in total. So either the margin is better than I think, or most of its value went to them.
- **Margins by product.** EOS reports costs by type, not by business. MARSS and ATS margins are my estimates.
- **Whether the last $30M of the loan was drawn** before it lapsed on 28 November. I assume not.
- **When the $75M of locked deposits comes back.** I assume it does, in all three cases.
- **The size of the earn-out charge.** The MARSS shares issued this week were worth about $175M, more than the whole $160M liability in June, and I estimate about $25M is still owed. I expect a further paper loss of about $40M in the second half. It does not change equity.
- **ATS's profit and balance sheet.** Only its revenue and order intake are public. I count the deal as done.
- **AeroVironment's Middle East laser order.** I read it only in search summaries. The pages would not open.
- **Consensus is thin.** Four or five brokers, seen through a data site, with no profit detail for 2027 beyond earnings per share.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. Tests of single changes were run on 26 December 2026 and are rounded. This is research, not personal financial advice.)_
