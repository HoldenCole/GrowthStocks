# Reviews of LPTH and what changed

**Where it stands: Watch.** The price of $7.13 (close of 24 December 2026) is 15% above the top of my start-buying range. On the stricter test it is 26% above, one point into Avoid. The newest change is first.

# Year-five sale multiples, 26 December 2026

One formula now sets the sale multiples of every company outside drugs: the middle of what past companies sold for, by growth, gross margin and operating margin, times an industry ratio (`screen/frontier/multiples.md`, section 8). I wrote the inputs in `data/processed/multiple_inputs.json` first, then ran. Earlier versions of the same day are withdrawn: a table with quartiles, a formula without the industry ratio, and new shares sold above what the case is worth. **My weighted value rises by $0.17 and the top of the range by $0.16. The word stays Watch, also without the industry ratio and with my own peers.**

| $ per share | Before (price $7.00, 23 December) | After (price $7.13, 24 December) | Without the industry ratio | Test: my own peers |
|---|---|---|---|---|
| Sale price in FY32, times sales: bear / base / bull | 1.0 / 2.2 / 4.4 | 1.0 / 3.2 / 4.6 | 1.0 / 3.2 / 4.5 | 1.0 / 2.2 / 4.4 |
| Bear / base / bull value | 0.79 / 3.64 / 10.98 | 0.76 / 4.13 / 10.81 | 0.76 / 4.11 / 10.76 | 0.76 / 3.50 / 10.60 |
| Weighted value / with the idea | 4.11 / 5.09 | 4.28 / 5.26 | 4.27 / 5.24 | 3.96 / 4.95 |
| Start buying | 4.54 to 6.05 | 4.66 to 6.21 | 4.64 to 6.19 | 4.32 to 5.76 |
| Buy more | 3.46 to 4.54 | 3.58 to 4.66 | 3.58 to 4.64 | 3.41 to 4.32 |
| Stricter test: weighted value | 3.58 | 3.82 | 3.80 | |
| Stricter test: start buying / buy more | 4.06 to 5.41 / 3.14 to 4.06 | 4.24 to 5.66 / 3.30 to 4.24 | 4.23 to 5.63 / 3.29 to 4.23 | |
| Shares in five years, bear / base / bull | 1.09 / 1.08 / 1.05 times | 1.50 / 1.30 / 1.20 times | same | same |
| Signal | Watch (stricter test: Avoid) | **Watch** (stricter test: Avoid, 26%) | Watch (stricter test: Avoid, 27%) | **Watch** |

| Formula inputs, FY32 | Bear | Base | Bull |
|---|---|---|---|
| Sales growth, FY32 / FY33 | 2.2% / 1.9% | 7.4% / 9.1% | 15.5% / 13.3% |
| Gross margin / operating margin | 35% / -1% | 42% / 10% | 46% / 20% |
| Middle, with the industry ratio | 2.1 | 3.2 | 4.5 |

**Industry ratio 1.02, so times 1.01.** Twelve optics and defence companies, every one this file named before today, written down before I computed a ratio: Red Cat 0.30, IPG Photonics 0.62, Ondas 0.84, Coherent 0.87, L3Harris 1.00, Kratos 1.02, Leonardo DRS 1.03, Karman 1.20, Teledyne 1.33, Mercury 2.21, nLIGHT 2.34, Syntec Optics 3.18. The spread is wide, so the middle says little. Figures and links are in the IndustryPeers tab. I had seen the peers' EV/sales in earlier work, so the list is fixed but not blind.

**New shares, a plain error corrected.** My first run today sold the bear's new shares at up to $3.80 when that case was worth about $0.90. That added $0.11 to the bear from nothing. New shares now sell at the lower of the price path and what the case is worth, in every case: from about $0.90 in the bear and $4.87 in base in FY28. A check in the MultipleCheck tab guards it. It takes $0.12 off the weighted value.

**Which kind of sale (guide, point 6, as corrected on 26 December 2026).** Shares sold to fund a need in the cash plan go at the market path. Shares added only to match the record go at the lower of that path and the case's worth. I took the sales out and looked at cash: the lowest year-end is about $62M in the bear, $72M in base and $73M in the bull, against a minimum of $20M. No case needs the money. So every sale is of the second kind and the model stays as it is. At the market path the weighted value would be $4.40, 2.8% higher, and still Watch. Stock pay should now follow the lower price too. I left it at the market path: the change is -0.7% ($4.26) and still Watch.

**What each change is worth, one put back at a time:** base multiple +0.29, bull multiple +0.05, bear multiple 0.00, new shares -0.18.

**Bear factor 0.5.** LightPath loses money today on sales of $77M, under $100M. The result, 1.03, is almost my old 1.0.

**Shares.** The count grew 2.6 times from September 2021 (27.0M) to November 2026 (70.1M), so I have no reason to be under the record. New shares are sold in four equal amounts, FY28 to FY31, and the money stays as cash.

**Bear against the record.** The bear ends FY32 at $1.59, or 0.22 of today's price. The record's worst 35% of small loss-makers ended at 0.26. That is close.

**Chance of losing half: about 45%.** The shared script `half.py` takes the middle of 38% from my three cases and 52% from past loss-makers with sales under $100M. It replaces the 29% I worked out by hand, which counted only the bear.

**No exception, and no other plain errors found.** LightPath reports under US accounts, which expense development, so nothing is taken off the margin. The what-if figures in the memo were rerun.

# First skeptic review, 24 December 2026

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base-case DCF and five-year price independently and matched the workbook, then raised 15 objections. I reopened the sources behind objections 2, 4, 9, 11, 12 and 15 and reran the model for the ones with numbers. The verdict stays Avoid.

| | Before | After |
|---|---|---|
| Bear / base / bull value | $0.79 / $4.01 / $11.79 | $0.79 / $3.64 / $10.98 |
| Weighted value | $4.44 | $4.11 |
| Buy below | $3.33 | $3.08 |
| Buy below, counting my 5% odds of the frontier idea | not shown | $3.82 |
| Five-year return on the weighted price | 7% | 5% |
| Average of the three five-year returns | not shown (about 0%) | about -2% |
| Base revenue FY27 / FY28 | $92M / $128M | $94M / $132M |
| Bull revenue FY27 | $103M | $109M |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | Peer multiples are after stock pay, but the model applied them to EBITDA before it | Right. Leonardo DRS and Teledyne figures on StockAnalysis confirm it | Multiples converted: year five 15x to 11.8x (base), 18.5x to 16.3x (bull); year ten 12.5x to 10.5x and 15x to 13.4x. Alone this moves weighted value from $4.44 to $4.08 |
| 2 | Camera customer's order pace understated | Right. The 10-K gives about $58.0M of orders shipping in calendar 2026 and 2027, plus $11M in July | Base orders now 15 for the rest of FY27, then 35 a year and slowly rising (was 0, then 25). Alone: $4.44 to $4.48 |
| 3 | No case delivers on time | Right | Bull now ships on time (FY27 $109M, above consensus and the finance chief's comment). Base still ships late. My rerun agrees that on-time delivery adds nothing to base value, and the memo now says the argument is about long-run margin, discount rate and multiple |
| 4 | Chief executive's backlog statement missing | Right. Wording confirmed in the call transcript (secondary) | Added, with the 31% growth without Amorphous Materials and the inventory split |
| 5 | A $50M sale at $4 also needs a vote | Right | Memo fixed. The Stress tab now shows yes or no for each sale |
| 6 | Pre-mortem did not match the bear sheet | Right | Story rewritten in the memo, case story and Inputs: most new work goes to a second supplier and old orders ship late into FY29. I kept the bear numbers. A full stop would take bear from $0.79 to $0.68 |
| 7 | Same risk charged several times | Partly rejected | I kept the 35% bear weight, 11.5% rate and 25% margin of safety. The odds describe what may happen, the rate is the return a small, volatile stock should earn, and the margin covers my own errors. It is true that they stack, so the memo now says $3.08 is a no-regret price and fair value is nearer $4 to $5. At a 10% rate the weighted value is $4.71; at 25/50/25 odds it is $4.77 |
| 8 | Overheads never scale | Rejected as a number, accepted as a disclosure | They fall from 49% of revenue now to 32% in FY32 and 29% in FY37. nLIGHT runs at 35% on $318M of sales and IPG Photonics at 34% on $1.1B. The ratio and peers are now in the memo. A 15% cut in administration lifts base to $4.09 and weighted value to $4.32 |
| 9 | "1,100 for each alternate supplier" is not in the source | Right | Now "asked for capacity of about 1,100 a year", with Lockheed's volume not disclosed. Memo, Inputs and Programmes tab fixed |
| 10 | Profit comparison with consensus flattered the base | Right | Guidance tab now compares FY28 operating profit ($7.1M against $10.9M) and EBITDA after stock pay ($14.7M against $17.2M). The memo says net income matches only because of interest and low tax. The base is now about two thirds of consensus operating profit, not half |
| 11 | Preferred stock keeps growing | Right. The certificate counts unpaid dividends in the conversion | Stress tab and memo show 0.4M extra shares now, about 1.1M by 2030 and at most 1.8M by mid 2032. Not added to the count, because the proxy and past conversions used stated value only |
| 12 | "$58M in the June backlog" too firm | Right | Now "up to" |
| 13 | Only the kinder return was shown | Right | Both are shown |
| 14 | Peer-median values not shown | Right | $6.42 on sales and $7.93 on gross profit are in the memo as the best evidence against me. I give them no weight in the value, because most of those peers already earn money |
| 15 | China cash had no size | Right. The 10-Q says about 6% of cash was in China and Latvia | At most $0.07 a share, now in the memo and Summary |

**Also tested and not adopted.** The reader would use 1.5x sales for the bear exit. I kept 1.0x, which is already about 13x bear EBITDA after stock pay for a business that does not grow. The change would add $0.04 to the weighted value.

**Other changes.** New Frontier tab and memo section: LightPath as large as FLIR Systems was in 2020. The price needs about a 15% chance of that; I give it 5%. The share price path for stock awards now follows the new case prices. A note says that unvested stock units are counted both as shares and in future cost, about 1% on the cautious side.

**Strongest argument against my verdict, which I accept as unresolved:** the backlog is firm and funded, management says it will deliver, and peers on sales and gross profit value the stock at or a little above today's price. If the February and May quarters show $25M and $28M of revenue, the shares may well be higher long before my model agrees. All the kinder choices together (10% rate, 25/45/30 odds, lower overheads, 1.5x bear exit) give a weighted value of about $6.10, still below $7.00.
