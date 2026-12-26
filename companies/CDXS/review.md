# Codexis (CDXS): one review and what changed, 26 December 2026

One reader tested the first version ([data/skeptic_raw.md](data/skeptic_raw.md)). The sums were right. Some facts were missing, three pages were cited wrongly, and some judgments were too kind. I checked the disputed facts at their source, wrote every input down in `data/processed/inputs_log.md` (part 7), and ran once. **The word stays Watch, but for another reason. It now rests on the first ECO deal, and no longer on price or on the big idea.**

| Dollars a share | Before | After | Reader |
|---|---|---|---|
| Odds, bear / base / bull | 42 / 42 / 16 | 44 / 42 / 14 | 44 / 42 / 14 |
| Value, bear / base / bull | 0.18 / 0.44 / 2.60 | 0.18 / 0.43 / 2.57 | 0.18 / 0.49 / 2.57 |
| Weighted, big idea out / in | 0.67 / 0.84 | 0.62 / 0.79 | 0.64 / 0.81 |
| Start buying | 0.73 to 1.06 | 0.69 to 0.99 | 0.71 to 1.02 |
| Word on price alone, idea in / out | Watch / Watch by a cent | Watch / Avoid | Watch, 65% sure |
| Stricter test: top, word | 0.90, Watch by half a cent | 0.86, Avoid | Avoid without the idea |

**Without the big idea the price alone no longer says Watch.** The top is $0.82, and Watch would end at $1.03. Before the review it held by one cent. A signed ECO deal lifts the range to $1.05 to $1.68 with the idea left out, so today's price would be inside. That is the project's second road to Watch, and `event.json` holds it.

## Points that move the value

Each size is measured by taking that change back out of the final model. Base changes affect each other, so they add up only roughly.

| # | Point | Verdict | What I did | Weighted value |
|---|---|---|---|---|
| 1 | The bull makes 5.5 times, and few did | Right | 16% becomes 14%. Averaging 5.5 times took the best 12% of all 1,063 loss-makers, 14% of those worth $50M to $400M, and only 5% of the 183 of its size. That list is not sorted by sales, and Codexis has about $50M. The memo now says that it uses two lists | -0.05 |
| 2 | $5.0M of the growth is enzymes for trials | Right, my omission | Other enzyme sales start at 28.5 in 2027, not 29.5, and grow 5%, not 6% to 8%. Without customer A they were about 31 in 2024 and will be about 27 in 2026 | -0.03 |
| 3 | A board would close ECO in 2028 without a deal | Right | The base closes it in the middle of 2028, cuts overhead to 20 and repays the loan. It sells $41M of shares, not $86M | +0.02 |
| 4 | First share sale 20% under the market | Right | July brought $1.38 a share after costs against $1.99, 30% under. The open program cost 5% in 2025. The middle is 18%, by dollars 22% | -0.01 |

## Points that do not move the value

| # | Point | Verdict | What I did |
|---|---|---|---|
| 5 | Enzymes are not worth the price | Right | New title. $62M today, between $38M and $86M, not $104M. Lower than the reader's $70M, because point 2 lowers it too |
| 6 | Customer A is an old buyer | Right, my omission | $5.9M in 2024, under $7.0M in 2025, about $24M in 2026. In the memo. It supports the cut to $16M, which stays |
| 7 | Contract assets of $8.6M | Right, my omission | In the memo and in what to watch. The filing gives no reason that I found |
| 8 | Deal odds of 35% have no clock | Right | 29% by the end of 2027 and 45% by the end of 2028 |
| 9 | One kilogram at 30% is too dark | Mostly right | 40%, not the reader's 45%, since money may run out first |
| 10 | The big idea shapes the word | Right, more than the reader found | See above. The verdict says so in its first lines |
| 11 | Loan tested every day; the bull is under the line for three years | Right | In the memo and in the Loan tab |
| 12 | Below the lowest broker for 2027 | Right | Said plainly: $57M against $79M |
| 13 | Three wrong citations | Right, my errors | Regions and the $2.75M milestone are on R11, customer shares on R20, and the remark on storing drug is from the Q2 call |
| 14 | The 2.4 times for Biocatalysts is too high | Right | The memo says why. It is no longer used for the enzymes |

## Points I turned down, with the size if I am wrong

| # | Point | Why not | Top of the range, word on price alone |
|---|---|---|---|
| 15 | Weight of a forced sale 25%, not 40% | No list supports either figure | 0.98, Watch |
| 16 | The seven peers suit it poorly | True, but they were named before their ratios were seen, and the rule holds. Without the ratio | 0.93, Watch |
| 17 | Base sold at 0.7 of the formula | The reader said the note on slow, thin companies did not apply. It does now, since the new base grows 4%. The rule for a base is still the middle, so the memo shows this as a test | 0.91, Watch |

**All disputed points kinder at once** (old odds, 15% discount, old other sales, customer A at $24M): value $0.83, top $1.25, Start buying. **All harsher at once** (bull 10%, customer A at $12M, 30% discount, base at 0.7 of the formula): value $0.42, top $0.71, Avoid.

## Not confirmed

- That customer A is customer D of the annual report. It is matched by one figure, 40% of receivables.
- That contract assets belong to customer A.
- Any price or royalty for ECO. At half my royalty the bull is $1.74.

**Strongest argument against my word:** price, the stricter test and my own peers all say Avoid today without the big idea. Only a deal with 29% odds holds the Watch. **Strongest argument for more:** management ties the growth to new drugs. If customer A keeps its volume, the base is worth $0.68.

## Event ranges in the money of the event day, 26 December 2026

- **What changed.** `whatif.py` now writes the event ranges in the money of 31 December 2027, big idea left out. After a deal: $1.05 to $1.68 becomes $1.19 to $1.90. Without one: $0.29 to $0.47 becomes $0.33 to $0.53. The March 2027 guidance row moved the same way. Value, start range and the word Watch did not change.
- **Why.** The price is compared with the range on that day, so both must be in the same money (`shared/MODEL_GUIDE.md`). Today's price of $1.12 would then be below the whole range after a deal, not inside it.
