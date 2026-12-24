# Skeptic review of PRIUA and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader found that the inputs, the accounts and the buying rule held up, then raised 15 objections. I checked each one against the source papers. I settled every changed input before the rerun and ran once. The verdict moves from Watch to Avoid, by a small margin.

| Per share, CZK | Before | After |
|---|---|---|
| Bear / base / bull value | 37 / 403 / 971 | 34 / 248 / 962 |
| Weighted value | 389 | 316 |
| Fair value with my 5% odds of the big idea | 434 | 366 |
| Start buying | 380 to 507 | 328 to 437 |
| Buy more | 299 to 380 | 248 to 328 |
| Stricter test: weighted value | 360 | 294 |
| Stricter test: start buying | 354 to 473 | 307 to 410 |
| Stricter test: buy more | 281 to 354 | 234 to 307 |
| Weighted 5-year return a year | 5% | 2% |
| Average of the three 5-year returns | -5.5% (not shown) | -9% |
| Signal at 558 | Watch | Avoid (28% above the top; the limit is 25%) |

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | Non-aid orders have no stated past pace and grow too fast | Right | Counted by year in the memo and Orders tab: 7 to 16 a year, middle 11. Base starts at 10 and adds about one a year, from new users since the NATO certificate and from replacements. The bull path stays: it needs a 100-aircraft deal as a reference | 2031: 19 to 15 aircraft. 2036: 26 to 19. Weighted value -35 |
| 2 | The list of what flips the signal is incomplete | Right | Full table in the memo, both directions. Signal now shown for every run in the WhatIf tab | 4 runs give Start buying, 9 Watch, the rest Avoid |
| 3 | A base case with no plant is not supported | Right | An even chance that all of it is built with no large deal: 750 of cost, a 300 loan, 15 a year to run. The memo gives the evidence each way | Base plant spending 30 to 391. Weighted value -29 |
| 4 | Advice above US$100,000 must be plain | Right | The memo says: pay up to about 371, or 350 on the stricter test. Today that is a clear Avoid | No label to Avoid |
| 5 | The average of the scenario returns is missing | Right | Shown under the first table | -9% a year |
| 6 | June 2026 letter missed | Right, my error | Quoted in the memo and catalysts. It is also a reason not to raise the odds of the large deals | Wording only |
| 7 | Materials use a kind reading | Right | Average of clean batches since January 2025 is 46%, the latest 51%, and parts per aircraft rise each year. Base uses 49%, bull 46%, bear 53%. The memo says what would lower it | Base 46% to 48% before, 49% now. Weighted value -14 |
| 8 | Odd fourth quarter of 2025 not flagged | Right | Added to "What I could not verify". That quarter and the next are left out of the materials average | See 7 |
| 9 | Cash fell in September | Right | In the cash paragraph, the CashAndAdvances tab and `data/research.md` | Wording only |
| 10 | One in ten is a weak base rate | Right | Recounted, each signed aircraft once: 125 of 611, or 20%. Range 12% to 31%. I use the middle for the two deals together | Deal A 31% to 29%, deal B 15% to 12%. Weighted value -14 |
| 11 | Two peers are too few | Right, went part of the way | 13 European defence makers. The five where most shares do not trade freely set the multiple: 13.5x, less 15% for size and 15% for one product with no orders. No extra cut for the controlling holder, who is already in the choice of peers | 2031: 8x and 9x to 10x and 10x. Weighted value +20 |
| 12 | Customer advances treated two ways | Right | Taken off the sale value in 2031 and 2036. The multiples on today's price are now after advances | 82 in the base, 350 in the bull. Weighted value about -7 |
| 13 | Lease figures do not add up | Right on the figures, no change in the model | The running total for 2025 falls, so I no longer rely on it. Rent stays at about 8 a year, on the lease table (5.6 due in 2026) plus new offices and short rents | No change in value |
| 14 | Supervisory board chair left | Right | In the governance paragraph, with dates. All three members now work for the company | Wording only |
| 15 | "Watch" and "too dear" side by side, and an unexplained range start | Right | The shared wording is fixed. The memo says "too dear" means Avoid. The start of the range is set 25% under its top by the shared rule; it now rounds to the same 330 as fair value at low multiples | Wording only |

The value effects are found by putting one old input group back at a time. They do not add up exactly, because the inputs work on each other.

**Also changed.** Base overhead now grows 4% a year, not 5%, because fewer aircraft are delivered. The long-run operating margin falls from 19% to 17% in the base and from 21% to 20% in the bull, the range of the Czech peers. Together these add about 3. Four charts became two to keep the memo at eight pages.

**What I rejected.** No objection in full. Three points in part. I did not use the middle of all 13 peers (11), because most of them are bigger, sell several products and have orders for years. I did not raise the bear odds or cut the bull odds for the missed June promise (6), because lower deal odds in the base already carry it. I did not lower the bull order path (1).

**Engine gap.** The shared engine counts all cash in the sale value and has no way to take off customer advances. `model.py`, `sensitivity.py` and `strict_test.py` each do it themselves, and checks tie the three together.

**Strongest argument against my verdict, which I accept as unresolved:** the Avoid is thin. A bull chance of 21% instead of 20%, or 10.5 times EBITDA instead of 10, makes it a Watch. At the middle of all 13 peers the stock is a start-buying price. Against that, the stricter test puts the price 36% above its range.
