# Electro Optic Systems (ASX: EOS): real orders, thin proof of profit, and one contract that can sink it

> **Verdict: AVOID at {{price:px2}}.** Buy below **{{buy:px2}}**. Confidence: medium that the stock is too dear, low on the exact value, because half the order book is one contract with no disclosed margin. Look again after about 9 April 2027, when the Kuwait export licences are due. Prices as of {{date:d}}. All figures are Australian dollars; {{price:px2}} is about US${{price*.6519:n2}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('val','Bear')/price-1:pp}} | {{V('val','Base')/price-1:pp}} | {{V('val','Bull')/price-1:pp}} | {{V('val','W')/price-1:pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

This is EOS the Australian weapons maker, not Eos Energy. It is worth about {{mktcap:m}} (US${{mktcap*.6519/1000:n2}}B) once every share is counted. Many data sites show less because they miss 23 million shares issued this week for the MARSS deal. I also count 14 million that may follow.

## The case in five points

1. **The orders are real and large.** The unconditional order book went from $136M in December 2024 to $1.42B on 1 December 2026. I expect 2026 revenue of {{R('rev','Base','FY26'):m}}, near the top of the company's $360-400M range.
2. **Half the book is one contract.** Kuwait is worth £370M, about {{K('kw_val'):m}} at today's rate. It came into force only after a £74M customer advance was dropped. Export licences are due about 9 April 2027. Kuwait can end the contract, take the work back at EOS's expense, and claim damages that are partly uncapped.
3. **Kuwait is mostly a risk, not a prize.** At the margin I assume, taking it out of the base case costs only about $0.40 a share. If it fails, the shares could be worth less than a dollar.
4. **Costs are rising almost as fast as sales.** Cash paid for staff, administration, research and marketing ran at $57.7M in the September quarter, against about $39M a quarter in the first half. Part of the jump is MARSS, which joined in late May. I expect little profit in 2027. Analysts expect about $0.17 a share.
5. **The price needs a decade of wins.** At a 12.5% operating margin, sales must grow about {{REV(2)['g']:p}} a year for ten years to justify today's price.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** Four or five brokers cover the stock and all rate it a buy, with an average target of $15.15. They see record orders, a world short of counter-drone weapons, and a share price {{abs(T['dd_high']):p}} below its October high. Two of the three named brokers helped sell shares in the May raising.

**My view on sales.** I am not far away. I have {{R('rev','Base','FY27'):m}} for 2027, near the middle of the company's $500-700M range. Consensus is $651M. The gap is Kuwait: I have {{R('kw_pct','Base','FY27'):p}} of it earned in 2027.

**My view on profit.** Here I am far away. Consensus of $0.17 a share implies about $42M of net profit in 2027. My net result is {{R('ni','Base','FY27'):m}}. My EBITDA on the company's own definition is {{R('ebitda','Base','FY27')+R('c_one','Base','FY27')+6.5:m}}; consensus profit would need roughly $90-100M. Two things explain it:

- **Overhead.** I use {{R('opex','Base','FY27'):m}} for 2027. That is the September quarter rate after taking out about $5M a quarter as one-off, plus pay rises, half a year of ATS and a Kuwait delivery team.
- **Mix.** EOS earns more than half of each sales dollar after materials on its own weapon stations. Kuwait and much of MARSS is bought-in radars, cameras, jammers and interceptors. I assume it keeps {{1-R('kw_c','Base','FY27'):p}} there.

**Why the market may be right.**

- The September quarter may have held more one-off cost than I think. If overhead is 10% lower from 2027, the base case rises by about $0.90.
- The company met its revenue guidance in 2023 and 2025, though it set the numbers late in each year. It raised the 2026 figure in July.
- Orders keep coming. December alone brought $57M of upgrade kits and $73M of extra Dutch laser work.
- Defence electronics firms trade on high multiples today. At the peer median of {{C('EV / EBITDA','peer'):n}} times EBITDA in 2031, the base case would be worth about $5.

**The outcome buyers hope for.** Suppose the bull case happens and the market then pays what it pays for Elbit today, 37 times EBITDA. That would be worth about {{(37.2*R('ebitda_adj','Bull','FY31')+R('cash','Bull','FY31')+K('other_claims','Bull'))/R('sh','Bull','FY31')/(1+K('wacc'))**5.02:px}} a share in today's money. A 5% chance of it lifts the weighted value to about {{.95*V('val','W')+.05*(37.2*R('ebitda_adj','Bull','FY31')+R('cash','Bull','FY31')+K('other_claims','Bull'))/R('sh','Bull','FY31')/(1+K('wacc'))**5.02:px}}. You would need about a one-in-ten chance to make {{price:px2}} fair.

![Growth needed to justify today's price at different final margins](charts/reverse.png)

## The business

| Business | Order book, 1 Dec 2026 | Who pays | Quality |
|---|---|---|---|
| Remote weapon stations (gun mounts, including the Slinger counter-drone gun) | $471M, plus $57M since | UAE, Australian Army, US and European vehicle makers | Proven: more than 2,500 in the field. Keeps 53-58% of sales after materials |
| High-energy lasers | $88M, plus $73M since | Dutch defence ministry | First export contract of its kind. One customer so far |
| MARSS command systems | $840M, of which Kuwait about $700M | Gulf governments | Bought in May 2026. Own software plus bought-in equipment |
| Space | $21M | Australian and New Zealand agencies | Small and loss-making |

**Customers are concentrated.** The Middle East was 55% of the order book in June, before Kuwait. The UAE group Generation 5 is a customer ($175M and $57M orders), a shareholder ($30M of the last placement) and the planned laser partner.

**Orders that did not happen.** EOS announced a US$80M Korean laser contract in December 2025. The buyer never met the conditions and has stopped talking. The contract is under review. The regulator, ASIC, has been investigating how it was announced since June. Two Ukrainian contracts worth about $180M are also "unlikely to proceed". None of this is in the order book or in my numbers.

**Advantages.** The weapon stations are accurate and light, and they are in service. The Dutch customer has just enlarged its laser order by about 60%, which is a strong signal. MARSS software already guards sites in the Gulf.

**Competition.** Kongsberg sells far more weapon stations and has scale that EOS lacks. Elbit and Rafael sell lasers. Rheinmetall, Leonardo, Thales, Saab and many start-ups sell counter-drone systems. One paid report puts that market at US$9B in 2026 and US$30B in 2031. My base case gives EOS {{R('cd_sh','Base','FY31'):p1}} of it in 2031, down from {{R('cd_sh','Base','FY28'):p1}} at the Kuwait peak.

**Management.** Dr Andreas Schwer has run EOS since August 2022, and Clive Cuthell has run finance since September 2022. They rescued a company close to failure. Schwer sold 1.5 million shares at $9.28 in March 2026, giving family reasons, and kept 1.4 million. I found no director purchase after June. In 2025 the company agreed to a $4M penalty for disclosure breaches in 2022, before most of this team's time.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

- **2026 looks safe on revenue.** The order book suggests the company had already earned about the top of its second-half range by 1 December.
- **2029 and 2030 are flat, and that is deliberate.** Kuwait deliveries end and other work has to fill a gap of about $250M.
- **One half-year of profit so far.** Underlying EBITDA was $21.6M in the first half of 2026. It was negative in every year from 2022 to 2025. From 2027 to 2031 I let 28 cents of each new sales dollar reach EBITDA. The record is 29 cents.
- **Cash is tight around Kuwait.** Free cash was $204M on 23 October. The company says Kuwait needs significant funding until mid-2027. I have free cash of {{R('cash','Base','FY26'):m}} at the end of 2026 and {{R('cash','Base','FY27'):m}} a year later. The $70M loan from Soul Patts, at 14.75% interest, falls due in February 2028.
- **A small share sale in 2028 is in my base case** ({{R('raise_x','Base','FY28'):m}}). A new loan could replace it.
- **The share count is up 27% in a year.** It reaches 34% with the ATS deal and the last MARSS payment.

| Base case, A$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Margin after materials | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

FY26 includes a $34M non-cash loss on the MARSS earn-out. My EBITDA is after rent, one-off costs and currency moves, so it is lower than the company's figure. Development spending that the accounts put on the balance sheet is charged here as capital spending.

**The covenant.** EOS's bond guarantor, Export Finance Australia, last disclosed two tests in November 2025: tangible net worth above $220M and free cash of at least $35M. Equity less goodwill and intangibles was {{HQ('Equity less goodwill and intangibles','2026-06-30'):m}} in June. That would fail, yet the company says it complied. So the definition is looser than mine or the level has changed. Turning the MARSS earn-out into shares adds about $160M to equity, which gives about {{R('equity','Base','FY26')-R('goodwill','Base','FY26')-R('intang','Base','FY26')-R('ppe_dev','Base','FY26')-220:m}} of headroom at the end of 2026 on my strict reading. In the bear case nearly all of it is gone by mid-2027, and only new shares keep EOS above the line. A breach would matter because every large export contract needs those guarantees.

## Valuation and scenarios

I weight a ten-year cash flow model equally with a year-five exit value. The discount rate is {{K('wacc'):p}}: half the book is one contract and the company's own lender charges 14.75%.

**The two methods do not agree, and you should know why.** In the base case, cash flow gives {{V('dcf','Base'):px}} and the exit value gives {{V('pvexit','Base'):px}}. The cash flow model charges for the working capital that growth needs and pays little for profit far away. The exit value assumes buyers in 2031 still pay {{K('exit_eb5'):n}} times EBITDA, as they do for big defence firms today. In the bear case the cash flow model says the shares are worth nothing. I blend in a small exit value and a break-up value of 0.8 times sales.

| | What happens | Orders outside Kuwait 2027 | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Kuwait licences come late or not at all. In 2028 the customer takes the work back, calls the $73M bond and claims damages. EOS cuts almost a third of its overhead and sells {{R('raise_x','Bear','FY28')+R('raise_x','Bear','FY27'):m}} of shares at low prices | {{R('rw_book','Bear','FY27')+R('hl_book','Bear','FY27')+R('ma_book','Bear','FY27'):m}} | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Kuwait runs about a year behind the company's timetable at a thin margin. Weapon stations grow steadily. Lasers settle at about two systems a year | {{R('rw_book','Base','FY27')+R('hl_book','Base','FY27')+R('ma_book','Base','FY27'):m}} | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Kuwait on time, neighbours buy the same system, a share of the $700M German vehicle programme, lasers in serial production | {{R('rw_book','Bull','FY27')+R('hl_book','Bull','FY27')+R('ma_book','Bull','FY27'):m}} | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** EOS has announced four big conditional contracts since 2023. Three have not gone ahead. Kuwait is in force, which is better, but the licences are still outstanding. That is why the bear case gets {{V('prob','Bear'):p}}. The bull case needs Kuwait on time and at least two more large wins.

**Why avoid, and not just wait?** The weighted value is {{1-V('val','W')/price:p}} below the price. The weighted five-year return of about {{V('irr5','W'):p}} a year does not pay for a {{V('prob','Bear'):p}} chance of losing about {{1-V('val','Bear')/price:p}}. The next paragraph shows that even good news in April would not close the gap.

**If the licences arrive,** I would move the odds to about 12% bear, 58% base and 30% bull. The weighted value becomes about {{.12*V('val','Bear')+.58*V('val','Base')+.30*V('val','Bull'):px}} and my buy price about {{.75*(.12*V('val','Bear')+.58*V('val','Base')+.30*V('val','Bull')):px}}. Good news alone does not make {{price:px2}} cheap.

**What moves the base case** ({{V('val','Base'):px}}), one change at a time:

| Change | New base value, about |
|---|---|
| Orders for weapon stations and lasers 20% higher every year | $4.70 |
| Overhead 10% lower from 2027 | $4.40 |
| Materials 5 points cheaper on weapon stations and lasers | $4.20 |
| Discount rate 10% / 12% | $3.90 / $3.30 |
| Kuwait margin 10 points better | $3.70 |
| Kuwait earned on the company's timetable | $3.50 |
| No Kuwait at all, and no damages | $3.10 |

![Free cash flow and net cash by scenario](charts/cash.png)

**Sum of the parts.** Mid-range sales multiples on each business, plus net cash, give about {{(2.2*R('rev_def','Base','FY27')+1.5*R('rev_marss','Base','FY27')+.5*(K('kw_val')*.24-10)+.8*83.25+1.5*R('rev_space','Base','FY27')+V('eq0','Base')-V('ev','Base'))/shares:px}} a share. The high end is about $6.70, still below the price. The middle figure is above my buy price because sales multiples assume a normal profit margin that EOS has not yet earned for a full year.

**Peers.** The median EV to sales multiple of listed defence peers is {{C('EV / sales','peer'):x}}. EOS trades at {{C('EV / sales'):x}} trailing sales and {{ev/R('rev','Base','FY27'):x}} my 2027 sales.

## Catalysts and entry

- **About 7 January 2027:** lenders are due to say whether they consent to the ATS purchase.
- **Late January 2027:** December quarter report. Watch free cash, the $75M release of locked deposits, and staff and administration payments.
- **Late February 2027:** full-year result. The MARSS earn-out may bring another non-cash loss.
- **About 9 April 2027:** Kuwait export licences due. This is the date that matters most.
- **February 2028:** the Soul Patts loan falls due.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its October high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It moves about 7-8% on an average day. Nearly 14% of the shares are sold short, so good news can cause a violent rally. That is a reason to size small, not a reason to buy.

## Main risks to owning it

- **Kuwait.** Late licences, a called bond, uncapped damages, a five-year warranty. MARSS had about $8M of sales in the first half of 2026 and now has to deliver a national system.
- **Dilution.** EOS sold $230M of shares in 2026 and issued 23 million more for MARSS. In the bear case the share count rises by another half by 2028.
- **The regulator.** ASIC could bring a second disclosure case. A class action could follow. I include small costs only in the bear case.
- **Gulf dependence.** One region, a few buyers, and export approvals that governments can stop.
- **Selling pressure.** I found no lock-up on the MARSS sellers' 23 million shares.

**It is three years on and the stock is down 70%. What happened?** Export licences for two of the bought-in parts arrived in late 2027. Kuwait had lost patience, took back the work and called the bond. Even after a first share sale, cash was down to about {{R('cash','Bear','FY27'):m}} just before the Soul Patts loan came due. EOS sold more shares at around {{R('px','Bear','FY28'):px}} to repay it. Other Gulf buyers waited. Revenue in 2029 was {{R('rev','Bear','FY29'):m}}, not a billion. Nothing on that list is exotic.

**What would change my mind (up).** Licences granted, the first Kuwait milestone paid, and a half-year in which overhead stays near $100M while sales pass $300M. Or a price near {{buy:px2}}.

**What I would sell on, if I owned it.** No licences by the end of April 2027. Free cash below $100M before the Soul Patts loan is refinanced. Another share sale at a discount. A second regulator case.

## What I could not verify

- **Kuwait's margin, milestones and damage limits** are not disclosed. My {{1-R('kw_c','Base','FY27'):p}} margin is a guess built on what the contract includes.
- **The covenant definition,** and whether it changed when the guarantees were amended on 11 December.
- **Margins by product.** EOS reports costs by type, not by business. MARSS and ATS margins are my estimates.
- **Whether the last $30M of the loan was drawn** before it lapsed on 28 November. I assume not.
- **When the $75M of locked deposits comes back.** I assume it does, in all three cases.
- **The size of the earn-out charge.** The MARSS shares issued this week were worth about $175M, more than the $160M liability in June. I expect a further loss on paper. It does not change equity.
- **ATS's profit and balance sheet.** Only its revenue and order intake are public. I count the deal as done.
- **Consensus is thin.** Four or five brokers, seen through a data site, with no profit detail for 2027 beyond earnings per share.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. Tests of single changes were run on 24 December 2026 and are rounded. This is research, not personal financial advice.)_
