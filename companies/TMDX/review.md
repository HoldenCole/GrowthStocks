# Skeptic review of TMDX and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They raised 15 objections and would sign Watch once the first four were fixed. I checked each one at source. The signal stays **Watch**, with a lower value.

| Per share, US$ | Before | After |
|---|---|---|
| Bear / base / bull value | 8.63 / 71.75 / 167.52 | 5.49 / 72.95 / 175.98 |
| Case odds | 35 / 40 / 25 | 42 / 34 / 24 |
| Weighted value | 73.60 | 69.34 |
| Start buying | 65.93 to 88.93 | 62.35 to 83.13 |
| Buy more | 49.45 to 65.93 | 46.84 to 62.35 |
| Strict test, start buying | 56.72 to 75.69 | 51.29 to 68.54 |
| Weighted return a year, 5 / 10 years | 5% / 7% | 4% / 6% |
| After a good 2027 guide: value, start buying | 114, 102 to 138 (29% chance) | 92, 83 to 110 (63% chance) |
| After a weaker guide | 57, 51 to 69 | 30, 27 to 36 |

The very first run gave 76.54, also Watch. Every input was written with its reason in `data/spot_check.md` part 7 before the model was run again.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The 29% chance of a good guide contradicts management | Right, my error | Read the talks again. The chief executive named 20% to 25% for the first guide. The guides for 2025 and 2026 were both set at exactly that range. Against it: "conservative", weak October. 40 / 70 / 95% by case. The two results average back to 69.34 | Chance 29% to 63% |
| 2 | The odds rest on a guess and leave out the dropouts | Right | One written rule on the reviewer's list, which I reused. Bankrupt = bear, takeovers at their growth to the sale, bought sales off at 3 times, weighted by what 2027 may bring. I added a count by profit, because a case also needs a margin. The organ limit is counted once, in sales | Sales 26 / 34 / 40, profit 58 / 34 / 8, average 42 / 34 / 24. Weighted -5.8 |
| 3 | The bundling ruling is missing | Right, my error | Read the 50-page order. One claim survives: that the chief executive falsely denied forcing hospitals to buy flights and surgeons with the machine. The other four groups were thrown out. A fifth of those sales now goes in bear, 30% in every case is a flip line, and it is the first sell trigger | Bear -1.6. Flip line: 59, Avoid |
| 4 | Weighted sales sit below the brokers | Right | Table in the memo with base, weighted, average and lowest broker. Bear starts later (2027 sales 790 to 814). I stay below the lowest broker for 2027 to 2029 because 42% goes to a case that no broker publishes. Labels in the Guidance tab corrected | Weighted sales 2027 to 2029: 887 / 937 / 945. Lowest broker: 888 / 985 / 1,106 |
| 5 | The notes story does not hold in base | Right, my error | Each case now follows its own value line from 2028. Base stands near $89 on 1 June 2028, so holders want cash. A second loan of $200M. Table by date | Cash at end 2028 in base: 304. If they converted: 69.0 |
| 6 | Sale odds of 10% are low | Half right | 15%, not 20% or 23%: the two natural buyers own rivals | +1.5 |
| 7 | FDA record: 111 of 136, not 104 | Right, my error | Same figure as companies/XVIVO | +0.8, with the split by case |
| 8 | TMDX and XVIVO disagree | Right | List below. The memo says that both bulls cannot come true | No change in value |
| 9 | Fuel charge; Medicare only in bear | Right | Flight sales do include it, size unknown. About 4% off per case. Base takes a 2% price cut in 2029 | -0.5 and -0.7 |
| 10 | Bear pays nothing for the business | Right | Said in the memo. Bear kept severe, a milder one shown | Milder bear: +3 |
| 11 | Say what the exit means | Right | Base is sold at 28 times 2031 earnings. Cash flow alone gives 56 and Avoid | Shown |
| 12 | The strict word is not robust | Half right | Table of four odds sets by both methods. At my new odds the strict test says too dear half linked as well | Half linked 57 to 76 |
| 13 | Borderline name | Right | Said plainly: bull 18% passes the 15% test, base 9% fails | Shown |
| 14 | The accusations are thin | Right | Company's reply quoted from the order. No open inquiry found | Text |
| 15 | First run and later steps are hidden | Right | Third paragraph of the memo | Text |

## The signal at each set of odds

| Odds | Published: weighted, start buying | Strict: weighted, start buying |
|---|---|---|
| Mine, 42 / 34 / 24 | 69.3, 62 to 83: Watch | 57.0, 51 to 69: too dear |
| Reviewer, 32 / 40 / 28 | 80.2, 72 to 96: Watch | 68.5, 62 to 82: Watch |
| First draft, 35 / 40 / 25 | 75.1, 68 to 90: Watch | 63.5, 57 to 76: too dear |
| First draft without its guess, 29 / 41 / 30 | 84.3, 76 to 101: Start buying | 72.8, 66 to 87: Watch |
| My rule, gross margin of 40% or more, 40 / 30 / 30 | 76.9, 69 to 92: Watch | 63.6, 57 to 76: too dear |

## Where this model and companies/XVIVO disagree

| Number | TMDX base | XVIVO base | Better source |
|---|---|---|---|
| US hearts 2025 | 4,646 (company call) | about 4,590 (search summary) | TMDX, though a transcript. Both should be replaced by the registry count |
| US hearts 2027 / 2031 / 2036 | 4,520 / 4,722 / 5,048 | 4,720 / 5,109 / 5,641 | TMDX. It builds hearts from donors, who fell 2.5% in 2025 and about 6% in Q3 2026. XVIVO grows 2% a year from the 2025 level |
| US livers 2027 / 2031 / 2036 | 11,970 / 12,852 / 13,985, deceased donors only | 12,900 / 14,239 / 16,110, all donors | TMDX for growth. Add about 700 living donors (709 in 2025) for a like count: about 14,700 in 2036. XVIVO uses one path in all three cases |
| US lungs | 3,229 in 2027, 3,376 in 2031 | World figure only, +4% a year from 8,940; its note has US lungs up about 3% in 2025 and down 9% to mid November 2026 | XVIVO for the 2026 fact, TMDX for the link to donors |
| US donors | 15,750 / 16,227 / 17,055 | No own path in base | TMDX (UNOS release, Strata call) |
| Share of US livers pumped, 2023 | TransMedics alone 17% | All machines 15.5% | TMDX. It follows from filed sales over the price per case. A study that ends in 2023 may miss the late growth |
| US heart price | $69,200 for the set, about $120,000 with service | $65,000 for the TransMedics set; $40,000 for XVIVO's box | TMDX for its own price: filed sales over reported cases |
| Share of US hearts in 2036, bull | 56% if the trial wins | 27% | They cannot both hold once Paragonix's 27% is added (110%). The two base cases fit |

## What moved the value most

1. Case odds: -5.8.
2. A sale at 15% in place of 10%: +1.5.
3. The FDA record and the matching trial odds: +0.8.

## Changed after seeing a result

- **Model:** nothing by choice. The first pass gave 69.52. The written rules for exit multiples, terminal margin and price path then ran until they settled at 69.34.
- **Odds:** I had seen the reviewer's counts by sales growth when I wrote the rule. I had not seen the count by profit. Checks run afterwards suggest the rule leans a little low: companies with high gross margins give 40 / 30 / 30. I kept the rule as written.
- **Cuts:** the rule fixed them at 3.1% and 13.7% growth. The revised cases put the halfway points at 2.3% and 13.6%. With those the odds would be 41 / 35 / 24, worth about $0.70 more. Not changed.

## What I rejected

- **The reviewer's odds, 32 / 40 / 28.** They count sales growth only. My bull also needs a 26% margin in 2031, and only 8% of similar companies made that much profit.
- **A sale at 20% or more.** See line 6.
- **New trial odds before the FDA step.** No new facts.

## Not confirmed

The size of the fuel charge. How much service would be lost without the bundle. The final trial designs. The letter from Congress and the Scorpion report, which I know only through the court order and the press. Call transcripts are third-party copies. The reviewer's list of companies was reused, with sample checks only.

## The strongest argument against my verdict

A 42% chance of losing 94% is harsh for a profitable company that beats its own guides. The profit count that puts it there includes one-off write-downs and many businesses with thin margins. If the count by sales is the better guide, the value is $97 and this is Start buying. On the other side, the strict test says too dear, and one ruling on the bundle would take the value to $59.
