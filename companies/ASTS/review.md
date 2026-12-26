# Skeptic review of ASTS and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the model, raised 14 objections and would sign Avoid once four of them were fixed. I reopened the FCC order, the 10-Q property note, AST's prospectus and 8-K, and the market forecast page. I chose the new inputs first, then ran about 45 full versions of the model (tabs WhatIf and RangeCheck). The verdict stays Avoid. (Numbers of 24 December. The last section has the current ones.)

| | Before | After |
|---|---|---|
| Verdict at $28.56 | Avoid | Avoid |
| Bear / base / bull value | $0.89 / $2.23 / $29.13 | $0.90 / $1.01 / $26.68 |
| Weighted value | $7.08 | $6.10 |
| Worth today if the big idea happens | $72 | $69 |
| Fair value, counting my 5% odds of the big idea | $10.34 | $9.22 |
| Start buying | $8.97 to $13.00 | $7.60 to $10.65 |
| Buy more | $6.73 to $8.97 | $5.70 to $7.60 |
| Start range if new shares are sold near today's price | $8.97 to $13.00 | $8.12 to $11.43 |
| Five-year return a year, bear / base / bull | -66% / -23% / +20% | -66% / -34% / +17% |
| Five-year return on the weighted price / average of the three | -9% / -32% | -13% / -37% |
| Year-five multiple of EBITDA before stock pay, base / bull | 20x / 18x | 15x / 16x |
| Likely range for the weighted value | $4 to $11 | $4 to $9 (single changes: about $1 to $13) |
| Revenue in every case | | unchanged |

Of the $0.98 fall in weighted value, the exit multiples explain $0.99. The launch cost changes nearly cancel each other. The buying range moves for two reasons: the lower multiples, and the fix for objection 2.

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | The main "change my mind" trigger does almost nothing | Right. Fixed payments work as a floor, and usage in my base passes $500M in 2029. My runs: $500M a year adds 1 cent to the weighted value, $1B adds 12 cents | Trigger replaced in the memo and `catalysts.md`. **What would make today's price a buy: AST earning about 2.9 times what I assume.** That is about $6 a month per active US user in 2030 (I have $2.10), on 50M users. Or about 155M users at my price, with about twice the satellites. Either puts 2030 revenue near $3.2B, close to consensus. The base is then worth about $37, the weighted value is about $20, and $28.56 is the top of the start range |
| 2 | The buying range assumes AST sells shares near $28.56 | Right | The range is now the set of prices that agree with themselves: $7.60 to $10.65. Each end is a price at which fair value, with new shares sold from that price, equals the price. The shared engine cannot do this, so `model.py` feeds it through `zone_alt`, and the new RangeCheck tab shows the runs. The value table still assumes sales near today's price, because that is what would happen today. The two range ends are fixed numbers: rerun them when inputs change |
| 3 | The $3.8B forecast is cited to a page that does not carry it | Right. I read the page: it is not there | Source corrected in `facts.csv`, `research.md`, MarketCheck and Sources. It is a ResearchAndMarkets report of October 2026, seen only as a search extract. The memo says so. No effect on value |
| 4 | Juniper's user forecast left out | Right. Same page: users "will top 150 million by 2031" | In the memo beside Omdia's 411M. My base has 45% of Juniper's figure and my bull 89% |
| 5 | "Approaching a billion dollars" missing | Right | In the memo, with the slip from 2027 to "12 months following commercial service launch", and the note that recent contracts could add to 2026. Forecast unchanged |
| 6 | FCC deadline missing | Right. The order wants 124 satellites by 2 August 2030 and 248 by 2 August 2033 | In the memo's satellite section. **My base misses the first date** (104 at the end of 2030). The bull meets it and just misses the second (234 at the end of 2033). Holding the base fleet near 100 would add 15 cents, because demand is the limit there, so I made no deduction |
| 7 | Base exit multiple too kind | Accepted in part | 20x to 15x in the base, 18x to 16x in the bull. A buyer who wants 12% a year could pay 18x (base) and 17x (bull). My cash flows after 2031 support 12x and 10x. The base takes the middle, because that company still sells shares in 2031. The bull stays near the market figure, because it pays its own way from 2030. At 12x in the base the weighted value is $5.85; with the middle rule in the bull too (13.5x) it is $5.45. I also found that Viasat's 10x is after stock pay, so my 2036 multiples were too high: now 8.5x and 11.5x (were 10x and 13x) |
| 8 | Launch cost falls while launches get scarcer | Accepted in part, both ways | Base launch cost falls more slowly ($18M a satellite in 2031, was $16M; $16M at the end, was $15M). Against that, the 10-Q "expects a replacement launch" for BlueBird 7, so I take $70M off 2027 in every case. The reader's floor of $25M and $20M is too harsh: a full New Glenn costs $9M to $14M a satellite at press prices. It would take off $0.48, now in the memo with the Rocket Lab evidence |
| 9 | "Twice my users" breaks the capacity limit | Right | With the bull's fleet to carry them, the base is worth $12.96 and the weighted value is $10.88. I kept a fifth of capacity for the US. My geometry puts the lower 48 states in view 7% to 8% of the time, so a fifth fits only if the company's 1M GB a month is earned over useful land. The company worded it that way |
| 10 | Too much rests on few outcomes | Right | The bull supplies 87% of the weighted value. Bull and big idea supply 92% of fair value. Said beside the range |
| 11 | Range too narrow | Accepted in part | Now $4 to $9 as the likely range, with single changes from about $1 to $13 |
| 12 | Owner costs left out | Right | In the memo: the 85% tax agreement (no figure disclosed, not deducted), all share units in full ($5.94), and the founder's 5M pledged shares |
| 13 | AST and Firefly bear cases differ | Right | See below. My bear now matches |
| 14 | "No satellite date was met" too strong | Right | Now "no original satellite date". The replacement launch is in the memo and the model |

**The big idea.** I ran it through my own model: 403M users, $15.1B of revenue, 357 satellites in 2036, 60% to 80% more overhead and network cost than the bull, and the share sales it needs. It gives a 48.5% margin, $22B of cash and 530M shares. That is worth $57 today on cash flows and $80 if a buyer in 2036 pays the bull's multiple. I use the middle, $69. The old sum gave $72. Its 20x multiple was too high (now 12.5x), but it ignored the cash. It needs more than the 248 satellites the licence allows. It does not overlap the bull: the bull stops at 258M users and $7.6B. The odds are 38% bear, 38% base, 19% bull and 5% big idea. It supplies 37% of fair value.

**Firefly's AST shares: the count and the date.** AST issued **10,000,000 shares on 17 November 2026** (prospectus and 8-K). The prospectus says an "estimated 10,000,000 to 14,000,000" in all, set by "a forward calculation based on the volume-weighted average prices" over "the specified period". It does not give the period, a formula or a date for the rest. **My 12.0M is a midpoint, not a disclosed figure**, and every file now says so. At 10.0M the weighted value is $6.12, at 14.0M $6.07.

**Firefly's bear case.** The final `companies/FLY/review.md` and its model have AST paying the whole $400M and all $250M of services in every case, bear included. It takes no engines in the bear. My bear now tells that story: AST pays for the licence and three years of services, stops its rocket at the end of 2028 and takes no engines. It used to spend on engines too. One difference is left: I take the $400M out in the fourth quarter of 2026, and Firefly's bear and base book it in 2027, because no filing confirms the payment. Each is the careful choice for its own company.

**Government backlog.** The $165M is my estimate, now labelled in the memo and on Inputs. At $100M the weighted value is $6.07, at $250M $6.13.

**Tested and not adopted.** Averaging five base cases gives $2.46 for the base and about $6.68 weighted. The reader's odds (38 / 42 / 20) change almost nothing, because bear and base are now worth about the same. Only the bull's odds matter: ten points moved from bear to bull add $2.58.

**Other changes.** The share price path for new shares follows the new case values. The $116.30 notes stay debt in the bull, because its 2036 price is now just below that. Two charts were cut to hold eight pages.

**Not verified.** Whether the $400M was paid. Any price in the carrier deal. The $3.8B forecast, the $1 to $2 per user and the Deutsche Bank and Berenberg figures (search extracts). The size of the tax agreement.

**Strongest argument against my verdict, which I accept as unresolved:** three carriers with 310M phones chose AST first, and shareholders keep all the upside. If analysts are right about 2030 revenue, the shares are worth about $27 to $37, so today's price is fair or cheap. My case rests on carriers paying about $2 per active user, and nobody has disclosed that number.

## 26 December 2026: the year-five sale multiple

The project now takes this multiple from past prices of companies with the same growth and margins (`shared/MODEL_GUIDE.md`; inputs in `data/processed/multiple_inputs.json`, written before the run; live in the PastPrices tab). Case odds, users, prices, satellites and costs did not change.

| | Bear | Base | Bull | Weighted | Start buying | Strict |
|---|---|---|---|---|---|---|
| 2031 multiple of sales, before | 2.50 (no weight) | 3.86 | 8.08 | | | |
| 2031 multiple of sales, after | 1.65 (no weight) | 3.63 | 7.26 | | | |
| Value before | $0.90 | $1.01 | $26.68 | $6.10 | $7.60-10.65 | $6.38-8.46 |
| Value after | $0.23 | $1.47 | $24.25 | $5.53 | $6.75-9.41 | $5.33-7.34 |
| Value with my old multiples, same share rule | $0.34 | $1.64 | $26.27 | $6.05 | Avoid | |

- **Steps in the weighted value:** new price date -$0.02, new share rule -$0.32, rescue bid in the base +$0.29, new multiples -$0.52.
- **Peers.** Seven companies that run communication satellites. Their middle ratio is 2.09, held at 2, which counts as 1.26. On reported gross margins it would be 1.14, and with the eight peers I named before, 1.16. With no ratio at all the weighted value would be $4.54.
- **New shares.** All sales here pay for needs in the cash plan, so they get an even path from today's price to the 2031 price of the case, less 10% (NewShares tab). Stock pay gets the path itself. In a first run of the day every new share sold at the case's own worth. That gave $0.18 for the base, and the guide was changed. At 20% below the path the weighted value is $5.43.
- **The bear fell from $0.89 to $0.23.** Its path was typed by hand and stopped near $1. It now runs to its own 2031 price of about two cents, so the company needs far more shares and the rescue bid is split among them.
- **Rescue bid in the base: yes.** Only the bear had one, so the base was worth less than the bear. A buyer who would want the weaker company would want this one too. I use the same odds (25%) and the same $7B at the end of 2029, set against going alone (75%). Holders refuse a bid below what going alone is worth. I decided this before the run, from three deals in five years: Inmarsat ($7.3B, 2021), Globalstar ($11.6B, 2026) and Iridium (about $8B, 2026). All three own airwaves and AST rents most of its own, so I go no higher. Without the bid the base is $0.74 and the weighted value $5.24. At even odds in both cases it is $5.92. The bid is in the value but not in the 2031 share price.
- **Notes.** At the lower 2031 price only the January 2036 notes turn into shares in the bull. Before, three issues did. The other two are repaid in cash.
- **Margins.** Gross margin is on full cost, with satellites written off over seven years. The bear's is -156%, far outside the formula, which counts nothing below 20%. The bear has no weight on this method, so it does not matter. The rocket sits on the balance sheet in my model. In 2031 its write-off is larger than its spending, so expensing it would not lower the bull margin.
- **How wide.** Half of past companies fit a weighted value of $4.07 to $7.66. If AST earns half as much per user in the bull, the weighted value is $0.94. With three times the users in the base it is $19.
- **Bear.** It ends at almost nothing, against 16% of today's price in the record for stocks at more than 20 times sales. I leave it: note holders take the company in 2030.

**Stock pay, third run of 26 December 2026.** Stock pay now turns into shares at the market path, not at a case's own worth and with no 10% discount, because staff get shares at the market price of the day (guide point 6c). The weighted value went from $5.18 to $5.53, the start range from $6.62-9.17 to $6.75-9.41 and the strict value from $3.43 to $3.73. Still Avoid.
The audit expected +5.0% and this is +6.7%. The audit held the price of share sales still. Here sales follow the same path, and that path ends higher once fewer shares go to staff. With sale prices held, this model also gives +5.0%. The strict program stopped after its 14 rounds because the price path had not settled. I ran the same program with 50 rounds. It settles from round 16, and the figure is the same to a cent from round 20.
