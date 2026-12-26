# Joby Aviation (JOBY): a real flying taxi, priced as if the hard part were nearly done

> **Verdict: WATCH at {{price:px2}}, for one dated event only.** On price alone the shares are far too dear. My weighted value is {{V('val','W'):px}}. I would start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. The event is the FAA certificate, the approval to carry paying passengers. I give it 43% by 24 December 2029. If it comes, my range on 31 December 2028, my base date, would be **$2.96 to $4.18**, which holds today's price. If not, it would be $0.27 to $0.36. **The word could easily fall to Avoid.** A third fewer aircraft, $1M more cost per aircraft, a year's delay, or my own named peers would each do it, because the top after a certificate would then miss today's price. The stricter test does not reach it either. **It could rise to Start buying** if Joby does as well as past loss-makers of its size. Do not buy now. Confidence: low. Prices as of {{date:d}}.

**What changed in this version.** An earlier draft said Avoid. It gave the range after a certificate in today's money: $2.40 to $3.37 on the new inputs, under the price. The project rule compares it with the price on the day of the event, so I now use that day's money. That alone turns the word. I also changed four inputs after an outside review: the case odds, the price of shares given to staff, the big idea, and what is left if Joby stops. Weighted value went from $1.12 to {{V('val','W'):px}}. Before that I had run the model four times and raised inputs after seeing results, from $0.18 to $1.12. The log is in data/spot_check.md.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| **Value per share today** | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**Read the returns with care.** The last column is the return on the average price, which one big winner lifts. The average of the three returns, at their odds, is {{V('irr5avg','W'):p}} a year. The bear's one cent in 2031 is what the arithmetic leaves after debt. In the value I count about $0.37 there, because failed companies of this kind still kept some worth on average. That would lift the weighted figure for 2031 to about $2.29. {{HALF}}

**How exact is this?** Not very. About three quarters of the value comes from the bull case. Nobody outside Joby knows what one aircraft costs to build. In the base case the two methods clash: the cash flow model gives nothing at all, and the 2031 sale price gives {{V('pvexit','Base'):px}}. In the bull they give {{V('dcf','Bull'):px}} and {{V('pvexit','Bull'):px}}.

**All of the value sits after 2031.** In every case Joby uses more cash than it earns until then.

{{BUYZONE}}

**Why Watch and not Avoid.** The rule allows Watch in two ways.

- **By price: no.** Watch ends 25% above the start range, at {{1.25*ZV('start',2):px2}}. The price is {{price/ZV('start',2):n1}} times the top of the range.
- **By a dated event: yes, narrowly.** The date must fall within three years. After a certificate the range would hold today's price, with the big idea ($2.96 to $4.18) and without it ($2.50 to $3.75). On the stricter test it would be $2.19 to $3.22, and it would not.

**What to do.** Buy nothing now. A certificate would not promise a bargain: the shares would jump that day, before you could buy.

## The case in five points

The whole company costs {{mktcap:m}} on the market.

1. **The aircraft is real, and it is not certified.** It has flown between two landing sites in Dubai and in two US states. The FAA has finished 78% of its side of stage four and 14% of stage five, the last one. Joby gives no certificate date.
2. **Every launch date so far has slipped.** In 2021 Joby planned to start in 2024, with 963 aircraft in 2026. Today it plans first passengers in 2027. No one has yet paid Joby for an air taxi flight.
3. **The certificate is not the finish.** Of nine makers that got one for a new aircraft, four closed or went bankrupt. Three reached 100 aircraft a year, and one of those, Eclipse, went bankrupt in the same year.
4. **The cash looks larger than it is.** Joby has {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}}. After debt it is about $1.5B, and about $1.0B after a purchase that has not closed. It uses about $800M a year.
5. **So new shares pay for the wait.** My base case sells {{R('raise_s','Base','FY27')+R('raise_s','Base','FY28')+R('raise_x','Base','FY29')+R('raise_x','Base','FY30')+R('raise_x','Base','FY31'):m}} of shares by 2031. The share count grows to {{R('sh','Base','FY31')/shares:n1}} times today's.

![Value per share by scenario against today's price](charts/value.png){3.3}

## Where I differ from the market, and why the market may be right

| $M | My base | My bull | Consensus | Company guidance |
|---|---|---|---|---|
| Sales 2026 | {{R('rev','Base','FY26'):n}} | {{R('rev','Bull','FY26'):n}} | 139 | 135 to 140 |
| Sales 2027 | {{R('rev','Base','FY27'):n}} | {{R('rev','Bull','FY27'):n}} | 198 | None |
| Sales 2028 | {{R('rev','Base','FY28'):n}} | {{R('rev','Bull','FY28'):n}} | 401 | None |
| Sales 2029 | {{R('rev','Base','FY29'):n}} | {{R('rev','Bull','FY29'):n}} | 942 | None |
| Sales 2030 | {{R('rev','Base','FY30'):n}} | {{R('rev','Bull','FY30'):n}} | 1,921 | None |
| Profit per share 2030 | {{R('eps','Base','FY30'):px2}} | {{R('eps','Bull','FY30'):px2}} | -$0.37 | None |

**Analysts are close to my bull case.** My 2027 number is higher only because I add the purchase of Resonant. It is not clear if analysts do. For 2030 they have about twice my base sales. My loss per share looks smaller mostly because I count far more shares. Only four analysts look as far as 2030.

**Why the market may be right to pay more.**

- **The money may come more easily than I think.** Toyota has agreed to pay $5.03 a share for its next part, above today's price, once contracts are signed.
- **The price already fell 78% from its January high.** Loss-makers of this size were worth 1.3 times their start on average after five years. A third lost half, and a fifth doubled.
- **Good news could come soon.** If FAA pilots fly the aircraft for credit by the end of 2027, my range that day would be $2.44 to $3.30.

**Why the market may be right to pay less.** The FAA's share of stage four moved from 73% to 78% in eight months. At the pace of stage five since February, the rest would take almost six years. It should speed up once FAA pilots fly, but that has not started.

**What today's price needs.** If the bull case were certain, Joby could build about 15% fewer aircraft than in it and still be worth {{price:px2}}. That means about $2.7B of sales in 2031, from $149M in the last twelve months. As the cases stand, the bull would need 37% odds for a Watch on price and 51% for Start buying. I count 18%. The steady-growth test says the same in another way: at a 17% margin, sales must grow about {{REV(3)['g']:p}} a year for ten years. No new aircraft maker has done that. Cirrus, the best of the nine, sold $1.35B in 2025, 27 years after its first certificate.

**The gap to the record.** My three cases average 0.63 times today's price in 2031. The 293 past loss-makers of this size averaged 1.31 times, and 17 listed makers of new hardware 1.71 times. So I am at half the record or less. These facts about Joby earn the gap to 1.31:

| Take away one fact after another | Average 2031 price, times today's |
|---|---|
| My cases as they stand | 0.63 |
| No jury award, court or claim cost | 0.65 |
| And the certificate is sure to come | 0.89 |
| And the share count grows only 1.3 times, as at past companies, not about 1.6 to 2.5 times | 1.31 |
| The record | 1.31 |

**Court costs explain almost nothing. The certificate explains about a third, and the need for new shares about two thirds.** This is not proof. That the last step lands on the record is chance, the order matters, and past loss-makers had troubles of their own. Among those that burned cash as fast as Joby, a reviewer's count found a middle result of 0.43 but an average of 1.80. For the 1.71 of the hardware makers I have no fact that earns the rest. If all three cases ended at the record of the 293, the weighted value would be $2.68 and the word Start buying.

## If the future arrives: flying taxis become normal city transport

Suppose quiet electric aircraft fly all day between airports, city centers and suburbs in 50 regions or more, and Joby leads.

| By 2040 | |
|---|---|
| Sales | {{FR('rev'):m}} |
| Operating margin | {{FR('mg'):p}} |
| Shares | {{FR('sh'):n}} million |
| Share price then | {{FR('px'):px}} |
| Worth today, at {{K('wacc'):p}} a year | {{FR('pv'):px}} |
| Odds today's price needs | {{FR('odds'):p}} |
| My odds | {{FR('me'):p}} |

**Where the size comes from.** Joby's own 2021 plan showed about $20B of sales some ten years out. KPMG put the world market at $120B a year by 2040. Morgan Stanley said $1 trillion. Eve, a rival, expects $280B over 20 years, or $14B a year for all makers. McKinsey's middle case in 2019 was only $1.5B. The range is that wide because no one has data. The margin is close to what my bull case reaches in 2036, so the idea is worth a little more than the bull carried on. Both margins are generous next to the 10% that Cirrus and Embraer earn.

**Why 4%.** Of the 25 listed makers of new hardware I first counted, one became this large: Tesla. None of the nine new aircraft makers did. Most of the 25 have had only five years so far. Without the big idea the start range is $1.03 to $1.49, and the word is still Watch, on the same event.

**What would raise my odds:** full flights at $150 in Dubai, an aircraft cost under $4M, and firm orders with deposits.

## The certificate

The FAA approves the design, then the factory, then the airline. The last design stage needs FAA pilots to fly the aircraft themselves.

| Aircraft | Months from FAA flight approval to certificate |
|---|---|
| Epic E1000, a propeller plane | 4 |
| Cirrus SF50, a small jet | 14 |
| HondaJet | 24 |
| AW609 tiltrotor, the nearest in kind | 21 and still waiting |

For the first half of 2027 Joby targets FAA pilot training and its own flight tests. It gives no date for FAA pilots flying for credit, the step that counts. That step was once due by early 2026. I assume it starts around mid-2027, which is hopeful. With the middle time of 17 months, the certificate then comes around the end of 2028.

| Chance the certificate is in hand, average over the year | 2028 | 2029 | 2030 | 2031 | 2036 |
|---|---|---|---|---|---|
| Bear, where it comes at all | 0% | 0% | {{R('c_in','Bear','FY30'):p}} | {{R('c_in','Bear','FY31'):p}} | {{R('c_in','Bear','FY36'):p}} |
| Base | {{R('c_in','Base','FY28'):p}} | {{R('c_in','Base','FY29'):p}} | {{R('c_in','Base','FY30'):p}} | {{R('c_in','Base','FY31'):p}} | {{R('c_in','Base','FY36'):p}} |
| Bull | {{R('c_in','Bull','FY28'):p}} | {{R('c_in','Bull','FY29'):p}} | {{R('c_in','Bull','FY30'):p}} | {{R('c_in','Bull','FY31'):p}} | {{R('c_in','Bull','FY36'):p}} |
| All cases, at their odds | 7% | 34% | 49% | 64% | 78% |

**If it never comes** (22% overall), I assume the board stops at the end of 2028. Cash of {{R('cash','Bear','FY28'):m}}, Blade, Resonant and the plants pay the debt and the closing cost. About $0.24 a share is left. **If the board stopped today, holders would get about $1.14,** after this quarter's cash use and with staff awards counted. That is about my weighted value. Each year of spending bets this money on the certificate.

## Building and selling the aircraft

| | Bear | Base | Bull |
|---|---|---|---|
| Built in 2031 | {{R('built','Bear','FY31'):n}} | {{R('built','Base','FY31'):n}} | {{R('built','Bull','FY31'):n}} |
| Built in 2036 | {{R('built','Bear','FY36'):n}} | {{R('built','Base','FY36'):n}} | {{R('built','Bull','FY36'):n}} |
| Price of one aircraft, 2031 | ${{R('ac_p','Bear','FY31'):n1}}M | ${{R('ac_p','Base','FY31'):n1}}M | ${{R('ac_p','Bull','FY31'):n1}}M |
| Cost to build one, 2031 | ${{R('ac_c','Bear','FY31'):n1}}M | ${{R('ac_c','Base','FY31'):n1}}M | ${{R('ac_c','Bull','FY31'):n1}}M |
| Flights a day for each, 2031 | {{R('fl_d','Bear','FY31'):n}} | {{R('fl_d','Base','FY31'):n}} | {{R('fl_d','Bull','FY31'):n}} |
| Paying passengers a flight | {{R('pax','Bear','FY31'):n1}} | {{R('pax','Base','FY31'):n1}} | {{R('pax','Bull','FY31'):n1}} |
| Fare | ${{R('fare','Bear','FY31'):n}} | ${{R('fare','Base','FY31'):n}} | ${{R('fare','Bull','FY31'):n}} |

**My base case is bold, but it has been done.** Cirrus delivered 721 aircraft in 2006, eight years after its first certificate, and 797 in 2025. Most were propeller planes that cost far less. New jets went slower: Cirrus built 81 small jets in 2019 and 106 in 2025, HondaJet never passed 43 in a year, and Eclipse made 161 in 2008 and went bankrupt. I have Joby at {{R('built','Base','FY31'):n}} in 2031, because it plans four a month in 2027 and Toyota helps run the plant. By 2036 it has built about 2,900. The bull case, at 1,250 a year, is above anything a new maker has done. Bain expects 12,000 air taxis to fly worldwide in 2035.

**What one aircraft costs is my largest guess.** Joby's 2021 plan hoped for $1.3M. It has published nothing since. I start near $8M and let it fall as output grows. Toyota will own 51% of the company that builds them, so part of the factory profit is not Joby's.

**Flying its own is a thin business at first.** In the base case an aircraft flown by Joby loses cash in 2031 and earns about $0.3M a year by 2036, on a cost of $2.8M. So I assume the board sells most of them. The buyers are not yet firm. ANA of Japan, a Saudi group and Kazakhstan have signed plans or letters, not orders with full payment. Dubai has given an exclusive six-year contract, but no fare. Uber will show Joby in its app.

## Who would pay, and how many are there

I counted one month of official New York trip records.

| Trips between Manhattan and an airport, one month | JFK | LaGuardia | Newark |
|---|---|---|---|
| Uber and Lyft trips | 303,689 | 514,500 | 130,694 |
| Middle price for the whole car | $118 | $82 | $112 |
| Trips at $150 or more | 63,099 | 16,985 | 20,336 |

**People do pay to skip traffic, in small numbers.** A Blade seat to JFK costs $195. Blade flew about 90,000 people in 2025 on all its routes. Cars at $150 or more make about 1.2 million airport trips a year in New York. But a car carries up to four people for that price. Two people at my ${{R('fare','Base','FY31'):n}} fare pay ${{2*R('fare','Base','FY31'):n}}.

**My base case needs {{R('paxk','Base','FY31')/1000:n1}} million passengers in 2031 and {{R('paxk','Base','FY36')/1000:n1}} million in 2036.** The second number is five times all of those New York cars. It needs about 60 landing sites as busy as the one at Dubai airport, which is built for 42,000 landings a year. The bull needs about 190. Today there are two finished sites in Dubai. A NASA study found few riders outside New York at $2 a mile, and Joby planned $3.

## The business today

| $M | 2024 | 2025 | 9 months 2026 |
|---|---|---|---|
| Blade sales, with both owners | {{HA('Blade passenger sales, both owners','2024-12-31'):n}} | {{HA('Blade passenger sales, both owners','2025-12-31'):n}} | {{HQ('Blade passenger sales, both owners','2026-03-31')+HQ('Blade passenger sales, both owners','2026-06-30')+HQ('Blade passenger sales, both owners','2026-09-30'):n}} |
| Joby sales, as reported | {{HA('Total revenue','2024-12-31'):n1}} | {{HA('Total revenue','2025-12-31'):n}} | {{HQ('Total revenue','2026-03-31')+HQ('Total revenue','2026-06-30')+HQ('Total revenue','2026-09-30'):n}} |
| Operating result | {{HA('Operating income','2024-12-31'):n}} | {{HA('Operating income','2025-12-31'):n}} | {{HQ('Operating income','2026-03-31')+HQ('Operating income','2026-06-30')+HQ('Operating income','2026-09-30'):n}} |
| Cash used, with investment | {{0-HA('Free cash flow (CFO less capex)','2024-12-31'):n}} | {{0-HA('Free cash flow (CFO less capex)','2025-12-31'):n}} | {{0-HQ('Free cash flow (CFO less capex)','2026-03-31')-HQ('Free cash flow (CFO less capex)','2026-06-30')-HQ('Free cash flow (CFO less capex)','2026-09-30'):n}} |

**Blade grows, and is small.** Counted under both owners, sales rose 23% in nine months of 2026 and 15% in the third quarter. Gross margin was 27%. New York City can end a heliport lease on 30 days' notice. My base has {{R('rev_bl','Base','FY31'):m}} of sales in 2031.

**Resonant: a sound business at a full price.** Joby agreed in August to pay $450M in cash and about $50M in shares. Resonant makes radar and stealth gear, with sales over $100M, up 40%. That is about five times sales. It takes almost a third of the net cash before the main product is certified. On its own profits I think it is worth about $0.11 a share less than it costs in the base case. The full model values it more kindly, since the formula pays for sales. Without the purchase my weighted value is $1.16, against {{V('val','W'):px}} with it. So it neither saves nor sinks the case. It has not closed. I treat it as done.

**Defense and the hybrid version.** Joby's own military work brought $1.9M in the third quarter. The longer-range hybrid built with L3Harris has flown, but no large contract is signed. I add nothing for it.

## Growth, margins and cash

| Base case, $M | 2025 actual | 2027 | 2028 | 2029 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Sales | {{HA('Total revenue','2025-12-31'):n}} | {{R('rev','Base','FY27'):n}} | {{R('rev','Base','FY28'):n}} | {{R('rev','Base','FY29'):n}} | {{R('rev','Base','FY31'):n}} | {{R('rev','Base','FY36'):n}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY29')/R('rev','Base','FY29'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating result | {{HA('Operating income','2025-12-31'):n}} | {{R('ebit','Base','FY27'):n}} | {{R('ebit','Base','FY28'):n}} | {{R('ebit','Base','FY29'):n}} | {{R('ebit','Base','FY31'):n}} | {{R('ebit','Base','FY36'):n}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):n}} | {{R('fcf','Base','FY27'):n}} | {{R('fcf','Base','FY28'):n}} | {{R('fcf','Base','FY29'):n}} | {{R('fcf','Base','FY31'):n}} | {{R('fcf','Base','FY36'):n}} |
| Cash at year end | {{HA('Cash, restricted cash and marketable securities','2025-12-31'):n}} | {{R('cash','Base','FY27'):n}} | {{R('cash','Base','FY28'):n}} | {{R('cash','Base','FY29'):n}} | {{R('cash','Base','FY31'):n}} | {{R('cash','Base','FY36'):n}} |

![Sales by business in the base case](charts/revenue.png){3.1}

**The first aircraft sell below cost.** That is why the gross margin turns negative in 2029. I assume the board cuts development by half after the certificate. If spending stays 20% higher, the weighted value is $1.01.

**New shares, by case.**

| | Bear | Base | Bull |
|---|---|---|---|
| Sold for cash, 2027 to 2031 | {{R('raise_s','Bear','FY27')+R('raise_s','Bear','FY28')+R('raise_s','Bear','FY29')+R('raise_s','Bear','FY30')+R('raise_s','Bear','FY31')+R('raise_x','Bear','FY27')+R('raise_x','Bear','FY28')+R('raise_x','Bear','FY29')+R('raise_x','Bear','FY30')+R('raise_x','Bear','FY31'):m}} | {{R('raise_s','Base','FY27')+R('raise_s','Base','FY28')+R('raise_s','Base','FY29')+R('raise_s','Base','FY30')+R('raise_s','Base','FY31')+R('raise_x','Base','FY27')+R('raise_x','Base','FY28')+R('raise_x','Base','FY29')+R('raise_x','Base','FY30')+R('raise_x','Base','FY31'):m}} | {{R('raise_s','Bull','FY27')+R('raise_s','Bull','FY28')+R('raise_s','Bull','FY29')+R('raise_s','Bull','FY30')+R('raise_s','Bull','FY31')+R('raise_x','Bull','FY27')+R('raise_x','Bull','FY28')+R('raise_x','Bull','FY29')+R('raise_x','Bull','FY30')+R('raise_x','Bull','FY31'):m}} |
| Average price of all new shares, 2027 | {{R('px','Bear','FY27'):px2}} | {{R('px','Base','FY27'):px2}} | {{R('px','Bull','FY27'):px2}} |
| The same, 2030 | {{R('px','Bear','FY30'):px2}} | {{R('px','Base','FY30'):px2}} | {{R('px','Bull','FY30'):px2}} |
| Shares at the end of 2031 | {{R('sh','Bear','FY31'):n}}M | {{R('sh','Base','FY31'):n}}M | {{R('sh','Bull','FY31'):n}}M |

The average includes shares handed to staff, counted at the market price of the year. Shares for cash sell at 10% under a steady path from today's price to the case's 2031 price. Joby's own sales came at 11% and 15% under. It sold at $16.85 in October 2025 and at $11.35 in February 2026. It cannot repeat that now.

**Toyota's next $250M** waits on a supply contract and licenses that are not signed. I give it 20%, 70% and 95% by case. Without it the weighted value falls by one cent.

**The $690M of notes** cost 0.75% a year and fall due in February 2032. After that I assume a new loan at 9%. In the bear case Joby could not carry it, and note holders would come before you.

## Court cases

All of these are contested and not final. The odds are mine, from general records, and say nothing about who is right.

- **Aerosonic.** On 2 October 2026 a jury awarded this parts maker $116.9M. Joby has asked the court to overturn it and has set nothing aside. I expect a payment of about $78M, or $0.07 a share. Aerosonic also asked for an order over the air data probe, the part that measures speed. I give a forced new design 35%.
- **Archer at the US trade commission.** Archer wants to stop imports of some Joby parts. A first decision is due by 14 May 2027 and a final one by 14 September 2027. I give a ban on some parts 35%. The commission found a fault in 14 of its 25 final decisions in 2025, but many cases settle first.

If either one costs half a year, the weighted value falls to $1.08.

## Valuation and scenarios

| | What happens | Sales 2031 | Sales 2036 | Operating margin 2036 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | In four of ten such worlds the certificate never comes and the board stops at the end of 2028. In the others it comes around 2031, to a small company with old debt | {{R('rev','Bear','FY31'):m}} | {{R('rev','Bear','FY36'):m}} | {{R('ebit','Bear','FY36')/R('rev','Bear','FY36'):p}} |
| Base ({{V('prob','Base'):p}}) | Certificate around the end of 2028. Most aircraft go to partners. Air taxis fly in about eight regions by 2031 | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| Bull ({{V('prob','Bull'):p}}) | Certificate in mid-2028. The Ohio plant reaches 500 a year in 2031 and doubles by 2034 | {{R('rev','Bull','FY31'):m}} | {{R('rev','Bull','FY36'):m}} | {{R('ebit','Bull','FY36')/R('rev','Bull','FY36'):p}} |

**Why these odds.** I counted three lists, losers in. The rule to average them dates from before the first run. The second list changed after the review: it now looks at five years, not three. That moved the odds from 56%, 26% and 18%.

| List | Bear | Base | Bull |
|---|---|---|---|
| Nine new aircraft makers with a certificate, times 77.5% odds of getting one | 57% | 26% | 17% |
| 17 listed makers of new cars, batteries, rockets and the like, five years on | 65% | 18% | 18% |
| 293 loss-makers worth $1.5B to $8B, five years on | 33% | 47% | 20% |
| **Average, used** | **{{V('prob','Bear'):p}}** | **{{V('prob','Base'):p}}** | **{{V('prob','Bull'):p}}** |

**What a buyer pays in 2031.** One formula for every company reads growth and margins. It was fitted on 1,864 past prices and explains only about a third of the spread. It gives {{K('exit_s5','Bear'):x}}, {{K('exit_s5','Base'):x}} and {{K('exit_s5','Bull'):x}} sales. My own named peers say 1.2, 1.7 and 4.3. The later cash flows support about 5.0 times in the bull but only 1.2 in the base. **So the base price may be too kind.** The cap of 12 times is not reached. With 12 in base and bull the weighted value is $2.81.

**The bear, tested both ways.** Joby sells at about 25 times its reported sales. Past loss-makers that dear, and in the worst third or so, were worth 0.13 of their start after five years, or $0.47. My bear has about $0.37, close to that. If you count Resonant's sales, the price is about 15 times sales, and that row says 0.41, or $1.48. With it the weighted value is $1.50 and the range tops out at $2.18. On price that is still too dear.

## What would change the answer

Each line is one change, with the whole model run again. The first line ends all cases at the record of past loss-makers.

| Change | Bear | Base | Bull | Weighted | Top today | Top if certified | Word |
|---|---|---|---|---|---|---|---|
| Same as the record | $0.72 | $2.80 | $8.17 | $2.68 | $3.69 | Not run | Start buying |
| Aircraft up a third | $0.23 | $0.95 | $7.57 | $1.77 | $2.58 | $6.03 | Watch |
| $1M less cost each | $0.23 | $0.70 | $7.46 | $1.67 | $2.49 | $5.92 | Watch |
| Bull builds 20% more | $0.23 | $0.60 | $6.46 | $1.46 | $2.20 | $4.94 | Watch |
| **My numbers** | $0.23 | $0.60 | $4.89 | $1.18 | $1.87 | $4.18 | **Watch** |
| Spending up 20% | $0.17 | $0.50 | $4.30 | $1.01 | $1.68 | $3.75 | Watch |
| Fares down 25% | $0.23 | $0.55 | $3.95 | $1.00 | $1.66 | $3.63 | Watch |
| Discount rate 14% | $0.21 | $0.55 | $3.46 | $0.90 | $1.48 | $3.49 | Avoid |
| $1M more cost each | $0.23 | $0.52 | $3.12 | $0.83 | $1.48 | $3.20 | Avoid |
| My named peers | $0.23 | $0.06 | $4.59 | $0.96 | $1.47 | $3.01 | Avoid |
| Aircraft down a third | $0.23 | $0.28 | $2.10 | $0.58 | $1.16 | $2.34 | Avoid |
| A year's delay | $0.20 | $0.46 | $3.05 | $0.79 | $1.41 | Too late | Avoid |

The column after a certificate is in the money of 31 December 2028. A year's delay moves my base date past the three years the rule allows. With spending 20% higher, the word holds only with the big idea: without it the top is $3.33. The same is true with fares a quarter lower ($3.20).

**Dated events, and my range after each.**

| Event | By | Valued on | My odds | Range if it comes | If not |
|---|---|---|---|---|---|
| FAA pilots fly the aircraft for credit | End of 2027 | 31 December 2027 | 53% | $2.44 to $3.30 | $0.29 to $0.38 |
| The FAA certificate | 24 December 2029 | 31 December 2028 | 43% | $2.96 to $4.18 | $0.27 to $0.36 |

Ranges are in the money of the day they are valued on, with each case's own cash, debt and shares that day. The case values keep their inputs. Only their odds move. The certificate odds are for the whole time to December 2029: none in the bear, 85% in the base, all in the bull. If it came only at the end of 2029, the range that day would be $3.28 to $4.54. FAA flights alone do not lift the range to today's price.

## Main risks

- **New shares at low prices.** Close to certain in every case. Only the amount is open.
- **Another year of delay.** It costs about a third of my weighted value, and the Watch.
- **Thin demand.** No one has shown that many people will pay $130 for a short hop.
- **A crash,** at Joby or a rival. One uncrewed Joby test aircraft was lost in 2022.
- **On the other side: a sharp jump in the price.** Almost 20% of the free float is sold short.
- **Also on the other side: a partner with deep pockets.** Toyota already owns about 13%. An offer near today's price would beat my value.

**It is three years on and the stock is down 90%. What happened?** FAA flights started in 2028 and found work to redo. Joby lost {{abs(R('ni','Bear','FY27')):m}} in 2027 and sold {{R('raise_s','Bear','FY27')+R('raise_s','Bear','FY28'):m}} of shares on the way down. By the end of 2028 it had {{R('cash','Bear','FY28'):m}} of cash against $721M of debt, and the board cut staff.

**What would change my mind.** For better: FAA pilots flying for credit before the end of 2027 together with a named certificate date. A signed Toyota contract with a stated cost per aircraft. Or a price under {{ZV('start',2):px2}} with more than $1.5B of cash still in the bank. For worse: no FAA flights for credit by the middle of 2028. Then a certificate within three years is unlikely, and the word goes to Avoid.

## What I could not verify

- **The cost to build one aircraft, and any certificate date.** Joby publishes neither.
- **Fares in Dubai, and how firm the partner orders are.** Neither is public.
- **Whether analysts count Resonant in 2027.**

_(Sources for every figure: model.xlsx, Sources and Inputs tabs, and data/research.md.)_
