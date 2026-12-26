# TMDX second independent review (raw notes)

## Step 1. My own value, written 2026-12-26 01:59 UTC, before opening the model, memo, review or results

Sources opened today: SEC company facts and filing list (data.sec.gov), 10-Q notes R17 and R20 (filed 5 Nov 2026), transcripts of Q2 2026, Q3 2026, Piper and Stifel (stockanalysis.com), data/research.md, facts.csv, peer pages in data/raw.

| 2031 | Bear | Base | Bull |
|---|---|---|---|
| US liver pool x share | 11,300 x 48% | 12,300 x 58% | 12,800 x 69% |
| US heart pool x share | 4,400 x 19% | 4,650 x 32% | 4,900 x 48% |
| US lung pool x share | 3,300 x 2% | 3,450 x 11% | 3,700 x 24% |
| US cases (heart, liver, lung) | 6,330 | 9,000 | 12,070 |
| Sales per case, $k | 114 | 123 | 126 |
| Kidney cases x $k | 0 | 300 x 60 | 2,500 x 63 |
| Outside US + PAD, other, $M | 105 | 160 | 290 |
| Sales, $M (growth a year from 769) | 826 (1.4%) | 1,285 (10.8%) | 1,969 (20.7%) |
| Reported operating margin | 12% | 20% | 26.5% |
| Buyer pays, x operating profit | 16 | 20 | 23 |
| Net cash after building, notes and loan, $M | -245 | 325 | 875 |
| Shares, M | 41.5 | 40.3 | 39.5 |
| Price a share 2031 | 32 | 136 | 326 |
| Today at 11% a year | 19 | 81 | 193 |

Odds 30/45/25: 2031 mean 152, worth **about $90** today at 11%; expected return 9.0% a year from $98.80.
Other odds tried at the same time: 25/50/25 gives 93; 32/48/20 gives 83; 35/45/20 gives 82.
A 100,000-run draw on the same drivers (narrower, no fat bull tail): 2031 mean 122, median 111, middle half 74 to 158, worth 72 today.
**Own value: $90, range $72 to $105.** My bear 2031 price is 33% of today's price.

## Step 2. Test of the model (after step 1; scratch copy only, nothing in the folder changed)

The copy reproduces 11.61 / 82.70 / 182.76 and 76.9 exactly. My step 1 value at the model's 10% rate would be 94, not 90. The model pays less because 42.5% of its value is cash flow ($58 in base).

### 1. Case odds: the method is not sound, but the size of the error is modest
- **Known before?** Half true. The rule was written before the count by profit was seen. But it is the second rule. It came after the first value ($73.60), after the reviewer's $80, and after the count by sales had been seen (spot_check.md 7.1 says so).
- **Fault.** It averages two separate counts of the same companies: by sales (26/34/40) and by profit (58/34/8). A fast grower with thin profit is then half bull and half bear. The sale formula gives it a middle value.
- **Bear label.** Companies in the profit count's bear group grew 2.6% a year in the middle. The bear case they are used for shrinks 4.6% a year.
- **Better: value each past company on its own growth and own margin together, then average.** No case odds needed. Same list, same 2027 weights, purchases taken off, same formula with the 0.87 ratio, TransMedics' gross margin, cash-flow half included. Growth capped at 20.7% a year because organs are limited.

| Companies used | Starts | Value, $ | 80% range |
|---|---|---|---|
| All | 463 | 70 | 64 to 76 |
| Starting margin 5% to 20% | 205 | 72 | 64 to 78 |
| Gross margin 40% or more | 198 | 79 | 69 to 88 |
| Gross margin 45% to 75% | 145 | 84 | 73 to 94 |
| Gross margin 45% to 75%, starting margin 5% to 20% (closest) | 49 | 82 | 66 to 98 |
| Same, starting margin 5% or more | 78 | 93 | 79 to 111 |

- Growth cap 18.1%: 5 to 8 lower. Write-downs added back at 2 points of margin: 4 to 6 higher. One point a year off for deals paid in shares: about 3 lower. Weaker 2027 weights (25/40/35): about 6 lower.
- **Middle: about $80, range $70 to $93.** Start buying needs $82.3. So the record puts the price on the line.
- Matched to the three cases as they stand, the 40% group gives about 35/46/19. I would use **36/40/24**. All of this is approximate: my map from sales and margin to value is fitted to the three cases.

### 2. The bear: too dark
- 2031 price $28, 0.29 of today. Sales fall 21% from 2026 and the margin is 4%.
- Companies with profits, 5-year worth of the worst 42%, from the project's own case file: 0.61 (all 515), 0.65 (3 to 9 times sales, worth $1B to $10B, 224), 0.65 (131 device rows), 0.51 (87 device rows, starts 2017 to 2021). In a market that rises less, about 0.5. A worth near 0.3 is much deeper than the average of the worst 42%.
- For a darker bear: donors down 6% in Q3 2026, OrganOx with a rich owner and flights, one bundling claim in discovery, Medicare checks from October 2028, $460M of notes. These are real, but the bear makes them all happen together. The 10-Q gives no loss estimate for the lawsuit.
- Against: liver sales up 39% in Q3 on 6% fewer donors; liver share "mid to high 40%s"; three first guides beaten.
- The modeler's own milder bear (share 46%, prices hold, sales $748M, margin 14%) is 0.55 of the price and worth $26. That is the fair one. It alone: 82.8, top 99.2, **Start buying by $0.40**.

### 3. Margins: kind, but not by as much as "middle margins" says
- Record: 8.5% (2024), 18.0% (2025), 11.9% last four quarters. Guide 12.5% to 14%. Long-term "at or near 30%", no date. Brokers 19.6% in 2029.
- Past companies with gross margin 40% to 80% and a starting margin of 5% or more: base growth band, middle 15%, upper quarter 22%, 31% reached 19.8% (29 rows). Bull band, middle 17.5%, upper quarter 26%, 27% reached 25.9% (37 rows).
- 14.2% for base is too harsh: it earned 18% on half the sales. Base also has 17.6% in 2029, under the brokers. I would use **18% in base and 23% in bull**. Effect -4.5.

### 4. Which error is larger

| Change, one at a time | Weighted | Top of start range |
|---|---|---|
| As it stands | 76.9 | 92.1 |
| Milder bear | 82.8 (+5.9) | 99.2 |
| Odds 36/40/24 | 81.1 (+4.2) | 97.1 |
| Margins 18% and 23% | 72.4 (-4.5) | 87.0 |
| Milder bear and odds | 86.2 | 103.2 |
| **All three** | **81.6 (+4.7)** | **97.9** |
| All three, odds 35/40/25 | 83.0 | 99.6 |
| All three, odds 38/38/24 | 80.5 | 96.7 |
| All three, margins 17% and 21% | 78.6 | 94.5 |
| All three, margins 14.2% and 15.2% | 70.2 | 85.0 |

The low errors are larger than the high one. The fair mix ends $0.90 under the price. The direct count, which does not use the case odds, says the same.

### 5. Industry ratio
- Fair as a list of device makers, but two names are wrong today. **Integer** was taken private by KKR on 17 November 2026 (raw/overview_ITGR.html). **Penumbra** trades at a deal price: the EU cleared Boston Scientific's purchase on 18 December 2026 (raw/overview_PEN.html). Their ratios are 1.50 and 1.41. Without both the middle is 0.86, not 0.87: under $0.20. TransMedics itself sells at about 0.9 of the formula. Keep 0.95.
- Base is sold at 23 times operating profit. Six profitable peers have a middle near 24 (Edwards, Globus, Haemonetics, LivaNova, LeMaitre, Merit). Fair.

### 6. The February guide
- 60% to 65% is believable. For: the chief executive said "20%-25%" for the first guide (Stifel). The 2026 guide's middle ($742M) stood 2.5% above the broker figure then ($723.8M, search extract only, page would not open). The same gap on $906M is $929M. Against: brokers stayed at $906M after he spoke, and the top one is at $935M.
- **The fall after a weak guide is too steep.** The current file has 33 to 45 (34 to 47 is the earlier run). It takes value from 77 to 37, down 52%. A guide of $906M, what brokers expect now, would count as weak.
- Past bad days: -30% on 29 October 2024, -23% on 6 May 2026 (FMP daily closes). Past companies in the 40% gross margin group whose next year grew 10% to 15% average $53, 15% to 20% $86, over 20% $97.
- Cause: the chances 40/70/95 leave the bull only 5% after a weak guide. With 50/68/85, odds 36/40/24, milder bear and margins 18%/23%: chance 66%, **good 83 to 111, weak 54 to 73**.

## What I would sign
- From scratch: **$90** (72 to 105), written 01:59 UTC before opening the model.
- Weighted **$82**, fair range $70 to $93. **Start buying $73 to $98. Buy more $55 to $73.**
- Word: **Watch, by about 1%. About 55% sure.** It is close to a coin toss with Start buying. It is not Avoid: about 10% likely.
- The memo must say it is a tie, and that a price of $97 or a guide of $924M or more makes it Start buying.

## To fix before it is shown, by effect on weighted value
1. Bear: use the milder one or explain with facts why 0.29 is right. **+5.9**
2. Margins: 18% base, 23% bull. **-4.5**
3. Odds: drop the average of two counts, value growth and margin together; about 36/40/24. **+4.2**
4. Event: weak range 54 to 73, not 33 to 45; good 83 to 111. 0 on today's value, about +$20 to $28 on the weak range.
5. Peers: take out Integer and Penumbra. Under -0.2.
6. Memo: say the odds rule was the second one, written after the first value was known. 0

Not confirmed: 2026 donor counts from the registry (search found none), OrganOx's US share, the court order itself (I read the 10-Q note only), the $723.8M broker figure at its page.

Links opened 26 December 2026: https://data.sec.gov/api/xbrl/companyfacts/CIK0001756262.json ; https://data.sec.gov/submissions/CIK0001756262.json ; https://www.sec.gov/Archives/edgar/data/1756262/000119312526449827/R17.htm and R20.htm (10-Q, 5 November 2026) ; https://stockanalysis.com/stocks/tmdx/transcripts/723973-q3-2026/ (5 November 2026) ; 661016-q2-2026 (4 August 2026) ; 788425-stifel (10 November 2026) ; 788447-piper-sandler (1 December 2026). Prices: FMP daily closes.
