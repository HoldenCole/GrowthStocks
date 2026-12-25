# AMPX: skeptic's review, 25 December 2026

Fresh reader. All values are US$ a share, weighted across the cases unless marked. I reran every formula with `shared/strict/evaluator.py` and the folder's own `path.py`. The published values come back exactly: 0.51, 1.76 and 7.50, weighted 1.29, start range 1.16 to 1.55.

**Would I sign it? The word Avoid: yes. The range: no, it is about a third too low.** My start range is **$1.80 to $2.45** and my buy-more range **$1.35 to $1.80**. The price is $8.23, so the word does not change.

## Is the wide gap earned, or is it stacked caution?

Both. The size of the gap is earned. The exact range is not.

| Test | Weighted | Start range | Word |
|---|---|---|---|
| Folder | 1.29 | 1.16 to 1.55 | Avoid |
| Folder's cases at my odds (55/35/10) | 1.65 | 1.46 to 2.01 | Avoid |
| My cases at the folder's odds | 1.59 | 1.43 to 1.90 | Avoid |
| **My cases, my odds** | **2.02** | **1.80 to 2.45** | **Avoid** |
| Every soft input at its kind end at once (no extra cost of clean cells, half the price erosion, no price drop on peace, multiples half higher, 10% rate), folder's odds | 2.57 | 2.31 to 3.09 | Avoid |
| Same, with odds of 40/40/20 | 4.75 | 4.18 to 5.88 | Avoid |

So the kind end of everything together still leaves the top 29% below the price. The bar is not what keeps this stock out. On my cases the bull needs 54% odds for Watch and 71% for Start buying.

**A check from outside the model.** For the folder's own 14 companies I looked up what each was worth five years later, as enterprise value over its sales at the start (FMP yearly figures).

| Company | Value in year 5 / sales at start | Note |
|---|---|---|
| Plug Power | 17.5 | The folder calls it a bear |
| Microvast | 11.1 | Base |
| Hollysys | 3.2 | Base |
| CBAK | 1.7 | Bear |
| CPI Aero | 1.5 | Bear |
| Pioneer Power | 1.2 | Base |
| Sunworks | 0.8 | Bear |
| FuelCell | 0.8 | Bear. FMP's share count is broken by later reverse splits. I rebuilt it from the price, so treat it as rough |
| Electro Scientific | 0.6 | Bear |
| TII, Highpower | 0.5 each | My assumption, not looked up. Both were bought |
| A123, Ecotality, XT Energy | 0 | Bear |

The average is **2.8 times**, or 1.7 without Plug. The folder's cases give 2.6 times 2026 sales. At 2.8 times, Amprius is worth roughly $1.45 to $1.60 today. So the folder's total fits its own list. It is not wildly harsh.

The two list members that were priced for growth at the start are Plug (5 times sales) and Microvast (17 times). Their shares went from 3.00 to 3.16 and from 17.10 to 2.80 in five years. Amprius trades at 9.2.

On the wide list the big winners were worth far more. Tesla alone adds 1.1 to the average of 157, and seven others add 1.1 more. I did not look up the remaining names. This is why I sit above the folder.

## My cases

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Odds | 55% | 35% | 10% | |
| Value today | 0.59 | 2.40 | 8.59 | 2.02 |
| Sales 2027, 2031, $M | 155, 112 | 202, 418 | 237, 834 | |
| Cash gross margin 2031 | 22% | 31% | 36% | |
| EBITDA margin 2031 | 4% | 15% | 21% | |
| Sale multiple 2031 | 0.6 | 1.8 | 3.5 | |

What I changed: half of the extra cost of clean US cells is passed on in the price. The price premium erodes 10% slower in the bear and 15% slower in the base. A ceasefire cuts all prices by 8%, 5% and 4%, not 10%, 8% and 5%. US volume in the base grows 5 points faster in 2027 to 2029. The base multiple is 1.8 and the bull 3.5 (AeroVironment 3.47). Everything else is the folder's.

Why 10% for the bull: of 157 makers, 5 pass the folder's bull line and 14 pass on sales alone. Eleven pass on sales with EBITDA above zero (7%, or 9% of those that grew 60% or more). I go slightly above, because US law shuts out Chinese cells by date and the company has no debt. That is the kind end of the evidence. I cannot support 20%.

## Objections, most serious first

1. **ERROR, too low. A price gap is used as a cost gap.** `na_f` adds 25% to the cost of clean US cells, because North American packs cost $145 against $117. BloombergNEF gives those as prices, and says the North American price rose 16% in 2026. Buyers pay that gap. In the model US prices erode like all others while cost rises 25%, so Amprius bears all of it. The company says pouch prices are rising. With the cost fully passed on: 1.29 becomes **1.51**, base 1.76 becomes 2.18. Half passed on is about +0.11. Fix: let the US price carry at least half.

2. **JUDGMENT, too low. The bull line needs sales and margin together, and it files winners as "base" or "bear".** On the wide list Tesla (34 times sales), Pure Storage (9.4) and FireEye (9.4) count as base, worth $1.76 here. On the main list Plug (3.6 times) counts as bear, worth $0.51, though buyers valued it at 17.5 times its starting sales. Half of the wide list's 111 bears (55) had positive EBITDA. Folder's cases at 55/35/10: **1.65** against 1.29. Counts with small rule moves: bull 0% (main), 3% (wide), 7% (EBITDA above zero), 9% (sales alone). In value, on the folder's cases, that is about 0.87 to 1.6.

3. **ERROR, in the event table and the watch list. The March guide hurdle does not fit how this company guides.** It first guided 2026 at "at least $125 million", then 130, 140 and 145. The first guide was 14% under the outcome. On that habit (one year only) the folder's own bull, with $237M in 2027, would first guide about $204M, and its base about $172M. Yet the folder gives $230M a 90% chance in the bull and 20% in the base. `catalysts.md` says a guide below $200M "would prove my caution right". It could happen in a year that ends at consensus. Fix: put the hurdle near $200M. With chances of 2%, 15% and 60%, my cases give a 12% chance of the event, then a start range of $4.55 to $6.63, and $1.40 to $1.87 without it. That is just inside Watch at today's price, but it does not reach the price. No `event.json` is needed.

4. **JUDGMENT, too low. Peace, price erosion and rivals are three cuts to the same price.** Rival supply already erodes the premium by 5% to 15% a year. A ceasefire then cuts every cell's price by another 5% to 10%, in the US and Asia too, and also cuts volume. Without the extra price cut: 1.37. With erosion halved: 1.59. The odds of peace are not harsh. Polymarket had 44% by the end of 2027 and the folder uses 30%.

5. **JUDGMENT, both ways. The exit hides the margin.** A multiple of sales ignores profit. Five points of gross margin move the published value from 1.29 to 1.52, or to 1.08. With EBITDA multiples set to give the same start (19.4 times base, 16.6 bull), five points give **1.75, or 0.74**. The margin is therefore the biggest hidden bet, and the memo's table plays it down. Fix: show both tests.

6. **JUDGMENT, too low. The base gross margin ends below today's.** It is 26.7% in 2031, against 26.9% reported in Q3 with 11% of sales going on air freight. The model saves 4 points of freight and grows volume 3.4 times, yet the margin falls. The peer table uses 22% for Enovix. Its latest quarter was 30.1%, or 34.5% on its own measure. I get 31% for the base. I see no evidence for 35% or more over time. EnerSys earns 30%, Ultralife 26%.

7. **JUDGMENT, slightly too low. Base sales.** $199M in 2027 is just below the lowest of nine brokers ($199.6M). $336M in 2030 is 39% below the lowest of six ($550M). I would not go near consensus. New orders over four quarters were 0.94 of sales, and the base already grows 2.6 times by 2031, more than the middle of the wide list's own base group (2.05 times). If the base case had the bull's US and European volume, the value would be 1.83.

8. **JUDGMENT. The three upward changes.** (a) Adding one company to each case: justified, keep. Undone, 0.87. (b) Bull sales up from 5.2 to 5.7 times: justified, because the bull must be a real success. Worth about 0.04. (c) A 50% sale in the bear, made after the first value was seen: the reason is sound, but the number is not. Two of 14 were bought, and 34 of 157. At 25% the value is 1.20. A board that hands back cash gives the same answer without the claim. Keep the value and change the reason.

9. **ERROR, presentation. The memo's list of changes does not add up.** It says 1.13 plus 0.09. The result is 1.29. `spot_check.md` shows the missing 0.07, from the new share price path. Say so.

10. **ERROR, small, too low.** The sale at the end of 2028 leaves out the $13M still due under the Fremont contract, which the other two methods count. About +0.02.

11. **JUDGMENT. Cash flow value against exit value in the bull ($5.52 and $9.56).** The exit pays 3.0 times sales in 2031, or 19.6 times EBITDA after stock pay. The cash flow model implies only 1.3 times sales (6.7 times EBITDA) in 2036, because it charges 12% for ever on a business that is then mature. At 10% it gives $7.70. The truth is between them, near $7.50 to $8.60. An average is fair.

12. **JUDGMENT, small. Share sale.** At today's market price in every case the value is 1.31. At each case's own worth it is 1.14. No planned sale gives 1.18 and $100M gives 1.39. No flip. The 4.35M awards are 2.9% of shares, about $0.04. They are already paid for in future stock pay, so leave them out.

13. **JUDGMENT, slightly too kind. Working capital.** The base ties up 24 cents for each new dollar of sales in 2027, against 37 today. If receivables stay at 36% of sales: 1.20.

14. **Checked, and I agree. The grant.** $22.3M is committed and $52.5M is not. It is a fixed-price contract paid by milestone, with no match. The chief executive says "most of those funds" go on tools. Counting none is fair. If 30% of the $22.3M stayed with Amprius, +0.02.

15. **Checked, and I agree. The big idea at zero.** One of 121 names would be 0.8%, or about $0.08. It changes nothing.

**Volume and price.** The pairs give the known sales total at any split. Prices of $350 and $700 give 1.35 and 1.25. The split does not matter.

**The rules on Chinese-linked batteries.** They help on demand from 2028. As modelled they hurt on cost, which is objection 1. They help SES AI and Enovix as well.

## What is too kind

The 1.7 multiple on a base case that earns 32 times EBITDA after stock pay, against 8.3 for EnerSys. Peace odds below the market's. Lower working capital. A 50% chance of a buyer in the bear. A new share sale at $4.39 in a case worth $0.51. Together these offset part of the harsh items. That is why the total fits the outside check.

## Numbers checked at their source

| Number | Folder | Source | Result |
|---|---|---|---|
| Price, 24 Dec | 8.23 | StockAnalysis page and price file | Same |
| Shares, 6 Nov 2026 | 146,643,613 | 10-Q cover | Same |
| Cash; restricted | 60.685; 1.156 | 10-Q | Same (1.100 + 0.056) |
| Receivables; stock; prepaid | 45.9; 15.9; 18.9 | 10-Q | Same |
| Sales Q3; nine months | 39.145; 101.713 | 10-Q | Same |
| North America Q3; nine months | 12.2; 23.9 | 10-Q | Same |
| Europe, Middle East, Africa, nine months | 63.1 | 10-Q | Same |
| Ukraine Q3; nine months | 8.7; 29.1 | 10-Q | Same |
| Signed orders | 46.0 | 10-Q | Same |
| Three customers; share of unpaid bills | 49%; 64% | 10-Q | Same |
| Options; awards; warrants | 6.50M; 4.35M; 10.47M | 10-Q | Same |
| 2025 and 2024 sales by region; Ukraine 33.0 and 6.4 | Same | 10-K | Same |
| 2026 guide: sales, margin, EBITDA, grants | 145; 28%; 2.5; 8.0 | Q3 release | Same. The release says "$145 million", not "at least" |
| Fourth-quarter margin implied | 35% | Q3 call: "almost 35%" | Same |
| Freight; possible saving | 11%; 5 points | Q3 call | Same |
| Price floor; pack prices | 350; 600 to 1,300 | Q3 call | Same |
| Pentagon money: total, committed, open | 74.8; 22.3; 52.5 | Agreement | Same |
| Ultralife: price; 2025 sales | 320; 191 | EnerSys release | Same |
| SES AI line | 1M to 3M cells by Q2 2027 | Shareholder letter | Same |
| Enovix 2027 guide; line; drone pipeline | 65 to 85; 19; 150 | Q3 release | Same |
| Pack prices | 117; 145 | BloombergNEF | Same, but they are prices (objection 1) |
| Berzelius purchases 2025; Q1 2026 | 23.6; 10.4 | Proxy | Same |
| Dates of the ban | 2028, 2029, 2031 | 10 USC 4865 | Same |
| First 2026 guide | 125 | Q4 2025 call | Same |

Not confirmed by me: the $2.40 average option price, the $131.0M of tax losses, and the 2030 goals in management's own words. An analyst states the $800M on the Q3 call.

## Would I sign it

**Yes for Avoid. For the range, yes if objections 1, 2 and 3 are settled.** The strongest case against the word: US sales doubled in one quarter, the law closes the door on Chinese cells from 2028, and a strong March guide would raise the bull odds to about half. Even then my range stops at $6.63.
