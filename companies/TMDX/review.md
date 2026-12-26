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

## Correction of 26 December 2026: what a buyer pays in 2031

**Two steps. This table is the first. The industry ratio below is the second, and the live numbers are those of the second.**

Not a new review. A study of 2,334 past prices (screen/frontier/multiples.md, section 8) gave all models one rule for the 2031 sale multiple. A second reader will value any Start buying result again.

| Per share, US$ | Before | After |
|---|---|---|
| Price | 98.80 (24 December) | 98.80 |
| Sale multiples 2031, times sales, bear / base / bull | 1.00 / 3.65 / 6.04 | 2.08 / 4.78 / 6.79 |
| Sale multiples 2036 | 1.00 / 3.21 / 4.53 | 2.04 / 4.65 / 5.97 |
| Diluted shares in 2031 against today | 1.41 / 1.08 / 1.15 | 1.20 / 1.25 / 1.20 |
| Bear / base / bull value | 5.49 / 72.95 / 175.98 | 12.13 / 85.39 / 188.02 |
| Weighted value | 69.34 | 79.25 |
| Start buying | 62.35 to 83.13 | 71.25 to 95.25 |
| Buy more | 46.84 to 62.35 | 53.44 to 71.25 |
| Strict test, start buying | 51.29 to 68.54: too dear | 62.19 to 83.42: Watch |
| Word | Watch | Watch, 4% above the range |
| After a good 2027 guide / a weaker one, start buying | 83 to 110 / 27 to 36 | 92 to 123 / 34 to 47 |

**How each was set.** By the formula, from each case's own growth in 2031 and 2032, gross margin and operating margin. The inputs were written before the run, in `data/processed/multiple_inputs.json`. The ExitCheck tab works the formula live and checks it. No exception: I found no fact that three listed companies share and that growth and margins do not show.

**What follows from it.** Two older rules depend on the case's own price. Base now stands near $112 on 1 June 2028, above $94, so its notes turn into shares and the second loan of $200M is gone. If they took cash, the value would be 79.7. The bear issues fewer shares for stock pay, because its price is higher; I had expected 1.41 to stay and corrected the inputs file after the first run.

**Shares.** The count grew 1.25 times from October 2021 to November 2026 (10-Q cover pages). Base follows that, bull and bear reach 1.20. New shares are sold in 2029 to 2031 at the case's own price. Effect with the notes: -0.10.

**Own peers.** 1.59 / 4.68 / 7.43 times sales. Value 80.1, start 71.9 to 96.3: Watch, the same word.

**Are the margins sound?** By definition yes: gross margin is on full cost and operating margin is after stock pay and depreciation. By level they are kind. Among US companies outside drugs with similar growth, size and gross margin, 30% reached my base margin of 19.8% and 23% my bull margin of 25.9%. The middle ones earned 14.2% and 15.2%. With 14.2% in base the value is 74.8 (Watch). With both it is 63.7 (Avoid). I did not change them.

**Where the rule may be wrong here.** The bear. It ends 2031 at 30% of today's price, and the worst 40% of past companies with profits kept 77% on average. The reason is bear sales, a fifth lower in 2031, not the multiple. A milder bear that keeps 58% gives 85.4 and Start buying, up to 102.6. The kind margins push the other way by about as much. I see no clear error in either direction.

### Second step, same day: the industry ratio

The rule gained one more input: how companies of the same business sell today against the formula. It counts to the power one third, because only part of a gap lasts. The peers are the 17 US device makers that the ExitCheck tab has named since 24 December. I wrote the list down before I saw any ratio. None makes organ machines, because no other listed US company does. Their middle ratio is 0.87 (`data/processed/industry_peers.csv`), so every multiple is taken times 0.95. The range is wide, from 0.42 (Inspire) to 2.65 (Glaukos), and the evidence for the rule is thin.

| Per share, US$ | Without the ratio | With it: live |
|---|---|---|
| Sale multiples 2031, times sales, bear / base / bull | 2.08 / 4.78 / 6.79 | 1.98 / 4.56 / 6.47 |
| Sale multiples 2036 | 2.04 / 4.65 / 5.97 | 1.95 / 4.43 / 5.69 |
| Bear / base / bull value | 12.13 / 85.39 / 188.02 | 11.61 / 82.70 / 182.76 |
| Weighted value | 79.25 | 76.86 |
| Start buying | 71.25 to 95.25 | 69.07 to 92.10 |
| Buy more | 53.44 to 71.25 | 51.93 to 69.07 |
| Strict test, start buying | 62.19 to 83.42: Watch | 60.33 to 80.56: Watch, 23% above |
| Word | Watch | Watch, 7% above the range |
| After a good 2027 guide / a weaker one, start buying | 92 to 123 / 34 to 47 | 89 to 119 / 33 to 45 |

- **Own peers' multiples:** unchanged by this step, value 80.1, start 71.9 to 96.3, Watch.
- **Margins again:** with 14.2% in base the value is 72.4 (Watch), and with 15.2% in bull too it is 61.6 (Avoid).
- **Notes:** base stands near $107 on 1 June 2028, still above $94, so they still turn into shares: 4.28M, not 4.09M.
- **Shares:** the count still grows 1.20 / 1.25 / 1.20 times. A lower price makes stock pay cost more shares, so 0.04M and 0.80M a year are sold in bear and base, not 0.11M and 0.88M.
- **Words that moved in the what-if list:** liver share of 65% now gives Watch, not Start buying. A small Europe now gives Avoid, not Watch. The milder bear keeps 55% of the price and still gives Start buying (82.8, up to 99.2).

Older tables above show the numbers of their own day.

## Second review, 26 December 2026

A second reader valued the company alone ($90) and then tested the model. They would sign $82, start buying $73 to $98: Watch by 1%, "close to a coin toss". Full text: `data/skeptic2_raw.md`. All inputs were written in `data/spot_check.md` part 9 before one run. What came out is kept, though it is higher than the reader's figure.

| Per share, US$ | Before | After: live |
|---|---|---|
| Case odds | 42 / 34 / 24 | 32 / 36 / 32 |
| Sale multiples 2031, times sales | 1.98 / 4.56 / 6.47 | 2.59 / 4.38 / 6.08 |
| Bear / base / bull value | 11.61 / 82.70 / 182.76 | 26.27 / 77.24 / 165.76 |
| Weighted value | 76.86 | 89.25 |
| Start buying | 69.07 to 92.10 | 80.20 to 106.93 |
| Buy more | 51.93 to 69.07 | 60.31 to 80.20 |
| Strict test, start buying | 60.33 to 80.56: Watch, by 23% | 73.38 to 97.84: Watch, by 1% |
| Word | Watch, 7% above the range | **Start buying, 8% below the top** |
| After a good 2027 guide / a weaker one | 89 to 119 / 33 to 45 | 90 to 121 / 59 to 78 |
| Chance of a good guide | 63% | 68% |
| Chance of losing half in five years | 10%, by hand | 15%, by the shared sum |

| # | Point | Verdict | What I did | Effect on the weighted value, one at a time |
|---|---|---|---|---|
| 1 | The bear is too dark | Right | Liver share stays at 46%, price and bundle hold, costs no longer fall after 2031. It keeps 52% of the price, was 29%. I found no sourced fact for worse. Fewer donors, the planes and the $76M lawsuit stay | +4.9 |
| 2 | Margins are kind | Right | 18% in base and 23% in bull, by higher selling and administration cost | -5.7 |
| 3 | The odds method is unsound | Right | One count of 145 starts with a gross margin of 40% or more, each sorted by its own growth and margin together. It gives 32 / 36 / 32, not the reader's 36 / 40 / 24 | +12.2 |
| 4 | Integer and Penumbra carry deal prices | Right | Out. 15 peers, middle ratio 0.86, factor still 0.95 | About 0 |
| 5 | The fall after a weak guide is too steep | Right | Chances 50 / 68 / 85% by case. The weak range now ends at 78, not 45. The reader expected 54 to 73 and 83 to 111. Mine are higher because of the odds | 0 |
| 6 | Say when the odds rule was written | Right | The memo dates all three rules | 0 |

**The word rests on the odds, and that choice was not blind.** When I wrote the rule I knew two earlier values, the reader's count and that $82.50 is the line. I did not know what the rule would give. With the reader's odds the value is $80.1, the range ends at $96 and the word is Watch. Five points moved from bull to bear do the same.

**Checks made after the result.** Without drug makers the count gives 31 / 38 / 31. With a starting margin of 5% to 20% and no drug makers 37 / 31 / 33, on 48 starts. The plain average of the past companies, with growth held at 20.7% a year, equals my three cases at my odds. Held at 18.1% it lies between mine and the reader's.

**A side effect to know.** The milder bear had a better product price than base from 2029, so I gave it the base price path. The new trial odds and this moved the cuts of the count by 1%. Counted again it would be 32 / 35 / 33. I kept the count as made.

**The strongest argument against my verdict now.** The strict test, the second reader's odds and both of my older odds rules all say Watch. Only my newest rule and the first reviewer's odds say Start buying. The word is a small first position at most, and the February guide could make it Avoid.

## Event ranges in the money of the event day, 26 December 2026

- **What changed.** `sensitivity.py` now also writes the ranges after the first 2027 guide in the money of 28 February 2027. Good guide: $90.5 to $120.6 becomes $92.1 to $122.7. Weak guide: $58.6 to $78.2 becomes $59.6 to $79.6. Value, start range and the word Start buying did not change.
- **Why.** The price is compared with the range on that day (`shared/MODEL_GUIDE.md`). At today's price a weak guide now means Watch, not Avoid, but by less than $1: Avoid starts at about $99.50 and the price is $98.80. This replaces the last line of the section above.
