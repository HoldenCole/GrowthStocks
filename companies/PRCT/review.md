# Skeptic review of PRCT and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They reproduced the model exactly and matched its filed figures. They signed the word, Avoid, but not the range, which they found too low. I agreed with most of it. The word stays Avoid. My value now sits slightly above theirs.

| Per share, US$ | Before | Reviewer | After |
|---|---|---|---|
| Bear / base / bull value | 2.71 / 8.98 / 30.97 | 5.40 / 12.10 / 35.60 | 4.26 / 9.49 / 32.20 |
| Case odds | 35 / 42 / 23% | 32 / 42 / 26% | 30 / 31 / 39% |
| Weighted value | 11.84 | 16.10 | 16.78 |
| Start buying | 10.40 to 13.90 | 14.30 to 19.00 | 14.80 to 19.70 |
| Buy more | 8.10 to 10.40 | 11.00 to 14.30 | 11.50 to 14.80 |
| Bull sales growth a year to 2031 | 20% | | 20% |

The price of $31.00 is 57% above the top of the new start range. Watch would begin near $24.60. So I added no `strict.json`. No single dated event lifts the range to the price, so I added no `event.json`. The best one, a 2027 sales guide of $470M or more, takes the top to $28.40.

I wrote each rule with its reason in part 7 of `data/spot_check.md` before the new run. Effects are on the weighted value. Each is taken alone from the final model, so they do not add up exactly.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The 2031 price counts cash flow a second time | Right, my error | The multiple comes from the market alone: a line through 36 device makers, up from 20, losers in. Paid deals sit in the sale route, because they hold only firms that found a buyer. The reviewer's line gives 1.1 / 2.0 / 4.1. Mine is lower because I added slower makers and base now starts at lower use. With theirs the value is $18.50 | 2031 multiple 0.73 / 1.55 / 3.30 to 0.87 / 1.65 / 3.52. Effect +$1.50 |
| 2 | The loss rule ignores what holders got | Right | One new rule for every company: a loss moves it down one case only if it remains after stock pay is added back. A loss paid in shares does not make a company ask for cash. The list drops five firms that sell no medical device | Old rule on the new list: 30 / 44 / 26. New: 30 / 31 / 39. Effect +$3.10 |
| 3 | The bear board should sell | Right in part | 30% chance of a sale at the end of 2028, at 1.3 times sales. Five of 16 stalled makers were bought within about five years. The price is the middle of eleven that left the market, three bankruptcies at zero. The reviewer used 50%, which the record does not support. At 50% the value is $17.00 | Bear sale worth $6.95 today. Effect +$0.20 |
| 4 | Shares grow faster than at any peer | Right | Old and new awards together add at most 4% of shares a year. I checked ten device makers in SEC data: 1% to 4% a year. Cost and shares fall together, so each award still counts once. Units already awarded stay as they were | Base share growth 5.5% to 3.9% a year. Effect +$0.60 |
| 5 | Medicare 2027 | Right on the table, not on the price | Both rates are shown. $10,688 carries an asterisk: I could not confirm it. The Federal Register text has only the proposed $10,797. The laser group is $6,292 as proposed. I kept the handpiece price at 1.5% a year, because after the handpiece the hospital still keeps only about $750 to $850 more than with laser | Left after the handpiece $1,543 to $855, or $746*. At 2% a year the value would be $17.00 |
| 6 | Base use starts above today | Right | Starts at the reported 5.34 and stays at 5.35. Bear starts lower too | Effect -$0.20 |
| 7 | Use by age is disclosed | Right, I had missed it | Added to `data/research.md` with its source. About 500 robots from before 2025 did 5.9 operations a month in 2025, newer ones about 5.5. Flat use still holds as the middle | No change in value |
| 8 | Mako and other deals are missing | Right | The Deals tab now holds 25 deals and bankruptcies. The premium is now 40%, the middle of 17 device deals. The bull buyer still pays the case's own price plus that. At 8 times sales the value would be $19.00 | Premium 33% to 40%. Effect +$0.20 |
| 9 | The kindest mix is understated | Right | The memo shows a kind and a harsh mix side by side. Kind: $23.80, top $27.30, Watch. Harsh: $10.40, top $12.20, Avoid. No fair mix reaches Start buying | Kind mix top $24 to $27.30 |

**What moved the value most.** The odds rule, by far. It goes further than the reviewer asked. With their odds the value is $13.70, below their own $16.10. The market-only multiple comes second and the limit on staff shares third.

**What I changed after seeing a first result.** I had typed 30 / 42 / 28 as a stand-in for the odds. That gave $15.23. The written rule then gave 30 / 31 / 39, and I took it. With more weight on bull, the cancer odds by case had to fall from 20 / 42 / 70% to 17 / 36 / 60%, so that they still average 40% (-$0.50). Last margins moved to each case's own 2036 margin: 5 / 11 / 20%. I changed no input after that.

**What I rejected.** A 50% chance of an early sale in bear. A handpiece price up 2% a year. The threshold of 5% of sales in the loss rule: I found no reason for that number, and stock pay gives one that differs by company. The reviewer's 32 / 42 / 26 odds, which mix a count with a view of the company.

**The big idea.** It has no recorded size. It would need about a third of men with early prostate cancer and 60% of all prostate operations, no source supports either share, and no trial goes beyond the prostate. This is a one-operation device, not a frontier company. The dashboard's list rule will drop it for that reason.

**Not confirmed.** The final 2027 Medicare rate. Broker sales for 2030, which sit on a paid page. Most deal prices and premiums come from search extracts, not from the filings. The Teleflex sales figure is the reviewer's sum. The plan's yearly rise of 5% and 1% is from an extract of the 2021 share filing.

**The strongest argument against my verdict.** Use per robot turns up as hospitals swap to HYDROS, the February guide is $470M or more, and WATER IV wins in May. Then the top of my range is $30.70, almost today's price. The strongest argument the other way: my odds take no account of falling use and a cut guide. On the reviewer's odds the top of my range is $16.10.

## Correction of 26 December 2026: the shared rule for sale multiples

Every company on the list now takes its 2031 sale multiple from one formula (`shared/MODEL_GUIDE.md`). The inputs were written down before any run (`data/processed/multiple_inputs.json`). The model was then run once. The later passes only settle the share price path, which must agree with itself.

| Per share, US$ | Before | After |
|---|---|---|
| Sale multiples 2031, times sales, bear / base / bull | 0.87 / 1.65 / 3.52 | 2.28 / 3.34 / 4.74 |
| Sale multiples 2036 | 0.99 / 1.58 / 2.46 | 2.32 / 3.78 / 4.70 |
| Share count 2031 over today | 1.22 / 1.22 / 1.16 | 1.22 / 1.32 / 1.20 |
| Bear / base / bull value | 4.26 / 9.49 / 32.20 | 5.59 / 14.57 / 39.16 |
| Weighted value | 16.78 | 21.47 |
| Start buying | 14.78 to 19.70 | 19.30 to 25.73 |
| Buy more | 11.48 to 14.78 | 14.50 to 19.30 |
| Strict test, start buying | not run | 17.89 to 24.01: Avoid, 29% above |
| Word at $31.00 | Avoid | Watch, 20% above the range |
| After a good / weak February guide, start buying | 21.3 to 28.4 / 7.2 to 9.6 | 27.1 to 36.1 / 10.3 to 13.7 |

- **What moved it.** The multiples add $4.7. The new shares take $0.3 off. The stock is now on Watch, so I added `strict_test.py`, `strict.json` and `event.json`.
- **Industry ratio.** 37 device makers, listed before I saw a ratio. Middle 0.67, so times 0.87. Without it: $23.6, Watch. Accuray has no forecast on its page. Its last twelve months stand in for both years, and leaving it out moves the ratio by 0.003.
- **Own peers.** The line through 36 device makers, which set the multiples until now: $16.8, start $14.6 to $19.5, Avoid. That differs from the rule, so the memo says it first.
- **Shares.** The count grew 1.32 times in five years (43.50M to 57.54M). Base now matches that and sells 6.0M shares in 2030 and 2031. Bull grows 1.20 times. In bear, stock pay alone gives 1.22. Stock pay and new shares count at the lower of the price path and what the case is worth. A buyer in 2029 still pays a premium on the full share price.
- **Bear against the record.** The bear keeps 42% of today's price after five years. The worst 30% of past loss-makers with sales above $100M kept 53% on average. Close enough, a little harsh.
- **A circle I had to break.** This model pays staff in shares at the case's own price and caps the number. So a low price made stock pay small and the margin look good. The formula now takes all planned stock pay as a cost: base has -0.1% in 2031, not the 3.1% of the old accounts. With the higher price the cap no longer bites, so the model's own margin is now -0.1% too.

**Where the rule may be wrong here.** It looks too kind to base, which is sold at 3.3 times sales with 6% growth and no operating profit. Past companies with a margin under 5% and growth under 5% sold at about 0.7 times the formula. With 0.7 in base the value is $20.5, the top $24.5, and the word Avoid. There is an odd pair in bear as well: a board that sells early gets 1.3 times sales in 2028, while the market pays 2.28 times in 2031. I left the 1.3, because it comes from real sales of stalled makers. If it is right, the bear multiple is too high, by about $1.3 a share in bear and $0.4 in the weighted value.

Older tables above show the numbers of their own day.

## Second change of 26 December 2026: no premium in a sale, and the bear's own price

No new reader for this company. Second readers of Insulet and Novocure found two faults that this model shared. I applied the same rule here and ran once.

| Per share, US$ | Before today | After the shared rule | Now |
|---|---|---|---|
| Sale multiples 2031, bear / base / bull | 0.87 / 1.65 / 3.52 | 2.28 / 3.34 / 4.74 | 2.20 / 3.24 / 4.60 |
| Bear / base / bull value | 4.26 / 9.49 / 32.20 | 5.59 / 14.57 / 39.16 | 6.71 / 12.88 / 34.78 |
| Weighted value | 16.78 | 21.47 | 19.57 |
| Start buying | 14.78 to 19.70 | 19.30 to 25.73 | 17.50 to 23.70 |
| Buy more | 11.48 to 14.78 | 14.50 to 19.30 | 13.12 to 17.50 |
| Strict test, start buying | not run | 17.89 to 24.01: Avoid | 16.17 to 22.11: Avoid |
| Word at $31.00 | Avoid | Watch, 20% above the range | **Watch, for the February guide only. On price alone Avoid, 31% above** |
| After a good / weak February guide, start buying | 21.3 to 28.4 / 7.2 to 9.6 | 27.1 to 36.1 / 10.3 to 13.7 | 24.0 to 32.7 / 10.0 to 13.4 |

- **No premium.** A buyer paid 40% on top of my own price in base and bull. The formula price is already above what the market pays for most device makers, so the premium counted twice. Effect: -$1.80.
- **The bear's buyer** pays the bear's own 2031 multiple, 2.20 times sales, not 1.3. That settles the odd pair I named above. Real sales of stalled makers fetched 1.3 in the middle, so this is kind. At the 0.6 paid for Nevro the value is $18.90.
- **Industry list.** Penumbra is out, because Boston Scientific is buying it. 36 makers, middle 0.61, so times 0.848.
- **Bear against the record.** It ends 2031 at 0.41 of today's price. The worst 30% of past loss-makers kept 53% on average. Harsh, and I left it: the price has risen 80% in three months.
- **Against its own market price.** The shares sell at 0.89 of the formula, not at the 0.61 of their peers. If Procept keeps that, the value is $21.40 and the word Watch on price alone.

**The word rests on one report.** With no dated event it would be Avoid.
