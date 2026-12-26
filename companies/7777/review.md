# 3-D Matrix (7777): two reviews and what changed, 26 December 2026

Two readers tested the first version. The first attacked it ([data/skeptic_raw.md](data/skeptic_raw.md)). The second wrote their own value before opening our model ([data/skeptic2_raw.md](data/skeptic2_raw.md)). Neither found an arithmetic error. I checked each disputed point at its source, wrote every input down in `data/processed/inputs_log.md`, and ran once. **The word goes from Buy more, by 3 yen, to Start buying. The price is 4% above the buy-more range, so the two words are a tie.**

| Yen a share | Before | After | First reader | Second reader, blind | Second reader, final |
|---|---|---|---|---|---|
| Bear / base / bull value | 102 / 380 / 835 | 77 / 358 / 827 | 81 / 350 / 822 | about 101 / 437 / 1,046, my sum of their two halves | not given |
| Weighted value | 397 | 377 | 374 | 441 | 402 |
| Start buying | 345 to 500 | 328 to 477 | 325 to 473 | 378 to 566 | 345 to 514 |
| Buy more | 259 to 345 | 246 to 328 | 245 to 325 | 284 to 378 | 259 to 345 |
| Word | Buy more | Start buying | Start buying, 65% sure | Buy more | Buy more at 50%, at least Start buying at 85% |
| Stricter test: value, start range | 378, 328 to 477 | 357, 310 to 452 | | | |
| Return a year to 2032: on the average price / average of the three | 19% / 15% | 18% / 13% | | | |

The chance of losing half comes from the shared rule, which now has its own row for companies whose first profit is recent. Both readers had called the old figure too low.

## Points that move the value

Sizes are measured by taking each change back out of the final model. They add to 20 only roughly.

| # | Point | From | Verdict | What I did | Value |
|---|---|---|---|---|---|
| 1 | Fewer hospitals join | First | Half right | FY28 stays at 290 net: about 1,000 contract sites are still without the gel, and new accounts run at 128 a quarter. FY29 and FY30 go to 160 and 110. The rival powder grew only about 10% in its fourth US year, and the beats against plan are shrinking | -7 |
| 2 | Use per hospital has not slipped, so growth should end near 7% | Second | Right on the start, not on the end | The slip now starts in FY29. It still ends at 128 cases: the German trial and the US study both show more late bleeding with the gel. Growth ends near 4% | under +1 |
| 3 | Bear at half of today's price | First | Mostly right | One year of profit after five of loss. I set the bear midway between steady earners and small loss-makers: 50% to 58% of today's price. It came out at 55% and I did not tune it. Lower use and hospitals, shares up 1.35 times | -8 |
| 4 | Second-half selling cost 0.3 billion higher | Second | Right | The plan leaves 4,168 for the half. My fixed part goes from 2,950 to 3,270 | -2 |
| 5 | Base runs stock down to a level never seen | First | Right | Ends at 29% of sales, the lowest year-end on record, not 25% | -4 |

## Points I turned down, with the size if I am wrong

| # | Point | From | Why not | Value, and word |
|---|---|---|---|---|
| 6 | Base multiple 3.9, bull 5.3 | First | The guide's formula gave 4.51 on my first figures and gives 4.43 now. The 20% margin behind it is not the kind part: H1 made 18.3%, and 46% of each added yen of sales reached profit. The memo now says that 23 times operating profit is rich | 356, Start buying |
| 7 | Bull odds 22.5% | Second | The list, redone, moves up, not down. The market ceiling is already why I cut 56% to 25% | 365, Start buying |
| 8 | No needless share sales | First | The project rule stands: past firms grew the count 1.3 times, this one 2.9 times. The memo says it is harsh, because the cash sits idle | 396, Start buying by 2 yen |
| 9 | US growth ends near 7% | Second | See point 2. In FY32 my base already equals the whole US market the company calls served today | 411, Buy more |
| 10 | Old tax losses of 7.7 billion | Second | They exist, but 5.3 billion sit in the parent, which lost money on its own operations in both of the last two years. The company books only 485 of a tax value of 5,382 | 378, Start buying |

**All upward points together give 434 and Buy more.** Multiples, bull odds and the first reader's full hospital path together give 337 and Start buying.

## Errors and omissions, all fixed

| # | Point | Verdict | Fix |
|---|---|---|---|
| 11 | Plan beats were partly the yen | Right, my error | FY26 at plan rates: about 6% to 7%, not 17%. US +15%, Europe -11%. I added the US record: +98%, +53%, then +15% |
| 12 | US study left out | Right, my omission | Late bleeding 12% with the gel, 3% without, 176 patients. It looks back, so harder cases may have got the gel. The Italian registry (77% of uses preventive) is in too |
| 13 | UK trial wording | Right | 540 patients, paid for by the company, due December 2024, no result found |
| 14 | Drug delivery left out | Right, my omission | MIRX002 is in the memo: safety goal met in nine patients, no terms shown, 0 yen today |
| 15 | Odds list broke its own rule | Right, my error | All 48 starts checked in SEC data: 2 false starts, 10 mergers. 18 / 3 / 27 becomes 16 / 3 / 27, and 9 / 1 / 26 without mergers. My odds stay at 35 / 40 / 25 |
| 16 | Wrong link for the 1,000 contract sites | Right, my error | Now the H1 report |
| 17 | US gap to plan hidden by Europe | Right | The memo shows US sales 26% above plan in dollars in FY29 |
| 18 | No test against the company's own market size | Right | Added |
| 19 | Loan terms and sell trigger missing | Right | Both added |

I also found one on my own: the workbook compared FY27 profit after the currency loss with a plan before it. That was fixed before the reviews.

## Not confirmed

- How much US use is preventive. No source splits it.
- Whether the UK trial has a result. The registry copy says results are available but shows none, and the main page did not open.
- The two readers follow the same guide as I do, so their agreement on method is not independent proof.

**Strongest argument against my word:** the base sells at 23 times operating profit in 2032 while sales grow 4%. Cash flows alone are worth 272 yen. **Strongest argument for more:** orders per hospital have not slipped, and US growth has beaten every plan since FY24.
