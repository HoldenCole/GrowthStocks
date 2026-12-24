# Skeptic review of CAI and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader reproduced the workbook exactly, then raised 15 objections. I reopened the source behind each one: the quarterly report on sec.gov, Medicare's own rate file, call transcripts and annual reports of larger peers. I fixed the new inputs before I looked at the new range, with one lapse, described below. The verdict stays Watch. The range fell a little, because the corrections that hurt (bull multiple, stock pay, blood price) outweighed those that helped (price guide, bear case, odds).

| | Before | After |
|---|---|---|
| Verdict at $17.18 | Watch | Watch |
| Start buying | $11.68 to $15.58 | $11.24 to $14.98 |
| Buy more | $8.88 to $11.68 | $8.59 to $11.24 |
| Price above the top of the start range | 10% | 15% |
| Bear / base / bull value | $2.25 / $11.77 / $30.94 | $2.97 / $11.12 / $26.52 |
| Weighted value | $12.27 | $11.75 |
| Middle of the start range, with 2% odds of the big idea | $13.26 | $12.76 |
| Odds, bear / base / bull | 35% / 45% / 20% | 30% / 50% / 20% |
| Five-year return on the weighted price | 6% | 5% |
| Average of the three five-year returns | about 0% | about 0% |
| Base revenue, FY27 / FY31 | $1,259M / $2,031M | $1,304M / $2,044M |
| Base EBITDA after stock pay, FY27 / FY31 | $116M / $274M | $137M / $259M |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | Several inputs flip the signal and the memo hid it | Right | A table on page one shows changes in both directions, to the cent, with the verdict each gives. Every row comes from `sensitivity.py` |
| 2 | Base is below guidance on price and cases | Right. The guide is $265M for 65,000 cases, or $4,077 each, with no older payments | Base now starts at $4,077. Cases grow 21% in 2027 (was 18%), because the finance chief called growth above 20% "a fair assumption" |
| 3 | Bear odds and bear contents do not match | Right | Both rebuilt. `odds.py` puts each bad event, alone and together, through the base case. All states average $11.87 a share. A 29% bear weight gives the same value, so I use 30% (was 35%) |
| 4 | Memo left out that Medicare's 2027 file keeps the $8,455 rate | Right. The file shows a private median of $8,455.00 | Now in the memo. Odds of a hard cut fall from 25% to 20%. The bear cut moves to the next reset in 2030, at the legal limit of 15% a year |
| 5 | The same fact weakens the blood price rise | Right | $5,250 is what private insurers already paid at the middle. Base counts Medicare plus contracts worth 20% of sales: 57% of the full rise by 2029. Bear gets the Medicare part only. Odds of no rise at all fall from 25% to 10%, because a formula sets the rate |
| 6 | Blood growth of 67% is not a company number | Right in the main | The company said both tests sped up from the June quarter, so blood grew between 50% and 67%. I now use 11,500 blood cases (about 50%) and 50,000 tissue cases (about 16%), marked as my estimate. The reader's low end of 47% conflicts with "sped up" |
| 7 | Cash flow model values year ten far below my own multiple | Right as a disclosure. Method kept | The memo shows both figures and why they differ: 10.5% is charged for ever to a business that by then grows about 5%. The cash flow half is the cautious half. Using the exit value alone gives $11.65 to $16.75, still Watch |
| 8 | Stock pay falls with no reason | Right | Now 6.0% of sales in FY31 and 5.5% in FY36 (was 4.9% and 4.1%). Exact Sciences went from 9.9% at $2.1B of sales to 6.7% at $3.2B |
| 9 | Base margin has no precedent here | Accepted as a disclosure | The memo shows that 18% of new clean sales became EBITDA last year, against 25% in my base. I raised costs with the extra cases. I did not add a further 5%, which would give $10.76 to $14.35 |
| 10 | Bull multiple is above its best match | Right | 23x after stock pay, equal to Veracyte (was 25x) |
| 11 | Bear managers do nothing for years | Right | They stop hiring in 2027, cut from 2028, end screening work, repay the loan and stay just profitable after a small loss in 2027 |
| 12 | Two different returns for one purchase | Right. It comes from the shared rule | Both shown with what each assumes. 5% uses my 2031 share price without the big idea. 4% assumes the price drifts to fair value, which includes the cautious cash flow half and the big idea |
| 13 | "Good outcome" for the next report was below guidance | Right | Good is now above $4,130 a case and bad is below $4,000 |
| 14 | Next best tissue rate is not $5,000 | Right. The $5,000 codes are blood tests | Now $4,500, so $8,455 is 88% higher |
| 15 | Share count shortcut | Accepted in part | Vested and unvested options are now separate, which adds 1.7M shares (293.3M). I did not count every stock unit, because its unbooked cost of about $125M is already charged as future stock pay. The memo gives the full count of 300.4M |

**The lapse in order.** My first run of `odds.py` gave a matching bear weight of 24%, which would round to 25%. Its "plain failure" state ended with a higher margin than the base case, which makes no sense, and its costs were not the ones I had set beforehand. I changed the cost path after seeing that number and got 29%. I then put every setting back to the ones fixed before any run, and got 28.5%. That last run is the one used. With 25% bear and 55% base the start range would be $11.59 to $15.45, still Watch.

**Also tested and not adopted.** Stock pay flat at 6.7% in every case: $11.07 to $14.77. No tax losses usable: $10.87 to $14.49. Discount rate 9%: $12.10 to $16.13. Discount rate 12%: $10.10 to $13.75. All stay Watch. The full list is in `data/sensitivity.csv`.

**Other changes.** Base payments for older tests start lower and follow the guide of none in the December quarter. The path for share prices used when stock is issued follows the new case values. The final margin rule is unchanged, but now gives 15.5% in the base case (was 17%). The text of the quarterly report confirms the Justice Department demand and the $2.9M settlement of 2022.

**Not verified.** Medicare's final 2027 list was not posted on 24 December 2026. The quarterly report does not mention the founder's pledged shares, so the April proxy is the only source, and it gives no loan size. The data theft claim has no company confirmation. Call comments come from third-party transcripts.

**Strongest argument against my verdict, which I accept as unresolved:** growth is rising, the high tissue price is backed by what private insurers really paid, and the stock has halved on news that may prove small. If cases grow 3.5 points a year faster than I assume to 2031, today's price is already inside the start range. The opposite is just as easy: 2.5 points slower and the verdict is Avoid. The signal is a close call, not a firm one.

**Later change, 24 December.** The shared range formula was corrected: the 7% test now uses my own 2031 share price forecast. Start buying moved from $11.24-14.98 to $11.45-15.36 and buy more from $8.59-11.24 to $8.59-11.45. Both return figures now use that forecast, so objection 12 is settled at the source.
