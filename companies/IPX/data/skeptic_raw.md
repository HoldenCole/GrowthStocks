# IPX: sceptic's review, 25 December 2026

All values are US dollars per depositary share (ADS = 10 ordinary shares). Fresh reader. Files read: memo_filled.md, model.xlsx rows (results.json and show.py), model.py, path.py, sensitivity.py, second_calc.py, research.md, spot_check.md, similar_companies.csv.

**Would I sign it?** The word Avoid: **yes**. The range $1.81 to $2.51: **no, too low**. Net, the model is too harsh by about $1.10 a share, or $1.40 with a better big idea. That does not come near the price of $12.33.

## My own view

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Odds, folder | 50% | 37% | 13% | |
| Value, folder | 0.35 | 0.78 | 9.36 | 1.68 |
| Odds, mine | 50% | 36% | 14% | |
| Value, mine | 1.05 | 1.80 | 11.20 | **2.74** |

- With a 3% big idea worth $25 today (point 5): **$3.42**. With the folder's $13.95 idea: $3.08. With none: $2.74.
- Start buying **$3.05 to $4.10**. Buy more **$2.30 to $3.05**. House rule: my FY31 multiples x 0.75 and x 1.5; the 7% test does not bind. Without the big idea: $2.40 to $3.43. With the folder's idea: $2.75 to $3.75.
- The price must fall 67% to reach the top. Watch would need about $5.10. So Avoid holds with and without the idea.
- What I changed: one share sale of $40M net at $10 in the first half of 2027 in every case; Titan at 20 / 45 / 110 ($M) from deal prices; half of the Army money matched by cost; margins after 2036 of 8% base and 20% bull; bull tonnes 70, 300, 700, 1,200, 1,500 in FY28 to FY32; bear stops at the end of 2028. My bear is a hand sum: 20 process + 25 cash + 20 Titan - 3 debt - 8 closing, over 43M ADS, 1.5 years at 12%. My base sits between the run value (1.67) and a stop in June 2027 (1.97).
- Weakest inputs in my view: the $40M sale at $10 (at $6.16 my base is worth about $0.10 less), and the Titan figure.

## Reruns

- `second_calc.py` rerun: same output as the file. Base 0.77 against 0.78, bull 8.89 against 9.36, FY31 sales and EBITDA equal.
- It is only partly independent. It reads the solved share price path and the Titan value from the workbook, and gives **no value for the bear case** (half the odds): it prints "stopped". It does not test the stop value, where point 1 lies.
- I wrote a separate version that solves the share price path itself: base 0.79, bull 8.90. The path converges to the same answer from another start.

## Objections, most serious first

**1. The share sales start too late, and at a collapsed price. JUDGMENT, near ERROR. Too low by about $0.30 to $0.60 weighted.**
The model sells nothing in FY27 in bear and base, lets cash fall to $21.6M and $22.7M in June 2027 with about $15M or more going out each half year, and then sells from 1 July 2027 at $0.31 (bear) and $1.37 (base). The row `px` drops from 5.71 to 0.31 and from 6.16 to 1.37 overnight. This company sold shares in July 2026 with $35M in hand, and in each of the five years before. House rule: "The next sale, months away, can follow today's market price." The rule in path.py allows it, but the least-cash trigger means it is never used. $50M at $11 in FY27 lifts base from 0.79 to 1.40; $30M at the model's own FY27 price of $6.16 gives 1.11. Bull hardly moves. Fix: put one sale in the first half of 2027 in every case.

**2. The board stops at the wrong moment. ERROR in logic. Too low by $0.24 (bear) and $0.15 (base), weighted. Overlaps with point 1; do not add them.**
On the model's own rows a stop in June 2027 pays $0.83 in bear and $1.18 in base. The model waits six months and books $0.35 and $0.74. In bear, the company holds $0.57 of cash per ADS in June 2027. By December it has burned almost $14M of that and sold 8.8M new ADS at $0.31, only to close. A board that has chosen to close does not raise money first. The text says no case falls below a stop; it tests only one date. With both moved: weighted $2.07. Fix: test June 2027, December 2027 and June 2028 and take the best, or explain what the board does not yet know.

**3. Loop. In base and bull it is sound. In bear it is not. ERROR, small.**
Base and bull: new shares are priced from the FY31 price. That is one linear equation with one answer; I reached it from another start. Burn is not counted twice there: losses reduce cash, new money refills it, and the count of shares carries the cost. Bear: the sale price is 0.9 x the bear value, and the bear value depends on how many shares are sold at that price. It feeds itself. Stock pay adds about 4M ADS in that half year for the same reason. Size is inside point 2.

**4. Titan is too low against what buyers and markets pay. JUDGMENT. Too low by about $0.30 to $0.50 weighted.**
The three cases hold $2.9M, $7.8M and $63.4M, or $12.6M weighted. That is 1.5% of the study's $813M. Evidence not in the folder:
| Project | Paid or priced | Study value | Share |
|---|---|---|---|
| Toliara, bought by Energy Fuels, 2024 | about US$178M at close, plus a A$0.065 dividend; a closing mine came with it | US$1.01B after tax at 10%, without monazite; about twice with it | 9% to 23% |
| Donald, 49% earned for A$183M, 2024 | A$190M implied for the whole before the money | A$852M after tax (2023) | 22%. The 2026 study cut it to A$462M |
| Goschen (VHM), market today | EV A$59M | A$807M to A$1.5B before tax | 4% to 7% |
| NioCorp, market today (folder's own peer file) | EV below zero | | none |
Donald had nearly all permits; Titan's two plants have none, and its study rests on price spikes. I use 3%, 6% and 14% of $813M, about $41M weighted, or $1.10 per ADS before new shares. The memo's "worth nothing at past prices" is fair on my reading (+$21M on budget, -$101M with the overrun), but it leaves out that the study says the mine "remains economically viable at the Mineral Reserve commodity price assumption".
- Middle price: base has yttrium at about $80 a kg, ten times the past average. I found no published long-run price. CRU expects Rotterdam yttrium at 78 times China's price in 2026 and calls the long run uncertain. The middle is a fair guess, labelled as one.
- Partner share of 50% to 60%: fair. Donald gave 49% for the first A$183M.

**5. The big idea is smaller than the company's own plan. JUDGMENT. Too low by about $0.35.**
The idea (60,000 t at $45 a kg in 2040) is worth $13.95 today. The company's plan, on time, is worth $71.39 on the same tool, and no case gives it any odds. 60,000 t is more than half of all titanium mill products sold in the world in 2011 (108,000 t, Timet 10-K), so the idea is also the harder one. Better anchor: the company's 10,000 t of parts, five years late. 10,000 t at $150 is $1.5B; 22% margin; 15 times; 70M ADS; that is about $25 today. The 3% has a source of sorts (one more try after 29) and is taken out of the weighted value correctly. The 110M share count for the 60,000 t is plausible. It does not decide the word.

**6. Army money is counted as pure profit. ERROR in part. Too high by $0.05 to $0.10 weighted (base -0.22 before the stop floor, bull -0.58, if all of it had a cost).**
`army` adds $12.5M, $16.5M and $45.0M straight to EBITDA. Task Order 2 is firm fixed price and pays for "equipment and manufacturing systems", furnaces and finishing. That spending is in no capital line, and research spending falls while the money arrives. Fix: match at least half with cost.

**7. Operating margin jumps after 2036. ERROR, small. Too high by about $0.07.**
Bull ends 2036 with an 18.3% margin after stock pay; the value after 2036 uses 22%. Base ends at 6.7% and uses 10%. No reason given. Effect: bull -0.39, base -0.05.

**8. The bull is a real bull, but a slow start. JUDGMENT. Too low by up to $0.30.**
$165M of sales by FY31 from almost nothing is more than the list shows for any of the 29 companies counted, at any date; 6 times sales is about 33 times EBITDA; the unit cost is the company's own. It includes 1,400 t built by June 2028, more parts than powder and heavy Army support. What is slow: 220 t sold in the first full year of a 1,400 t plant, with an order book that justified building it. The lowest broker figure for FY28 on StockAnalysis is about $14M (+141% on $5.8M), and the highest about $150M. Bull has $13.1M, below the lowest. The memo shows only "84 to 90". My faster path takes the bull from $8.90 to $11.18 in my version of the model.
- Brokers: FY28 is three analysts at FMP, FY31 is one with a band from $161M to $909M. Targets were cut three times since August but the sales were not. I judge them stale. The model is right not to follow them.

**9. In base the cash-flow half has little meaning. JUDGMENT.**
The engine's own cash-flow value is -$51M in bear and -$77M in base; the $0.01 floor hides both. The Routes tab replaces them, so no weighted value rests on the floor. But the $0.20 for base exists only because new holders put in $143M at $1.37 to $2.02 a share for cash flows worth $0.20. That breaks "one path per case" for half the weight. What holds base up is the stop value (0.74) and the FY31 multiple (1.35). The memo says this, which is to its credit. A board would carry on: listed peers do, and their holders pay. Share counts rose 74% at Tekna and 46% at Amaero in the past year. So base at 118M ADS in FY31 (29% a year) is not too harsh.

**10. Odds. JUDGMENT. About right, a touch kind.**
Halfway between the two rows is 53 / 36 / 11, not 50 / 37 / 13. That is +$0.17. Moves: metal makers only $0.97; with printers $2.01; win line at $25M about $3.0; Boston Metal and Coogee as survivors shift about 5 points from bear to base, worth +$0.02. No company in the list reached $165M of sales in five years. Against that, IperionX has $60M of US building money, which the list shows for none of the others. I take 14%.

**11. A bulk Army order by end 2027 at 16% is too kind. JUDGMENT. No effect on value.**
Of 16,959 military small-business contracts, 1,024 (6%) ever reached $10M in total sales. The folder asks for $20M a year within twelve months. Its own base sells $4.9M in FY28 and $14M in FY29, so a 20% chance of $20M a year there does not fit the case. I would say 8% to 10%. The 10 of 18 programs in the GAO count were large systems with a planned production step.

**12. The five late changes. JUDGMENT: sound, with two wrong reasons.**
Smaller plant, leaner overheads and the new price rule follow the house rules, and I found the net model still too harsh, so I would not reverse them. But (a) the note says base is "close to break-even" in FY31 like Tekna. Its EBITDA is -14% of sales and its operating margin -38%. (b) The bear shrink no longer matters, because the bear stops.

**13. Exit multiples of 5 and 6. PRESENTATION.**
The memo names 6K Additive (4.5) and Tekna (6.1). The folder's own file also has Amaero at 17.9 and Titomic at 28.1, from the same group the memo uses for its $169M average. Say why they are left out (sales too small to mean much). 5 and 6 stand: base $49M x 5 = $244M, above that group's average market value.

**14. Refunds. Correct, with one likely slip. JUDGMENT. Too low by about $0.04.**
$33.7M is right and belongs to one program (47.1 less 13.4). Money already spent on that program is not deducted: $13.4M refunded suggests roughly $20M to $27M spent, part of it on the Titan study. Bull still charges the full $75.1M. I could not find how much of the company's $49.2M is spent.

**15. Small text points. PRESENTATION.**
With Titan certain, the WhatIf tab gives bear 6.59 above base 6.54, and 12.65 above 11.08; a reader will ask why (more new shares in base). AP&C: the cited page says "$35 million" with no currency and no sales, so the 5.4 times is not supported there. The Metalysis $2.5M is from trade press; Reuters said undisclosed.

## Units
No slip found. 362,303,540 / 10 = 36.23M. A$1.83 x 10 x the ECB rate (0.6517) = $11.93 on 11 December, close to Nasdaq then. Option tests use A$ x 10 x rate. June years are used throughout. Mid-year timing is right.

## Numbers checked at source

SEC pages by WebFetch. The ASX links open a terms page that asks for a promise on use; I did not pass it, and used other copies.

| Number | Folder | Source says | Where |
|---|---|---|---|
| Ordinary shares, 11 Dec 2026 | 362,303,540 | same | Scheme booklet, SEC 6-K 17 Dec 2026, 6.9 |
| Options; rights | 7,713,679; 7,033,486 | same | same |
| Stock units | 4,509,508 | 4,120,875 + 388,633 approved = same | same |
| Last ASX price; cost of move | A$1.83; 2.47M | same | same |
| Cash, Sept 2026 | 63.0M | same | Quarterly report, SEC 6-K 29 Oct 2026 |
| Customer receipts, Sept quarter | 46,000 | same | same, App. 5B |
| Running cash, Sept quarter | -12.6M | same | same |
| Powder: Sept, June, stock | 8.7 t, 1.4 t, 19 t | same | same |
| US refunds left | 33.7M | 47.1 - 13.4 | same, table 4 |
| Army ceiling left; options | 79.2M; 6.9M | same | same |
| Program total; company share | 96.3M; 49.2M | same | 20-F FY26 |
| Cash June 2026; loss FY26 | 35.2M; 66.8M | same | 20-F |
| Running cash FY26 | -44,954,662 | same | 20-F, by search extract |
| July sale | 2.275M ADS at 21.98; 46.1M net | same; "about US$46 million" | 424B5, 7 July 2026 |
| Settlement shares | 1,273,179 | same, at $4.11 | 424B5, 23 Feb 2026 |
| Titan value; before tax; capital | 813; 1,016; 381.3 | same | Study, SEC 6-K 4 June 2026 |
| Rare-earth price; share paid | 41,759; 50% | same (advised range 46% to 65%) | same |
| Titan plants without permits | yes | same | same |
| Timet 2011 | 1,045M; 16,070 t; 51.95; 108,000 t | same | 10-K 2011 |
| Tekna; 6K; Amaero EV/sales | 6.1; 4.5; 17.9 | 6.10; 4.52; 17.86 | StockAnalysis |
| Broker sales FY31, FY28 | 543M (161 to 909); 90M | same | FMP |
| Broker targets; FY27 sales | 31 (26 to 34); 5.8M | same | StockAnalysis |
| Military contracts | 58%, 6%, 0.7% | 58%; 1,024 and 116 of 16,959 | sbir.gov study |
| Price ranges per kg | 60-120, 50-80, 200-1,000+ | same | Quartr summary only; the slides are images |
| Cost at 1,400 t; at 200 t; capital | 29; 55; 75M | same | Company release, 2 Sept 2025, by search extract |

**Not confirmed:** FY26 customer receipts of $63,480 (the 20-F page was cut before the cash flow table), StockAnalysis FY28 of $84M (behind a paywall), the oxide prices of 2021 to 2025, and the sale price of Dynamet and Puris. Toliara, Donald and Goschen figures come from search extracts of trade press, not from company filings.

New sources: mining-technology.com/news/energy-fuels-base-178m ; miningweekly.com Toliara update 2024-12-06 ; Energy Fuels release 3 June 2024 (Donald) ; proactiveinvestors.com.au 1089786 (Donald 2026) ; smallcaps.com.au (Goschen, Donald) ; stockanalysis.com/quote/asx/VHM/statistics ; crugroup.com rare earths 2026.

## Strongest argument against my view
Raising $40M at $10 helps today's holders only because the buyers overpay. The shares have fallen from $21.98 to $12.33 in five months, and the next sale may be near $6. If the market learns first, the folder's low values are right, and cash of about $1.70 per ADS is all there is.

**Would I sign it: yes for Avoid; yes for the range only if points 1, 2 and 4 are fixed.**
