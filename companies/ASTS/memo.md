# AST SpaceMobile (ASTS): the phones work, but shareholders are last in line

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that space coverage becomes standard on every phone. Confidence: medium that the stock is overpriced, low on the exact value, because nobody outside the company knows what carriers will pay or how many people will use the service. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A reasonable range for the weighted value is $4 to $11. The base value is small because debt and new shares take almost everything, so a modest change in users moves it a lot. If the base case had twice my users, it would be worth about $23. The {{V('irr5','W'):p}} a year in the last column is the return on the average price. The average of the three returns is {{V('irr5avg','W'):p}}.

**What you pay.** About {{mktcap:m}} for the shares and {{ev:m}} with net debt. I count {{shares:n}}M shares. Data sites that show about 311M leave out 89M Class B and C shares, which have the same claim on profits.

{{BUYZONE}}

## The case in five points

1. **The technology works on ordinary phones.** The company reports up to 98.9 Mbps from its oldest satellites. I found no independent test. The US regulator has approved commercial service with up to 248 satellites.
2. **There are 12 satellites up. The company says steady service needs 45 to 60.** The target of about 45 moved from the end of 2026 to mid-2027 within seven months. AST put up six in 2026 and lost one. Meeting mid-2027 needs 33 more in about six months.
3. **Each satellite costs about twice what management says, so far.** The company quotes $21M to $23M for parts and launch. The accounts point to $45M to $68M. A Falcon 9 at list price costs $24.7M per satellite before any hardware.
4. **No phone has ever earned AST a dollar.** Revenue over the last twelve months was {{ttm:m}}, from ground equipment and government work. Customers so far treat satellite coverage as a free extra.
5. **The cash is mostly spoken for.** AST reported $3.2B. After locked money and the Firefly licence, $2.4B is free. My base case still needs {{(R('raise_x','Base','FY27')+R('raise_s','Base','FY27')+R('raise_x','Base','FY28')+R('raise_s','Base','FY28')+R('raise_x','Base','FY29')+R('raise_s','Base','FY29')+R('raise_x','Base','FY30')+R('raise_s','Base','FY30')+R('raise_x','Base','FY31')+R('raise_s','Base','FY31')):m}} of new shares by 2031.

![Value per share by scenario against today's price](charts/value.png){3.9}

## Where I differ from the market, and why the market may be right

**The market's view.** AT&T, Verizon and T-Mobile chose AST on 21 December as the first partner of their joint satellite venture. Carriers want a supplier that is not SpaceX. The average analyst target is $53, although the two set in the last month average $30.

| | Consensus | My bear | My base | My bull |
|---|---|---|---|---|
| Revenue 2027 | $514M | {{R('rev','Bear','FY27'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Bull','FY27'):m}} |
| Revenue 2028 | $1.4B | {{R('rev','Bear','FY28'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Bull','FY28'):m}} |
| Revenue 2030 (two analysts) | $3.3B | {{R('rev','Bear','FY30'):m}} | {{R('rev','Base','FY30'):m}} | {{R('rev','Bull','FY30'):m}} |
| EBITDA before stock pay, 2030 | $2.1B | {{R('ebitda_adj','Bear','FY30'):m}} | {{R('ebitda_adj','Base','FY30'):m}} | {{R('ebitda_adj','Bull','FY30'):m}} |
| Operating result, 2030 | $1.1B | {{R('ebit','Bear','FY30'):m}} | {{R('ebit','Base','FY30'):m}} | {{R('ebit','Bull','FY30'):m}} |

**We agree on costs. We disagree on customers.** Consensus for 2030 leaves about $1.2B of yearly cash cost, though the provider does not say how it treats stock pay. Mine is {{R('rev','Base','FY30')-R('ebitda_adj','Base','FY30'):m}}. Nearly the whole cash gap is revenue. One forecast puts everything carriers will pay all satellite suppliers at $3.8B in 2030. Consensus gives AST 87% of that. My base case gives its phone service {{R('rev_phone','Base','FY30')/3790:p}} and my bull case {{R('rev_phone','Bull','FY30')/3790:p}}.

**Why the market may be right.**

- Three carriers with about 310M phones want this service. If they pay a fixed yearly amount for coverage, the number of users stops mattering.
- Use is small but growing fast. SpaceX's monthly phone users rose 37% in one quarter, to 22M.
- Market forecasts vary fivefold. Omdia sees $12B of retail spending by 2030. Press extracts say Deutsche Bank and Berenberg have AST at $4.5B in 2030, above even my bull case.
- Extra users cost AST almost nothing. If demand beats my base by half, the base value goes from {{V('val','Base'):px}} to about $11.
- A buyer could step in. Amazon agreed to pay $11.6B for Globalstar, mainly for airwaves and an Apple contract.

If you move ten points of odds from bear to bull, the weighted value is {{.3*V('val','Bear')+.4*V('val','Base')+.3*V('val','Bull'):px}}. Even at 50% bull and no bear it is only {{.5*V('val','Base')+.5*V('val','Bull'):px}}.

![Revenue in my three cases against analyst consensus](charts/scenarios.png){4.2}

**What the price needs.** On cash flows alone, with a 35% final operating margin, revenue must grow about {{REV(3)['g']:p}} a year for ten years, to about {{REV(3)['rev']:m}}. At a 25% margin the growth needed is {{REV(1)['g']:p}}. My bull case reaches {{R('rev','Bull','FY36'):m}}. It is worth about today's price only because half its value uses a hopeful 2031 multiple. In a long study of US companies that started this small, 7.7% grew faster than 30% a year after inflation for ten years. AST starts from almost nothing, which makes high growth rates easier, so judge the revenue figure instead.

## If the future arrives: every phone on Earth, always connected

Suppose phones simply never lose signal. Carriers everywhere include space coverage, and AST runs one of the two networks that can supply it. By 2036 a billion people use it each month and AST serves 400M of them at $2.70. That is $13B. Governments use the same large antennas for sensing and secure links, worth $2B more. Total: {{FR('rev'):m}} of revenue at a {{FR('mg'):p}} operating margin. For scale, SpaceX's Starlink connectivity business sells about $21B a year today.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is what buyers are paying for.** Few listed companies aim at something this large. But today's price needs about a {{FR('odds'):p}} chance of it. I give it {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. At 10% it is {{FR('v10'):px}} and at 20% it is {{FR('v20'):px}}.

**Why only {{FR('me'):p}}?** SpaceX has about 650 phone satellites up, its own rockets, its own airwaves and 22M monthly users. AST has 12 satellites and buys every launch from others. In its favour, the hardware works and three large carriers want a second supplier.

**What would raise my odds by 2029.** A carrier contract with fixed payments. Satellites that cost under $30M each in the accounts. One phone in ten on a partner network using AST each month. Download speeds confirmed by an outside tester, indoors as well.

## The satellites: when, and at what cost?

**No satellite date in the record was met.** The first large satellite was promised for the winter of 2024-25 and flew in December 2025. In August 2025 the company expected 45 to 60 during 2026.

| Satellites in orbit, year end | 2026 | 2027 | 2028 | 2029 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Bear | {{R('fl','Bear','FY26'):n}} | {{R('fl','Bear','FY27'):n}} | {{R('fl','Bear','FY28'):n}} | {{R('fl','Bear','FY29'):n}} | {{R('fl','Bear','FY31'):n}} | {{R('fl','Bear','FY36'):n}} |
| Base | {{R('fl','Base','FY26'):n}} | {{R('fl','Base','FY27'):n}} | {{R('fl','Base','FY28'):n}} | {{R('fl','Base','FY29'):n}} | {{R('fl','Base','FY31'):n}} | {{R('fl','Base','FY36'):n}} |
| Bull | {{R('fl','Bull','FY26'):n}} | {{R('fl','Bull','FY27'):n}} | {{R('fl','Bull','FY28'):n}} | {{R('fl','Bull','FY29'):n}} | {{R('fl','Bull','FY31'):n}} | {{R('fl','Bull','FY36'):n}} |

None of my cases has 45 satellites by mid-2027. The bull gets there in the autumn, the base about a year late. The base already assumes {{R('nl','Base','FY27'):n}} launched in 2027, almost four times this year's six.

**Rockets are the bottleneck.** Three finished satellites have waited since September for a SpaceX date. The press now says 30 December. Blue Origin's New Glenn, which lost a satellite in April, had its pad blown up in May. It should return in January with three AST satellites, not the eight it could hold. AST's answer is Blacklift, its own rocket, planned for late 2028. New rockets usually take about five years. I assume 2030.

**What does one cost?** The company's figure is an average for more than 90 satellites, and covers direct materials and launch only.

| Evidence | US$M each |
|---|---|
| Company target, launch included | 21 to 23 |
| Falcon 9 at list price, three on board, launch only | 24.7 |
| Added to "satellites in orbit" last quarter, if it covers six satellites | 45 |
| Same amount, if it covers the four that began depreciating | 68 |
| BlueBird 7, alone on its rocket and lost | 158 |
| My base case for 2027, 2029, 2031 | {{R('uc','Base','FY27'):n}} / {{R('uc','Base','FY29'):n}} / {{R('uc','Base','FY31'):n1}} |
| My bull case for 2027, 2029, 2031 | {{R('uc','Bull','FY27'):n}} / {{R('uc','Bull','FY29'):n1}} / {{R('uc','Bull','FY31'):n}} |

Cost matters less than it seems. If every satellite cost $22M from 2027 in all three cases, the weighted value would rise by only about $0.80. If cost stayed at $45M, it would fall by about $1.45. Satellites also last about seven years, so the fleet must be bought again and again.

## Who will use it, and what does AST get?

**Usage today is tiny.** SpaceX counts 22M people who connect at least once a month, worldwide. One analyst puts that below 10% of those with access. T-Mobile charges $10 a month or includes it free. T-Mobile's chief executive says "pretty much no one buys satellite standalone". AST's satellites are built to be fast enough to change that habit.

**AST's share is undisclosed.** An old Vodafone filing shows a 50/50 split. Half of $10 would be $5, but most users pay nothing extra. An analyst estimate seen in a press extract puts what T-Mobile pays SpaceX at $1 to $2 per active user a month.

| | 2028 | 2031 | 2036 |
|---|---|---|---|
| Monthly users, base (bull) | {{R('users','Base','FY28'):n}}M ({{R('users','Bull','FY28'):n}}M) | {{R('users','Base','FY31'):n}}M ({{R('users','Bull','FY31'):n}}M) | {{R('users','Base','FY36'):n}}M ({{R('users','Bull','FY36'):n}}M) |
| Share of US phones at the three carriers that use it, base (bull) | {{R('us_ac','Base','FY28')*R('us_f','Base','FY28'):p}} ({{R('us_ac','Bull','FY28')*R('us_f','Bull','FY28'):p}}) | {{R('us_ac','Base','FY31'):p}} ({{R('us_ac','Bull','FY31'):p}}) | {{R('us_ac','Base','FY36'):p}} ({{R('us_ac','Bull','FY36'):p}}) |
| Paid to AST per US user a month, base (bull) | ${{R('us_net','Base','FY28'):n2}} (${{R('us_net','Bull','FY28'):n2}}) | ${{R('us_net','Base','FY31'):n2}} (${{R('us_net','Bull','FY31'):n2}}) | ${{R('us_net','Base','FY36'):n2}} (${{R('us_net','Bull','FY36'):n2}}) |
| Users per satellite, base | {{R('users','Base','FY28')/R('flavg','Base','FY28')*1000:n}}K | {{R('users','Base','FY31')/R('flavg','Base','FY31')*1000:n}}K | {{R('users','Base','FY36')/R('flavg','Base','FY36')*1000:n}}K |
| Phone revenue per satellite, base | {{R('rev_phone','Base','FY28')/R('flavg','Base','FY28'):m}} | {{R('rev_phone','Base','FY31')/R('flavg','Base','FY31'):m}} | {{R('rev_phone','Base','FY36')/R('flavg','Base','FY36'):m}} |

**Capacity is not the limit.** The company once said a satellite can sell about 1M GB a month. On that figure my base case uses {{R('util','Base','FY36'):p}} of US capacity in 2036. The fleet could then give each US user about {{R('gbmax','Base','FY36'):n1}} GB a month. That covers messages, calls and light data, not video for everyone.

**The carriers buy together.** AT&T's chief executive said in May that the venture will "keep pricing in check, so there isn't a bottleneck of any particular single provider." The December deal is an agreement in principle, with no price and no exclusivity. SpaceX plans better satellites from 2027 and its own US mobile service in 2028. That makes it a rival of the carriers, which helps AST. It also sets the price.

## Government work, a separate line

Services, mostly for the US government, made {{HQ('Revenue: US government','2026-09-30'):m}} last quarter. AST has 16 awards, one worth about $100M from the Space Force. Management says over $100M is already contracted for 2027. I have {{R('rev_gov','Base','FY27'):m}} in 2027 and {{R('rev_gov','Base','FY31'):m}} in 2031, or {{R('rev_gov','Bull','FY31'):m}} in the bull case. This is the most solid revenue AST has. If awards doubled in every case, the weighted value would rise by about $3, mostly through the bull case.

Gateways, the ground stations sold to carriers, add {{R('rev_gate','Base','FY27'):m}} in 2027, including part of a one-time software fee from Japan. They sold for less than they cost last quarter.

## Which cash is truly free?

| US$M | Amount | Left |
|---|---|---|
| Cash and restricted cash, 30 September 2026 | 3,233 | 3,233 |
| Locked, mainly behind the UBS loan | -435 | 2,799 |
| Firefly engine licence | -400 | 2,399 |
| Fourth-quarter spending, middle of guidance | -585 | 1,814 |
| Firefly services and engines, three years | -500 | 1,314 |
| Airwave deals, closing payments | -65 | 1,249 |
| Orders for satellite parts, gateways and services | -850 | 399 |
| Japan, first estimate, three years | -1,400 | -1,001 |

The last two lines overlap with the fleet AST would build anyway, and the orders can be cancelled for a fee. So this is a cautious view, not a forecast. I could not confirm that the Firefly cash has been paid.

**Japan helps less than the headline.** The government grant of up to about $938M goes to a venture that Rakuten controls with 51% of the votes. AST pays everything above the grant, about $1.4B by its own first estimate, through preferred shares with no coupon. The venture keeps all revenue in its three home markets. AST gets satellites whose spare capacity it can use elsewhere. I count that capacity in the fleet, and {{(R('grant','Base','FY27')+R('grant','Base','FY28')+R('grant','Base','FY29')):m}} of grant.

**The notes are debt at this price.** AST owes $3.7B of convertible notes. All but $3.5M convert at $72 or more. No large note falls due before October 2032, which buys time. Interest is low, at about $74M a year. In my bull case the notes turn into about 40M shares between 2032 and 2036.

**Dilution pays for the fleet.** The base case adds {{R('draw_qg','Base','FY27')+R('draw_qg','Base','FY28'):m}} of government-backed loans, out of $1.2B that management calls "very serious" but that nobody has signed. The share count goes from {{shares:n}}M to {{R('sh','Base','FY31'):n}}M in 2031 and {{R('sh','Base','FY36'):n}}M in 2036. The bull case needs {{R('sh','Bull','FY31'):n}}M in 2031.

## Growth, margins and cash

![Revenue by business in the base case](charts/revenue.png){4.2}

| Base case | 2025 actual | 2026 | 2027 | 2028 | 2029 | 2031 | 2036 |
|---|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY29'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating result | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY29'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY29'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY29'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

- **Costs are nearly all fixed.** Cash engineering and administration run at about $540M a year on fourth-quarter guidance. I grow engineering slowly from there. Headcount doubled to 2,250 in 2026.
- **The base burns {{abs((R('fcf','Base','FY27')+R('fcf','Base','FY28')+R('fcf','Base','FY29')+R('fcf','Base','FY30')+R('fcf','Base','FY31'))):m}} from 2027 to 2031** before free cash flow turns positive in 2032. A press extract gives Deutsche Bank's figure as about $4.6B, with a turn in 2029.
- **For 2026 I am at the low end of guidance** ($150M to $200M), because revenue missed consensus in all three quarters so far.

## Valuation and scenarios

I weight a ten-year cash flow model (plus ten years of fading growth) equally with a year-five exit value in base and bull. The discount rate is {{K('wacc'):p}}, about 7 points over the 10-year Treasury. Stock pay counts as a real cost.

| Value per share | Bear | Base | Bull |
|---|---|---|---|
| Cash flow model | below zero | below zero | {{V('dcf','Bull'):px}} |
| Year-five exit, discounted | {{V('pvexit','Bear'):px}} | {{V('pvexit','Base'):px}} | {{V('pvexit','Bull'):px}} |
| Chance of a rescue bid | {{V('cust','Bear'):px}} | not used | not used |

**Why the methods disagree.** On cash flows the base business is not worth its debt, even after ten years. The exit value assumes buyers in 2031 pay {{K('exit_eb5'):n}}x EBITDA before stock pay, or {{ZV('sBase',1):x}} sales, because growth is still fast. Viasat, which hardly grows, trades at 10x.

| | What happens | Revenue 2031 | EBITDA before stock pay 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Another launch fails and the fleet stalls below 50. SpaceX sells the same service to the same carriers, so 2% of US phones use AST and carriers pay under $1 for each. Note holders take most of the company in 2030 | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | The network works, a year late, as one of two suppliers. AST sells shares in most years to 2034 | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | About 100 satellites by the end of 2028 at falling cost. Carriers put AST in most plans. Government work passes $500M in 2030 | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: of five earlier ventures to build low-orbit phone or internet fleets (Iridium, Globalstar, ICO, Teledesic, OneWeb), four went bankrupt and one never started service. AST has more cash, no early debt wall and three carriers behind it, so its odds are better than theirs. Bull at {{V('prob','Bull'):p}}: launches must rise almost sevenfold in a year, costs must halve and people must use it, all while SpaceX improves.

**What moves the answer.** I ran each change separately on 24 December.

| Change | Base | Weighted |
|---|---|---|
| As it stands | {{V('val','Base'):px}} | {{V('val','W'):px}} |
| Base users 20% lower / 25% higher | $0.12 / $5.72 | $6.23 / $8.47 |
| Base users 50% higher / double | $11 / $23 | $10.57 / $15.43 |
| Bull case: AST earns half as much per user | unchanged (bull $4.08) | $2.07 |
| Engineering and administration 25% lower in the base | $4.13 | $7.83 |
| Exit multiple 10x / 25x in base and bull | $0.38 / $3.16 | $4.42 / $9.12 |
| Discount rate 10% / 14% | $2.44 / $2.04 | $8.96 / $5.82 |

**One bias to know about.** Shareholders cannot lose more than everything, but they keep all the gains. So the average of many outcomes is higher than the value at the middle one. Averaging five base cases, from 40% fewer to 50% more users, gives $3.81 instead of {{V('val','Base'):px}}, and about {{.4*V('val','Bear')+.4*3.81+.2*V('val','Bull'):px}} weighted. That does not change the verdict.

**Cross-check.** Book equity, with the Firefly shares added, is about {{(HQ('Equity (incl. mezzanine and minorities)','2026-09-30')+365)/shares:px}} a share. It is close to my weighted value and well below the price.

![Free cash flow and net cash by scenario](charts/cash.png){3.8}

## Catalysts and entry

- **About 30 December 2026:** three satellites on a Falcon 9, if the press date holds.
- **January to March 2027:** New Glenn's return with three more, then the first trials with ordinary users.
- **About 1 March 2027:** fourth-quarter results and the first full plan for 2027.
- **No date:** the signed contract with the carrier venture. It matters more than any launch.
- **Mid-2027:** the 45-satellite target and the larger government-backed loan.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its May high and {{abs(T['price']/T['sma200']-1):p}} below its falling 200-day average. The carrier news faded in two days. The December low was {{T['lo52']:px2}}. The stock last closed inside my start-buying range in July 2024.

## Main risks to owning it

- **Dependence on rivals.** SpaceX is both AST's main launcher and its main competitor.
- **Airwaves.** AST owns no US mobile licence. It leases from AT&T and Verizon, and waits for the regulator on the Ligado band. Approval costs at least $80M a year. A refusal should bring back $520M.
- **Control.** Founder Abel Avellan holds about 72% of the votes and is both chair and chief executive.
- **Insiders and partners.** Rakuten sold half its stake at $65 to $91 this spring. One director bought in November.
- **Legal and accounts.** A securities class action was filed in September. The chief accounting officer leaves on 20 January, just before the audit.

**It is three years on and the stock is down about 90%. What happened?** Rockets stayed scarce, and another launch failed. AST had {{R('fl','Bear','FY28'):n}} satellites at the end of 2028, near the minimum for constant service, but SpaceX's new satellites were already up. Carriers paid for their contract minimums and little else. Phone revenue in 2029 was {{R('rev_phone','Bear','FY29'):m}}. The company sold {{R('raise_s','Bear','FY27'):m}} of shares in 2027 and {{R('raise_x','Bear','FY29'):m}} more in 2029, near $3.40. Lenders then stepped back.

**What would make me change my mind (up).** A signed carrier contract with fixed payments of $500M a year or more. Or 30 satellites launched in 2027 with a full cost under $30M each. Or a price in my start-buying range with the fleet still growing.

**What I would sell on, if I owned it.** Fewer than 25 satellites in orbit by September 2027. A carrier contract that is pay-per-use only. A SpaceX deal with the same venture. A large share sale below $8.

## What I could not verify

- **The three numbers that matter most.** What carriers will pay, how many people will use the service, and the true cost per satellite. None is disclosed. Mine are estimates.
- **Capacity.** The 1M GB a month is a 2025 conference comment. The first 33 satellites have about a tenth of full capacity. I assume a fifth of capacity falls on the US.
- **Japan.** The number of satellites and the accounting are not disclosed. I found no sign that the $1.4B comes on top of the main fleet, so I count one fleet. If it did, AST would need much more cash.
- **Several broker and price figures** (Deutsche Bank, Berenberg, the $1 to $2 per user, the 30 December launch date, short interest) came from search extracts, because the pages would not open. Call comments come from an automated transcript.

_(Sources are in the Sources and Inputs tabs of model.xlsx, in data/research.md and in data/spot_check.md. This is research, not personal financial advice.)_
