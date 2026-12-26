# Skeptic review of PL and what changed

**Where it stands: Avoid.** The price of $12.57 (24 December 2026) is 82% above the top of my start-buying range. With my own named peers it is Avoid too. The newest check is first. The older section stands as it was written then.

# US government orders, 26 December 2026

The project's search of award records showed US money committed to Planet falling from $60.0M to $21.8M between government years 2025 and 2026. I checked whether the base case still holds.

- **The model has no US government line.** It sits inside data licences, which grow about 11% in FY28 without Ukraine.
- **Mostly timing.** NASA placed two yearly orders in 2025 and the next one in November 2026. The Navy ordered twice in 2025, once in 2026. A Pentagon research deal shrank from $10.2M to $3.5M. That part, and a smaller NASA order (20.0, 13.5, then 14.5), are real.
- **Sales went the other way.** US revenue rose 11% in FY25 and 13% in FY26. North America rose 19% in nine months of FY27, though only 8% in the third quarter. Defense and intelligence rose 39% that quarter, civil 7% and commercial 39%.
- **Decision: no input changed.** The path is fair. The weak third quarter in North America is the thing to watch.
- **Size of the risk:** each 10% off US government sales takes $0.12 to $0.36 from the weighted value of $4.26. The low end uses $41M of sales (the record), the high end $124M (all US customers). The test cuts data sales from FY28 in all three cases and does not solve the new-share price path again.
- **No value changed:** $1.59 / $3.53 / $10.06, weighted $4.26, start $5.18 to $6.91, Avoid.

# Year-five sale multiples, 26 December 2026

One formula now sets the sale multiples of every company outside drugs: the middle of what past companies sold for, by growth, gross margin and operating margin (`screen/frontier/multiples.md`, section 8). The inputs are in `data/processed/multiple_inputs.json`.

| US$ per share, price 12.57 | Before | After | Test: my own peers |
|---|---|---|---|
| Sale multiple in FY32, times sales: bear / base / bull | 1.5 / 2.8 / 5.5 | 2.0 / 3.3 / 4.9 | 1.5 / 2.8 / 5.5 |
| Bear / base / bull value | 1.43 / 3.29 / 10.71 | 1.59 / 3.53 / 10.06 | 1.45 / 3.25 / 10.64 |
| Weighted value | 4.22 | 4.26 | 4.19 |
| Start buying / buy more | 5.16 to 6.88 / 4.07 to 5.16 | 5.18 to 6.91 / 4.10 to 5.18 | 5.11 to 6.82 / 4.07 to 5.11 |
| Shares in five years, bear / base / bull | 1.29 / 1.19 / 1.24 times | 1.25 / 1.30 / 1.25 times | as after |
| Signal | Avoid | **Avoid** | **Avoid** |

| Formula inputs, FY32 | Bear | Base | Bull |
|---|---|---|---|
| Sales growth, FY32 / FY33 | 1.1% / 1.1% | 9.9% / 8.7% | 17.1% / 14.7% |
| Gross margin / operating margin after stock pay | 49% / -3% | 54% / 2% | 58% / 12% |
| Lower quartile / middle / upper quartile | 1.5 / 2.5 / 4.0 | 2.0 / 3.3 / 5.4 | 3.6 / 4.9 / 6.8 |

**Margins checked, because the formula counts them again.** Gross margin holds the full cost: staff, ground stations, satellite depreciation and stock pay. It was 56% in the last four quarters. Operating margin was -22%. The base gives 2% after stock pay of 9% and depreciation of 15% of sales. EBITDA before stock pay is then 26%, the company's own long-term target. I found no kind margin.

**Industry ratio: 1.01, so no real change.** The ten peers this model already named sell at 0.54 to 6.15 times the formula (`data/processed/industry_peers.csv`). BlackSky, the closest, sells at 0.72 and Spire at 1.01. The word was Avoid before this step and is Avoid after it. The evidence behind the ratio is thin.

**Shares.** The base now sells 43.5M shares in FY29 to FY31, at the lower of the price path and what the case is worth (NewShares tab). That takes the base from $3.62 to $3.53. Planet's own count grew 1.41 times in the last five years.

**The bear against the record.** My bear ends at 19% of today's price in five years. The record's worst 30% of loss-makers of this size kept 53%. Bear sales are 1.13 times today's, against 1.4 in the record. At 1.4 times it would still end near 23%. The gap comes from the start: 11 times sales. I leave it.

**The chance of losing half** is about 35% (`shared/scripts/half.py`, the same sum for every company): 48% from my own cases, 21% from past companies of its kind.

**Is the range too low?** The owner once said so. Planet sells today at 1.75 times what the formula gives with the growth analysts expect. If buyers keep all of that premium for five years, the top of the range is $9.08, still Avoid. Multiples would have to be about three times the formula's to reach $12.57. DigitalGlobe, the listed image company before Planet, sold at 0.51 to 1.25 times the formula in 2013 to 2016. So I do not think the rule is wrong here. The price asks for sales my bull case does not reach: about $2.4B in FY32 at the base multiple.

**Also moved:** the price, from $12.82 (23 December) to $12.57. The model now takes sale multiples on sales in every case. The old multiples of EBITDA stay on the SumOfParts tab as a test.

# First review, 24 December 2026

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base cash flow model independently and matched the workbook ($1.69 against $1.68), then raised 14 objections. Weighted value moved from $4.45 to $4.22 and the buy price from $3.34 to $3.16. With my 7% odds of the frontier case the figures are $5.91 and $4.43. The verdict stays Avoid.

| Value per share | Bear | Base | Bull | Weighted | Buy below |
|---|---|---|---|---|---|
| Before | $1.43 | $3.53 | $11.80 | $4.45 | $3.34 |
| After | $1.43 | $3.29 | $10.71 | $4.22 | $3.16 |

"Effect" below is what the new model would show without that one change, against $3.29 base and $4.22 weighted. The effects overlap, so they do not add up.

| # | Objection | Verdict | What I did | Before and after |
|---|---|---|---|---|
| 1 | Convertible counted as debt and as shares in three places | Right, error | The notes are now debt below $11.95 and shares above it, never both. A new check tests it. The memo uses the workbook figures. The shared engine had the same fault on the Comps tab (4.83). It is now fixed there too and shows 4.23; the memo's 4.28 also drops options that would be worthless at that price | Sum of parts $2.43 / $5.30 / $8.54, now $2.78 / $6.06 / $9.47. Peer value $3.74, now $4.28. Selling all the remaining stock at $12.82, on the old weighted value: $6.15, corrected $6.34 |
| 2 | The bull case is only management's own targets; no case shows the big idea | Right | Added a frontier case built from market sizes, not from the reviewer's figures: $6.0B of revenue, 28% margin, 520M shares. It stays outside the weighted value. It replaces the "one in ten" paragraph | None before. Now $81 a share in 2036, $28 today. The price needs 36% odds; I give 7% |
| 3 | Wrong size group in the base rates | Right, error | Planet's $404M of sales is about $285M in 2015 dollars (price index 237.0 in 2015, 336.0 in November 2026, checked). Only the under-$325M group applies | Growth above 30%: "1.1% or 7.7%", now 7.7%. Above 20%: "5% to 18%", now 18.1% |
| 4 | 17x exit is too high against the model's own cash flows | Right | Peer multiples are after stock pay and mine was applied before it. I now set the multiple after stock pay (18x base, 22x bull) and convert. I kept a multiple above the 5.6x my cash flows support, because this method asks what a buyer might pay. The memo gives both methods as a range | Base 17x, now 11x. Bull 22x, now 17x. Effect: base $4.30, weighted $5.03 with the old multiples |
| 5 | Margin doubles overnight in year 11 | Right | The margin now climbs in even steps from FY37 to year 20 (MarginPath tab). The memo says all base cash flow value sits after year 10 | FY37 margin 8.2%, now 12.3%, because of items 8 and 9. Effect: weighted $4.25 with the jump, $4.11 if the margin never rises |
| 6 | "Planet builds and owns the satellites" is not established | Right on Japan, wrong on the rest | On the third-quarter call the finance chief said customers of dedicated capacity "are not taking ownership of the hardware". That covers the German and November contracts. Japan is not disclosed: a trade report calls it the customer's own fleet. Reworded, and listed under "What I could not verify" | No number changed. If Japan owns its fleet, item 7's 13% line is the guide |
| 7 | Satellite cost of 22% is not measured | Right that it is weak; number kept | FY26 and FY27 spending, less the own fleet, points to about 17% so far, with the Japanese satellites unfinished. I keep 22% and show the range in the memo | Effect: weighted $4.47 at 13%, $3.99 at 30% |
| 8 | Base new awards too low against the record | Mostly right | Base now signs 2.6 programmes a year at $170M, the pace of the last two years, growing slowly. I did not use $550M a year, because $481M of the last two years' $1.1B is one contract | FY28 awards $320M, now $442M. Effect: base $2.79 with the old awards, $3.92 at $550M |
| 9 | New programmes never renew | Right | They now renew after six years at the same rate as signed contracts, with new satellites paid for | Effect: base $3.17, bull $10.14 without it |
| 10 | Unused tax losses ignored; notes deducted at par | Half right | Tax losses left after FY37 now count. I kept the notes at $460M. Lenders accepted 0.5% interest because the right to convert is worth something. Taking the discount and ignoring that right would count only the good half | Tax losses: base $0.09, weighted $0.05. Notes at $350M would add $0.13 weighted |
| 11 | 9% data growth is partly an input | Right | The 4% to 13% range now sits beside the figure. The effect is in the memo | Weighted $3.26 with growth 5 points lower, $5.12 with it 4 points higher |
| 12 | 35% bear stacks every failure | Right | Odds are now tied to the record: 22% of companies this size grew under 5% a year after inflation. Bear stays above that because Planet loses money and 12% of sales came from Ukraine | 35/45/20, now 30/50/20. Effect: weighted $4.12 with the old odds |
| 13 | AI tests in orbit left out | Right | Confirmed in the third-quarter release: Suncatcher satellite launched, first test of Google's chips done, outside AI model run on a Pelican in under eight minutes, Planet AI opened. No revenue is disclosed, so it moves only the frontier odds | None before. No effect on the three cases |
| 14 | BlackSky margin, a source link and a research note | Right | Memo says 30% was one adjusted quarter and near zero over twelve months. "Ten Pelicans" now cites the March 2025 results release. `data/research.md` notes that I later opened the investor deck | Wording only |

**Where I kept my number against the review:** 22% satellite cost (7), $442M rather than $550M of awards (8), notes at par (10), and an exit multiple above what my own cash flows support (4).

**Strongest argument against my verdict, which I accept as unresolved:** awards arrive in single jumps, few Western suppliers exist, and Planet is one of very few companies already testing AI chips in orbit. A buyer who waits for proof may pay far more. My answer is that today's price already asks for about a one-in-three chance of the frontier case.
