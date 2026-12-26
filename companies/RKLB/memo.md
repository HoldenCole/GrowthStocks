# Rocket Lab (RKLB): a very good company at a price that needs perfection

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds of a second SpaceX. Confidence: medium to high that the stock is overpriced, low on the exact value, because about {{V('tvs','Base'):p}} of base DCF value sits beyond year 10 and Neutron has never flown. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**What changed on 26 December 2026.** The weighted value fell from $14.70 to {{V('val','W'):px2}}, and the start range from $17.0-22.6 to {{ZN('start')}}. The word stays Avoid. One shared formula now sets every company's sale multiples, from what past companies with the same growth and margins sold for. For 2031 the bear goes from 1.9 to {{K('exit_s5','Bear'):n1}} times sales, the base from 4.3 to {{K('exit_s5'):n1}} and the bull from 8.0 to {{K('exit_s5','Bull'):n1}}. Each case also counts more new shares. With my own peers' multiples, as before, the top of the range would be $20, also Avoid. {{HALF}}

**How exact is this?** Not very. A reasonable range for the weighted value is $10 to $16. My cash flow model gives {{V('dcf','Base'):px}} for the base case and the year-five exit method gives {{V('pvexit','Base'):px}}. Priced at today's peer multiples, the businesses that already have revenue are worth about $14 a share at the low end and $22 in the middle, with nothing for Neutron. No version gets near {{price:px}}.

The market values the company at about {{mktcap:m}} once every share is counted, not the smaller figure many data sites show. They miss the chief executive's preferred shares and the shares issued for Iridium on 17 December.

{{BUYZONE}}

## The case in five points

1. **Execution on small rockets and satellites is real.** Electron flew 25 times in 2026 to 23 December without a failure. Revenue guidance was met or beaten in each of the last seven quarters. Backlog was $3.57B at 30 September.
2. **The price already assumes a second SpaceX.** To earn {{K('wacc'):p1}} a year from here, revenue must grow about {{REV(2)['g']:p}} a year for ten years and end at a 25% operating margin. That is {{REV(2)['rev']:m}} of revenue, {{REV(2)['mult']:n}} times today's combined total.
3. **Strip out what exists and Neutron is priced at about {{(ev-(10*R('rev_launch','Base','FY27')+6*R('rev_space','Base','FY27')+7351)):m}}.** I value Electron, Space Systems and Iridium at mid-range multiples. What is left over is roughly {{(ev-(10*R('rev_launch','Base','FY27')+6*R('rev_space','Base','FY27')+7351))/(R('rev_neutron','Base','FY36')-R('cogs_neutron_d','Base','FY36')):n}} times the gross profit I expect from Neutron in 2036, ten years from now.
4. **Neutron's schedule has never held.** First flight moved from 2024 to "2027", and two separate first-stage tank problems occurred this year.
5. **Iridium adds cash flow now and a large bill later.** I expect about {{R('ir_eb','Base','FY27'):m}} of EBITDA from it in 2027, against $486M in the last four quarters. It also brings {{1774.7+151.4+183.4+50:m}} of debt and a satellite network that must be replaced in the 2030s.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $90. Buyers see the only Western company besides SpaceX that builds rockets, satellites and components and now owns global spectrum. They look at SpaceX trading near 65 times sales and see room.

**My view.** On 2027 revenue without Iridium I am close to consensus ({{R('rev','Base','FY27')-R('rev_iridium','Base','FY27'):m}}). On profit I am not: I have EBITDA of {{R('ebitda_adj','Base','FY27')-R('ir_eb','Base','FY27'):m}} without Iridium, against about $134M, because I expect Neutron spending to run through 2027. For 2030 I have {{R('rev','Base','FY30')-R('rev_iridium','Base','FY30'):m}} of revenue against consensus of $3.0B, and {{R('ebitda_adj','Base','FY30')-R('ir_eb','Base','FY30'):m}} of EBITDA against about $1.0B. I run Neutron a year behind the company's plan of one, three, then five flights. Analysts seem to assume margins close to the company's long-term target within three years of first flight.

**Why the market may be right.**

- Launch supply is tight. SpaceX is reported to be winding down Falcon 9 for Starship, and Blue Origin's New Glenn exploded in a ground test in May 2026. Neutron's list price has gone up, from $50-55M to $70M, while its date slipped.
- Management has built Electron from nothing to a flight every eight working days.
- My model gives little value to ideas not yet announced, such as phone services on Iridium spectrum. Rocket Lab has a habit of adding businesses.

My three cases leave out the outcome most buyers are hoping for, so here it is on its own.

## If the future arrives: a second SpaceX

Suppose Neutron flies weekly and is reused, a bigger rocket follows, and Rocket Lab runs its own satellite network on Iridium's spectrum. By 2036 it is as large as SpaceX is today: {{FR('rev'):m}} of revenue at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet.** At today's price you need roughly a {{FR('odds'):p}} chance of a second SpaceX, not a small one. I would give it about {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. Even at 10% it is {{FR('v10'):px}}. The same dream bought near {{ZV('start'):r}} would pay {{(FR('px')/ZV('start')):n}} times your money.

![Growth needed to justify today's price at different final margins](charts/reverse.png)

## The business

**What it sells.** Rocket Lab reports two segments and has just added a third business.

| Business | 12 months to Sept 2026 | Who pays | Quality |
|---|---|---|---|
| Launch (Electron, HASTE) | $237M | Satellite companies, US hypersonic test programmes | Gross margin 35% last quarter, down from 48% three quarters earlier |
| Space Systems | $645M | Space Development Agency, Space Force, satellite makers | Gross margin 33%; two large fixed-price military satellite contracts ($515M and $816M) |
| Iridium (from 17 December) | $903M | Satellite phone and tracking users, US government | EBITDA margin about 55%; growth near zero on a like-for-like basis |

**Customers are concentrated.** One government customer was 42% of revenue in the first nine months of 2026. Five customers made up 77% of backlog at the end of 2025.

**Backlog flatters the near term.** It rose 52% in the third quarter, but only 33% of it is due within twelve months. The part due within a year grew about 10%, to $1.18B. Sixteen of the 117 launches in backlog are on a rocket that has not flown.

**Advantages.** Electron is the only small rocket in the West flying at a real rate. Owning components (reaction wheels, solar cells, radios, laser terminals) wins satellite contracts and protects supply. Launching its own satellites at cost could become an edge that only SpaceX has now.

**Competition.** Falcon 9 lists at about $74M for more payload than Neutron. Starship would undercut both. Stoke's Nova and Relativity's Terran R target first flights in 2027 too. In satellites, York, Lockheed Martin, L3Harris and others bid on the same awards. In phones and trackers, Starlink and Amazon now own spectrum and have far deeper pockets than Iridium.

**Management.** Peter Beck founded the company, runs it, and holds about 41M preferred shares through a family trust. Those convert one for one, so I count them all. Insiders sold about $548M of stock in twelve months, including roughly $288M by the Beck trust. I found no open-market purchases.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

- **Growth is partly bought.** Third-quarter revenue rose 73%. Adjusted for acquisitions, it rose about 49%.
- **Margins are slipping.** Launch gross margin fell in each of the last three quarters: 47.5%, 44.3%, 42.9%, 35.3%. Management has booked losses on the second Neutron flight without giving the amount.
- **It has not funded itself.** Free cash flow was {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} in 2025. Share sales raised $3.9B gross in the first nine months of 2026, some near the $150 peak.
- **Share count is up 23% in a year** including Iridium. It rose 1.4 times in five years before Iridium. So my base and bull cases sell shares from 2028 to 2031, until the count is 1.3 and 1.2 times today's. The bear case must sell them from 2030, at very low prices.
- **Balance sheet after the deal.** I estimate {{R('cash','Base','FY26'):m}} of cash and {{R('debt','Base','FY26'):m}} of debt at year end. The Iridium term loan costs about 7% now that its rate cap has lapsed.

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock comp | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

FY26 includes about $160M of one-off deal costs (my estimate) and only 15 days of Iridium.

**Iridium deserves its own warning.** Its merger proxy shows free cash flow falling from $529M in 2030 to minus $21M in 2031 and staying under $140M through 2035. I read that as roughly $3.0B for a replacement network. Its adviser valued the company below the $54 headline price on every method. Like for like, third-quarter revenue fell 1.4%. Anyone valuing Rocket Lab on Iridium's 2028-30 cash flow is ignoring the bill that follows.

## Valuation and scenarios

I weight a ten-year cash flow model (with ten more years of fading growth) equally with a year-five exit value. The exit multiple is {{K('exit_s5'):n1}} times sales in the base case and {{K('exit_s5','Bull'):n1}} in the bull (ExitMultiple tab). It includes 5% extra, because space and defense firms sell a little above the formula today. In the base that equals {{K('exit_s5')*R('rev','Base','FY31')/R('ebitda','Base','FY31'):n}}x EBITDA after stock compensation. Iridium is about half of that EBITDA and other satellite operators sell at 6x to 10x, so it is not harsh. In the bear case the cash flow model says the shares are worth nothing. I use a break-up value for half of it, since buyers would want Iridium and the satellite business. The cash flow model counts stock compensation as a real cost. The discount rate is {{K('wacc'):p1}}, about 5.5 points over the 10-year Treasury.

| | What happens | Neutron flights 2031 | Revenue 2031 | EBITDA 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Neutron first flies in 2028, fails, and is stopped in 2030. Satellite awards slow. Iridium loses voice users and a quarter of its government contract | 0 | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Neutron earns revenue from 2028, a year behind plan. Satellite backlog keeps growing. The new Iridium network costs a quarter less than its own plan implied | {{R('nt_n','Base','FY31'):n}} | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Clean first flight in 2027, reuse by 2029, a prime role on a large military network, new services on Iridium spectrum | {{R('nt_n','Bull','FY31'):n}} | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: new medium rockets usually slip and often fail early, and this one has already had two structural problems. Bull at {{V('prob','Bull'):p}}: it needs four separate things to go right. If you think I am too gloomy, the Valuation tab shows weighted value for other odds. With 30% bull and 20% bear it is still far below the price.

**My base case is not harsh.** It has Neutron flying {{R('nt_n','Base','FY31'):n}} times in 2031, its fourth year, and never failing. Falcon 9 flew 7 times in its sixth calendar year, and one of those failed.

![Free cash flow and net cash by scenario](charts/cash.png)

**What moves the answer.** In the base case, one point on the discount rate moves the cash flow value by about a quarter. No reasonable change to one input gets the base case near {{price:px}}.

**Peers.** The median EV to sales multiple of listed space and defence peers is {{C('EV / sales','peer'):x}}. Rocket Lab trades at {{C('EV / sales'):x}}, including Iridium's revenue.

## Catalysts and entry

- **Late February 2027:** fourth-quarter results and the first guidance that includes Iridium.
- **First quarter 2027:** Neutron tank pressure tests, then a new launch date. A third tank failure would point to 2028 and toward my bear case.
- **March 2027:** Iridium's government airtime contract ($110.5M a year) reaches the end of its extension with no signed successor.
- **2027:** Neutron's first flight; 18 military satellites due to launch.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its May high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It has bounced from $42 in November and sits just above its 50-day average. My buying ranges are far below any support level on it.

## Main risks to owning it

- **Neutron.** Delay, failure, or success at a lower price. It drives {{(R('rev_neutron','Base','FY36')/R('rev','Base','FY36')):p}} of base revenue in 2036.
- **Defense budgets.** Nearly half of 2025 revenue came from the US government.
- **Fixed-price satellite contracts.** One overrun on an $816M contract would hurt.
- **Integration.** Iridium is several times larger than anything Rocket Lab has bought, and laser-maker Mynaric already loses about $14M a quarter.
- **Dilution.** The company sells stock whenever the price is strong.

**It is three years on and the stock is down 70%. What happened?** Neutron flew in early 2028 and lost its second stage. The Space Development Agency split its next award among cheaper bidders. Iridium's government contract was renewed at a lower price while phones talked to Starlink directly. Cash was down to about {{R('cash','Bear','FY29'):m}}, with a new satellite network still to fund, so the market priced in a large share sale at a low price.

**What would make me change my mind (up).** A successful Neutron orbital flight and a recovered booster with gross margins disclosed, together with a price below about $22. Or a signed anchor contract for several years of Neutron flights at $70M that is paid even if flights slip.

**What I would sell on, if I owned it.** A third Neutron structural failure. A first flight slipping past the first half of 2028. Launch gross margin below 30% for two quarters. A new share sale within twelve months. Iridium's government contract cut by more than 20%.

## What I could not verify

- **No combined accounts exist yet.** Closing balances use Iridium's 30 September figures and preliminary purchase accounting. Actual shares issued and cash paid at closing are not disclosed.
- **Neutron economics are guesswork.** Spending to date, remaining spending, cost per flight and the size of the booked loss are not disclosed in the filings I read. My costs are fitted to the company's 50% margin ambition.
- **The next Iridium network has no published cost or date.** My figure is inferred from cash flow projections. Iridium has also said its current satellites may last well into the 2030s, which would push the bill out.
- **The backlog split and several margin comments** come from third-party call transcripts.
- **Consensus appears to exclude Iridium.** The data providers do not say so.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
