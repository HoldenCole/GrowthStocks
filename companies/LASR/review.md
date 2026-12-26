# Skeptic review of LASR and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base-case DCF and five-year return independently and matched the workbook, then raised 15 objections. I checked each one. Weighted value moved from $18.04 to $19.73 and the buy price from $13.53 to $14.80. The verdict stays Avoid at $42.95.

| Per share | Bear | Base | Bull | Weighted | Buy below |
|---|---|---|---|---|---|
| Before | $4.69 (35%) | $18.07 (45%) | $41.32 (20%) | $18.04 | $13.53 |
| After | $6.56 (35%) | $19.59 (50%) | $50.90 (15%) | $19.73 | $14.80 |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | Bear is worth less than the cash | Right | The bear DCF let ten years of losses run and nobody acted. It now has no weight. Half the bear value is a sale at the end of 2028 for one times sales plus cash ($7.70), half the year-five exit ($5.43). Bear moves from $4.69 to $6.56. I did not go to the reader's $8.70 to $9.90, because the bear business still burns through its margin and buyers would wait |
| 2 | The 2028 fielding date is missing | Right | I reopened the call. The CEO said the Department of War "has discussed plans to move the Joint Laser Weapon System, or JLWS, towards fielding in 2028". The quote is in the dossier and the point is in the memo. Follow-on production now starts in FY30 in the base (was FY31), two years after the target, because the published plan to FY31 has no purchase money. The bull is on time, with production from FY29 (was FY30). Starting the base two years earlier still adds only $0.70 |
| 3 | FY27 defence products start below the current run rate | Right | Other defence hardware in FY27 goes from $89M to $100M, against a Q4 rate of $108M. I stay a little under because the CFO would not comment on later 2027. Q4 itself stays at the middle of guidance. Base revenue FY27 moves from $373M to $381M |
| 4 | The gap to consensus is never priced | Right | Two rerun rows added. Consensus revenue through 2030 lifts the base to $25.28. Adding 20x and 28x exits and a 10% rate gives $30.35 base and $27.13 weighted. Both are in the memo |
| 5 | DCF and exit contradict each other | Right on disclosure, weights kept | The memo now shows both and gives the base as a range of $15.73 to $23. It says the exit multiple is generous and the DCF strict. I keep equal weights because the errors run in opposite directions |
| 6 | "At most $345M" is not a maximum | Right, an error | Now a range of about $380M to $530M, using 51% and 74% shares, with the funded $44M on top and money for another Navy laser taken out. The Programmes tab shows both ends. The base books 53% to 75% of it, not 82% |
| 7 | Stock comp counted twice | Right, an error. One part rejected | Unvested awards are now counted by the treasury stock method, net of the $61.4M still to be charged. Shares fall from 63.4M to 62.0M. All later stock comp issues new shares. I rejected lower payouts: the 2024 and 2025 grants started near $12.78 and $11.67, so they would still be well ahead at my weighted value |
| 8 | The "26 systems" figure is not on the cited page | Citation wrong, number kept | The figure comes from Defence Blog, citing Laser Wars. I could read it only as a search extract. The source is fixed, and the inputs now show a range of $10M to $19M a system for 24 to 48 systems. The memo lists it as unverified. My price input does not change |
| 9 | Reverse DCF compares unlike things | Right, an error | It now compares only laser weapon revenue ($2.1B of the $2.3B needed) with a low market forecast (about $5B in 2036) and a wide one (about $23B). It shows nLIGHT's 38% a year defence growth, and gives a base rate for each size group |
| 10 | "The mix is turning" is one-sided | Right | The memo now gives the record Q4 implied by guidance, the rise in customer advances and the CFO's view of backlog. Product cost inputs stay: 42% product margin in FY27 fits "north of 40%" |
| 11 | "$0.50 if every option is exercised" misleads | Right | Replaced by options and production both certain: +$2.70 |
| 12 | Stock comp falls too far | Partly right | Stock comp now ends at 6.4% of revenue, not 5.2%, and grows in dollars after FY28. I rejected an 8% floor: AeroVironment pays about 2%. The floor would cost $0.14 on the base |
| 13 | The bull is an expected value, not a bull | Right | Every bull event now happens, on time, and nLIGHT wins 45% of other orders. Bull revenue in FY31 is $1.2B and value rises from $41 to $51, above the price. A fuller success is less likely, so its odds fall from 20% to 15%. At 20% the weighted value is $21.30 |
| 14 | The best argument for the verdict is missing | Right | It is now point 1: about 13 times next year's sales for the defence products, against 9 times for Karman. It was 14 before the higher FY27 revenue |
| 15 | A German naval laser award is missing | Right, and I had missed more | Added Rheinmetall and MBDA. I also found $405M and more than $50M of foreign orders for AeroVironment. The order market is larger (FY30: $300M of laser content, was $200M). nLIGHT won none of it, so its base share falls from 25% to 20% |

**Also added:** the "laser weapons become standard kit" case. It needs $3.3B of revenue in 2036 and gives $233 a share. Today's price needs about a 37% chance of it. I give it 7%, which lifts the weighted value to $24.09 and the buy price to $18.06.

**The reader's own range** was $20 to $23 weighted and a buy price of $15 to $17. I land just under both. I did not close the gap, because no evidence supports a further change.

**Strongest argument against my verdict, which I accept as unresolved:** only two vendors were chosen, nLIGHT holds 74% of the ceiling, the Pentagon talks of fielding in 2028, and the Army is closing its rival programme. If production orders come in 2028, the stock could rise long before cash flow shows it. It closed near $85 in May on less. Avoid means do not own it at this price. It does not mean short it.

## 26 December 2026: sale multiples by one rule

The rule is in `shared/MODEL_GUIDE.md`. The inputs are in `data/processed/multiple_inputs.json`, written before the run. The ExitMultiple tab works them out live.

| EV / sales | Bear 2031 | Bear sale, end 2028 | Base 2031 | Bull 2031 |
|---|---|---|---|---|
| Before | 1.0 | 1.0 | 3.67 (16x EBITDA) | 5.21 (22x EBITDA) |
| Formula alone | 1.51 | 1.03 | 2.88 | 3.99 |
| With the industry ratio (1.02) | 1.52 | 1.04 | 2.90 | 4.02 |

| Per share | Bear | Base | Bull | Weighted | Start buying | Buy more | Word |
|---|---|---|---|---|---|---|---|
| Before, at $42.95 | $6.56 | $19.59 | $50.90 | $19.73 | $21.11 to $28.15 | $16.54 to $21.11 | Avoid |
| Without the industry ratio, at $42.23 | $6.57 | $17.22 | $44.16 | $17.53 | $18.56 to $24.74 | $15.20 to $18.56 | Avoid |
| Now, at $42.23 | $6.60 | $17.26 | $44.32 | $17.59 | $18.61 to $24.82 | $15.24 to $18.61 | Avoid |
| Test: my own peer multiples | $5.95 | $19.11 | $50.55 | $19.22 | $20.28 to $27.04 | $16.11 to $20.28 | Avoid |

- **Margins.** Gross margin counts the full cost: labor, plant depreciation and stock pay. The base operating margin is 13% after stock pay in 2031. Today it is about -3% before restructuring. A kind margin counts twice, in profit and in the multiple. At zero in the formula the base multiple falls to 2.3 and the base value by $1.20.
- **Shares.** My base grew the count 1.15 times in five years. nLIGHT's own record is 1.33 times. The base now reaches 1.3 times and the bull 1.2. New shares, stock pay included, go out at no more than the case is worth. That lowers the bear and the base by about $0.60 each.
- **Bear against the record.** The bear is worth about 0.24 of today's price in five years. The worst third of past loss-makers of this size kept 0.59. I leave it: nLIGHT's own sales fell 26% from 2021 to 2024, and the shares start at over seven times sales.
- **Chance of losing half: about 35%.** From `shared/scripts/half.py`: 47% from my three cases, 21% from past companies of this kind.
- **Peers.** The eleven are all the names in the Comps tab. I had seen rough ratios for nine of them before I fixed the list, so I took them all.
- **Price of new shares, checked later the same day.** The guide now lets shares that fund a need sell on the market path. No case here needs money. I added the sales only to match the record of share growth, so they stay at the lower of that path and the case's worth. No change.

## Price of stock pay, 26 December 2026

- **What changed.** Stock pay now goes out at the market path, not at the lower of that path and the case's worth. `path.py` solves it and the NewShares tab checks it. The weighted value goes from $17.59 to $18.03 and the start range from $18.61 to $24.82 up to $18.98 to $25.30. Bear $6.60 to $7.36, base $17.26 to $17.61, bull unchanged. The word stays Avoid.
- **Why.** Staff get shares at the market price of the day (`shared/MODEL_GUIDE.md`, point 6c). Sales to investors keep their dollars and their rule. The base count now ends at 1.25 times, not 1.30, because less stock is needed for the same pay. I did not add sales to make up for it.
