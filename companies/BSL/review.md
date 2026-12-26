# Independent review of BSL and what changed

The first independent reader with no stake in the model. They wrote their own value before opening ours (`data/skeptic2_raw.md`), then attacked our model (`data/skeptic_raw.md`). They matched 16 figures to the company's reports and found no input error. They would sign **Start buying, small position only**, if the bull and the chance of losing half were fixed. They are 55% sure. The other 45% is nearly all Watch.

I took all their changes together, wrote them down before the run (`data/processed/multiple_inputs.json`) and ran the model once. The word stays Start buying, by €0.31.

| Per share, € | Before | Reader, blind | Reader, final | After |
|---|---|---|---|---|
| Weighted value | 20.09 | 19.80 | 19 | 18.93 |
| Start buying | 17.50 to 25.27 | 16.50 to 26.30 | 16.50 to 25 | 16.47 to 23.86 |
| Buy more | 13.13 to 17.50 | | | 12.35 to 16.47 |
| Bear / base / bull value | 5.51 / 16.96 / 36.05 | | | 6.82 / 18.62 / 32.64 |
| Case odds | 31 / 34 / 35 | 33 / 47 / 20 | 33 / 37 / 30 | 33 / 37 / 30 |
| Stricter test, start buying | 15.73 to 23.06: Watch | | | 15.40 to 22.61: Watch |
| Own named peers, start buying | 16.74 to 23.79: Start buying | | | 15.02 to 21.39: Watch |
| Word at €23.55 | Start buying | Start buying | Start buying | Start buying, small position only |
| After good / weak orders in August 2027 | 24.31 to 34.95 / 13.57 to 19.68 | | | 22.17 to 32.05 / 13.46 to 19.54 |

| # | Objection | Verdict | What I did | Effect, by the reader |
|---|---|---|---|---|
| 1 | The bull needs high growth and peak margins together | Right | Long-run bull margin 16%, not 18%. Past companies with such sales reached the 2031 margin in 22% of cases, before 11% | -€1.03 |
| 2 | Odds of 31 / 34 / 35 are too kind for that bull | Right | 33 / 37 / 30. The bare count stays in the memo, with its value of €19.87 | -€1.18 |
| 3 | Base sales of 2031 are only 4% above 2026 | Right | €331M, not €309M. The market is forecast to grow 7.2% a year to 2030 | +€0.36 |
| 4 | The bear ends below its row in the record | Right | 2031 sales near €230M. It ends at 0.66 of today's price, not 0.57 | +€0.23 |
| 5 | The chance of losing half is not 10% | Right, not in my power | The shared tool still prints 10%, because Basler made money in 2025. The memo says next to it that I read it as 15% to 20% | None on value |
| 6 | The formula does not fit Basler at the top of a cycle | Agreed, rule kept | The memo gives the value if half of today's gap lasts (€15.92) and at Basler's own middle multiple of 3.3 times sales (€17.72). Both say Watch | None |
| 7 | The peer step is soft | Right | The memo says how wide it is: 0.67 for seven European peers, 1.26 for the other nine | None |
| 8 | Currency helped 2026 | Right | Said in the memo. The report gives no figure | Text |
| 9 | Demand from AI data centers is mostly China | Right, checked in the Q4 2025 call | Said in the memo. It is one risk with China, not a second leg | Text |
| 10 | The claim on Hikrobot's listing has no source | Right | Source found and opened on 26 December 2026: [Eastmoney](https://finance.eastmoney.com/a/202612173957264767.html). The board of the parent, Hikvision, ended the plan | Text |
| 11 | Start buying stands beside a value below the price | Right | First lines of the memo | Text |

**A buyer of the whole company** now pays each case's own 2031 multiple (2.05 / 3.41 / 3.99 times sales, before 1.0 / 2.5 / 4.5). All four companies I corrected today use this rule.

**How firm is the word?** Not firm. Of 40 other tests with one change each, 20 say Start buying, 17 Watch and 3 Avoid. The stricter test and my own peers say Watch. The top of the range is 1% above the price.

**What I rejected.** None of the five changes. Their own bull has odds of 20%. I kept their second answer of 30%, because the count of 86 booms gives 35%.

## Correction of 26 December 2026: the shared rule for sale multiples

Every company on the list now takes its 2031 sale multiple from one formula (`shared/MODEL_GUIDE.md`). The inputs were written down before any run (`data/processed/multiple_inputs.json`). The model was then run once. The later passes only settle the price of the new shares, which must agree with what each case is worth.

| Per share, € | Before | After |
|---|---|---|
| Sale multiples 2031, times sales, bear / base / bull | 0.75 / 2.05 / 3.10 | 1.95 / 3.35 / 4.32 |
| Sale multiples 2036 | 0.75 / 2.05 / 3.00 | 1.95 / 3.26 / 3.84 |
| Share count 2031 over today | 1.00 / 1.00 / 1.00 | 1.20 / 1.03 / 1.03 |
| Bear / base / bull value | 3.57 / 13.40 / 30.94 | 5.51 / 16.96 / 36.05 |
| Weighted value | 16.49 | 20.09 |
| Start buying | 14.73 to 20.02 | 17.50 to 25.27 |
| Buy more | 11.05 to 14.73 | 13.13 to 17.50 |
| Strict test, start buying | 13.00 to 17.85: Avoid | 15.73 to 23.06: Watch, 2% above |
| Word at €23.55 | Watch | Start buying |
| After good / weak orders in August 2027, start buying | 20.94 to 28.51 / 11.14 to 15.11 | 24.31 to 34.95 / 13.57 to 19.68 |

- **What moved it.** The multiples add €3.76. The new shares take €0.16 off.
- **Development.** Basler reports under IFRS and puts development on its balance sheet. The formula rests on US accounts, which show neither that nor its write-off. So the year's spending on the balance sheet comes off the margin and the write-off goes back in: 4.4% / 12.8% / 19.7%, against 4.1% / 13.1% / 20.6% as reported. The peers are treated the same way.
- **Industry ratio.** 16 vision and measuring companies, listed before I saw a ratio. Middle 0.93, so times 0.975. Without it: €20.38, Start buying.
- **Own peers.** 23.3 times operating profit, or 1.17 / 2.92 / 4.20 times sales: €19.09, start €16.74 to €23.79. Start buying, with €0.24 to spare.
- **Shares.** The count grew from 29.91M on average in 2021 (after the 3 for 1 split) to 30.76M, 1.03 times. Base and bull now match that. The bear goes to 1.20 times, as the rule asks. All are sold at what the case is worth.
- **Bear against the record.** The bear keeps 57% of today's price after five years. The worst 30% of past companies with profits kept 68% on average. A little harsh, not kind.

**Where the rule may be wrong here.** It looks too kind, by about €2 a share. Three signs. Basler sells at 2.59 times sales today and the formula gives 5.27 for its growth and margins today. If it keeps that gap (0.49, not the 0.93 of its peers), the value is €18.08, the top €22.28, and the word Watch. The margins count twice, in the profit and in the multiple, and they are high: 32% of past companies alike reached the base margin and 11% the bull margin. Two points less gives €18.32 and Watch. And the growth of 2026 is a peak, so today's low multiple may already show what buyers think of it.

**An odd pair I left alone.** In the bear, a buyer pays 1.0 times sales in 2028, while the market pays 1.95 times in 2031. The first comes from real sales of vision companies. It has a weight of 10%.

The numbers in this section are those before the independent review above.

## Event ranges in the money of the event day, 26 December 2026

- **What changed.** `sensitivity.py` now writes the ranges after the August 2027 orders in the money of 4 August 2027. Good orders: €22.17 to €32.05 becomes €23.50 to €33.98. Weak orders: €13.46 to €19.54 becomes €14.27 to €20.72. Value, start range and the word Start buying did not change.
- **Why.** The price is compared with the range on that day, so both must be in the same money (`shared/MODEL_GUIDE.md`). At today's price weak orders still mean Watch.
