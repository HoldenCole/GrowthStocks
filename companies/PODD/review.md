# Independent review of PODD and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They matched 30 figures to the filings and would not sign Start buying. I checked each objection at source and wrote down every input with its reason before the rerun (`data/spot_check.md`, "Revision after the independent review"). The verdict changes from Start buying to **Watch**.

| Per share, $ | Before | After |
|---|---|---|
| Bear / base / bull value | 48 / 121 / 310 | 48 / 121 / 247 |
| Weighted value | 137.57 | 119.95 |
| Start buying | 117.70 to 156.94 | 104.53 to 139.37 |
| Buy more | 92.78 to 117.70 | 80.70 to 104.53 |
| Stricter test: weighted value, start buying | 120.46, 102.67 to 136.89, Watch | 112.74, 97.46 to 129.95, Watch |
| Good / weak February guide | 172 / 96, chance 54.5% | 172 / 84, chance 50% |
| Bull operating margin, 2031 / 2036 | 25.7% / 31.1% | 22.4% / 23.5% |
| Weighted return a year, 5 / 10 years | 9% / 9% | 6% / 7% |
| Signal at $143.90 | Start buying | Watch, 3% above the range |

| # | Objection | Verdict | What I did | Effect |
|---|---|---|---|---|
| 1 | The odds count growth only, but the bull also has a 26% margin | Right, my error | Odds stay as they are. The bull margin follows one rule for all five fast growers: their average change in margin, without one-time items (+3.9 points) | Weighted 137.57 to 119.95. This is the whole change |
| 2 | Rebates owed rose 50% | Right to ask | Split of the $91M: sales growth 27, a higher rate 11 to 24, slower payment 40 to 53. Days owed went from about 100 to 130. The table of causes now allows 2 points of rebates, not 1 | None. The lasting part is already in the starting price |
| 3 | "Slow next year" row used another method | Right, my error | Both rows now count again by one method: 53 / 35 / 12 on 17 companies | That row: $85 to $97, still Avoid |
| 4 | One bull name decides the word | Right then, not now | Five rows, one per name, each also dropped from the margin rule. Leaders list put on the lines of the rule (45 / 18 / 36 to 55 / 9 / 36) | All five say Watch, $102 to $117. Dexcom weighs most |
| 5 | The February guide rests on judgment | Right | Good line at 11.6% growth, where brokers and my base sit. Chance from ten first guides: five met brokers, five did not. Odds after it from the 18 companies by growth in their next year | Average of the two outcomes $128, 11% below the price. The memo says not to buy before it |
| 6 | MiniMed's US pumps up over 30% | Right, checked | Added with its source | Text |
| 7 | "$415 per US user" is wrong. Show rivals' prices | Right | New row in the rival table: about $445 against about $420 and $350 to $400. `research.md` is the raw file and stays as it was | Text |
| 8 | Death reports: dates, and the fall since July | Right, checked in the FDA database | By date of event 53 in 2025 and 90 in 2026. 30 reports received in July, 4 in November. Still neutral. Odds of a sales stop kept at 1% a year, with the cost of 3% shown | Text. At 3%: $2 to $3 less, the reviewer's figure |
| 9 | "Active users" may include people on a break | Right | Said in the memo | Text |
| 10 | 30% premium in the bull is generous | Rejected | The bull is now a smaller company, so the bid is smaller too. The test without it is in the table | Without it: $117, Watch |
| 11 | Bear multiple is fair | Agreed | None | None |
| 12 | Base margin a point or two too low | Rejected | The same margin rule on the base companies gives -4 points. The company hopes for +1 a year. My base sits between | Two points more: $123, Watch |
| 13 | Two roundings of one range | Right | `catalysts.md` gives exact ranges and says the memo rounds | Text |

**What moved the value most.** Lower bull margins to 2031 took $6, lower margins after 2031 took $8, and the lower exit multiples that follow from them took $4.

**How firm is the word?** Of 49 other tests with one change each, 33 say Watch, 11 Start buying, 1 Buy more and 4 Avoid.

**Where I differ from the reviewer.** They tried bull margins of 20% to 24% in 2031 and got $118 to $131. My rule lands inside that. They put the odds of a good guide at 48%. I count 50%.

**What could be wrong in my own fix.** Dexcom went from a loss to a profit, which Insulet cannot repeat. Without Dexcom the bull margin is 17.9% and the value $102. I kept it because the same five names must carry both the odds and the margin. The middle change of the five is +1.8 points, not +3.9, which would also give less. So the margin leans kind, if anything.

**Not confirmed.** The rebate rate by quarter, so the split of the $91M rests on the 2025 rate. The broker figure for 2018. The 2016 broker figure may include a unit sold that month. One-time items at Mindray. The 2025 guide met brokers by a hair, and as a miss it would make the chance 40%. Broker figures come from press reports.

## Correction of 26 December 2026: the shared rule for sale multiples

Every company on the list now takes its 2031 sale multiple from one formula (`shared/MODEL_GUIDE.md`). The inputs were written down before any run (`data/processed/multiple_inputs.json`). The model was then run once. The later passes only settle the share price path, which must agree with itself.

| Per share, US$ | Before | After |
|---|---|---|
| Sale multiples 2031, times sales, bear / base / bull | 1.44 / 2.48 / 3.65 | 2.69 / 4.67 / 6.05 |
| Sale multiples 2036 | 1.34 / 2.48 / 3.01 | 2.55 / 4.51 / 5.29 |
| Share count 2031 over today | 0.97 / 0.87 / 0.89 | 1.20 / 0.99 / 0.98 |
| Bear / base / bull value | 48.25 / 121.29 / 246.93 | 68.17 / 177.06 / 332.32 |
| Weighted value | 119.95 | 166.09 |
| Start buying | 104.53 to 139.37 | 147.13 to 204.00 |
| Buy more | 80.70 to 104.53 | 110.35 to 147.13 |
| Strict test, start buying | 97.46 to 129.95: Watch | 142.29 to 197.99: Start buying |
| Word at $143.90 | Watch | Buy more |
| After a good / weak February guide, start buying | 148 to 198 / 74 to 99 | 210 to 293 / 104 to 143 |

- **What moved it.** The multiples add $49.6. Stopping the buybacks after 2026 and selling 11.5M shares in bear take $3.4 off.
- **Industry ratio.** 23 device makers, listed before I saw a ratio. Middle 0.76, so times 0.91. Without it: $177, Buy more.
- **Own peers.** 2.02 / 2.93 / 3.90 times sales: $128, start $115 to $153, Start buying. That differs from the rule, so the memo says it first.
- **Shares.** The count has not fallen in five years: 68.97M in October 2021, 69.37M in October 2026. Base and bull now stop buying after this quarter. They still end just under 1.00 times, because about $400M is bought now and stock pay costs fewer shares at a higher price. In bear, new shares sell at what the case is worth, below its share price path. Stock pay is counted the same way in every case: at the lower of the price path and what the case is worth. A buyer in 2029 still pays a premium on the full share price.
- **Bear against the record.** The bear keeps 94% of today's price after five years. The worst 40% of past companies with profits kept 77% on average, and my bear has odds of 50%. So it is now a little kind.
- **Margins.** Gross margin is full cost. Operating margin is after stock pay: 12% / 19% / 22%. Past companies alike had 17% / 23% / 25% in the middle. Sound.

**Where the rule may be wrong here.** It looks too kind. Insulet sells at 3.25 times sales today, and the formula gives 6.5 for its growth and margins today. The rule assumes that most of this gap closes while growth falls from 22% to 5%. Base is then sold at 34 times earnings, and its 2031 price is worth twice its cash flows. If Insulet keeps its own gap (0.50, not the 0.76 of its peers) the value is $152. With base sold at today's multiple and bull at 4.67 it is $144. Both still give Start buying. So the rule may be $14 to $22 too high, and the word one step too good.

Older tables above show the numbers of their own day.

## Second reader, 26 December 2026

A second reader valued Insulet blind and then opened our model (`data/skeptic2_raw.md`). They got $149 blind and $144 after seeing our evidence, start $124 to $183, Start buying, 60% sure. They would wait for the February guide. I settled each point on evidence and ran the model once.

| Per share, US$ | Before today | After the shared rule | After the second reader |
|---|---|---|---|
| Sale multiples 2031, bear / base / bull | 1.44 / 2.48 / 3.65 | 2.69 / 4.67 / 6.05 | 2.42 / 4.95 / 6.05 |
| Bear / base / bull value | 48.25 / 121.29 / 246.93 | 68.17 / 177.06 / 332.32 | 52.35 / 182.74 / 315.99 |
| Weighted value | 119.95 | 166.09 | 154.86 |
| Start buying | 104.53 to 139.37 | 147.13 to 204.00 | 135.98 to 192.61 |
| Buy more | 80.70 to 104.53 | 110.35 to 147.13 | 101.98 to 135.98 |
| Strict test, start buying | 97.46 to 129.95: Watch | 142.29 to 197.99: Start buying | 137.85 to 194.97: Start buying |
| Word at $143.90 | Watch | Buy more | **Start buying** |
| After a good / weak February guide, start buying | 148 to 198 / 74 to 99 | 210 to 293 / 104 to 143 | 203 to 288 / 90 to 128 |

| Point | Verdict | What I did | Effect |
|---|---|---|---|
| A buyer pays 30% on top of a full price | Right | No premium, in all four companies I corrected today. The odds of a sale stay at 14% | -$8.40 |
| Base margin too low | Right, checked in two calls | 22% from 2031, not 18.7%, and one point more in 2027. The finance chief kept the goal of [100 basis points a year](https://stockanalysis.com/stocks/podd/transcripts/740218-wells-fargo-21st-annual-healthcare-conference/). I rejected this in the first review. I was wrong | +$3.30 |
| The bear was too kind | Right | It ends 2031 at 0.80 of today's price, not 0.94. The record for its odds is 0.77 | About -$6 |
| February guide: line at US growth of 5% | Right | About 10% in total. The count of 18 splits the same way as at 11.6%. A weak guide gives Watch | None today |
| Half of today's gap to the formula should last | Not in the value | The guide's exception needs a named fact and three companies like it. Neither of us has that. The memo gives the value: $136, Start buying. If all lasts: $117, Watch | -$19 |
| US price down 2.5% in 2027, not 4% | Refused | One of three contracts was signed by 4 November, and rebates rose 45% in 2025 | +$0.70 |
| Odds 40 / 38 / 22 | Refused | The reader calls theirs a guess, moved half way to our count of 18. The row is in the memo | +$5 |
| The bear sells shares it does not need | Kept | The guide asks for 1.20 times. Without the sale: $155.70 | +$0.80 |

**Where the rule may be wrong here.** It may still be too kind. It assumes that buyers in 2031 pay 5 times sales for 5% growth, when they pay 3.3 times today.
