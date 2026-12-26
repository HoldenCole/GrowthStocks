# York Space Systems (YSS): real satellites, a missing next order, and a price that needs a better one

> **Verdict: START BUYING by the rule at {{price:px2}}, but I would wait for the next report.** York builds satellites for the US military. My weighted value is {{V('val','W'):px}} a share, below the price. I would start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. The price is inside by {{ZV('start',2)-price:px2}}. **The project's formula pays {{K('exit_s5','Base'):n1}} times sales in 2031 in my base case, for a company that still loses {{-R('ebitda_adj','Base','FY31'):m}} that year before stock pay. So there is no profit to put a multiple on.** In the bull it pays {{K('exit_s5','Bull'):n1}} times sales, or {{K('exit_s5','Bull')*R('rev','Bull','FY31')/R('ebitda_adj','Bull','FY31'):n}} times that profit. **With the middle of six real deals for satellite makers, 1.7 times sales, the word is Avoid.** The stricter test says Watch. Confidence: low. Prices as of {{date:d}}.

**What changed in this version.** Two outside readers checked the first one, which gave $3.85 and $3.50 to $5.39. I now price new satellites at what York really sold them for, and no longer count a cost cut that York has not announced. Each takes $0.43 off the value. A milder bear adds $0.17. The word is the same, with far less room.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| **Value per share today** | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |

**Read this table with care.** {{V('prob','Bull')*V('val','Bull')/V('val','W'):p}} of the value comes from a bull case with {{V('prob','Bull'):p}} odds. In my cases a share averages {{V('p5','W')/price:n1}} times today's price in 2031. Past loss-makers of this size averaged 1.5 times.

{{HALF}} **Plan on a higher figure: my own odds put {{V('prob','Bear'):p}} on the bear, which I counted as ending at half of today's price or less.** The two lists of past companies say 38% and 62%. The bear in the table ends at {{V('p5','Bear')/price:n1}} times today's price, because the guide sets it at the average of the worst third of like companies. Many of those did far worse.

{{BUYZONE}}

**What to do: wait.** York should give its first 2027 sales forecast by 31 March 2027. I expect a weak one 72% of the time. After it my range would be $2.04 to $3.46, below today's price. After a good one it would be $5.01 to $7.48, so you could still buy up to 81% above today's price. Waiting costs little unless the stock jumps past that. If you must own some now, keep it to 0.25% of the portfolio.

| | Value | Start buying | At $4.14 | Why it differs |
|---|---|---|---|---|
| **This memo** | **$3.05** | **$2.79-4.45** | Inside, but wait | |
| Reader 1 | about $3.60 | $3.05-4.75 | Buy, just | Counts half of an overhead cut and sales near mine. Pays 1.9 times sales in the base. Their blind value was $4.56, with 22% for the bull |
| Reader 2 | $2.80 | $2.10-2.90 | Do not buy | Uses multiples of 0.7 to 2.5, not the formula. With the formula they get $4.45 to $4.60 |

## The case in five points

1. **The product is real.** All 42 of York's Tranche 1 satellites are in orbit, and York says they are healthy ([release](https://ir.yorkspacesystems.com/news/news-details/2026/York-Space-Systems-First-to-Deploy-Second-Layer-of-T1TL-Transport-System-Confirms-Health-of-21-Additional-Satellites-on-Orbit-Within-Hours/default.aspx)). It sells them at about half its rivals' price.
2. **The next big order is missing.** One customer brought 84% of sales in the third quarter. Its budget holds nothing for the next batch of York's main program. The network that replaces it gave its first $2.29B to SpaceX ([report](https://www.quiltyspace.com/post/welcome-to-the-space-x-data-network)). York has about $12M of it.
3. **Signed work covers about a year and a half.** York has $581M left. I expect a hole in 2028. Analysts see none.
4. **York will miss its bank's test in March 2027, in all my cases.** This matters less than it sounds. York had {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} of cash in September against a $147M loan.
5. **The price is low for a reason.** The whole company, after cash and loan, costs {{ev:m}}. That is {{ev/ttm:n1}} times sales. York loses money on those sales, and its price is no proof of a bargain.

![Value per share by scenario against today's price](charts/value.png){3.3}

## Where I differ from the market

| Sales, $M | My bear | My base | My bull | Analysts |
|---|---|---|---|---|
| 2026 | {{R('rev','Bear','FY26'):n}} | {{R('rev','Base','FY26'):n}} | {{R('rev','Bull','FY26'):n}} | 388 |
| 2027 | {{R('rev','Bear','FY27'):n}} | {{R('rev','Base','FY27'):n}} | {{R('rev','Bull','FY27'):n}} | 447 |
| 2028 | {{R('rev','Bear','FY28'):n}} | {{R('rev','Base','FY28'):n}} | {{R('rev','Bull','FY28'):n}} | 581 |
| 2029 | {{R('rev','Bear','FY29'):n}} | {{R('rev','Base','FY29'):n}} | {{R('rev','Bull','FY29'):n}} | 736 |
| 2030 | {{R('rev','Bear','FY30'):n}} | {{R('rev','Base','FY30'):n}} | {{R('rev','Bull','FY30'):n}} | 882 |

**Analysts sit near my bull case for 2027 and 2028.** To reach their 2027 figure York needs about $55M more than my base from new work, in the same year it is won. York itself guides 2026 sales to $380M to $400M. In March it had said $545M to $595M.

**Why analysts may be right.** The Senate's bill puts $3.3B into the network and wants several makers ([report](https://satnews.com/2026/11/17/senate-appropriators-move-to-bar-sole-source-awards-over-100-million-for-space-data-network-and-sb-amti/)). It is not law. York has already built half of the satellite bodies for a future contract.

**Why the bears may be right.** The final defense bill dropped the rule for several makers, says one report. That bill then failed. York's chief executive expects decisions "probably mid-2027", and that is a guess.

![My sales cases against analysts](charts/scenarios.png){3.3}

## If the future arrives: the second mass maker

Suppose the Space Force splits its network between two makers for good. York builds 250 satellites a year at $12M each, a little under my own price for that year, and sells $1B of terminals and services with them.

| By 2036 | |
|---|---|
| Sales; operating margin | {{FR('rev'):m}}; {{FR('mg'):p}} |
| Share price; times your money | {{FR('px'):px}}; {{FR('x'):n1}} |
| Worth today | {{FR('pv'):px}} |
| Odds I count | {{FR('me'):p}} |

**Where the size comes from.** York says its plant can build over 1,000 a year. It shipped about 21 in each of the last two years. The network's budget request for 2027 alone was about $4.1B.

**Where the odds come from.** Of 412 past loss-makers of this size, six made ten times in five years. That is 1.5%. **The idea does not decide the word, but it is close.** If its two points go back to the bull, the range is $2.63 to $4.39.

**What would raise my odds:** one order of 50 satellites or more, a law that asks for several makers, and two years in a row with over 60 satellites shipped.

## Sales, program by program

York publishes only the total of its signed work, and that over 57% of it falls within a year. **The split below is my estimate** from the [award values](https://spacenexus.us/programs/sda-pwsa).

| Signed on 30 September 2026 | Left, $M | What I expect |
|---|---|---|
| Tranches 0 and 1, and a dropped test program | {{K('t1_s','Base'):n}} | Support in orbit, and a settlement. Done in 2028 |
| Tranche 2: 72 satellites | {{K('t2_s','Base'):n}} | Mostly 2027. The first launch missed September 2026 |
| Tomorrow.io (weather) and others | {{K('com_s','Base'):n}} | Starts in 2027, ends in 2029 |
| Bought companies | {{K('sub_s','Base'):n}} | Used up within a year |

| Base case, $M | Q4 26 | Q1 27 | Q2 27 | Q3 27 | Q4 27 | Q1 28 | Q2 28 | Q3 28 | Q4 28 |
|---|---|---|---|---|---|---|---|---|---|
| Tranches 0 to 2, signed | {{R('rev_t1','Base','Q4 FY26')+R('rev_t2','Base','Q4 FY26'):n}} | {{R('rev_t1','Base','Q1 FY27')+R('rev_t2','Base','Q1 FY27'):n}} | {{R('rev_t1','Base','Q2 FY27')+R('rev_t2','Base','Q2 FY27'):n}} | {{R('rev_t1','Base','Q3 FY27')+R('rev_t2','Base','Q3 FY27'):n}} | {{R('rev_t1','Base','Q4 FY27')+R('rev_t2','Base','Q4 FY27'):n}} | {{R('rev_t1','Base','Q1 FY28')+R('rev_t2','Base','Q1 FY28'):n}} | {{R('rev_t1','Base','Q2 FY28')+R('rev_t2','Base','Q2 FY28'):n}} | {{R('rev_t1','Base','Q3 FY28')+R('rev_t2','Base','Q3 FY28'):n}} | {{R('rev_t1','Base','Q4 FY28')+R('rev_t2','Base','Q4 FY28'):n}} |
| New government orders | {{R('rev_net','Base','Q4 FY26'):n}} | {{R('rev_net','Base','Q1 FY27'):n}} | {{R('rev_net','Base','Q2 FY27'):n}} | {{R('rev_net','Base','Q3 FY27'):n}} | {{R('rev_net','Base','Q4 FY27'):n}} | {{R('rev_net','Base','Q1 FY28'):n}} | {{R('rev_net','Base','Q2 FY28'):n}} | {{R('rev_net','Base','Q3 FY28'):n}} | {{R('rev_net','Base','Q4 FY28'):n}} |
| Other customers | {{R('rev_com','Base','Q4 FY26'):n}} | {{R('rev_com','Base','Q1 FY27'):n}} | {{R('rev_com','Base','Q2 FY27'):n}} | {{R('rev_com','Base','Q3 FY27'):n}} | {{R('rev_com','Base','Q4 FY27'):n}} | {{R('rev_com','Base','Q1 FY28'):n}} | {{R('rev_com','Base','Q2 FY28'):n}} | {{R('rev_com','Base','Q3 FY28'):n}} | {{R('rev_com','Base','Q4 FY28'):n}} |
| Bought companies | {{R('rev_sub','Base','Q4 FY26'):n}} | {{R('rev_sub','Base','Q1 FY27'):n}} | {{R('rev_sub','Base','Q2 FY27'):n}} | {{R('rev_sub','Base','Q3 FY27'):n}} | {{R('rev_sub','Base','Q4 FY27'):n}} | {{R('rev_sub','Base','Q1 FY28'):n}} | {{R('rev_sub','Base','Q2 FY28'):n}} | {{R('rev_sub','Base','Q3 FY28'):n}} | {{R('rev_sub','Base','Q4 FY28'):n}} |
| **Total** | {{R('rev','Base','Q4 FY26'):n}} | {{R('rev','Base','Q1 FY27'):n}} | {{R('rev','Base','Q2 FY27'):n}} | {{R('rev','Base','Q3 FY27'):n}} | {{R('rev','Base','Q4 FY27'):n}} | {{R('rev','Base','Q1 FY28'):n}} | {{R('rev','Base','Q2 FY28'):n}} | {{R('rev','Base','Q3 FY28'):n}} | {{R('rev','Base','Q4 FY28'):n}} |

**New government orders decide the case.** I type satellites and a price, not a growth rate.

| New government satellites ordered | Bear | Base | Bull |
|---|---|---|---|
| 2027 | {{R('sat_n','Bear','FY27'):n}} | {{R('sat_n','Base','FY27'):n}} | {{R('sat_n','Bull','FY27'):n}} |
| 2028 | {{R('sat_n','Bear','FY28'):n}} | {{R('sat_n','Base','FY28'):n}} | {{R('sat_n','Bull','FY28'):n}} |
| 2031 | {{R('sat_n','Bear','FY31'):n}} | {{R('sat_n','Base','FY31'):n}} | {{R('sat_n','Bull','FY31'):n}} |
| Price in 2028, all cases | {{R('sat_p','Bear','FY28'):px}}M | {{R('sat_p','Base','FY28'):px}}M | {{R('sat_p','Bull','FY28'):px}}M |

**What the price rests on.** In Tranche 2 York sold two types ([awards](https://spacenexus.us/programs/sda-pwsa)):

| | Satellites | Share | Price each |
|---|---|---|---|
| Alpha, the plain type | 62 | 86% | $9.95M |
| Gamma, with a tactical radio and four laser links | 10 | 14% | $17.0M |
| **Mix, used in all cases, up 2% a year** | **72** | | **$10.9M** |

All five York awards together give $10.8M. If only the plain type sells, at $10.0M, the range ends at $4.05 and the word is Watch. It turns at $10.2M. The $11.5M often quoted for SpaceX is for another kind of satellite, so I do not use it.

![Sales by program in the base case](charts/revenue.png){3.3}

## Costs, and when York could break even

| Base case, $M | Q3 2026, times four | 2027 | 2028 | 2029 | 2031 |
|---|---|---|---|---|---|
| Sales | 337 | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} | {{R('rev','Base','FY29'):n}} | {{R('rev','Base','FY31'):n}} |
| Left from each dollar after materials and contract losses | 40% | 40% | 42% | 42% | 43% |
| Labor and factory | 65 | {{R('fac','Base','FY27'):n}} | {{R('fac','Base','FY28'):n}} | {{R('fac','Base','FY29'):n}} | {{R('fac','Base','FY31'):n}} |
| Selling, office and research | 181 | {{R('sg','Base','FY27')+R('rd','Base','FY27'):n}} | {{R('sg','Base','FY28')+R('rd','Base','FY28'):n}} | {{R('sg','Base','FY29')+R('rd','Base','FY29'):n}} | {{R('sg','Base','FY31')+R('rd','Base','FY31'):n}} |
| **Sales needed to cover that** | **610** | **646** | **633** | **641** | **683** |

**My base never catches up.** York has announced no cost cut, so I count none: overhead keeps today's pace and rises 3% a year. Before stock pay, wear and write-offs York then turns positive in 2033, and free cash flow in 2034. There is no operating profit by 2036. The bull gets there in 2029 and 2030.

**This is harsh on purpose.** A real board would probably cut before it sold shares for seven years. If York cuts a quarter by 2028, the base is worth $3.25, not {{V('val','Base'):px}}, and the range is $3.16 to $4.99. An announced cut is good news to buy on. The bull has 8% less office cost in 2027, because York says that the cost of its bought companies falls as they turn stock into sales.

**Contract losses are small now, but have not always been.** Every contract has a fixed price. Loss reserves took 2.5% of sales in nine months of 2026. In 2024 wrong estimates cost 9%.

## The loan, cash and new shares

| Twelve months to | Dec 26 | Mar 27 | Jun 27 | Dec 27 | Sep 28 |
|---|---|---|---|---|---|
| Sales the bank asks for, $M | 373 | 427 | 502 | 617 | 759 |
| My bear | 378 | 333 | 316 | 304 | 268 |
| My base | 387 | 359 | 362 | 393 | 371 |
| My bull | 393 | 380 | 401 | 485 | 531 |

**Every case passes in December and fails in March.** York has said that it may not meet the 2027 tests and that no waiver is assured ([loan note](https://www.sec.gov/Archives/edgar/data/2086587/000162828026073533/R13.htm)).

| | Bear | Base | Bull |
|---|---|---|---|
| What the bank does | Paid off by June 2027 | Waiver for about half of the money and a higher rate | Waiver with new tests |
| Paid back in 2027 | {{R('repay_tl','Bear','FY27'):m}} | {{R('repay_tl','Base','FY27'):m}} | {{R('repay_tl','Bull','FY27'):m}} |
| Cash at the end of 2027 | {{R('cash','Bear','FY27'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Bull','FY27'):m}} |
| Cash at the end of 2028 | {{R('cash','Bear','FY28'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Bull','FY28'):m}} |
| Free cash flow, 2027 and 2028 | {{R('fcf','Bear','FY27')+R('fcf','Bear','FY28'):m}} | {{R('fcf','Base','FY27')+R('fcf','Base','FY28'):m}} | {{R('fcf','Bull','FY27')+R('fcf','Bull','FY28'):m}} |
| New shares sold for cash to 2031 | $109M | $468M | $190M |
| Average price of new shares, 2027 | {{R('px','Bear','FY27'):px2}} | {{R('px','Base','FY27'):px2}} | {{R('px','Bull','FY27'):px2}} |
| Shares at the end of 2031, times today | {{R('sh','Bear','FY31')/shares:n2}} | {{R('sh','Base','FY31')/shares:n2}} | {{R('sh','Bull','FY31')/shares:n2}} |

**York has more ways out than I first wrote** ([loan agreement](https://www.sec.gov/Archives/edgar/data/2086587/000119312525284187/d941199dex101.htm), section 7.02).

- **New shares can cure a miss.** The money counts as sales in the test, in at most two quarters of four and five in all. Curing the base miss of $68M would take about 16 million shares, 12% more. The next test is missed by $140M, so this buys a quarter.
- **Lenders must wait.** They cannot call the loan until 15 business days after York's certificate is due. That points to about mid-June, not March.
- **York can switch to a test of debt against profit by letter.** Only $100M of cash counts, so the debt is $47M. Profit is negative, so York would fail it today.

None of this changes cash in my cases. **Why I expect a waiver:** one [study](https://lbsresearch.london.edu/id/eprint/1536/8/lender-forbearance.pdf) finds that banks act on about 5% to 13% of missed tests near the line. [Another](https://www.fdic.gov/analysis/cfr/bank-research-conference/annual-21st/papers/karolyi-paper.pdf) finds about 25%. York misses by $47M to $94M, which is far, so my base has a price for it. What the bank does moves my value by under $0.05 a share.

**Cash without new shares.** In the base it runs out in the third quarter of 2028. So York must sell shares, and most of the $468M comes in 2028 to 2030. I price cash sales 10% under a steady path from today's price to each case's own 2031 price. Shares for staff go at the path itself. There is one class of shares, and no options or warrants.

**Payments due on the programs.** Unpaid work and bills stood at $181M in September, 45% of sales. It was 23% at the end of 2025. My base gets about $41M back by the end of 2028 as Tranche 2 ships.

## Could someone buy York?

**I count nothing for it.** There is no bid and no sale process. And a buyer must pay York's old owners about $261M at once, for old tax losses. That is $1.89 a share. The debt is not on the balance sheet, because a payment is not probable today ([tax note](https://www.sec.gov/Archives/edgar/data/2086587/000162828026073533/R14.htm)).

| A buyer pays, times sales | Left a share after the old owners |
|---|---|
| 0.8 (Space Systems/Loral in 2012, OHB in 2023) | $1.59 |
| 1.3 (Lanteris in 2026) | $2.95 |
| 2.2 (COM DEV in 2015) | $5.55 |
| 3.3 (Terran Orbital in 2024) | $8.84 |

**A buyer needs to pay 1.7 times sales just to match today's price.** Terran is the closest case: 71% of its sales came from one customer. That customer bought it, and holders got $0.25 a share.

## Valuation, and why the word is fragile

| | What happens | Sales 2031 | Gross margin | Times sales |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | SpaceX keeps the network. Sales fall by two fifths. Two rounds of cuts | {{R('rev','Bear','FY31'):m}} | {{R('gp','Bear','FY31')/R('rev','Bear','FY31'):p}} | {{K('exit_s5','Bear'):n1}} |
| Base ({{V('prob','Base'):p}}) | A small second place, won late in 2027. A hole in 2028. No cost cut | {{R('rev','Base','FY31'):m}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{K('exit_s5','Base'):n1}} |
| Bull ({{V('prob','Bull'):p}}) | York is the clear second maker | {{R('rev','Bull','FY31'):m}} | {{R('gp','Bull','FY31')/R('rev','Bull','FY31'):p}} | {{K('exit_s5','Bull'):n1}} |

**Why these odds.** I set the rule before the first run. Bear means half of today's price or less in five years. Bull means three times or more.

| List | Bear | Base | Bull |
|---|---|---|---|
| 412 loss-makers worth $300M to $1.2B, five years on | 38% | 50% | 12% |
| 13 US space and drone stocks down 80%, three years on | 62% | 15% | 23% |
| Average | 50% | 33% | 18% |
| **Used, before the big idea takes its 2%** | **50%** | **34%** | **16%** |

I take two points from the bull, because SpaceX already holds the main contract. I do not raise the bear, because York is larger than nearly all of the 13 and had $309M of cash.

**What a buyer pays for sales.** The formula reads growth and margins of 336 US companies and explains about a third of the spread. It gives my base {{K('exit_s5','Base'):n1}} times.

**Real satellite makers fetched less.** Six were bought: Space Systems/Loral (0.8, in 2012), OHB (0.8), Lanteris (1.3), COM DEV (2.2), Terran (3.3) and Blue Canyon (3.9). The middle is 1.7. Space Systems/Loral earned 14% before wear and still went for 0.8 times sales, or 5.7 times that profit. **At 1.7 times in every case the range is $2.20 to $3.29, and the word is Avoid.** OHB and MDA Space trade at 3.2 to 3.3 times today, and both earn money.

**Two methods, two answers.** Base and bull take half from the 2031 price and half from the cash flow model. **The cash flow model gives nothing in the base.** Alone, it would make the word Avoid. At a 10% margin the price needs sales to grow about {{REV(2)['g']:p}} a year for ten years. I do not expect that.

## What would change the answer

Each line is one change, with the whole model run again.

| Change | Bear | Base | Bull | Weighted | Start range | Word |
|---|---|---|---|---|---|---|
| A third more new government satellites | $1.84 | $3.14 | $16.65 | $4.41 | $3.90-6.23 | Start buying |
| Odds of the 13 fallen space stocks | $1.44 | $2.01 | $11.35 | $3.66 | $3.32-5.19 | Start buying |
| Satellites at $11.0M, $12.0M and $12.5M, as before | $1.45 | $2.28 | $13.66 | $3.48 | $3.15-5.01 | Start buying |
| Base cuts overhead by a quarter by 2028 | $1.44 | $3.25 | $11.35 | $3.48 | $3.16-4.99 | Start buying |
| All cases do as the record | $0.44 | $3.04 | $14.29 | $3.32 | $3.01-4.54 | Start buying |
| **My numbers** | $1.44 | $2.01 | $11.35 | $3.05 | $2.79-4.45 | **Start buying** |
| No big idea | $1.44 | $2.01 | $11.35 | $3.22 | $2.63-4.39 | Start buying |
| New government orders a year later | $1.43 | $1.89 | $9.45 | $2.74 | $2.51-4.09 | Watch |
| Only plain satellites, at $10.0M | $1.34 | $1.79 | $10.07 | $2.74 | $2.55-4.05 | Watch |
| Bought companies sell a third less | $1.15 | $1.59 | $8.72 | $2.38 | $2.25-3.58 | Watch |
| 2.0 times sales in 2031 | $1.37 | $1.41 | $8.37 | $2.38 | $2.30-3.48 | Watch |
| Real makers: 1.7 in every case | $1.47 | $1.16 | $7.74 | $2.26 | $2.20-3.29 | Avoid |
| A third fewer new government satellites | $1.05 | $1.20 | $6.43 | $1.87 | $1.83-2.91 | Avoid |
| Cash flow model only | $1.44 | $0.01 | $7.94 | $1.87 | $1.88-2.51 | Avoid |
| 1.0 times sales in 2031 | $0.73 | $0.58 | $6.18 | $1.46 | $1.60-2.13 | Avoid |

The full list is in the WhatIf tab. **When the word flips.** Start buying ends below 2.45 times sales in 2031 in base and bull, below $10.2M a satellite, or once the bear's odds pass 57%. Watch ends below 1.9 times sales.

**The March report.** Ranges are in the money of 31 March 2027.

| | Good | Weak |
|---|---|---|
| York's 2027 sales forecast, midpoint | $430M or more | Under $430M, or none |
| My odds | 28% | 72% |
| Start-buying range | $5.01 to $7.48 | $2.04 to $3.46 |
| The same, if one report tells little | $3.80 to $5.81 | $2.53 to $4.12 |

**Why the report and not the loan.** A waiver tells me that the bank feels safe. A sales forecast tells me if new work is coming. **How I get to 28%.** A good forecast comes in 15% of bear worlds, 30% of base and 65% of bull. **It is no proof.** York's first forecast for 2026 was about a third too high, and that is why even a bear York may say $430M. The base has {{R('rev','Base','FY27'):m}} for 2027, so a forecast like my base counts as weak: the word goes to Watch, but nothing is broken.

## Main risks

- **One customer.** If the network goes to SpaceX alone, York is my bear case.
- **New shares at low prices.** Certain in every case. In the base the count grows {{R('sh','Base','FY31')/shares:n1}} times by 2031.
- **Bought companies.** York spent $183M of cash on them in nine months, and its sponsor owned part of two. Their sales are not published.
- **Two investor lawsuits.** No sum is set aside. A $30M bill would cut the value by about $0.08.

**It is three years on and the stock is down another quarter, as in my bear case. What happened?** SpaceX's network worked, and the Space Force stopped looking for a second maker. Tranche 2 slipped to 2028. York paid off the bank, cut twice and sold shares near $3.

**What would make me buy with conviction.** One order of 25 satellites or more, or an announced cut of $30M or more a year. A forecast of $430M or more would do for a first small position.

**What would make me sell.** A 2027 forecast under $350M, a share sale under $3 to pay the bank, or a new order for plain satellites under $9M each. None of these happens in my base case.

## What I could not verify

- **Sales, profit and payments still due by program.** I split the $581M myself.
- **Sales and losses of the bought companies.** York gives only 10% to 15% of 2026 sales.
- **Any talks with the bank, and the day of the next report.** I found no news of either up to 26 December 2026.
- **Whether sales of bought companies before closing count in the bank's test.** That could soften the miss.
- **Which satellites the network will want.** [One press report](https://breakingdefense.com/?p=99545) puts a "translator" type at $12M to $14M, 12 or 13 in all, shared by five firms. That rests on unnamed sources, so I leave it out.

_(Sources for every figure: model.xlsx, Sources and Inputs tabs, and data/research.md.)_
