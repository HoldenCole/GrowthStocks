# Skeptic review of TWST and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the DCF and five-year return for all three cases and matched the workbook, then raised 15 objections. Weighted value moved from $42.35 to $47.03 and the buy price from $31.76 to $35.27. The verdict did not change.

| | Bear | Base | Bull | Weighted | Buy below |
|---|---|---|---|---|---|
| Before | $7.94 (30%) | $39.27 (50%) | $101.64 (20%) | $42.35 | $31.76 |
| After | $8.16 (25%) | $44.33 (55%) | $103.01 (20%) | $47.03 | $35.27 |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | The AI account story left out what the finance chief said about repeat work | Right | I re-opened both transcripts. The memo now gives both halves of the quote. The large accounts are relabelled and the bear story rewritten. Bear odds fall from 30% to 25%, base rises from 50% to 55%. I did not go lower: no contract or concentration figure is disclosed |
| 2 | The growth needed is about 25%, not 27%, without a hidden cap | Right | My own rebuild gives 26.7% with the cap and 24.8% without. The memo says "about 25% to 27%" and the ReverseDCF tab names the cap |
| 3 | The base rate rested on Illumina alone | Right | DexCom added (28% a year, 20% margin). I also counted SEC filings: 21 of 2,051 cases grew 25% a year for ten years, or 1%. New BaseRates tab. New title |
| 4 | FY27 sat barely above guidance | Right on AI | The chief executive said they were "confident" of triple-digit growth in orders and revenue. AI in FY27 goes from $105M to $118M, and total sales from $564M to $577M. FY31 sales go from $1,062M to $1,105M. I left sales outside AI unchanged: no evidence points higher. A case with all sales 5% higher is shown ($52 weighted) |
| 5 | The $32 buy price is below any multiple the market offered; show the peer value and a range | Partly right | The memo gives the peer-median value ($63), last December's multiple (about 4.5 times sales) and a range of $35 to $46 for readers who trust peer multiples. I keep the 25% margin of safety for the main price. A recent market low is not evidence of value |
| 6 | Exit multiples are low against sales | Shown, not adopted | New PeerMultiples tab and a line in the memo: $10 / $58 / $131, weighted $61. I keep my multiples. The base one is already about 46 times EBITDA after stock pay |
| 7 | Discount rate is generous and thinly defended | Shown, rate kept | 9.5% gives $52 and 12% gives $41. The memo says a higher rate could be justified. I keep 10.5% because the three cases already carry the company risk |
| 8 | Stock pay assumes fewer grants without evidence | Right to flag, number kept | The memo now gives the size, the effect ($45 with three points more) and the February 2027 proxy as the test |
| 9 | Unvested awards charged twice | Right | The cost not yet charged ($80.3M and $28.6M) is now treated like an exercise price. Base-case shares fall by about 2.8M in the cash flow model, worth about $1 a share (my estimate) |
| 10 | Selling cost must do what Twist has never done | Fair, number kept | The memo states the full path (52% to 32% of sales) and a re-run with 8% growth in fixed cost ($44). Guidance for positive FY27 EBITDA supports the first year |
| 11 | Bear at 2.0 times sales is too severe | Disagree | Twist itself traded at about 1.2 times sales on 2 May 2023, with cash of $388M and growth above 20%. I keep 2.0, fix the pre-mortem to say "about two", and show 3.0 in the StressTests tab ($10.27 bear, $47.55 weighted) |
| 12 | GenScript growth compared over different periods | Right | The table shows all three Twist figures. "Growing faster" is gone from the five points |
| 13 | 4.7M awards and Natera at 15.3 times did not match the model | Right | Now 4.4M. The Natera sentence was cut from the memo. The SumOfParts tab uses 15.4 |
| 14 | Short interest, inventory and related-party sales missing | Right | All three added |
| 15 | Too much precision | Right | The memo opens with a range of $40 to $60 |

**Also added:** the "If the future arrives" section and Frontier tab. If Twist becomes as large as WuXi AppTec was in 2025, the shares would be worth about $626 in 2036, or $230 today. Today's price needs a 42% chance of that. I give it 5%, which lifts weighted value to $56 and the buy price to $42.

**Strongest argument against my verdict, which I accept as unresolved:** management says demand exceeds capacity, the largest accounts have moved to repeat work, and the capacity is funded. If FY31 buyers pay GenScript's present sales multiple in the bull case, the stock returns about 19% a year from here.

## 26 December 2026: sale multiples by one rule

The rule is in `shared/MODEL_GUIDE.md`. The inputs are in `data/processed/multiple_inputs.json`, written before the run. The ExitMultiple tab works them out live.

| EV / sales in FY31 | Bear | Base | Bull |
|---|---|---|---|
| Before | 2.0 | 5.31 (25x EBITDA) | 8.45 (30x EBITDA) |
| Formula alone | 2.23 | 4.18 | 5.86 |
| With the industry ratio (1.70, so 1.19 times) | 2.66 | 4.99 | 6.99 |

| Per share | Bear | Base | Bull | Weighted | Start buying | Buy more | Word |
|---|---|---|---|---|---|---|---|
| Before, at $124.91 | $8.16 | $44.33 | $103.01 | $47.03 | $50.19 to $68.22 | $37.64 to $50.19 | Avoid |
| Without the industry ratio, at $122.13 | $7.61 | $38.09 | $84.68 | $39.79 | $42.09 to $56.12 | $32.93 to $42.09 | Avoid |
| Now, at $122.13 | $8.60 | $41.73 | $92.35 | $43.57 | $45.98 to $61.31 | $35.03 to $45.98 | Avoid |
| Test: my own peer multiples | $7.08 | $43.17 | $102.27 | $45.97 | $48.45 to $64.60 | $36.36 to $48.45 | Avoid |

- **Margins.** Gross margin counts the full cost: labor, depreciation and stock pay. The base operating margin is 6% after stock pay in FY31, against -30% in FY26. It needs selling and overhead to fall from 66% to 42% of sales, stock pay included. Twist has never done that. A kind margin counts twice, in profit and in the multiple. At zero in the formula the base value falls by $2 and the bull by $10.
- **Peers.** Eight makers of laboratory tools and DNA, all from the Comps tab. Left out: Natera, Guardant Health and Tempus AI, which sell tests to patients. I had seen rough ratios for most of these names before I fixed the list. The middle hangs between two names: without GenScript it is 1.53, not 1.70, and the lift is 15%, not 19%.
- **Shares.** My base grew the count 1.14 times in five years. Twist's own record is 1.37 times. The base now reaches 1.3 times and the bull 1.2. New shares, stock pay included, go out at no more than the case is worth. That lowers the bear by about $1.10 and the base by about $1.45.
- **Bear against the record.** The bear is worth about 0.17 of today's price in five years. The worst quarter of past loss-makers this size kept 0.46, and of those above 20 times sales 0.07. Twist starts at 18 times.
- **Chance of losing half: about 35%.** From `shared/scripts/half.py`: 46% from my three cases, 21% from past companies of this kind. Above 20 times sales the record is 64%, and Twist is at 18.
- **Price of new shares, checked later the same day.** The guide now lets shares that fund a need sell on the market path. No case here needs money. I added the sales only to match the record of share growth, so they stay at the lower of that path and the case's worth. No change.
